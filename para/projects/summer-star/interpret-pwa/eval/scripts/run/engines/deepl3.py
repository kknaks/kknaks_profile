"""DeepL ③ 두 단계 — Voice 받아쓰기(spoken terms) → 원문 확정 조각마다 /v2/translate.

근거 문서(2026-12-10 DeepL 문서 MCP):
- Voice 세션(POST /v3/voice/realtime): `target_languages` 는 required 표시가 없다(required 는 source_media_content_type
  뿐) — 대상 없이 받아쓰기만 여는 예시는 문서에 없다 → 실물로 확인. 400 이면 대상 하나(voice_fallback_target)를
  받고 그 번역은 버린다. spoken_terms_id 는 세션 칸(/api-reference/voice/request-session).
- 원문 확정 = source_transcript_update.concluded (/api-reference/voice/voice.asyncapi.yaml)
- /v2/translate: text[] · source_lang · target_lang · context(번역 · 과금 안 됨) · model_type(quality_optimized) ·
  glossary_id · custom_instructions(≤10 × 300자 · 대상 언어 style_rules 키 — yue ✗) · show_billed_characters
  (/api-reference/translate/request-translation · /docs/customize/custom-instructions)
- 언어: 원문 zh(대만도 zh) · 대상 ZH-HANS · ZH-HANT · YUE(텍스트 번역 표에 Cantonese) · EN-US(EN 은 옛 값)
  (/docs/getting-started/supported-languages)

번역 단위(conditions.json translate.per): sentence(기본) = 원문 확정 조각을 모아 문장부호(. ? ! 。 ？ ！)로 끝나는 조각에서
한 번 + 끝에 남은 것 한 번 · segment = 확정 조각마다. pilot-2 첫 회 실물: Voice 확정 조각이 낱말 단위(「자가세안하고」 ·
「오셨어요?」)라 조각마다 번역하면 뜻이 깨졌다(请用粉扑轻轻涂抹) → sentence 로 바꿈.
순서: 번역 단위가 차면 대기열에 넣고, 일꾼 하나가 순서대로 하나씩 /v2/translate 를 부른다(번역문 순서 보장).
끝: Voice end_of_stream 을 받고 대기열의 번역이 다 끝나면 끝 이벤트.
시각(단계별 지연 — 문장 시작 기준 ms): 조각마다 원문 확정 받은 때 · 번역 요청 보낸 때 · 번역 응답 받은 때(stages).
가정(문서에 없음): 조각 사이 이음은 zh · zh-Hant · yue · ja 대상이면 붙이고 그 밖은 띄어쓰기 하나.
"""

import asyncio
import json
import re
import time
import urllib.error
import urllib.request

import websockets

from run.engines.base import EngineError, RateLimited, Unsupported, ws_status
from run.engines.deepl import DeepLEngine

NO_SPACE_TARGETS = {"zh", "zh-Hant", "yue", "ja"}
SENTENCE_END = re.compile(r"[.?!。？！]$")


class DeepLTwoStepEngine(DeepLEngine):
    name = "deepl3"
    vendor = "deepl"
    voice_targets_rejected = False  # 대상 없는 Voice 세션이 400 이면 이번 실행 동안 바로 대안 대상으로

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.src = self.tgt = None
        self.voice_targets_used = None
        self.stages: list[dict] = []
        self.translations: list[str] = []
        self.queue: asyncio.Queue | None = None
        self.segq: asyncio.Queue | None = None
        self.tasks: list[asyncio.Task] = []
        self.billed_characters = 0
        self.buffer: list[str] = []
        self.per = ((self.tuning or {}).get("translate") or {}).get("per", "sentence")

    # 언어 ---------------------------------------------------------------
    def check_support(self, src: str, tgt: str) -> None:
        if src in self.conf.get("unsupported", []):  # Voice 원문 인식이 yue 를 못 함(문서)
            raise Unsupported(f"DeepL Voice 원문 언어에 {src} 없음(문서) — 두 단계도 불가")

    def _tr_lang(self, code: str, target: bool) -> str:
        m = self.conf.get("translate_target_map" if target else "translate_source_map", {})
        return m.get(code, code.upper())

    def lang_settings(self, src: str, tgt: str) -> dict:
        t = (self.tuning or {}).get("translate") or {}
        return {
            "voice": {"source_language": self.conf.get("source_map", {}).get(src, src),
                      "source_language_mode": self.conf.get("source_language_mode", "fixed"),
                      "target_languages": self._voice_targets(tgt)},
            "translate": {"source_lang": self._tr_lang(src, False), "target_lang": self._tr_lang(tgt, True),
                          "model_type": t.get("model_type")},
        }

    def _voice_targets(self, tgt: str) -> list[str]:
        if (self.tuning or {}).get("voice_targets", "none") == "none" and not type(self).voice_targets_rejected:
            return []
        fb = (self.tuning or {}).get("voice_fallback_target", "en")
        return [self.conf.get("target_map", {}).get(fb, fb)]

    def session_body(self, src: str, tgt: str) -> dict:
        lang = self.lang_settings(src, tgt)["voice"]
        body = {"source_media_content_type": self.conf["content_type"], "message_format": "json",
                "source_language": lang["source_language"], "source_language_mode": lang["source_language_mode"]}
        if lang["target_languages"]:
            body["target_languages"] = lang["target_languages"]
        return {**body, **self.tuning_fields()}

    def voice_glossary(self) -> bool:
        return False  # glossary 는 /v2/translate 에서

    # 연결 ---------------------------------------------------------------
    async def connect(self, src: str, tgt: str) -> None:
        self.check_support(src, tgt)
        self.src, self.tgt = src, tgt
        body = self.session_body(src, tgt)
        try:
            info = await asyncio.to_thread(self._request_session, body)
        except EngineError as exc:
            if exc.code == 400 and "target_languages" not in body:
                type(self).voice_targets_rejected = True  # 대상 없이 안 됨 → 대안 대상 하나 받고 무시
                body = self.session_body(src, tgt)
                info = await asyncio.to_thread(self._request_session, body)
            else:
                raise
        self.voice_targets_used = body.get("target_languages", [])
        url = f"{info['streaming_url']}?token={info['token']}"  # token 1회용 — 기록하지 않음
        try:
            self.ws = await websockets.connect(url, open_timeout=15, max_size=None)
        except websockets.exceptions.InvalidStatus as exc:
            code = ws_status(exc)
            raise (RateLimited if code == 429 else EngineError)(f"deepl 연결 거절 HTTP {code}", code) from None
        self.queue = asyncio.Queue()
        self.segq = asyncio.Queue()
        self.tasks = [asyncio.create_task(self._read()), asyncio.create_task(self._worker())]

    def _ms(self) -> float | None:
        return None if self.t_ref is None else round((time.monotonic() - self.t_ref) * 1000, 1)

    async def _read(self):
        try:
            async for raw in self.ws:
                msg = json.loads(raw)
                if "source_transcript_update" in msg:
                    for seg in msg["source_transcript_update"].get("concluded", []):
                        if (seg.get("text") or "").strip():
                            self.buffer.append(seg["text"])
                            if self.per == "segment" or SENTENCE_END.search(seg["text"].strip()):
                                await self._dispatch()
                await self.queue.put(msg)
                if "end_of_stream" in msg or "error" in msg:
                    break
        except websockets.exceptions.ConnectionClosedError as exc:
            await self.queue.put({"deepl3_error": f"deepl 연결 끊김: {exc.code}"})
        await self._dispatch()  # 끝 — 문장부호 없이 남은 원문(태국어 등)
        await self.segq.put(None)  # 받아쓰기 끝 → 일꾼이 남은 번역을 마치고 끝 이벤트

    async def _dispatch(self):
        """모인 원문 확정 조각을 번역 단위 하나로(per=sentence: 문장부호에서 · per=segment: 조각마다)."""
        text = "".join(self.buffer).strip()
        n = len(self.buffer)
        self.buffer = []
        if not text:
            return
        self.stages.append({"i": len(self.stages), "src": text, "src_segments": n, "src_concluded_ms": self._ms()})
        await self.segq.put(self.stages[-1])

    async def _worker(self):
        while True:
            stage = await self.segq.get()
            if stage is None:
                break
            stage["tr_request_ms"] = self._ms()
            try:
                body = await asyncio.to_thread(self._translate, stage["src"].strip())
            except EngineError as exc:
                await self.queue.put({"deepl3_error": str(exc), "rate_limited": isinstance(exc, RateLimited),
                                      "code": exc.code})
                return
            stage["tr_response_ms"] = self._ms()
            if stage["tr_request_ms"] is not None and stage["tr_response_ms"] is not None:
                stage["translate_ms"] = round(stage["tr_response_ms"] - stage["tr_request_ms"], 1)
            tr = (body.get("translations") or [{}])[0]
            stage["text"] = tr.get("text", "")
            stage["billed_characters"] = tr.get("billed_characters")
            stage["model_type_used"] = tr.get("model_type_used")
            self.billed_characters += int(tr.get("billed_characters") or 0)
            await self.queue.put({"deepl3_translation": {"i": stage["i"], "text": stage["text"]}})
        await self.queue.put({"deepl3_end": {}})

    def translate_body(self, text: str) -> dict:
        t = (self.tuning or {}).get("translate") or {}
        lang = self.lang_settings(self.src, self.tgt)["translate"]
        body = {"text": [text], "source_lang": lang["source_lang"], "target_lang": lang["target_lang"],
                "show_billed_characters": True}
        if t.get("model_type"):
            body["model_type"] = t["model_type"]
        if t.get("context"):
            body["context"] = t["context"]
        if t.get("custom_instructions"):
            body["custom_instructions"] = list(t["custom_instructions"])
        if (self.tuning or {}).get("glossary_id"):
            body["glossary_id"] = self.tuning["glossary_id"]
        return body

    def _translate(self, text: str) -> dict:
        headers = {"Authorization": f"DeepL-Auth-Key {self.key}", "Content-Type": "application/json"}
        if self.run_tag:
            headers["X-DeepL-Reporting-Tag"] = self.run_tag[:100]
        req = urllib.request.Request(self.conf["translate_url"], data=json.dumps(self.translate_body(text)).encode(),
                                     headers=headers, method="POST")
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                return json.loads(resp.read())
        except urllib.error.HTTPError as exc:
            detail = ""
            try:
                detail = " " + str(json.loads(exc.read() or b"{}").get("message", ""))[:200]
            except Exception:  # noqa: BLE001
                pass
            cls = RateLimited if exc.code == 429 else EngineError
            raise cls(f"deepl translate HTTP {exc.code}{detail}", exc.code) from None

    async def messages(self):
        while True:
            msg = await self.queue.get()
            yield msg
            if "deepl3_end" in msg or "deepl3_error" in msg or "error" in msg:
                return

    def parse(self, msg: dict) -> list[dict]:
        if "deepl3_error" in msg:
            raise (RateLimited if msg.get("rate_limited") else EngineError)(msg["deepl3_error"], msg.get("code"))
        if "deepl3_translation" in msg:
            text = msg["deepl3_translation"]["text"]
            sep = "" if (not self.translations or self.tgt in NO_SPACE_TARGETS) else " "
            self.translations.append(text)
            return [{"kind": "tr_final", "text": sep + text}] if text else []
        if "deepl3_end" in msg:
            return [{"kind": "end"}]
        events = [e for e in super().parse(msg) if e["kind"] in ("src_final", "src_partial")]
        return events  # Voice 대상 글(대안 대상)과 Voice end_of_stream 은 쓰지 않는다

    def extra_record(self) -> dict:
        out = super().extra_record()
        if self.tuning:
            t = self.tuning.get("translate") or {}
            out["tuning"].update({"glossary_id": self.tuning.get("glossary_id"),
                                  "glossary_entries": len((self.tuning.get("glossary") or {}).get("entries") or []) or None,
                                  "model_type": t.get("model_type"),
                                  "custom_instructions": len(t.get("custom_instructions") or []),
                                  "context_chars": len(t.get("context") or "")})
        out["voice_targets_used"] = self.voice_targets_used
        out["stages"] = self.stages
        out["translate_billed_characters"] = self.billed_characters
        return out

    async def close(self) -> None:
        for task in self.tasks:
            if not task.done():
                task.cancel()
        await asyncio.gather(*self.tasks, return_exceptions=True)
        await super().close()
