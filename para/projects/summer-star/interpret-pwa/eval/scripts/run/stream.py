"""stream — 같은 음성을 여러 엔진에 실제 말 속도로 동시에. 끝 무음 · 끝 신호 · 남은 결과 다 받고 닫기.

한 문장 순서(설계 4 「실측 단계」):
 1. 엔진마다 새 웹소켓을 동시에 연다(원문 · 대상 언어 지정) — 연결 연 시각
 2. 모두 열리면 같은 시각 t0 에서 시작해 0.1초 조각을 t0 + i × 0.1초마다 각 연결에 보낸다 — 첫 · 마지막 조각 시각
 3. 끝 무음 2초도 같은 속도로 → (엔진 설정 drain 이 있으면) 출력이 멈출 때까지 무음을 더 붙임 → 엔진별 끝 신호
    → 남은 결과를 끝 이벤트까지 받고 닫는다
 drain(GPT · eval-fix): 끝 무음 뒤에도 같은 속도로 무음을 계속 보내면서, 엔진 출력(engine.is_output — GPT 는
 오디오 · 자막 델타)이 idle_sec 동안 안 오면 끝 신호를 보낸다. 상한 max_sec. 더 보낸 무음 길이 = extra_silence_ms.
 근거: GPT 가이드 「Keep appending silence while the session is active」 · pilot-1 에서 자막이 오디오보다 늦게 와
 일찍 닫으면 자막이 빠졌다.
시각은 단조 시계(time.monotonic) ms, 문장 시작(t_ref) 기준.
"""

import asyncio
import time
from dataclasses import dataclass, field

from run.engines.base import EngineError, RateLimited


@dataclass
class EngineRun:
    name: str
    engine: object
    prepared: object
    attempt: int = 1
    status: str = "pending"  # ok | error | rate_limited
    error: str | None = None
    final_parts: list = field(default_factory=list)
    partial: str = ""
    src_final: list = field(default_factory=list)
    src_partial: str = ""
    times: dict = field(default_factory=dict)
    ended: bool = False
    last_output: float | None = None  # 마지막 엔진 출력(단조 시계 초) — drain 판단용
    extra_silence_ms: float = 0.0  # drain 으로 끝 무음 뒤에 더 보낸 무음(소리 길이)
    drain_stop: str | None = None  # idle | max — drain 을 멈춘 까닭
    fatal: bool = False  # 이 조건으로 더 돌릴 수 없는 오류(Soniox context 거절 등) → 실행을 멈춘다


def _ms(t_ref: float) -> float:
    return round((time.monotonic() - t_ref) * 1000, 1)


async def _sleep_until(t: float) -> None:
    delay = t - time.monotonic()
    if delay > 0:
        await asyncio.sleep(delay)


async def _connect(run: EngineRun, src: str, tgt: str, t_ref: float) -> None:
    run.times["connect_start"] = _ms(t_ref)
    await run.engine.connect(src, tgt)
    run.times["connect_open"] = _ms(t_ref)


async def _send(run: EngineRun, t0: float, chunk_sec: float, t_ref: float, raw, audio_chunk_sec: float | None = None,
                time_scale: float = 1.0) -> None:
    prep = run.prepared
    i = 0
    for chunk in prep.speech:
        await _sleep_until(t0 + i * chunk_sec)
        await run.engine.send_audio(chunk)
        now = _ms(t_ref)
        run.times.setdefault("first_chunk_sent", now)
        run.times["last_chunk_sent"] = now  # 말 끝(마지막 음성 조각)
        i += 1
    for chunk in prep.silence:
        await _sleep_until(t0 + i * chunk_sec)
        await run.engine.send_audio(chunk)
        run.times["last_audio_sent"] = _ms(t_ref)
        i += 1
    drain = run.engine.drain_conf()
    if drain:
        i = await _drain(run, t0, i, chunk_sec, t_ref, raw, drain, audio_chunk_sec or chunk_sec, time_scale)
    await _sleep_until(t0 + i * chunk_sec)
    await run.engine.end()
    run.times["end_signal_sent"] = _ms(t_ref)
    raw(run, {"ctl": "end_signal"})


def _silence_chunk(prep) -> bytes:
    if prep.silence:
        return prep.silence[-1]
    return b"\x00" * len(prep.speech[0]) if prep.speech else b""


async def _drain(run: EngineRun, t0: float, i: int, chunk_sec: float, t_ref: float, raw, drain: dict,
                 audio_chunk_sec: float, time_scale: float) -> int:
    """끝 무음 뒤 — 출력이 idle_sec 동안 멈출 때까지(상한 max_sec) 같은 속도로 무음을 더 보낸다. 반환 = 다음 조각 번호."""
    idle = float(drain["idle_sec"]) * time_scale
    cap = float(drain["max_sec"]) * time_scale
    silence = _silence_chunk(run.prepared)
    start = time.monotonic()
    n = 0
    while True:
        await _sleep_until(t0 + i * chunk_sec)
        now = time.monotonic()
        ref = run.last_output if run.last_output is not None else start
        if now - ref >= idle:
            run.drain_stop = "idle"
            break
        if now - start >= cap:
            run.drain_stop = "max"
            break
        await run.engine.send_audio(silence)
        run.times["last_audio_sent"] = _ms(t_ref)
        n += 1
        i += 1
    run.extra_silence_ms = round(n * audio_chunk_sec * 1000, 1)
    raw(run, {"t_ms": _ms(t_ref), "ctl": "drain_done", "extra_silence_ms": run.extra_silence_ms, "stop": run.drain_stop})
    return i


async def _receive(run: EngineRun, t_ref: float, raw) -> None:
    async for msg in run.engine.messages():
        now = _ms(t_ref)
        raw(run, {"t_ms": now, "event": run.engine.strip_for_raw(msg)})
        if run.engine.is_output(msg):
            run.last_output = time.monotonic()
        for ev in run.engine.parse(msg):  # 오류면 여기서 던진다
            kind, text = ev["kind"], ev.get("text", "")
            if kind == "tr_final" and text:
                run.final_parts.append(text)
                run.times.setdefault("first_result", now)
                run.times["last_final"] = now
            elif kind == "tr_partial":
                run.partial = text
                if text:
                    run.times.setdefault("first_result", now)
            elif kind == "src_final" and text:
                run.src_final.append(text)
                run.times.setdefault("first_src_final", now)  # 원문 확정(단계별 지연 — DeepL ③ 받아쓰기 확정)
                run.times["last_src_final"] = now
            elif kind == "src_partial":
                run.src_partial = text
            elif kind == "end":
                run.ended = True
    run.times["closed"] = _ms(t_ref)


async def _stream_one(run: EngineRun, t0: float, chunk_sec: float, t_ref: float, deadline: float, raw,
                      audio_chunk_sec: float | None = None, time_scale: float = 1.0) -> None:
    recv = asyncio.create_task(_receive(run, t_ref, raw))
    send = asyncio.create_task(_send(run, t0, chunk_sec, t_ref, raw, audio_chunk_sec, time_scale))
    try:
        done, _ = await asyncio.wait({recv, send}, return_when=asyncio.FIRST_EXCEPTION,
                                     timeout=max(0.0, deadline - time.monotonic()))
        for task in done:
            if task.exception():
                raise task.exception()
        await asyncio.wait_for(recv, timeout=max(0.1, deadline - time.monotonic()))
        if not run.ended:
            raise EngineError("끝 이벤트 전에 연결이 닫힘")
    except TimeoutError:
        raise EngineError("시간 초과 — 끝 이벤트를 못 받음") from None
    finally:
        for task in (recv, send):
            if not task.done():
                task.cancel()
        await asyncio.gather(recv, send, return_exceptions=True)


async def run_sentence(runs: list[EngineRun], src: str, tgt: str, *, chunk_sec: float, receive_timeout: float,
                       connect_timeout: float, time_scale: float = 1.0, raw=lambda run, row: None) -> float:
    """runs 를 한 문장에 동시에 돌린다. 각 run 의 status/times/결과를 채운다. 반환 = t_ref(단조 시계 초)."""
    t_ref = time.monotonic()
    for r in runs:
        r.engine.t_ref = t_ref  # 엔진 안 단계별 시각(DeepL ③ 번역 요청 · 응답)을 같은 기준으로
    audio_chunk_sec = chunk_sec  # 조각 하나의 소리 길이(기록용 — time_scale 과 무관)
    chunk_sec = chunk_sec * time_scale

    async def connect(run):
        try:
            await asyncio.wait_for(_connect(run, src, tgt, t_ref), timeout=connect_timeout)
            raw(run, {"t_ms": run.times["connect_open"], "ctl": "connected"})
        except Exception as exc:  # noqa: BLE001 — 엔진마다 따로 기록
            _fail(run, exc)

    await asyncio.gather(*(connect(r) for r in runs))
    live = [r for r in runs if r.status == "pending"]
    if not live:
        return t_ref
    t0 = time.monotonic() + 0.05  # 모두 열린 뒤 같은 시각에 시작
    longest = max(len(r.prepared.speech) + len(r.prepared.silence) for r in live) * chunk_sec
    drain_max = max((float(d["max_sec"]) for d in (r.engine.drain_conf() for r in live) if d), default=0.0)
    deadline = t0 + longest + drain_max * time_scale + receive_timeout

    async def stream(run):
        try:
            await _stream_one(run, t0, chunk_sec, t_ref, deadline, raw, audio_chunk_sec, time_scale)
            run.status = "ok"
        except Exception as exc:  # noqa: BLE001
            _fail(run, exc)
        finally:
            try:
                await run.engine.close()
            except Exception:  # noqa: BLE001
                pass

    await asyncio.gather(*(stream(r) for r in live))
    return t_ref


def _fail(run: EngineRun, exc: Exception) -> None:
    run.status = "rate_limited" if isinstance(exc, RateLimited) else "error"
    run.error = f"{type(exc).__name__}: {exc}"
    run.fatal = bool(getattr(exc, "fatal", False))
