"""실제 엔진 모듈 3개를 로컬 가짜 서버(127.0.0.1 임시 포트)에 붙여 프로토콜 흐름을 시험한다 — 외부 호출 0.
서버가 보내는 메시지 모양은 각 엔진 공식 문서의 예시를 따른다(모듈 머리말 URL)."""

import asyncio
import json

import pytest
from websockets.asyncio.server import serve

from run.audio import Prepared
from run.engines import create
from run.engines.base import Unsupported
from run.stream import EngineRun, run_sentence

KEY = "test-key-not-real"


def prepared():
    return Prepared("mp3", [b"x" * 16] * 5, [b"\0" * 16] * 2, 0.5, 0.2)


async def drive(engine, src, tgt):
    r = EngineRun(engine.name, engine, prepared())
    rows = []
    await run_sentence([r], src, tgt, chunk_sec=0.01, receive_timeout=3, connect_timeout=3,
                       raw=lambda run, row: rows.append(row))
    return r, rows


def test_soniox_flow():
    seen = {}

    async def handler(ws):
        seen["auth"] = ws.request.headers.get("Authorization")
        seen["config"] = json.loads(await ws.recv())
        n = 0
        async for msg in ws:
            if isinstance(msg, bytes):
                n += 1
                if n == 2:
                    await ws.send(json.dumps({"tokens": [
                        {"text": "안녕", "is_final": False, "translation_status": "original", "start_ms": 0, "end_ms": 300},
                        {"text": "你", "is_final": False, "translation_status": "translation", "language": "zh"}]}))
            elif msg == "":
                break
        seen["chunks"] = n
        await ws.send(json.dumps({"tokens": [
            {"text": "안녕하세요", "is_final": True, "translation_status": "original", "start_ms": 0, "end_ms": 600},
            {"text": "你好", "is_final": True, "translation_status": "translation", "language": "zh", "source_language": "ko"},
            {"text": "<end>", "is_final": True}]}))
        await ws.send(json.dumps({"tokens": [], "final_audio_proc_ms": 700, "total_audio_proc_ms": 700, "finished": True}))

    async def main():
        async with serve(handler, "127.0.0.1", 0) as server:
            port = server.sockets[0].getsockname()[1]
            eng = create("soniox", key=KEY, run_tag="run:ko-zh:F-001")
            eng.conf = {**eng.conf, "url": f"ws://127.0.0.1:{port}"}
            return await drive(eng, "ko", "zh")

    r, rows = asyncio.run(main())
    assert r.status == "ok", r.error
    assert "".join(r.final_parts) == "你好" and "".join(r.src_final) == "안녕하세요"
    assert seen["auth"] == f"Bearer {KEY}"
    c = seen["config"]
    assert c["model"] == "stt-rt-v6" and c["audio_format"] == "auto"
    assert c["language_hints"] == ["ko"] and c["language_hints_strict"] is True
    assert c["translation"] == {"type": "one_way", "target_language": "zh"}
    assert "context" not in c and c["client_reference_id"] == "run:ko-zh:F-001"
    assert c["max_endpoint_delay_ms"] == 2000 and c["endpoint_sensitivity"] == -0.3
    assert seen["chunks"] == 7  # 말 5 + 무음 2
    t = r.times
    assert t["first_chunk_sent"] <= t["first_result"] <= t["last_final"] and t["last_chunk_sent"] < t["last_final"]


def test_soniox_zh_hant_yue_mapping_and_display():
    eng = create("soniox", key=KEY)
    assert eng.config_message("yue", "ko")["language_hints"] == ["zh"]
    assert eng.config_message("ko", "zh-Hant")["translation"]["target_language"] == "zh"
    assert eng.display("zh-Hant", "激光美白 双下巴") == "雷射美白 雙下巴"
    assert eng.display("zh", "激光") == "激光"


def test_soniox_rate_limit_error():
    async def handler(ws):
        await ws.recv()
        await ws.send(json.dumps({"tokens": [], "error_code": 429, "error_type": "max_concurrent_streams_reached",
                                  "error_message": "limit"}))

    async def main():
        async with serve(handler, "127.0.0.1", 0) as server:
            eng = create("soniox", key=KEY)
            eng.conf = {**eng.conf, "url": f"ws://127.0.0.1:{server.sockets[0].getsockname()[1]}"}
            return await drive(eng, "ko", "en")

    r, _ = asyncio.run(main())
    assert r.status == "rate_limited"


def test_gpt_flow():
    seen = {"appends": 0}

    async def handler(ws):
        seen["auth"] = ws.request.headers.get("Authorization")
        seen["path"] = ws.request.path
        await ws.send(json.dumps({"type": "session.created", "event_id": "e1", "session": {"id": "sess_1", "type": "translation"}}))
        seen["update"] = json.loads(await ws.recv())
        await ws.send(json.dumps({"type": "session.updated", "event_id": "e2", "session": {"id": "sess_1"}}))
        async for raw in ws:
            msg = json.loads(raw)
            if msg["type"] == "session.input_audio_buffer.append":
                seen["appends"] += 1
                if seen["appends"] == 2:
                    await ws.send(json.dumps({"type": "session.output_transcript.delta", "delta": "Hel", "elapsed_ms": 200}))
                    await ws.send(json.dumps({"type": "session.input_transcript.delta", "delta": "안녕", "elapsed_ms": 200}))
            elif msg["type"] == "session.close":
                await ws.send(json.dumps({"type": "session.output_audio.delta", "delta": "AAAA" * 100}))
                await ws.send(json.dumps({"type": "session.output_transcript.delta", "delta": "lo", "elapsed_ms": 400}))
                await ws.send(json.dumps({"type": "session.closed", "event_id": "e9"}))
                break

    async def main():
        async with serve(handler, "127.0.0.1", 0) as server:
            eng = create("gpt", key=KEY)
            eng.conf = {**eng.conf, "url": f"ws://127.0.0.1:{server.sockets[0].getsockname()[1]}/v1/realtime/translations?model=gpt-realtime-translate",
                        "drain": {"enabled": False}}
            return await drive(eng, "ko", "en")

    r, rows = asyncio.run(main())
    assert r.status == "ok", r.error
    assert "".join(r.final_parts) == "Hello" and "".join(r.src_final) == "안녕"
    assert seen["auth"] == f"Bearer {KEY}" and "model=gpt-realtime-translate" in seen["path"]
    s = seen["update"]["session"]["audio"]
    assert seen["update"]["type"] == "session.update" and s["output"]["language"] == "en"
    assert "input" not in s  # 원문 받아쓰기 끔(켜면 ko→ja 번역 0자 — 2026-12-09 실물)
    assert seen["appends"] == 7
    audio_rows = [x for x in rows if x.get("event", {}).get("type") == "session.output_audio.delta"]
    assert audio_rows and audio_rows[0]["event"]["delta"].startswith("<")  # raw 에 오디오 바이트를 싣지 않음


def _gpt_late_transcript_server(seen, *, audio_forever=False):
    """pilot-1 흐름 흉내: 오디오 델타가 먼저 오고 자막 델타는 늦게 온다. session.close 를 받으면 남은 것 없이 바로 닫는다
    (= 일찍 닫으면 자막을 잃는다)."""

    async def late(ws):
        n = 0
        while audio_forever or n < 6:  # 0.3초 동안 오디오 델타 50 ms 마다
            await ws.send(json.dumps({"type": "session.output_audio.delta", "delta": "AAAA" * 10}))
            n += 1
            await asyncio.sleep(0.05)
        await asyncio.sleep(0.1)
        for d in ("Hel", "lo"):
            await ws.send(json.dumps({"type": "session.output_transcript.delta", "delta": d}))
            await asyncio.sleep(0.05)

    async def handler(ws):
        await ws.send(json.dumps({"type": "session.created", "session": {"id": "s"}}))
        await ws.recv()
        await ws.send(json.dumps({"type": "session.updated", "session": {"id": "s"}}))
        task = None
        async for raw in ws:
            msg = json.loads(raw)
            if msg["type"] == "session.input_audio_buffer.append":
                seen["appends"] = seen.get("appends", 0) + 1
                if seen["appends"] == 7:  # 말 5 + 끝 무음 2 다 받은 뒤부터 출력
                    task = asyncio.create_task(late(ws))
            elif msg["type"] == "session.close":
                seen["close_at_append"] = seen.get("appends")
                if task:
                    task.cancel()
                await ws.send(json.dumps({"type": "session.closed"}))
                break

    return handler


def _run_gpt(handler, drain):
    async def main():
        async with serve(handler, "127.0.0.1", 0) as server:
            eng = create("gpt", key=KEY)
            eng.conf = {**eng.conf, "url": f"ws://127.0.0.1:{server.sockets[0].getsockname()[1]}/x", "drain": drain}
            return await drive(eng, "ko", "en")

    return asyncio.run(main())


def test_gpt_drain_waits_for_late_transcript():
    seen = {}
    r, rows = _run_gpt(_gpt_late_transcript_server(seen), {"enabled": True, "idle_sec": 0.8, "max_sec": 3})
    assert r.status == "ok", r.error
    assert "".join(r.final_parts) == "Hello"  # 자막을 다 받음
    assert r.drain_stop == "idle" and r.extra_silence_ms > 0
    assert seen["close_at_append"] > 7  # 끝 무음 뒤에도 무음을 더 붙였다
    assert r.extra_silence_ms == round((seen["close_at_append"] - 7) * 0.01 * 1000, 1)
    # last_final = 마지막 자막 델타 받은 때 · 끝 신호는 그 뒤 idle 만큼
    assert r.times["last_final"] < r.times["end_signal_sent"]
    assert any(x.get("ctl") == "drain_done" for x in rows)


def test_gpt_without_drain_loses_late_transcript():
    """고치기 전 동작(바로 닫기) — 같은 서버에서 자막이 빠진다(pilot-1 증상 재현)."""
    seen = {}
    r, _ = _run_gpt(_gpt_late_transcript_server(seen), {"enabled": False})
    assert r.status == "ok" and "".join(r.final_parts) == "" and r.extra_silence_ms == 0
    assert seen["close_at_append"] == 7


def test_gpt_drain_ignores_audio_deltas():
    """오디오 델타는 무음에도 계속 온다(실물) — drain 은 자막만 보고 멈춘다(오디오가 끝없이 와도 idle 로 끝남)."""
    seen = {}
    r, _ = _run_gpt(_gpt_late_transcript_server(seen, audio_forever=True), {"enabled": True, "idle_sec": 0.2, "max_sec": 2})
    assert r.status == "ok", r.error
    assert r.drain_stop == "idle" and r.extra_silence_ms <= 400


def test_gpt_drain_cost_includes_extra_silence():
    from run import record
    from run.stream import EngineRun

    class Job:
        pass

    eng = create("gpt", key=KEY)
    r = EngineRun("gpt", eng, prepared(), status="ok")
    r.extra_silence_ms = 1500.0
    r.drain_stop = "idle"
    cell = record.cell_from_run(r, Job(), eng, "ko", "en")
    assert cell["extra_silence_ms"] == 1500.0 and cell["drain_stop"] == "idle"
    assert cell["audio_sent_sec"] == round(0.7 + 1.5, 3)
    assert cell["estimated_cost"]["audio_min"] == round(2.2 / 60, 5)


def test_deepl_flow(monkeypatch):
    seen = {"chunks": 0}

    async def handler(ws):
        seen["path"] = ws.request.path
        async for raw in ws:
            msg = json.loads(raw)
            if "source_media_chunk" in msg:
                seen["chunks"] += 1
                if seen["chunks"] == 2:
                    await ws.send(json.dumps({"source_transcript_update": {"concluded": [], "tentative": [
                        {"language": "ko", "text": "안녕", "start_time": 0, "end_time": 300}]}}))
                    await ws.send(json.dumps({"target_transcript_update": {"language": "zh-HANT", "concluded": [],
                                                                           "tentative": [{"text": "你", "start_time": 0, "end_time": 300}]}}))
            elif "end_of_source_media" in msg:
                await ws.send(json.dumps({"source_transcript_update": {"concluded": [
                    {"language": "ko", "text": "안녕하세요", "start_time": 0, "end_time": 600}], "tentative": []}}))
                await ws.send(json.dumps({"target_transcript_update": {"language": "zh-HANT", "concluded": [
                    {"text": "您好", "start_time": 0, "end_time": 600}], "tentative": []}}))
                for m in ({"end_of_source_transcript": {}}, {"end_of_target_transcript": {"language": "zh-HANT"}},
                          {"end_of_stream": {}}):
                    await ws.send(json.dumps(m))
                break

    async def main():
        async with serve(handler, "127.0.0.1", 0) as server:
            port = server.sockets[0].getsockname()[1]
            eng = create("deepl", key=KEY)
            body = eng.session_body("ko", "zh-Hant")
            seen["body"] = body
            monkeypatch.setattr(eng, "_request_session", lambda b: {
                "streaming_url": f"ws://127.0.0.1:{port}/v3/voice/realtime/connect", "token": "tok1", "session_id": "s1"})
            return await drive(eng, "ko", "zh-Hant")

    r, _ = asyncio.run(main())
    assert r.status == "ok", r.error
    assert "".join(r.final_parts) == "您好" and "".join(r.src_final) == "안녕하세요"
    assert seen["path"].endswith("?token=tok1") and seen["chunks"] == 7
    assert seen["body"] == {"source_media_content_type": "audio/mpeg", "message_format": "json", "source_language": "ko",
                            "source_language_mode": "fixed", "target_languages": ["zh-HANT"]}


def test_deepl_language_rules():
    eng = create("deepl", key=KEY)
    assert eng.session_body("zh-Hant", "ko")["source_language"] == "zh"
    assert eng.session_body("th", "ko")["source_language"] == "th"
    with pytest.raises(Unsupported):
        eng.check_support("yue", "ko")
    with pytest.raises(Unsupported):
        eng.check_support("ko", "yue")


def test_fake_engine_keeps_real_rules():
    eng = create("deepl", dry_run=True, sentence_id="F-001", answer="x")
    with pytest.raises(Unsupported):
        eng.check_support("ko", "yue")
    assert create("gpt", dry_run=True, sentence_id="F-001").audio_kind == "pcm24k"
