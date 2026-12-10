"""기록지 → 엔진별 평가 행(scores.json). 기계 항목만 채운다 — 뜻 · 부정 · 누락 · 추가는 judge merge 가 채운다.

scores.json
{run_id, scored_at, rules, rows: [
  {key: "<쌍>|<문장>|<엔진>", pair, direction, src, tgt, sentence_id, engine, status(ok|error|unsupported),
   translation, error,
   names{verdict, correct, total, excluded, wrong_names, items, reason},   [기계]
   numbers{verdict, correct, total, items, reason},                          [기계]
   latency{first_ms, final_ms, reason},                                      [기계]
   cost{estimated_usd, transcription_usd, reason},                           [기계]
   source_check{expected, detected, match, reason},                          [기계] 원문 인식 언어(글자 체계) 확인
   split(select|check — tuning/split-1.json) · condition(2차 조건 이름 · 1차 null)
   2차 조건 칸만: names.items[].in_lexicon(그 이름의 lexicon 줄이 이 조건 · 쌍 단어집에 들어갔나) · in_lexicon_fields(인식 · 번역)
                 cost.actual_usd(Soniox usage logs 요청 단위 · DeepL 단가 미정) · latency.stages(DeepL ③ 받아쓰기 · 번역 단계)
   meaning · negation · omission · addition: null 또는 {verdict, where?, reason}   [LLM]
   human: [{item, original, changed, reason, at}]                            [사람] 판정을 바꿀 때만}]}
지연: 첫 반응 = 첫 결과 받은 때 − 첫 조각 보낸 때 · 완료 = 마지막 확정 번역 받은 때 − 마지막 음성 조각 보낸 때(말 끝).
"""

import datetime as dt
import json
import unicodedata
from functools import lru_cache

from common import jsonl
from common.paths import EVAL, run_dir
from score import names, numbers
from score import normalize as N

LLM_FIELDS = ("meaning", "negation", "omission", "addition")
SCRIPT_OF_LANG = {"ko": "hangul", "ja": "kana", "zh": "han", "zh-Hant": "han", "yue": "han", "en": "latin", "th": "thai"}


def detect_script(text: str) -> str | None:
    counts = {}
    for ch in text or "":
        name = unicodedata.name(ch, "")
        if "HANGUL" in name:
            s = "hangul"
        elif "HIRAGANA" in name or "KATAKANA" in name:
            s = "kana"
        elif "CJK UNIFIED" in name:
            s = "han"
        elif "THAI" in name:
            s = "thai"
        elif "LATIN" in name:
            s = "latin"
        else:
            continue
        counts[s] = counts.get(s, 0) + 1
    if not counts:
        return None
    if counts.get("kana"):  # 일본어는 한자가 많아도 가나가 있으면 일본어
        return "kana"
    return max(counts, key=counts.get)


def source_check(src: str, recognized: str | None) -> dict | None:
    if not recognized:
        return None
    expected = SCRIPT_OF_LANG[src]
    detected = detect_script(recognized)
    ok = detected == expected
    return {"expected": expected, "detected": detected, "match": ok,
            "reason": "[기계] " + ("원문 인식 글자 체계 맞음" if ok else f"원문 인식 글자 체계 {detected} — 원문({src})과 다름")}


def latency(times: dict) -> dict:
    t = times or {}
    first = t["first_result"] - t["first_chunk_sent"] if "first_result" in t and "first_chunk_sent" in t else None
    final = t["last_final"] - t["last_chunk_sent"] if "last_final" in t and "last_chunk_sent" in t else None
    parts = [f"첫 반응 {first:.0f}ms" if first is not None else "첫 결과 없음",
             f"완료 {final:.0f}ms" if final is not None else "확정 번역 없음"]
    return {"first_ms": None if first is None else round(first, 1), "final_ms": None if final is None else round(final, 1),
            "reason": "[기계] " + " · ".join(parts)}


def stage_latency(times: dict, cell: dict) -> dict | None:
    """DeepL ③ 단계별 — 받아쓰기 = 마지막 원문 확정 − 말 끝 · 번역 = 마지막 번역 응답 − 마지막 원문 확정. 조각마다 번역 왕복도."""
    stages = cell.get("stages")
    if not stages:
        return None
    t = times or {}
    rec = t["last_src_final"] - t["last_chunk_sent"] if "last_src_final" in t and "last_chunk_sent" in t else None
    tr = t["last_final"] - t["last_src_final"] if "last_final" in t and "last_src_final" in t else None
    trips = [s.get("translate_ms") for s in stages if s.get("translate_ms") is not None]
    return {"recognize_ms": None if rec is None else round(rec, 1), "translate_ms": None if tr is None else round(tr, 1),
            "segments": len(stages), "translate_roundtrip_ms": trips,
            "reason": "[기계] 받아쓰기 확정(말 끝 → 마지막 원문 확정) "
                      + (f"{rec:.0f}ms" if rec is not None else "없음") + " · 번역(마지막 원문 확정 → 마지막 번역 응답) "
                      + (f"{tr:.0f}ms" if tr is not None else "없음") + f" · 조각 {len(stages)}"}


def cost(cell: dict, actual: dict | None = None) -> dict:
    est = cell.get("estimated_cost_usd")
    detail = cell.get("estimated_cost") or {}
    trans = detail.get("transcription_usd")
    if est is None:
        reason = "[기계] 예상 비용 없음 — 단가 문서에 없음"
    else:
        reason = f"[기계] 보낸 오디오 {cell.get('audio_sent_sec')}초 × ${detail.get('price_per_min_usd')}/분 = ${est}"
    if trans is not None:
        reason += f" · 원문 인식 ${trans} 별도"
    out = {"estimated_usd": est, "transcription_usd": trans, "reason": reason}
    if actual is not None:  # 2차 조건 칸 — 실제값
        out.update(actual)
        out["reason"] += " · " + actual["actual_reason"]
        del out["actual_reason"]
    return out


def actual_cost(unit_usage: dict | None, sid: str, cell: dict) -> dict | None:
    if unit_usage is None:
        return None
    vendor = unit_usage.get("vendor")
    if vendor == "soniox":
        req = (unit_usage.get("requests") or {}).get(sid)
        if not req:
            return {"actual_usd": None, "actual_reason": "[기계] 실제 비용 — usage logs 에 이 문장 없음(--refresh-usage)"}
        return {"actual_usd": round(req["cost_usd"], 8), "actual": req,
                "actual_reason": f"[기계] 실제 ${req['cost_usd']:.6f}(usage logs · context 입력 {req['input_text_tokens']} · "
                                 f"오디오 {req['input_audio_tokens']} · 출력 {req['output_text_tokens']} 토큰)"}
    billed = cell.get("translate_billed_characters")
    extra = {"translate_billed_characters": billed} if billed is not None else {}
    return {"actual_usd": None, **extra,
            "actual_reason": "[기계] 실제 비용 단가 미정(DeepL Voice 분당 단가 문서에 없음)"
                             + (f" · 번역 글자 {billed}" if billed is not None else "")}


@lru_cache(maxsize=1)
def lexicon_index() -> dict:
    """ko 표기(공백 · 기호 무시) → lexicon 줄 id — 채점 이름을 단어집 줄로 잇는다(survey.py 와 같은 방식)."""
    path = EVAL / "data" / "tuning-lexicon.json"
    if not path.exists():
        return {}
    out = {}
    for t in json.loads(path.read_text(encoding="utf-8"))["terms"]:
        for k in [t["ko"], *t["ko_aliases"]]:
            out.setdefault(N.name_key(k), t["id"])
    return out


@lru_cache(maxsize=1)
def split_index() -> dict:
    path = EVAL / "data" / "split-1.json"
    if not path.exists():
        return {}
    s = json.loads(path.read_text(encoding="utf-8"))
    return {**{x: "select" for x in s["select"]}, **{x: "check" for x in s["check"]}}


def mark_in_lexicon(result: dict, values: dict | None) -> None:
    if values is None:
        return
    rec, tr, idx = set(values.get("recognition_ids") or []), set(values.get("translation_ids") or []), lexicon_index()
    for it in result.get("items", []):
        i = idx.get(N.name_key(it["name"]))
        fields = [f for f, ids in (("인식", rec), ("번역", tr)) if i in ids]
        it["lexicon_id"] = i
        it["in_lexicon"] = bool(fields)
        it["in_lexicon_fields"] = fields


def score_row(line: dict, engine: str, cell: dict, values: dict | None = None, unit_usage: dict | None = None) -> dict:
    tuned = values is not None or unit_usage is not None or bool(cell.get("tuning"))
    base = {"key": f"{line['pair']}|{line['sentence_id']}|{engine}", "pair": line["pair"], "direction": line["direction"],
            "src": line["src"], "tgt": line["tgt"], "sentence_id": line["sentence_id"], "engine": engine,
            "condition": engine if tuned else None,
            "split": line.get("split") or split_index().get(line["sentence_id"]),
            "status": cell["status"], "translation": cell.get("translation"), "error": cell.get("error")}
    if cell["status"] != "ok":
        reason = "[기계] 미지원 — 호출 안 함" if cell["status"] == "unsupported" else f"[기계] 오류 — {cell.get('error')}"
        empty = {"verdict": "미지원" if cell["status"] == "unsupported" else "오류", "reason": reason}
        err_cost = cost(cell, actual_cost(unit_usage, line["sentence_id"], cell)) if cell["status"] == "error" else None
        return {**base, "names": empty, "numbers": empty, "latency": None, "cost": err_cost, "source_check": None}
    result = cell.get("translation") or ""
    ex_answer, ex_result = names.exclude_strings(line)
    nm = names.score(line, result)
    mark_in_lexicon(nm, values)
    lat = latency(cell.get("times_ms"))
    st = stage_latency(cell.get("times_ms"), cell)
    if st:
        lat["stages"] = st
        lat["reason"] += " · " + st["reason"].removeprefix("[기계] ")
    return {**base,
            "names": nm,
            "numbers": numbers.compare(line["answer"], result, ex_answer, ex_result),
            "latency": lat,
            "cost": cost(cell, actual_cost(unit_usage, line["sentence_id"], cell)),
            "source_check": source_check(line["src"], cell.get("recognized_source"))}


def run(run_id: str) -> dict:
    root = run_dir(run_id)
    sheets = sorted((root / "sheet").glob("*.jsonl"))
    if not sheets:
        raise SystemExit(f"기록지 없음: {root / 'sheet'}")
    old = {r["key"]: r for r in (jsonl.load_json(root / "scores.json") or {}).get("rows", [])}
    use = (jsonl.load_json(root / "usage.json") or {}).get("pairs", {})
    rows = []
    for path in sheets:
        for line in jsonl.read(path):
            for engine, cell in sorted(line["engines"].items()):
                vpath = root / "conditions" / engine / f"{line['pair']}.json"
                values = jsonl.load_json(vpath) if vpath.exists() else None
                uu = (use.get(line["pair"]) or {}).get(engine)
                unit_usage = uu if uu and uu.get("vendor") else None  # 2차 조건 칸만(1차 칸은 vendor 없음)
                row = score_row(line, engine, cell, values, unit_usage)
                prev = old.get(row["key"], {})
                for f in LLM_FIELDS:  # 기계 채점을 다시 해도 LLM · 사람 판정은 그대로
                    row[f] = prev.get(f)
                row["human"] = prev.get("human", [])
                if prev.get("judged_translation") is not None and prev.get("judged_translation") != row["translation"]:
                    for f in LLM_FIELDS:  # 번역이 바뀌었으면(다시 돌림) LLM 판정은 낡았다 → 비움
                        row[f] = None
                else:
                    row["judged_translation"] = prev.get("judged_translation")
                rows.append(row)
    value = {"run_id": run_id, "scored_at": dt.datetime.now(dt.UTC).isoformat(timespec="seconds"),
             "rules": {"machine": "scripts/score (names.py · numbers.py · normalize.py)",
                       "llm": "scripts/judge (Claude Code 워커 판정 → merge)",
                       "human": "rows[].human — 판정을 바꿀 때만"},
             "rows": rows}
    jsonl.save_json(root / "scores.json", value)
    return value
