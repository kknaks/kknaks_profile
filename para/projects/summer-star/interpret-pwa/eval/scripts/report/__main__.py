"""집계 진입점.  사용: cd eval/scripts && .venv/bin/python -m report --run-id <실행ID>

칸 = 엔진 × 쌍(방향 + 언어). 칸마다:
- 시술명 정확도 = 맞은 이름 수 ÷ 채점한 이름 수(기준 없음 제외 — 제외 수도 적음)
- 수치 정확도 = 맞은 수치 수 ÷ 정답 수치 수
- 뜻 정확도 = 맞음 ÷ LLM 판정 행 수 (부분 · 틀림 수도) · 부정/누락/추가 있음 건수
- 첫 반응 · 완료 지연 중앙값 · p90(ms, 최근접 순위법)
- 예상 회당 비용 = 예상 비용 합 ÷ 실행 수 · 실제 회당 비용 = usage.json 실제 금액 ÷ 실행 수(있으면)
- 미지원 · 오류 수 · 원문 인식 글자 체계 다름 수
판정은 사람 확인 행(rows[].human)이 있으면 그 판정을 쓴다.
by_engine_direction 은 같은 셈을 엔진 × 방향으로 한 번 더 묶은 것.
2차(조건 칸 — 칸 이름 = 조건 이름): 시술명을 단어집에 든 이름 / 안 든 이름으로 나눈 맞음률(names_in_lexicon) ·
DeepL ③ 단계별 지연(latency_stages: 받아쓰기 확정 · 번역) · 실제 회당 비용(Soniox usage logs 요청 단위 합 ÷ 실행 수).
--split select|check 로 split-1 한쪽만 셀 수 있다(최종 점수 = check). 결과 파일 summary[-<split>].json.
"""

import argparse
import datetime as dt
import math
import statistics

from common import jsonl
from common.paths import run_dir

ITEMS = ("names", "numbers", "meaning", "negation", "omission", "addition")


def effective(row: dict, item: str):
    """사람 확인 행이 있으면 마지막 것의 changed 를 판정으로."""
    v = row.get(item)
    for h in row.get("human") or []:
        if h.get("item") == item and h.get("changed") is not None:
            v = {**(v or {}), "verdict": h["changed"], "reason": f"[사람] {h.get('reason', '')}"}
    return v


def pct(values: list[float], q: float) -> float | None:
    if not values:
        return None
    s = sorted(values)
    k = max(0, math.ceil(q * len(s)) - 1)
    return round(s[k], 1)


def stats(values: list[float]) -> dict:
    return {"n": len(values), "median": round(statistics.median(values), 1) if values else None, "p90": pct(values, 0.9)}


def rate(a: int, b: int) -> float | None:
    return round(a / b, 4) if b else None


def cell(rows: list[dict], actual_cost: float | None = None) -> dict:
    ok = [r for r in rows if r["status"] == "ok"]
    out = {"lines": len(rows), "ok": len(ok),
           "unsupported": sum(1 for r in rows if r["status"] == "unsupported"),
           "errors": sum(1 for r in rows if r["status"] == "error")}
    nc = sum(effective(r, "names").get("correct", 0) for r in ok if effective(r, "names"))
    nt = sum(effective(r, "names").get("total", 0) for r in ok if effective(r, "names"))
    ne = sum(effective(r, "names").get("excluded", 0) for r in ok if effective(r, "names"))
    out["names"] = {"correct": nc, "total": nt, "excluded_no_basis": ne, "rate": rate(nc, nt)}
    qc = sum(effective(r, "numbers").get("correct", 0) for r in ok if effective(r, "numbers"))
    qt = sum(effective(r, "numbers").get("total", 0) for r in ok if effective(r, "numbers"))
    out["numbers"] = {"correct": qc, "total": qt, "rate": rate(qc, qt)}
    judged = [r for r in ok if effective(r, "meaning")]
    m = {k: sum(1 for r in judged if effective(r, "meaning")["verdict"] == k) for k in ("맞음", "부분", "틀림")}
    out["meaning"] = {**m, "judged": len(judged), "not_judged": len(ok) - len(judged), "rate": rate(m["맞음"], len(judged))}
    for item in ("negation", "omission", "addition"):
        out[item] = sum(1 for r in ok if (effective(r, item) or {}).get("verdict") == "있음")
    out["latency_first_ms"] = stats([r["latency"]["first_ms"] for r in ok if r["latency"] and r["latency"]["first_ms"] is not None])
    out["latency_final_ms"] = stats([r["latency"]["final_ms"] for r in ok if r["latency"] and r["latency"]["final_ms"] is not None])
    runs = [r for r in rows if r["status"] in ("ok", "error")]
    est = [r["cost"]["estimated_usd"] for r in runs if r.get("cost")]
    trans = [r["cost"].get("transcription_usd") for r in runs if r.get("cost") and r["cost"].get("transcription_usd") is not None]
    known = est and all(x is not None for x in est)
    out["cost"] = {"runs": len(runs),
                   "estimated_per_run_usd": round(sum(est) / len(est), 6) if known else None,
                   "estimated_total_usd": round(sum(est), 6) if known else None,
                   "transcription_per_run_usd": round(sum(trans) / len(trans), 6) if trans else None,
                   "actual_total_usd": actual_cost,
                   "actual_per_run_usd": round(actual_cost / len(runs), 6) if actual_cost is not None and runs else None}
    out["source_script_mismatch"] = sum(1 for r in ok if r.get("source_check") and not r["source_check"]["match"])
    items = [i for r in ok for i in ((effective(r, "names") or {}).get("items") or []) if "in_lexicon" in i]
    if items:
        def part(flag):
            js = [i for i in items if i["in_lexicon"] is flag and i["result"] != "기준 없음"]
            c = sum(1 for i in js if i["result"] == "맞음")
            return {"correct": c, "total": len(js), "rate": rate(c, len(js))}
        out["names_in_lexicon"] = {"in": part(True), "out": part(False),
                                   "note": "이름 자리 기준(기계 채점 items) · 사람 확인으로 바뀐 행 판정은 행 단위라 여기엔 안 들어감"}
    stages = [r["latency"]["stages"] for r in ok if r.get("latency") and r["latency"].get("stages")]
    if stages:
        out["latency_stages"] = {
            "recognize_ms": stats([x["recognize_ms"] for x in stages if x.get("recognize_ms") is not None]),
            "translate_ms": stats([x["translate_ms"] for x in stages if x.get("translate_ms") is not None]),
            "translate_roundtrip_ms": stats([t for x in stages for t in x.get("translate_roundtrip_ms") or []])}
    acts = [r["cost"].get("actual_usd") for r in runs if r.get("cost") and "actual_usd" in r["cost"]]
    if acts:
        known_a = [a for a in acts if a is not None]
        out["cost"]["actual_rows"] = {"known": len(known_a), "runs": len(runs),
                                      "per_run_usd": round(sum(known_a) / len(known_a), 8) if known_a else None}
    return out


def main(argv=None):
    p = argparse.ArgumentParser(prog="python -m report", description=__doc__.split("\n\n", 1)[1],
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--run-id", required=True)
    p.add_argument("--split", choices=("select", "check"), help="split-1 한쪽 문장만(2차 · 최종 점수 = check)")
    args = p.parse_args(argv)
    root = run_dir(args.run_id)
    scores = jsonl.load_json(root / "scores.json")
    if not scores:
        raise SystemExit("scores.json 없음 — python -m score 먼저")
    use = jsonl.load_json(root / "usage.json", {"pairs": {}})
    if args.split:
        scores = {**scores, "rows": [r for r in scores["rows"] if r.get("split") == args.split]}
    groups = {}
    for r in scores["rows"]:
        groups.setdefault((r["engine"], r["pair"]), []).append(r)
    cells = []
    for (engine, pair), rows in sorted(groups.items()):
        actual = ((use.get("pairs") or {}).get(pair, {}).get(engine) or {}).get("actual_cost_usd")
        if args.split or any("actual_usd" in (r.get("cost") or {}) for r in rows):
            known = [r["cost"]["actual_usd"] for r in rows if r.get("cost") and r["cost"].get("actual_usd") is not None]
            actual = round(sum(known), 8) if known else None  # 2차 — 행(요청) 단위 실제값의 합(한쪽 split 만 세도 맞게)
        cells.append({"engine": engine, "pair": pair, "direction": rows[0]["direction"], "src": rows[0]["src"],
                      "tgt": rows[0]["tgt"], "lang": rows[0]["tgt"] if rows[0]["src"] == "ko" else rows[0]["src"],
                      **cell(rows, actual)})
    by_dir = {}
    for r in scores["rows"]:
        by_dir.setdefault((r["engine"], r["direction"]), []).append(r)
    dirs = []
    for (engine, direction), rows in sorted(by_dir.items()):
        acts = [((use.get("pairs") or {}).get(p, {}).get(engine) or {}).get("actual_cost_usd")
                for p in sorted({r["pair"] for r in rows})]
        actual = round(sum(acts), 6) if acts and all(a is not None for a in acts) else None
        dirs.append({"engine": engine, "direction": direction, **cell(rows, actual)})
    summary = {"run_id": args.run_id, "split": args.split,
               "summarized_at": dt.datetime.now(dt.UTC).isoformat(timespec="seconds"),
               "from": ["scores.json", "usage.json"], "cells": cells, "by_engine_direction": dirs,
               "notes": {"names": "rate = 맞음 ÷ 채점 이름(기준 없음 제외 — excluded_no_basis)",
                         "latency": "p90 = 최근접 순위법", "cost": "actual 은 usage.json 실제 금액(자동 또는 수동 입력)이 있을 때만"}}
    name = f"summary-{args.split}.json" if args.split else "summary.json"
    jsonl.save_json(root / name, summary)
    print(f"{name} 칸 {len(cells)} · 엔진×방향 {len(dirs)}")
    for c in cells:
        print(f"  {c['engine']:7} {c['pair']:10} ok {c['ok']}/{c['lines']} 미지원 {c['unsupported']} 오류 {c['errors']} · "
              f"시술명 {c['names']['rate']} · 수치 {c['numbers']['rate']} · 뜻 {c['meaning']['rate']} · "
              f"완료 중앙 {c['latency_final_ms']['median']}ms · 예상 회당 ${c['cost']['estimated_per_run_usd']} · "
              f"실제 회당 ${c['cost']['actual_per_run_usd']}")


if __name__ == "__main__":
    main()
