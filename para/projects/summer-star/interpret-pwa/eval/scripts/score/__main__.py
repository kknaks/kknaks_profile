"""기계 채점 진입점.  사용: cd eval/scripts && .venv/bin/python -m score --run-id <실행ID>"""

import argparse
import collections

from score.score import run


def main(argv=None):
    p = argparse.ArgumentParser(
        prog="python -m score",
        description="기록지(results/<실행ID>/sheet/*.jsonl) → 엔진별 평가 행(시술명 · 수치 · 첫 반응/완료 지연 · 예상 비용, "
                    "항목마다 [기계] 사유) → results/<실행ID>/scores.json. 다시 돌려도 LLM · 사람 판정은 유지한다.")
    p.add_argument("--run-id", required=True, help="실행ID")
    args = p.parse_args(argv)
    value = run(args.run_id)
    c = collections.Counter((r["engine"], r["status"]) for r in value["rows"])
    print(f"scores.json {len(value['rows'])}행 — " + " · ".join(f"{e} {s} {n}" for (e, s), n in sorted(c.items())))


if __name__ == "__main__":
    main()
