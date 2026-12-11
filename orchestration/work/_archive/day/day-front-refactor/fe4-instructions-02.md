# frontend 추가 지시 02 — 4단계 검수 WARN 4건 반영 (2026-12-11 코디)

검수 리포트: 같은 폴더 `review-stage4-report.md`(판정 WARN · FAIL 0 · 동작 차이 0 · 조용히 틀림 0). **W1~W4 를 고친다.** 범위 · 금지 · 부하 규칙은 원 브리프 그대로.
모듈은 손으로 고치지 않는다 — 스크립트 · 설정을 고쳐 `scripts/split-front.sh c8100058` 로 다시 낸다.

- **W1(가장 중요 — 마지막 PR 뒤 통짜가 없어지면 관문도 없어진다)**: 통짜 없이도 도는 장치 둘.
  1. ESLint `backend/day/js/**`(단 `names.js` · `index.js` 제외)에 `no-restricted-imports` — `names.js`(같은 폴더 `./names.js` · 하위 폴더 `../names.js` …)가 아닌 import 는 오류. 리뷰어의 재현(`ui/tip.js` 에 `../board/doctor-call.js` 직접 import)이 lint 오류가 되는 시험 또는 실측.
  2. `backend/tests/architecture/test_web_rules.py` 에 글자 시험: `names.js` 는 `export * from "./…";` / `import "./…";` 줄만(주석 · 빈 줄 · 그 밖의 코드 금지 · 같은 모듈 두 번 금지) · `index.js` 는 `import "./names.js";` 한 줄만 · **`backend/day/js/**/*.js` 중 `index.js` · `names.js` 밖의 모든 모듈이 `names.js` 에 정확히 한 번** 나온다(파일만 만들고 names.js 에 안 넣으면 실패 — CSS 의 `@import` 집합 시험과 대칭).
  문서(AGENTS.md 「웹 화면」)에 「이 규칙은 lint 와 `test_web_rules` 가 지킨다」 한 마디.
- **W2**: 대입 바로 바깥의 괄호가 그 대입만 싸고 있으면 바깥 괄호를 호출 괄호로 쓴다(`if ((x = e))` → `if (setX(e))`). 시험 1개 · 그 출력이 `prettier --check`(78) 를 통과하는지까지.
- **W3**: 편집기 · `npx prettier` 가 78 을 찾게 — `backend/day/js/.prettierrc.json`(`{ "printWidth": 78 }` · 필요한 다른 옵션이 있으면 같이)을 두고 `format:check` 도 그 기본 탐색을 쓰게 한다(`scripts/frontend/prettier.config.mjs` 가 이것만을 위한 것이면 지운다 — 한 곳만 남긴다).
  `prettier --find-config-path backend/day/js/res/board.js` 가 그 파일을 찾는지 · `format:check` 바꿀 것 0 · 지문(점 파일 제외)이 안 바뀌는지 · `split-front` 의 옛 출력 지우기가 이 파일을 지우지 않는지 확인. 이 파일은 스크립트 출력이 아니라 손 파일이다 — 문서에 한 줄.
- **W4**: `split-js` 1단계 — 벗길 IIFE 의 화살표 스코프(중첩 화살표 포함 · 일반 `function` 안은 제외)에 `this` · `arguments` · `new.target` 이 있으면 멈춤. 시험 1개.
- 리포트 「마지막 단계에서 할 것」에 검수 §6-10 의 7개를 합쳐 다시 적는다(빠진 것: lint · format 도 돌린다 · 돌연변이 대상 글자 다시 세기 · 갈라진 브랜치는 「옛 통짜에 적용 → split → base split 과 모듈 diff → 적용」 방식 · `--check` 두 번).

끝나면: `scripts/split-front.sh c8100058` 재실행(관문 통과 · unchanged) · `build-js.mjs --check` · `npm run lint` · `format:check` · 스크립트 시험 3파일 · `test_web_rules.py` · JS 전체 1회(`--test-concurrency=2`)를 확인하고,
`fe-stage4-report.md` 맨 아래에 「추가 지시 02 반영」 절을 덧붙여 원 브리프 §9 방식으로 완료 보고.
