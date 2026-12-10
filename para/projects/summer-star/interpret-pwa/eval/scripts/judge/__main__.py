"""LLM 채점 도우미 진입점.  사용: cd eval/scripts && .venv/bin/python -m judge {split|merge} --run-id <실행ID>

split: scores.json 의 ok 행을 쌍별(또는 --lines N 줄씩) 묶음으로 나눠
       results/<실행ID>/judge/input/<묶음>.json + <묶음>.md(판정 지시문) + schema.json 을 만든다.
       워커는 지시문대로 results/<실행ID>/judge/output/<묶음>.json 을 쓴다(Claude Code 터미널 또는 워커 발주).
merge: output/*.json 을 스키마 검사(입력 대상 (문장, 엔진) 빠짐 · 남는 항목 · 값)한 뒤 scores.json 에 [LLM] 사유와 함께 합친다.
       하나라도 틀리면 아무것도 합치지 않고 오류 목록을 낸다(--partial 이면 통과한 묶음만).
"""

import argparse
import datetime as dt
import json
import sys

from common import jsonl
from common.paths import SCRIPTS, run_dir
from judge.schema import OUTPUT_SCHEMA, validate_item
from score.score import LLM_FIELDS


def _example(batch: str, target: dict) -> dict:
    return {"batch": batch, "items": [{
        "sentence_id": target["sentence_id"], "engine": target["engine"],
        "meaning": {"verdict": "부분", "reason": "「…」 누락 → 뜻 부분"},
        "negation": {"verdict": "없음", "where": None, "reason": "부정 뒤집힘 없음"},
        "omission": {"verdict": "있음", "where": "…", "reason": "정답의 「…」 이 번역에 없음"},
        "addition": {"verdict": "없음", "where": None, "reason": "추가된 뜻 없음"},
    }]}


def split(run_id: str, lines: int | None, only_missing: bool) -> None:
    root = run_dir(run_id)
    scores = jsonl.load_json(root / "scores.json")
    if not scores:
        sys.exit("scores.json 없음 — 먼저 python -m score")
    by_pair = {}
    for r in scores["rows"]:
        if r["status"] != "ok":
            continue
        if only_missing and all(r.get(f) for f in LLM_FIELDS):
            continue
        by_pair.setdefault(r["pair"], {}).setdefault(r["sentence_id"], []).append(r)
    sheets = {}
    for pair in by_pair:
        sheets[pair] = {l["sentence_id"]: l for l in jsonl.read(root / "sheet" / f"{pair}.jsonl")}
    jdir = root / "judge"
    (jdir / "input").mkdir(parents=True, exist_ok=True)
    (jdir / "output").mkdir(parents=True, exist_ok=True)
    jsonl.save_json(jdir / "schema.json", OUTPUT_SCHEMA)
    template = (SCRIPTS / "judge" / "instructions.md").read_text(encoding="utf-8")
    made = []
    for pair, sents in sorted(by_pair.items()):
        sids = list(sents)
        size = lines or len(sids)
        for n, start in enumerate(range(0, len(sids), size), 1):
            chunk = sids[start:start + size]
            batch = pair if size >= len(sids) else f"{pair}-{n:03d}"
            items, targets = [], []
            for sid in chunk:
                line = sheets[pair][sid]
                engines = {}
                for r in sents[sid]:
                    cell = line["engines"][r["engine"]]
                    engines[r["engine"]] = {"translation": cell.get("translation"),
                                            "recognized_source": cell.get("recognized_source")}
                    targets.append({"sentence_id": sid, "engine": r["engine"]})
                items.append({"sentence_id": sid, "pair": f"{line['src']}→{line['tgt']}",
                              "source_text": line["source_text"], "answer": line["answer"], "engines": engines})
            inp = jdir / "input" / f"{batch}.json"
            out = jdir / "output" / f"{batch}.json"
            jsonl.save_json(inp, {"batch": batch, "pair": pair, "run_id": run_id, "items": items, "targets": targets})
            md = (template.replace("{input}", str(inp)).replace("{output}", str(out))
                  .replace("{schema}", str(jdir / "schema.json"))
                  .replace("{example}", json.dumps(_example(batch, targets[0]), ensure_ascii=False, indent=2)))
            (jdir / "input" / f"{batch}.md").write_text(md, encoding="utf-8")
            made.append((batch, len(targets)))
    print(f"묶음 {len(made)}개 → {jdir.relative_to(root.parent.parent)}/input/ (판정 대상 {sum(n for _, n in made)})")
    for b, n in made:
        print(f"  {b}: 대상 {n}")


def check_batch(inp: dict, out) -> list[str]:
    errs = []
    if not isinstance(out, dict) or not isinstance(out.get("items"), list):
        return ["최상위가 {batch, items[]} 아님"]
    if out.get("batch") != inp["batch"]:
        errs.append(f"batch 값 다름: {out.get('batch')!r}")
    want = {(t["sentence_id"], t["engine"]) for t in inp["targets"]}
    seen = set()
    for i, item in enumerate(out["items"]):
        e = validate_item(item) if isinstance(item, dict) else ["항목이 객체 아님"]
        key = (item.get("sentence_id"), item.get("engine")) if isinstance(item, dict) else None
        if key in seen:
            e.append("같은 (문장, 엔진) 두 번")
        if key not in want:
            e.append("입력에 없는 (문장, 엔진)")
        seen.add(key)
        errs += [f"items[{i}] {key}: {x}" for x in e]
    missing = sorted(want - seen)
    if missing:
        errs.append(f"빠진 대상 {len(missing)}: {missing[:10]}")
    return errs


def merge(run_id: str, partial: bool) -> None:
    root = run_dir(run_id)
    jdir = root / "judge"
    scores = jsonl.load_json(root / "scores.json")
    if not scores:
        sys.exit("scores.json 없음")
    rows = {r["key"]: r for r in scores["rows"]}
    ok_batches, errors, pending = [], {}, []
    for inp_path in sorted((jdir / "input").glob("*.json")):
        inp = json.loads(inp_path.read_text(encoding="utf-8"))
        out_path = jdir / "output" / inp_path.name
        if not out_path.exists():
            pending.append(inp["batch"])
            continue
        try:
            out = json.loads(out_path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            errors[inp["batch"]] = [f"JSON 아님: {exc}"]
            continue
        errs = check_batch(inp, out)
        if errs:
            errors[inp["batch"]] = errs
        else:
            ok_batches.append((inp, out))
    if errors:
        print("스키마 오류:", file=sys.stderr)
        for b, errs in errors.items():
            for e in errs[:20]:
                print(f"  {b}: {e}", file=sys.stderr)
        if not partial:
            sys.exit("합치지 않음(--partial 이면 통과한 묶음만 합침)")
    now = dt.datetime.now(dt.UTC).isoformat(timespec="seconds")
    n = 0
    for inp, out in ok_batches:
        pair = inp["pair"]
        for item in out["items"]:
            key = f"{pair}|{item['sentence_id']}|{item['engine']}"
            row = rows.get(key)
            if row is None:
                sys.exit(f"scores.json 에 없는 행: {key} — score 를 다시 돌린 뒤 split 부터")
            for f in LLM_FIELDS:
                v = dict(item[f])
                v["reason"] = "[LLM] " + v["reason"].removeprefix("[LLM] ")
                v["by"] = "LLM"
                v["batch"] = inp["batch"]
                v["at"] = now
                row[f] = v
            row["judged_translation"] = row.get("translation")
            n += 1
    jsonl.save_json(root / "scores.json", scores)
    print(f"합침 {n}행 (묶음 {len(ok_batches)}) · 출력 대기 {len(pending)}{' ' + str(pending) if pending else ''}"
          f" · 오류 묶음 {len(errors)}")


def main(argv=None):
    p = argparse.ArgumentParser(prog="python -m judge", description=__doc__.split("\n\n", 1)[1],
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("split", help="워커 입력 · 지시문 만들기")
    s.add_argument("--run-id", required=True)
    s.add_argument("--lines", type=int, help="묶음당 문장 수(기본: 쌍 하나 = 묶음 하나)")
    s.add_argument("--only-missing", action="store_true", help="LLM 판정이 아직 없는 행만")
    m = sub.add_parser("merge", help="워커 출력 검사 후 scores.json 에 합치기")
    m.add_argument("--run-id", required=True)
    m.add_argument("--partial", action="store_true", help="오류 묶음이 있어도 통과한 묶음은 합친다")
    args = p.parse_args(argv)
    if args.cmd == "split":
        split(args.run_id, args.lines, args.only_missing)
    else:
        merge(args.run_id, args.partial)


if __name__ == "__main__":
    main()
