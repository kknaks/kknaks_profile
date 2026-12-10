"""fake — 시험용 엔진. 네트워크 없음. 진짜 엔진의 이름 · 언어 지정 · 미지원 판단 · 오디오 형식은 그대로 쓰고
연결 · 결과만 흉내 낸다(지연 · 부분/확정 결과 · 오류 · 429).

결과 문장 = 그 문장의 정답에서 만든다(variant):
- exact: 정답 그대로 · drop_tail: 뒤 25% 를 뺌 · swap_number: 첫 숫자를 +1(없으면 그대로)
오류 흉내: fail={(문장ID, 엔진)} → 연결에서 EngineError · rate_limit_once={(문장ID, 엔진)} → 첫 시도만 RateLimited.
"""

import asyncio
import re
import time

from run.engines.base import Engine, EngineError, RateLimited


def make_output(answer: str, variant: str) -> str:
    if variant == "drop_tail":
        return answer[: max(1, int(len(answer) * 0.75))]
    if variant == "swap_number":
        return re.sub(r"\d+", lambda m: str(int(m.group()) + 1), answer, count=1)
    return answer


class FakeEngine(Engine):
    def __init__(self, name: str, real=None, answer: str = "", source_text: str = "", sentence_id: str = "",
                 fail=(), rate_limit_once=(), attempt: int = 1, time_scale: float = 1.0, **kwargs):
        self.name = name
        self.real = real(**kwargs) if real else None
        super().__init__(conf=(self.real.conf if self.real else {}), **kwargs)
        from common import config

        fconf = config.load()["fake"]
        self.audio_kind = self.real.audio_kind if self.real else "mp3"
        self.variant = fconf["variants"].get(name, "exact")
        self.first_delay = fconf["first_result_delay_sec"] * time_scale
        self.final_delay = fconf["final_delay_sec"] * time_scale
        self.answer, self.source_text, self.sentence_id = answer, source_text, sentence_id
        self.fail = (sentence_id, name) in set(fail)
        self.rate_limit = (sentence_id, name) in set(rate_limit_once) and attempt == 1
        self.queue: asyncio.Queue = asyncio.Queue()
        self.started = None
        self.bytes_in = 0
        self.output = ""
        self._first_task = None
        self.fake_stages = []
        if self.real is not None:
            self.real.t_ref = None

    def check_support(self, src, tgt):
        if self.real:
            self.real.check_support(src, tgt)

    def lang_settings(self, src, tgt):
        return {**(self.real.lang_settings(src, tgt) if self.real else {}), "fake": True}

    def model(self):
        return f"fake({self.real.model() if self.real else ''})"

    def price(self):
        return self.real.price() if self.real else {"per_min_usd": None}

    def display(self, tgt, text):
        return text  # fake 출력은 이미 정답 표기

    def extra_record(self):
        out = self.real.extra_record() if self.real else {}
        if self.real is not None and getattr(self.real, "name", "") == "deepl3":
            out["stages"] = self.fake_stages  # 두 단계 흉내 — 원문 확정 · 번역 요청 · 응답 시각
        return out

    def _ms(self):
        return None if self.t_ref is None else round((time.monotonic() - self.t_ref) * 1000, 1)

    async def connect(self, src, tgt):
        self.check_support(src, tgt)
        if self.rate_limit:
            raise RateLimited("fake 429", 429)
        if self.fail:
            raise EngineError("fake 오류(시험용 주입)", "fake")
        self.output = make_output(self.answer, self.variant)
        await asyncio.sleep(0.01)

    async def send_audio(self, chunk):
        self.bytes_in += len(chunk)
        if self.started is None:
            self.started = time.monotonic()
            self._first_task = asyncio.create_task(self._first())

    async def _first(self):
        await asyncio.sleep(self.first_delay)
        half = self.output[: len(self.output) // 2]
        await self.queue.put({"type": "fake.partial", "text": half})
        await self.queue.put({"type": "fake.source", "text": self.source_text})
        self.fake_stages.append({"i": 0, "src": self.source_text, "src_concluded_ms": self._ms()})

    async def end(self):
        asyncio.create_task(self._finish())

    async def _finish(self):
        if self._first_task:
            await self._first_task
        if self.fake_stages:
            self.fake_stages[-1]["tr_request_ms"] = self._ms()
        await asyncio.sleep(self.final_delay)
        if self.fake_stages:
            st = self.fake_stages[-1]
            st["tr_response_ms"] = self._ms()
            if st["tr_request_ms"] is not None and st["tr_response_ms"] is not None:
                st["translate_ms"] = round(st["tr_response_ms"] - st["tr_request_ms"], 1)
            st["text"] = self.output
        await self.queue.put({"type": "fake.final", "text": self.output, "bytes_in": self.bytes_in})
        await self.queue.put({"type": "fake.end"})

    async def messages(self):
        while True:
            msg = await self.queue.get()
            yield msg
            if msg["type"] == "fake.end":
                return

    def parse(self, msg):
        t = msg["type"]
        if t == "fake.partial":
            return [{"kind": "tr_partial", "text": msg["text"]}]
        if t == "fake.source":
            return [{"kind": "src_final", "text": msg["text"]}]
        if t == "fake.final":
            return [{"kind": "tr_partial", "text": ""}, {"kind": "tr_final", "text": msg["text"]}]
        if t == "fake.end":
            return [{"kind": "end"}]
        return []

    async def close(self):
        pass
