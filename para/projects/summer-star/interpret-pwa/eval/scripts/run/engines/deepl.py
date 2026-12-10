"""DeepL Voice API(실시간).

근거 문서(2026-12-09 확인):
- 세션 요청 REST(POST /v3/voice/realtime · 본문 필드 · 응답 streaming_url/token · 429/456):
  https://developers.deepl.com/api-reference/voice/request-session
- WebSocket 메시지(source_media_chunk · end_of_source_media · source/target_transcript_update(concluded/tentative) ·
  end_of_source_transcript · end_of_target_transcript · end_of_stream · error):
  https://developers.deepl.com/api-reference/voice/voice.asyncapi.yaml
- 언어(원문 zh 만 · 대상 zh-HANT · th 원문 지정 필수 · yue 없음): https://developers.deepl.com/docs/voice/supported-voice-languages
- 조각 조건(최대 1초/100KB · 권장 50~250 ms): 위 asyncapi SourceMediaChunk
- 인증 헤더 Authorization: DeepL-Auth-Key <키>: https://developers.deepl.com/api-reference/voice/request-session
- 사용량 GET /v2/usage(speechToText 분): https://developers.deepl.com/api-reference/usage-and-quota/check-usage-and-limits

설계: source_language(fixed) · target_languages(대만 = zh-HANT) · yue 는 미지원 → 호출하지 않음.

가정(문서에 없음):
- 분당 단가 · 회(세션)마다 1분 올림 여부 → 예상 비용 null, 실제는 /v2/usage 분 수로.
- 동시 세션 한도 → config 10.
- Pro 끝점(api.deepl.com) 사용 — Voice API 는 Free 제외(문서 overview).
- 확정 번역 = target_transcript_update.concluded 를 받은 순서대로 이은 것 · 끝 = end_of_stream.
"""

import asyncio
import base64
import json
import urllib.error
import urllib.request

import websockets

from run.engines.base import Engine, EngineError, RateLimited, Unsupported, ws_status


class DeepLEngine(Engine):
    name = "deepl"
    audio_kind = "mp3"

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.ws = None
        self.session_id = None

    def check_support(self, src: str, tgt: str) -> None:
        bad = [x for x in (src, tgt) if x in self.conf.get("unsupported", [])]
        if bad:
            raise Unsupported(f"DeepL Voice 지원 언어에 {', '.join(bad)} 없음(문서)")

    def lang_settings(self, src: str, tgt: str) -> dict:
        return {
            "source_language": self.conf.get("source_map", {}).get(src, src),
            "source_language_mode": self.conf.get("source_language_mode", "fixed"),
            "target_languages": [self.conf.get("target_map", {}).get(tgt, tgt)],
        }

    def session_body(self, src: str, tgt: str) -> dict:
        lang = self.lang_settings(src, tgt)
        body = {"source_media_content_type": self.conf["content_type"], "message_format": "json", **lang}
        return {**body, **self.tuning_fields()}

    def tuning_fields(self) -> dict:
        """2차 deepl-2 · deepl-3 — spoken terms 모음 id · glossary id(문서 request-session: spoken_terms_id · glossary_ids)."""
        t = self.tuning or {}
        out = {}
        if t.get("spoken_terms_id"):
            out["spoken_terms_id"] = t["spoken_terms_id"]
        if t.get("glossary_id") and self.voice_glossary():
            out["glossary_ids"] = [t["glossary_id"]]
        return out

    def voice_glossary(self) -> bool:
        return True  # deepl-2: 번역(대상 글)에 glossary · deepl-3 은 Voice 에서 번역을 안 쓰므로 False

    def extra_record(self) -> dict:
        if not self.tuning:
            return {}
        t = self.tuning
        sp, gl = t.get("spoken_terms") or {}, t.get("glossary")
        return {"tuning": {"condition": t.get("condition"), "spoken_terms_id": t.get("spoken_terms_id"),
                           "spoken_terms_chars": sp.get("chars"), "spoken_terms_entries": len(sp.get("entries") or []),
                           "spoken_terms_lang": sp.get("lang"),
                           "glossary_id": t.get("glossary_id") if self.voice_glossary() else None,
                           "glossary_entries": len(gl["entries"]) if gl and self.voice_glossary() else None}}

    def _request_session(self, body: dict) -> dict:
        headers = {"Authorization": f"DeepL-Auth-Key {self.key}", "Content-Type": "application/json"}
        if self.run_tag:
            headers["X-DeepL-Reporting-Tag"] = self.run_tag[:100]
        req = urllib.request.Request(self.conf["session_url"], data=json.dumps(body).encode(), headers=headers,
                                     method="POST")
        try:
            with urllib.request.urlopen(req, timeout=15) as resp:
                return json.loads(resp.read())
        except urllib.error.HTTPError as exc:
            cls = RateLimited if exc.code == 429 else EngineError
            detail = ""
            if exc.code == 400:  # 오류 메시지만(키 · 토큰 없음) — 어떤 칸이 거절됐는지 알아야 한다
                try:
                    detail = " " + str(json.loads(exc.read() or b"{}").get("message", ""))[:200]
                except Exception:  # noqa: BLE001
                    detail = ""
            raise cls(f"deepl 세션 요청 HTTP {exc.code}{detail}", exc.code) from None

    async def connect(self, src: str, tgt: str) -> None:
        self.check_support(src, tgt)
        info = await asyncio.to_thread(self._request_session, self.session_body(src, tgt))
        self.session_id = info.get("session_id")
        url = f"{info['streaming_url']}?token={info['token']}"  # token 1회용 — 기록하지 않음
        try:
            self.ws = await websockets.connect(url, open_timeout=15, max_size=None)
        except websockets.exceptions.InvalidStatus as exc:
            code = ws_status(exc)
            raise (RateLimited if code == 429 else EngineError)(f"deepl 연결 거절 HTTP {code}", code) from None

    async def send_audio(self, chunk: bytes) -> None:
        await self.ws.send(json.dumps({"source_media_chunk": {"data": base64.b64encode(chunk).decode()}}))

    async def end(self) -> None:
        await self.ws.send(json.dumps({"end_of_source_media": {}}))

    async def messages(self):
        try:
            async for raw in self.ws:
                msg = json.loads(raw)
                yield msg
                if "end_of_stream" in msg or "error" in msg:
                    return
        except websockets.exceptions.ConnectionClosedError as exc:
            raise EngineError(f"deepl 연결 끊김: {exc.code}") from None

    def parse(self, msg: dict) -> list[dict]:
        if "error" in msg:
            err = msg["error"] or {}
            code = err.get("error_code")
            text = f"deepl {code} {err.get('reason_code')}: {err.get('error_message', '')}"
            raise (RateLimited if code == 429 else EngineError)(text, code)
        events = []
        if "target_transcript_update" in msg:
            upd = msg["target_transcript_update"]
            for seg in upd.get("concluded", []):
                if seg.get("text"):
                    events.append({"kind": "tr_final", "text": seg["text"]})
            events.append({"kind": "tr_partial", "text": "".join(s.get("text", "") for s in upd.get("tentative", []))})
        if "source_transcript_update" in msg:
            upd = msg["source_transcript_update"]
            for seg in upd.get("concluded", []):
                if seg.get("text"):
                    events.append({"kind": "src_final", "text": seg["text"]})
            events.append({"kind": "src_partial", "text": "".join(s.get("text", "") for s in upd.get("tentative", []))})
        if "end_of_stream" in msg:
            events.append({"kind": "end"})
        return events

    def strip_for_raw(self, msg: dict) -> dict:
        if "target_media_chunk" in msg:
            chunk = dict(msg["target_media_chunk"])
            chunk["data"] = f"<{len(chunk.get('data') or [])} packets>"
            return {"target_media_chunk": chunk}
        return msg

    async def close(self) -> None:
        if self.ws is not None:
            await self.ws.close()
