"""scripts/check.sh 와 같은 검사 — 프론트 JS 시험만 동시 실행 2개로 제한한다(코디 · 부하 방지).

checking.py 의 `execute("frontend", npm run check)` 를 package.json `check` 의 네 걸음으로 풀어 같은 순서로 돌린다.
나머지(구조 · ruff · format · mypy · taut · pytest)는 원본 그대로.
"""
import sys

import scripts.devtools.checking as checking

_execute = checking.execute


def execute(label, command, directory, *args, **kwargs):
    if label != "frontend":
        return _execute(label, command, directory, *args, **kwargs)
    steps = [
        ("frontend-css-check", ["node", "backend/day/styles/build.mjs", "--check"]),
        ("frontend-js-check", ["node", "scripts/frontend/build-js.mjs", "--check"]),
        ("frontend-lint", ["npm", "--prefix", "scripts/frontend", "run", "lint"]),
        ("frontend-format", ["npm", "--prefix", "scripts/frontend", "run", "format:check"]),
        (
            "frontend-test",
            ["bash", "-c", "cd scripts/frontend && node --test --test-concurrency=2 tests/*.test.mjs"],
        ),
    ]
    for name, cmd in steps:
        # JS 시험은 동시 실행 2개라 원래 한도(300초)를 넘을 수 있다 — 이 걸음만 1500초.
        with checking.start_check(name, cmd, directory, 1500 if name == "frontend-test" else 300) as check:
            check.wait()


checking.execute = execute
sys.exit(checking.main())
