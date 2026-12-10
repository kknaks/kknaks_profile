"""record — 기록지 한 줄(문장 1개 = 1줄) + raw 이벤트.

기록지 results/<실행ID>/sheet/<쌍>.jsonl (추적):
  {pair, direction, src, tgt, sentence_id, source_text, answer, audio{path, sha256, speech_sec}, split?(2차 select|check),
   engines{<엔진>: {status: ok|error|unsupported, translation, translation_raw?, recognized_source, partial_at_end,
                   times_ms{connect_open, first_chunk_sent, last_chunk_sent, last_audio_sent, end_signal_sent,
                            first_result, last_final, closed}, audio_sent_sec, speech_sec, silence_sec,
                   extra_silence_ms(drain 으로 끝 무음 뒤 더 보낸 무음 · audio_sent_sec · 예상 비용에 포함), drain_stop?,
                   estimated_cost_usd, estimated_cost{…}, model, lang_settings, error, notes, attempts, recorded_at,
                   (2차 조건 칸만) tuning{조건 값 요약 · 자원 id} · stages[](DeepL ③ 단계별 시각) · voice_targets_used ·
                   translate_billed_characters}}}
  칸 이름 = 1차 엔진 이름(soniox · gpt · deepl) · 2차 조건 이름(soniox-3 · deepl-2 · deepl-3).
  times_ms 의 first_src_final · last_src_final = 원문 확정 받은 때(엔진이 원문을 줄 때만).
raw results/<실행ID>/raw/<쌍>/<엔진>.jsonl (git 제외): 받은 이벤트 원본 전부(오디오 바이트만 길이로).
"""

import datetime as dt

from common import jsonl
from common.paths import run_dir

ORDERED_TIMES = ("connect_start", "connect_open", "first_chunk_sent", "last_chunk_sent", "last_audio_sent",
                 "end_signal_sent", "first_src_final", "last_src_final", "first_result", "last_final", "closed")


def now_iso() -> str:
    return dt.datetime.now(dt.UTC).isoformat(timespec="seconds")


def sheet_path(run_id: str, pair: str):
    return run_dir(run_id) / "sheet" / f"{pair}.jsonl"


def raw_path(run_id: str, pair: str, engine: str):
    return run_dir(run_id) / "raw" / pair / f"{engine}.jsonl"


class Sheet:
    """쌍 하나의 기록지. 줄을 고칠 때마다 파일 전체를 원자적으로 다시 쓴다(174줄)."""

    def __init__(self, run_id: str, pair: str, order: list[str]):
        self.path = sheet_path(run_id, pair)
        self.order = order
        self.rows = {r["sentence_id"]: r for r in jsonl.read(self.path)}

    def get(self, sid: str) -> dict | None:
        return self.rows.get(sid)

    def engine_done(self, sid: str, engine: str) -> bool:
        """끝난 칸 = ok 또는 unsupported. error · 없음 → 다시 돌린다."""
        row = self.rows.get(sid)
        cell = (row or {}).get("engines", {}).get(engine)
        return bool(cell) and cell.get("status") in ("ok", "unsupported")

    def put(self, job, cells: dict, split: str | None = None) -> None:
        row = self.rows.get(job.sentence_id) or {
            "pair": job.pair, "direction": job.direction, "src": job.src, "tgt": job.tgt,
            "sentence_id": job.sentence_id, "source_text": job.source_text, "answer": job.answer,
            "audio": {"path": job.audio_path, "sha256": job.audio_sha256, "speech_sec": job.speech_sec},
            "engines": {},
        }
        if split is not None:
            row["split"] = split  # 2차: split-1 고르는 쪽(select) · 확인하는 쪽(check)
        row["engines"].update(cells)
        row["engines"] = dict(sorted(row["engines"].items()))
        self.rows[job.sentence_id] = row
        known = [s for s in self.order if s in self.rows] + sorted(s for s in self.rows if s not in self.order)
        jsonl.write(self.path, [self.rows[s] for s in known])


def estimated_cost(price: dict, sent_sec: float) -> tuple[float | None, dict]:
    """예상 비용 = 보낸 오디오 길이 × 단가. 단가가 없으면 None. GPT 원문 인식(transcription)은 별도 칸."""
    minutes = sent_sec / 60
    detail = {"audio_min": round(minutes, 5), "price_per_min_usd": price.get("per_min_usd")}
    main = None if price.get("per_min_usd") is None else round(minutes * price["per_min_usd"], 6)
    detail["translation_usd"] = main
    if price.get("transcription_per_min_usd") is not None:
        detail["transcription_price_per_min_usd"] = price["transcription_per_min_usd"]
        detail["transcription_usd"] = round(minutes * price["transcription_per_min_usd"], 6)
    if main is None:
        detail["note"] = "단가 문서에 없음 — 실제는 usage.json"
    return main, detail


def cell_from_run(run, job, engine, src, tgt) -> dict:
    prep = run.prepared
    translation_raw = "".join(run.final_parts)
    translation = engine.display(tgt, translation_raw)
    extra_sec = getattr(run, "extra_silence_ms", 0.0) / 1000
    sent_sec = prep.sent_sec + extra_sec
    cost, detail = estimated_cost(engine.price(), sent_sec)
    notes = []
    if engine.name == "gpt":
        notes.append("원문 언어 지정 칸 없음(자동 감지) — 원문 오인식은 채점 때 따로 표시")
    cell = {
        "status": "ok" if run.status == "ok" else "error",
        "translation": translation if run.status == "ok" else None,
        "recognized_source": ("".join(run.src_final) + run.src_partial) or None,
        "partial_at_end": run.partial or None,
        "times_ms": {k: run.times[k] for k in ORDERED_TIMES if k in run.times},
        "speech_sec": round(prep.speech_sec, 3),
        "silence_sec": round(prep.silence_sec, 3),
        "extra_silence_ms": getattr(run, "extra_silence_ms", 0.0),
        "audio_sent_sec": round(sent_sec, 3),
        "estimated_cost_usd": cost,
        "estimated_cost": detail,
        "model": engine.model(),
        "lang_settings": engine.lang_settings(src, tgt),
        "error": run.error,
        "notes": notes,
        "attempts": run.attempt,
        "recorded_at": now_iso(),
    }
    if getattr(run, "drain_stop", None):
        cell["drain_stop"] = run.drain_stop
    cell.update(engine.extra_record())  # 2차 조건 값 요약(tuning) · DeepL ③ 단계별 시각(stages) — 1차는 비어 있음
    if translation != translation_raw:
        cell["translation_raw"] = translation_raw
    return cell


def unsupported_cell(engine, reason: str) -> dict:
    return {"status": "unsupported", "translation": "미지원", "error": None, "reason": reason, "model": engine.model(),
            "estimated_cost_usd": 0, "recorded_at": now_iso()}
