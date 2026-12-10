"""Soniox 실시간 STT + 번역(one_way).

근거 문서(2026-12-09 확인):
- 연결 · 설정 · 응답 · 끝내기 · 오류: https://docs.soniox.com/api-reference/stt/websocket-api
- 번역 토큰(translation_status · one_way target_language): https://docs.soniox.com/translation/stt-translation
  · https://docs.soniox.com/translation/stt-translation/rt-translation
- 언어 지정(language_hints · language_hints_strict): https://docs.soniox.com/stt/concepts/language-hints
  · https://docs.soniox.com/stt/concepts/language-restrictions
- 오디오(audio_format auto = mp3 바로): https://docs.soniox.com/stt/rt/real-time-transcription
- 끝점: https://docs.soniox.com/stt/rt/endpoint-detection · 한도: https://docs.soniox.com/stt/rt/limits-and-quotas
- 오류 목록(429 max_concurrent_*): https://docs.soniox.com/api-reference/errors
- 사용량 추적 client_reference_id: https://docs.soniox.com/guides/usage-logs
운영 참고: interpret-pwa origin/main back/app/service/interpret/soniox.py · langs.py — 모델 stt-rt-v6 · 끝점 2000 / -0.3 ·
Bearer 헤더. 운영과 다른 점(설계 3탭 「언어 지정」): two_way → one_way · language_hints 원문 하나 + strict ·
context(사전) 끔(1차) · agent text 끔(통역 앱 TTS 용이라 평가에 필요 없음).

가정(문서에 없음):
- zh-Hant · yue 는 지원 목록에 없다 → 운영처럼 zh 로 보내고, 대상이 zh-Hant · yue 면 출력 간체를 s2tw(+激光→雷射) 로
  바꿔 기록한다(원본은 translation_raw). 원문이 yue 일 때 language_hints=["zh"] strict 가 광둥어를 어떻게 받는지 문서에 없음.
- 「<fin>」「<end>」 같은 특수 토큰(수동 확정 · 끝점)은 번역 문장에서 뺀다 — 번역 토큰에 붙는지 문서에 없음.
- 확정 번역 = is_final=true 이고 translation_status="translation" 인 토큰을 받은 순서대로 이은 것.
"""

import json

import websockets

from run.engines.base import Engine, EngineError, RateLimited, ws_status

SPECIAL_TOKENS = {"<fin>", "<end>"}
RATE_ERRORS = {"max_concurrent_streams_reached", "max_concurrent_connections_reached", "rate_limit_exceeded",
               "too_many_requests"}


def _opencc(config: str):
    from opencc import OpenCC

    return OpenCC(config)


class SonioxEngine(Engine):
    name = "soniox"
    audio_kind = "mp3"

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.ws = None

    def _lang(self, code: str) -> str:
        return self.conf.get("lang_map", {}).get(code, code)

    def lang_settings(self, src: str, tgt: str) -> dict:
        return {
            "language_hints": [self._lang(src)],
            "language_hints_strict": bool(self.conf.get("language_hints_strict", True)),
            "translation": {"type": "one_way", "target_language": self._lang(tgt)},
            "display_conversion": self.conf.get("display", {}).get(tgt),
        }

    def config_message(self, src: str, tgt: str) -> dict:
        lang = self.lang_settings(src, tgt)
        msg = {
            "model": self.conf["model"],
            "audio_format": "auto",  # mp3 그대로 — 문서 audio formats
            "language_hints": lang["language_hints"],
            "language_hints_strict": lang["language_hints_strict"],
            "translation": lang["translation"],
            **self.conf.get("endpoint", {}),
        }
        if self.run_tag:
            msg["client_reference_id"] = self.run_tag[:256]
        if self.tuning and self.tuning.get("context"):
            msg["context"] = self.tuning["context"]  # 2차 soniox-3 — general · text · terms · translation_terms
        return msg  # context 없음 = 사전 끔(1차)

    def extra_record(self) -> dict:
        if not self.tuning:
            return {}
        size = self.tuning.get("size") or {}
        return {"tuning": {"condition": self.tuning.get("condition"), "context_chars": size.get("chars"),
                           "context_chars_by_field": size.get("chars_by_field"),
                           "terms": size.get("terms"), "translation_terms": size.get("translation_terms"),
                           "hash": (self.tuning.get("hash") or "")[:16]}}

    def display(self, tgt: str, text: str) -> str:
        conv = self.conf.get("display", {}).get(tgt)
        if not conv or not text:
            return text
        out = _opencc(conv["opencc"]).convert(text)
        for old, new in conv.get("replace", {}).items():
            out = out.replace(old, new)
        return out

    async def connect(self, src: str, tgt: str) -> None:
        try:
            self.ws = await websockets.connect(self.conf["url"], additional_headers={"Authorization": f"Bearer {self.key}"},
                                               open_timeout=15, max_size=None)
        except websockets.exceptions.InvalidStatus as exc:
            code = ws_status(exc)
            cls = RateLimited if code == 429 else EngineError
            raise cls(f"soniox 연결 거절 HTTP {code}", code) from None
        await self.ws.send(json.dumps(self.config_message(src, tgt), ensure_ascii=False))

    async def send_audio(self, chunk: bytes) -> None:
        await self.ws.send(chunk)  # 바이너리 프레임

    async def end(self) -> None:
        await self.ws.send("")  # 빈 텍스트 프레임 = 끝 → 남은 토큰 + finished

    async def messages(self):
        try:
            async for raw in self.ws:
                msg = json.loads(raw)
                yield msg
                if msg.get("finished") or msg.get("error_code") or msg.get("error_type"):
                    return
        except websockets.exceptions.ConnectionClosedError as exc:
            raise EngineError(f"soniox 연결 끊김: {exc.code}") from None

    def parse(self, msg: dict) -> list[dict]:
        if msg.get("error_code") or msg.get("error_type"):
            etype = msg.get("error_type") or ""
            code = msg.get("error_code")
            text = f"soniox {code} {etype}: {msg.get('error_message', '')}"
            if code == 429 or etype in RATE_ERRORS:
                raise RateLimited(text, code)
            # context 를 넣은 회에서 400/invalid_request = 한도 초과 등 설정 거절 → 조용히 줄이지 않고 실행을 멈춘다(발주서)
            fatal = bool(self.tuning) and (code == 400 or etype == "invalid_request")
            raise EngineError(text, code, fatal=fatal)
        events = []
        partial_tr, partial_src = [], []
        for tok in msg.get("tokens", []):
            text = tok.get("text", "")
            if text in SPECIAL_TOKENS:
                continue
            is_tr = tok.get("translation_status") == "translation"
            if tok.get("is_final"):
                if text:
                    events.append({"kind": "tr_final" if is_tr else "src_final", "text": text})
            else:
                (partial_tr if is_tr else partial_src).append(text)
        # 미확정 토큰은 응답마다 새로 온다(문서: non-final 은 다음 응답에서 바뀔 수 있음) → 덮어쓰기
        events.append({"kind": "tr_partial", "text": "".join(partial_tr)})
        events.append({"kind": "src_partial", "text": "".join(partial_src)})
        if msg.get("finished"):
            events.append({"kind": "end"})
        return events

    async def close(self) -> None:
        if self.ws is not None:
            await self.ws.close()
