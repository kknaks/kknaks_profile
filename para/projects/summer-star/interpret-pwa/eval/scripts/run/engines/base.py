"""엔진 공통 인터페이스.

한 번 = 문장 1개 · 엔진 1개 · 새 웹소켓 1개. 순서:
  connect(src, tgt) → send_audio(조각)… → end() → messages() 를 끝까지 → close()
messages() 는 엔진 원본 메시지(dict)를 받은 그대로 내보내고, parse(msg) 가 그것을 공통 이벤트로 바꾼다:
  {"kind": "tr_final", "text": 덧붙일 확정 번역}
  {"kind": "tr_partial", "text": 지금의 미확정 번역 전체(덮어씀)}
  {"kind": "src_final" | "src_partial", "text": …}  — 엔진이 알아들은 원문
  {"kind": "end"}  — 남은 결과를 다 받았다
오류는 EngineError(재시도 불가) · RateLimited(429 — 기다렸다 재시도)로 던진다.
"""

from collections.abc import AsyncIterator


class EngineError(Exception):
    def __init__(self, message: str, code=None, fatal: bool = False):
        super().__init__(message)
        self.code = code
        self.fatal = fatal  # True = 이 조건으로는 더 돌릴 수 없다(예: Soniox context 한도 초과) → 실행을 멈춘다


class RateLimited(EngineError):
    pass


class Unsupported(Exception):
    """이 엔진이 그 언어 쌍을 지원하지 않는다 → 호출하지 않고 「미지원」 기록."""


class Engine:
    name = "base"
    audio_kind = "mp3"  # "mp3" | "pcm24k"

    def __init__(self, conf: dict | None = None, key: str | None = None, run_tag: str | None = None,
                 tuning: dict | None = None):
        from common import config

        self.conf = conf or config.load()["engines"][getattr(self, "vendor", self.name)]
        self.key = key  # 출력 · 로그 금지
        self.run_tag = run_tag  # 사용량 추적 태그(실행ID:쌍:문장[:조건]) — 지원 엔진만 보냄
        self.tuning = tuning  # 2차 조건 값(run/conditions.values + 자원 id) — None = 1차와 같음(끔)
        self.t_ref = None  # stream 이 문장 시작 시각(단조 시계 초)을 넣는다 — 단계별 시각 기록용

    # 언어 ---------------------------------------------------------------
    def check_support(self, src: str, tgt: str) -> None:
        """미지원이면 Unsupported."""

    def lang_settings(self, src: str, tgt: str) -> dict:
        """엔진에 실제로 보내는 원문/대상 언어 값(기록용)."""
        raise NotImplementedError

    def model(self) -> str:
        return self.conf.get("model") or self.conf.get("label", self.name)

    def display(self, tgt: str, text: str) -> str:
        """기록용 최종 번역(엔진 출력 후처리 — 기본은 그대로)."""
        return text

    # 연결 ---------------------------------------------------------------
    async def connect(self, src: str, tgt: str) -> None:
        raise NotImplementedError

    async def send_audio(self, chunk: bytes) -> None:
        raise NotImplementedError

    async def end(self) -> None:
        raise NotImplementedError

    def messages(self) -> AsyncIterator[dict]:
        raise NotImplementedError

    def parse(self, msg: dict) -> list[dict]:
        raise NotImplementedError

    async def close(self) -> None:
        raise NotImplementedError

    def drain_conf(self) -> dict | None:
        """끝 무음 뒤 출력이 멈출 때까지 무음을 더 붙일지(config engines.<엔진>.drain: enabled · idle_sec · max_sec)."""
        d = self.conf.get("drain")
        return d if d and d.get("enabled") else None

    def is_output(self, msg: dict) -> bool:
        """drain 판단용 — 이 메시지가 엔진 출력(번역 결과)인가. 기본 False."""
        return False

    def strip_for_raw(self, msg: dict) -> dict:
        """raw 기록용 — 큰 오디오 바이트만 길이로 바꾼다(그 밖은 그대로)."""
        return msg

    def price(self) -> dict:
        return {"per_min_usd": self.conf.get("price_per_min_usd")}

    def extra_record(self) -> dict:
        """기록지 칸에 더 실을 것(조건 값 요약 · 단계별 시각 등). 기본 없음 — 1차 기록 모양 그대로."""
        return {}


def ws_status(exc) -> int | None:
    """websockets 연결 거절 예외에서 HTTP 상태(있으면)."""
    resp = getattr(exc, "response", None)
    code = getattr(resp, "status_code", None)
    if code is None:
        code = getattr(exc, "status_code", None)
    return code
