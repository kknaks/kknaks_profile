"""OpenAI gpt-realtime-translate (WebSocket).

근거 문서(2026-12-09 확인):
- 가이드(연결 URL · 헤더 · session.update · 닫기 절차): https://developers.openai.com/api/docs/guides/realtime-translation
- 클라이언트 이벤트(session.update · session.input_audio_buffer.append · session.close):
  https://developers.openai.com/api/reference/resources/realtime/translation-client-events
- 서버 이벤트(session.created · session.updated · session.output_transcript.delta · session.input_transcript.delta ·
  session.output_audio.delta · session.closed · error):
  https://developers.openai.com/api/reference/resources/realtime/translation-server-events
- 단가: https://developers.openai.com/api/docs/models/gpt-realtime-translate · 한도: https://developers.openai.com/api/docs/guides/rate-limits

설계: 원문 언어 지정 칸 없음(자동 감지) → 기록에 표시. 대상 = audio.output.language.
원문 인식 = audio.input.transcription(gpt-realtime-whisper) 켬(코디 결정 Q3) — 비용은 예상 비용 별도 칸.

가정(문서에 없음):
- audio.output.language 허용 값(언어 목록 없음 · 예시 es · fr · en) — config output_language 대로 앱 코드를 보냄.
- 번역 텍스트 「확정」 이벤트가 없다 → output_transcript.delta 는 덧붙이기만 하므로(문서) 델타마다 확정으로 본다.
  「마지막 확정 번역 받은 때」 = 마지막 output_transcript.delta 를 받은 때. 끝 = session.closed.
- 닫기(eval-fix · 사용자 결정 가): pilot-1 에서 오디오 델타는 왔는데 자막 델타가 0개 · 뒷부분만 온 칸이 있었다 —
  끝 무음 2초 뒤 바로 session.close 를 보내 자막이 다 오기 전에 닫혔다고 본다. 그래서 끝 무음 뒤에도 무음을 계속
  붙이면서(가이드 「Keep appending silence while the session is active」) 출력(오디오 · 자막 델타)이
  config drain.idle_sec 동안 멈추면 session.close(상한 drain.max_sec). 더 붙인 무음 = 기록 extra_silence_ms.
- 0.1초 조각: 문서는 200 ms 권장 · 짧으면 서버가 모아 씀 → 설계대로 0.1초로 보낸다.
- 레이트 리밋 오류 코드 이름 — error.code 에 "rate_limit" 이 들어가면 429 로 본다.
"""

import base64
import json

import websockets

from run.engines.base import Engine, EngineError, RateLimited, ws_status


class GptEngine(Engine):
    name = "gpt"
    audio_kind = "pcm24k"

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.ws = None
        self._buffered: list[dict] = []

    def lang_settings(self, src: str, tgt: str) -> dict:
        return {
            "source_language": None,
            "source_language_note": "지정 칸 없음(자동 감지)",
            "audio.output.language": self.conf["output_language"].get(tgt, tgt),
            "audio.input.transcription.model": self.conf.get("transcription", {}).get("model"),
        }

    def session_update(self, tgt: str) -> dict:
        session = {"audio": {"output": {"language": self.conf["output_language"].get(tgt, tgt)}}}
        trans = self.conf.get("transcription", {}).get("model")
        if trans:
            session["audio"]["input"] = {"transcription": {"model": trans}}
        return {"type": "session.update", "session": session}

    def price(self) -> dict:
        return {"per_min_usd": self.conf.get("price_per_min_usd"),
                "transcription_per_min_usd": self.conf.get("transcription", {}).get("price_per_min_usd")}

    async def connect(self, src: str, tgt: str) -> None:
        try:
            self.ws = await websockets.connect(self.conf["url"], additional_headers={"Authorization": f"Bearer {self.key}"},
                                               open_timeout=15, max_size=None)
        except websockets.exceptions.InvalidStatus as exc:
            code = ws_status(exc)
            raise (RateLimited if code == 429 else EngineError)(f"gpt 연결 거절 HTTP {code}", code) from None
        # 첫 서버 이벤트 = session.created(문서) → 출력 언어 설정 → session.updated 를 받고 나서 소리를 보낸다
        await self._wait_for("session.created")
        await self.ws.send(json.dumps(self.session_update(tgt)))
        await self._wait_for("session.updated")

    async def _wait_for(self, etype: str) -> None:
        async for raw in self.ws:
            msg = json.loads(raw)
            self._buffered.append(msg)
            if msg.get("type") == "error":
                self.parse(msg)  # 던짐
            if msg.get("type") == etype:
                return
        raise EngineError(f"gpt: {etype} 전에 연결 닫힘")

    async def send_audio(self, chunk: bytes) -> None:
        await self.ws.send(json.dumps({"type": "session.input_audio_buffer.append",
                                       "audio": base64.b64encode(chunk).decode()}))

    async def end(self) -> None:
        await self.ws.send(json.dumps({"type": "session.close"}))

    async def messages(self):
        while self._buffered:
            yield self._buffered.pop(0)
        try:
            async for raw in self.ws:
                msg = json.loads(raw)
                yield msg
                if msg.get("type") == "session.closed":
                    return
        except websockets.exceptions.ConnectionClosedError as exc:
            raise EngineError(f"gpt 연결 끊김: {exc.code}") from None

    def display(self, tgt: str, text: str) -> str:
        conv = self.conf.get("display", {}).get(tgt)
        if not conv or not text:
            return text
        from .soniox import _opencc
        out = _opencc(conv["opencc"]).convert(text)
        for old, new in conv.get("replace", {}).items():
            out = out.replace(old, new)
        return out

    def parse(self, msg: dict) -> list[dict]:
        etype = msg.get("type")
        if etype == "error":
            err = msg.get("error") or {}
            code = str(err.get("code") or "")
            text = f"gpt {err.get('type')} {code}: {err.get('message', '')}"
            raise (RateLimited if "rate_limit" in code else EngineError)(text, code)
        if etype == "session.output_transcript.delta":
            return [{"kind": "tr_final", "text": msg.get("delta", "")}]
        if etype == "session.input_transcript.delta":
            return [{"kind": "src_final", "text": msg.get("delta", "")}]
        if etype == "session.closed":
            return [{"kind": "end"}]
        return []

    def is_output(self, msg: dict) -> bool:
        return msg.get("type") == "session.output_transcript.delta"  # 오디오 델타는 무음에도 계속 와서 drain 판단에서 뺌

    def strip_for_raw(self, msg: dict) -> dict:
        if msg.get("type") == "session.output_audio.delta" and isinstance(msg.get("delta"), str):
            return {**msg, "delta": f"<{len(msg['delta'])} base64 chars>"}
        return msg

    async def close(self) -> None:
        if self.ws is not None:
            await self.ws.close()
