# frontend 추가 지시 03 — 생성물 몸 지문(node 없이 잡는 장치) (2026-12-11 코디)

네 실측: pytest 의 JS 지문 시험은 「통짜 수정이 생성물에 섞인 상태」를 못 잡는다(머리 줄의 원본 지문은 그대로라서). 그 상태는 `build-js --check`(node)만 잡는다.
PR 뒤 `skip-ci` + pytest 만 돌리는 사람 · 에이전트가 이 구멍으로 빠진다. **node 없이 파이썬에서 잡는 장치**를 넣는다.

1. **생성 JS 머리 줄에 몸 지문을 더한다**: `build-js.mjs` 가 첫 줄(배너)에 `source-sha256:<원본 지문>` 에 더해 `output-sha256:<첫 줄을 뺀 나머지 생성물 바이트의 sha256>` 을 적는다.
   - 몸은 첫 줄 뒤의 모든 바이트(머리 문서 주석 · 래퍼 · 모듈 전부). 계산이 결정적이어야 한다(`--check` 두 번 같음).
   - `--check` · `port-generated-edits.mjs` · `compare-js.mjs` · `adopt-front.mjs` 처럼 첫 줄을 다루는 곳이 새 글자를 견디는지 확인하고 필요한 만큼 고친다(「지문 줄은 값만 다를 수 있다」 처리).
2. **파이썬 시험**: `test_web_rules.py` 의 JS 지문 시험 옆에 「생성 JS 의 몸 sha256 == 머리 줄의 `output-sha256`」 시험. 실패 문구 = 「`static/day.js` 가 빌드 뒤에 바뀌었다(손 수정 · git 이 통짜 수정을 섞음) — 원본을 고치고 `scripts/build-js.sh`, 통짜 브랜치를 머지한 것이면 `scripts/adopt-front-refactor.sh …`」.
   scratchpad 클론의 「섞인 상태」(네가 앞에서 만든 것)에서 이 시험이 **실패하는지** 1회 확인.
3. **CSS 도 같은 장치**: `backend/day/styles/build.mjs` 배너에 `output-sha256` · `test_web_rules.py` 시험 · `compare-css.mjs` · `build.mjs --check` 가 견디는지. (이번에는 `backend/day/styles/build.mjs` 와 생성물 `day.css` 첫 줄을 고쳐도 된다.)
4. 생성물 `static/day.js` · `static/day.css` 는 **첫 줄만** 바뀐다(다시 빌드). 그 밖의 모듈 · CSS 원본 글자 변화 0. `split-front.sh c8100058 --check` 관문 통과.
5. 문서: `quality-gates.md` 지문 설명에 한 줄(「생성물 몸 지문 — 빌드 뒤 손 수정 · 머지로 섞인 글자를 pytest 가 잡는다」).

확인: `build-js.mjs --check` · `build.mjs --check` 각 2회 · `test_web_rules.py` · `adopt-front` · `port-generated-edits` · `split-js` · `split-front` 시험 파일 · lint · format · `split-front.sh c8100058 --check` · JS 전체 1회(`--test-concurrency=2`) ·
`git diff --stat 1256237f -- backend/day/js backend/day/styles/*.css`(원본 = 0) · 생성물 diff 는 첫 줄만.
`fe-stage5-report.md` 맨 아래에 「추가 지시 03 반영」 절을 덧붙여 완료 보고. 부하 규칙 그대로(한 번에 하나).
