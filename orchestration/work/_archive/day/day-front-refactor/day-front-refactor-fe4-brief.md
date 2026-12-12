
# [frontend] DAY 프론트 리팩토링 4단계 — 코어(큰 IIFE)를 모듈로: 옮기는 스크립트의 변환 확장

너는 **day `frontend` 워커**다. 먼저 역할 문서를 읽어라 (이 워크트리엔 없다 — 절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/clownfish/orchestration/roles/day/frontend/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)

작업 워크트리: `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-front-refactor`
base 브랜치: `origin/dev` → 최종 PR 대상 `dev` (PR 은 코디네이터가 올린다)

**너는 앞 맥락이 없다.** 이 브리프와 「읽을 것」이 전부다. 워크트리 브랜치 `kknaksss/day-front-refactor` 에는 2 · 3단계가 커밋돼 있다 — 시작할 때 `git log -4` · `git status` 로 깨끗한지 확인하고 sha 를 리포트에 적어라.

## 1. SSOT — 먼저 읽을 것

폴더(절대경로 · 읽기만) = `/Users/kknaks/orca/workspaces/kknaks_profile/clownfish/orchestration/work/day-front-refactor/`

- `plan.md` — 전체 계획 · 결정. `_RESUME.md` §1-1 「4단계 설계 메모」.
- `research-front-map.md` — **§Q1 전부**(구획 28 · 모듈 후보 33 · 공유 `let` · 리스너 · 읽는 순간 실행 순서 · 순환 12모듈 · TDZ 0) · §Q5(시험이 생성물을 읽는 방식) · §Q10(손이 필요한 자리) · 부록 A(선언 442 — 이름 · 줄 · 모듈 후보) · 부록 E(분석 스크립트 — `analyze.mjs` · `modmap.mjs` · `hand.mjs` 를 가져다 써라). 줄 번호는 `1a3741e8` 기준(지금 통짜와 `day.js` 는 같다).
- `module-map.json` — 엔트리 616(선언별 `module` · `reads` · `writes` · `mutates`) · `edges`.
- `fe-stage3-report.md` — 3단계가 만든 스크립트(`scripts/frontend/split/` · 설정 표 · 관문 둘 · 수 기록 · 「4단계 변환」 실측 4 · 5 · 「추가 지시 02 반영」).
- `review-stage3-report.md` — **§6 「4단계 설계 의견」**(엄격 모드 실측 · `intro` 가 `"use strict"` 를 끄는 함정 · 이름 겹침은 앞 모듈이 `$1`) · W8.
- `fe-stage2-report.md` · `review-stage2-report.md` — 되돌려 붙이기 도구(`port-generated-edits.mjs`)가 하는 일.
- 레포 규칙: 워크트리 루트 `AGENTS.md` · `docs/development/*.md` · `scripts/frontend/README.md`.

**기대는 개념** — 해당 없음.

## 2. 배경 / 무엇을 바꾸나

3단계까지: `scripts/split-front.sh <ref>` 가 dev 의 통짜 `day.js` · `app.css` 를 모듈로 나눈다(출력을 커밋 · 손으로 안 고침). JS 는 `core.js`(큰 IIFE 통째 11,916줄) + 꼬리 3개(IIFE 그대로)이고, 생성물 `static/day.js` 는 통짜와 글자가 같다(래퍼 5줄 제외). CSS 는 끝났다.

이번 단계: **`core.js` 를 구획별 모듈로 나눈다.** 손으로 나누지 않는다 — 스크립트에 변환을 더하고 설정을 채워, 스크립트가 낸다. dev 는 끝까지 통짜이고 마지막 날 최신 dev 에 다시 돌린다.

**코디가 정한 설계(다시 묻지 않는다 — 실측으로 안 되는 것이 나오면 멈추고 `[질문]`)**

1. **생성물 글자를 지킨다.** 다시 빌드한 `static/day.js` 는 통짜와 **「설명되는 차이 목록」만** 달라야 한다(아래 계약 2). 이유: 파이썬 글자 시험 · 돌연변이 검증(`scripts/devtools/verification_*.py` — 형식 검증 영수증에 묶여 **한 글자도 못 고친다**) · 동작 불변의 증명.
2. **실행 순서를 지킨다 — 통짜의 문장 순서 = 생성물의 문장 순서.** Rollup 은 모듈을 의존(import) 순서로 늘어놓으므로, 모듈이 서로를 직접 import 하면 뒤 구획이 앞으로 끌려와 리스너 등록 순서가 바뀐다. 그래서:
   - **이름 모음 모듈 하나**(`backend/day/js/names.js` — 이름은 바꿔도 된다): 통짜 순서대로 `export * from "./<모듈>.js";` 만 가진다. 내보낼 이름이 없는 모듈은 `import "./<모듈>.js";`.
   - **모든 모듈은 다른 모듈의 이름을 `names.js` 에서만 가져온다**(`import { openPop, runtime } from "./names.js";` — 하위 폴더면 `"../names.js"`). 모듈끼리 직접 import 하지 않는다.
   - 진입 `index.js` = `import "./names.js";` 한 줄(+ 주석).
   - 이렇게 하면 순환이 전부 「모듈 ↔ names.js」가 되어 Rollup 이 `names.js` 에 적힌 순서 그대로 모듈을 늘어놓는다(ES 모듈 의미로도 같은 순서다). **이 가정을 먼저 작은 실험으로 확인하고**(모듈 4~5개 · 앞 모듈이 뒤 모듈 함수를 부름 · `export *` 와 `import ""` 가 섞임) 리포트에 적어라. 안 되면 멈추고 `[질문]`.
   - Rollup 의 `CIRCULAR_DEPENDENCY` 경고는 이 모양에서만 허용한다(「모듈 ↔ names.js」가 아닌 순환이면 실패).
3. **모듈 경계 = 통짜에서 이어진 줄 범위.** 한 모듈이 떨어진 두 범위를 가질 수 없다(가지면 이어 붙일 때 순서가 바뀐다) — 떨어져 있으면 모듈 둘로(예: `mount` · `mount-swap`). 모듈 후보 · 이름은 `module-map.json` 의 33개를 따르되(하위 폴더 `ui/` · `board/` · `res/` · `shared/`), 머리 제목과 내용이 어긋나는 구획(S00 · S26 · S27 — 조사 §1-1)은 설정에 「이 선언 이름부터 다음 모듈」 식의 **이름 기준 경계**를 적는다(줄 번호 금지).
   `shared/phone` 은 순수 함수 앞부분과 예약 상태를 쓰는 뒷부분을 **두 모듈**로(조사 §1-2 아래 주) — 문진 · 에이전시가 빌리는 것은 앞쪽뿐이다.
4. **내어쓰기 + 다시 들여쓰기.** 코어 IIFE 몸의 문장을 모듈 최상위로 내리며 2칸 내어쓴다 — **템플릿 문자열 안 줄은 건드리지 않는다**(3단계 실측: 통짜 2877~2881). Rollup `output.indent: "  "` 로 다시 들여써 생성물 글자가 통짜와 같아진다(3단계 실측: 코어 몸 11,848줄 같음).
   Prettier 는 원본에 `printWidth: 78` 을 준다(`backend/day/js/**` 만 — 2칸 내어쓴 78 = 원래 80 이라 줄바꿈이 그대로다). `prettier --check` 가 **바꿀 것 0** 이어야 한다. 0 이 아니면 그 줄들을 리포트에(스크립트 출력을 Prettier 로 다시 쓰지 마라 — 글자가 통짜에서 멀어진다).
5. **꼬리 3개도 같은 변환**: IIFE 껍데기를 벗기고 2칸 내어써 모듈 최상위로. 엄격 모드로 가도 뜻이 안 바뀌는 것은 검수가 실측했다(§6-1).
   이름 겹침 2개 — `drag`(코어 `ui/sort` ∩ 시술실 관리) · `leaveAction`(직원 설정 ∩ 시술실 관리): Rollup 은 **앞 모듈** 쪽을 `$1` 로 바꾼다 → 코어 글자가 흔들린다. 그래서 스크립트가 **뒤 모듈(시술실 관리) 쪽 식별자를 바꿔 쓴다**(설정 `rename`: 모듈 · 옛 이름 → 새 이름 · AST 로 그 모듈 스코프의 그 바인딩만). 새 이름은 그 파일의 접두어 관례(`rs…`)를 따른다. 다시 돌릴 때 새 겹침이 생기면 멈추고 목록.
6. **엄격 모드 · 가드.** Rollup `output.strict: true`(래퍼 맨 앞 `'use strict';`). 코어의 `"use strict";` 문장과 `data-day-mounted` 가드 두 줄(`if (…hasAttribute("data-day-mounted")) return;` · `…setAttribute("data-day-mounted", …)` — 실제 글자는 통짜에서 확인)은 모듈에 두지 않고 **Rollup `output.intro`** 로 래퍼 안 맨 앞에 둔다(가드가 `'use strict'` 뒤에 오는지 생성물로 확인 — 검수 §6-2 의 함정).
   이 때문에 가드가 꼬리 3개까지 덮게 된다(같은 문서에서 두 번 실행될 때만 달라진다 — 꼬리가 두 벌 등록되지 않는다). **이것이 이번 단계에서 유일하게 허용하는 동작 차이**다 — 리포트 맨 위에 적는다.
7. **다른 모듈이 다시 대입하는 `let`(조사 §1-3 ✋ 17이름 · 26자리).** ES 모듈은 가져온 이름에 대입할 수 없다. 스크립트가 고친다:
   - 선언 모듈에 `export function set<Name>(value) { <name> = value; }` 를 **그 `let` 선언 바로 뒤**에 넣는다.
   - 다른 모듈의 대입을 호출로 바꾼다: `x = e` → `setX(e)` · `x += e` 류 · `x++` 류 · 구조 분해 대입이 있으면 **멈추고 목록**(실제 26자리가 어떤 모양인지 먼저 세어 리포트에).
   - 대입식의 **값을 쓰는 자리**(`if ((x = f()))` · `return (x = e)` · `a = x = e`)가 있으면 setter 가 값을 돌려주게(`return (x = value);`) 하되, 그런 자리를 리포트에 전부 적는다.
   - 같은 모듈 안의 대입은 안 건드린다.
   - 다시 돌릴 때 새 교차 대입이 생기면 스크립트가 알아서 같은 변환을 하고 「새로 생긴 setter」를 목록으로 알린다(실패 아님).
8. **`export` 는 필요한 것만.** 다른 모듈이 쓰는 이름에만 `export` 를 붙인다(선언 앞에 `export ` 만 — Rollup 이 떼므로 생성물 글자는 그대로). `import` 줄은 모듈 맨 위, 이름은 통짜에 나오는 순서 또는 알파벳 순으로 **결정적**으로.
9. **머리 문서 주석(통짜 1~62줄 — `data-*` 속성 안내).** 모듈에 두면 Rollup 이 들여쓴다 → `output.banner` 의 일부로 지문 줄 **뒤**에 글자 그대로 둔다(원본은 `backend/day/js/` 의 주석 전용 파일 하나에서 읽는다 — 스크립트 출력). 생성물에서 통짜 1~62줄 글자가 그대로 나오게.

**설명되는 차이 목록(이것만 허용)**: ⓐ Rollup 래퍼 줄 · `'use strict';` · 지문 줄 ⓑ 코어 IIFE 머리 · 꼬리 줄과 `"use strict";` 줄이 없어짐 · 가드 줄의 자리 ⓒ 꼬리 IIFE 3개의 머리 · 꼬리 줄이 없어짐 ⓓ `rename` 한 식별자가 나오는 줄 ⓔ setter 함수 정의 줄 · 호출로 바뀐 대입 줄 ⓕ 모듈 사이 빈 줄 수.
이 밖의 차이는 0 이어야 한다.

## 3. 계약 — 끝났을 때 참이어야 하는 것

1. **스크립트 확장**(`scripts/frontend/split/`): 위 변환 전부. 3단계의 성질 유지 — 결정적 · 빠짐없이 · 모르면 멈춤 · 이전 출력만 지움 · 수 기록 경고. 「최상위는 머리 달린 IIFE 만」 검사는 「벗길 IIFE 목록 = 설정」으로 바꾼다(목록 밖의 최상위 문장 → 멈춤).
   새 멈춤: 모듈이 떨어진 범위를 가짐 · 구획 머리 순서 다름 · 새 이름 겹침 · 못 바꾸는 모양의 교차 대입 · 읽는 순간(모듈 최상위 실행문 · 초기값)에 **뒤 모듈**의 `let`/`const`/`class` 를 읽음(TDZ — 조사 §1-6 은 0건) · `names.js` 를 안 거친 모듈 간 import · 모듈 안에서 안 쓰는 import.
2. **생성물 대조 관문(자동)**: `split-front.sh` 가 빌드 뒤 「생성물 = 통짜에 설명되는 차이 목록을 적용한 것」을 대조한다 — 스크립트가 통짜에 같은 글자 변환(없앨 줄 · 바꿔 쓴 식별자 · setter)을 적용한 「기대 생성물」을 만들고 번들과 **글자 단위**로 비교한다. 다르면 exit 1 + 첫 자리.
   그리고 차이 목록을 사람이 읽을 수 있게 출력한다(종류별 줄 수 · ⓓⓔ 는 자리 전부). 리포트에 붙인다.
3. **결과**: `backend/day/js/**` — `index.js` · `names.js` · 머리 주석 파일 · 모듈들(하위 폴더). 가장 큰 모듈 줄 수 표. `core.js` 는 없어진다.
4. **빌드 · 검사**: `build-js.mjs` 옵션(`indent` · `strict` · `intro` · `banner`) · 순환 경고 처리 · 지문은 그대로 원본 전체. JS/CSS `--check` · lint(`sourceType: module` · `no-undef` 0 · `no-import-assign` 0 · `effect-boundary` 그대로) · `format:check`(printWidth 78 · 바꿀 것 0).
5. **시험**: JS 시험 전체 통과 · 파이썬 관련 시험 통과. setter · rename · 가드 줄 때문에 깨지는 시험은 **최소로** 고치고 표로(파일:줄 · 전 → 후 · 이유). **`scripts/devtools/verification_*.py` 는 고치지 않는다** — 그 돌연변이 대상 글자(`verification_cases.py` 의 `MUTATIONS` 중 `static/day.js` 것)가 생성물에 여전히 **정확히 1번** 나오는지 확인해 리포트에.
6. **되돌려 붙이기 도구**(`scripts/frontend/port-generated-edits.mjs` — 이번에는 고쳐도 된다): 생성물 줄과 원본 줄의 글자가 이제 다르다(2칸 들여쓰기 · `export ` 가 떼짐 · setter). 들여쓰기 2칸과 `export ` 를 알고 맞추게 고친다. `import` 줄 · `rename` 줄 · setter 로 바뀐 줄에 걸친 수정은 「못 옮김」. 시험 보강(모듈 3개 · 들여쓴 생성물 · export 줄 고침 · 템플릿 문자열 안 줄).
7. **다시 돌리기 시연**(scratchpad 사본): (가) `origin/dev` 를 fetch 해 `split-front.sh origin/dev` (나) 가짜 통짜 — ① 코어 구획 안 새 함수 + 그 함수를 다른 구획에서 부름(→ export/import 가 자동으로) ② 코어 구획에서 다른 구획의 `let` 에 새로 대입(→ 새 setter 목록) ③ 코어 IIFE 안에 새 구획 머리(→ 멈춤) ④ 꼬리와 이름이 겹치는 새 코어 선언(→ 멈춤).
8. **문서**: `AGENTS.md` · `README.md` · 가이드 · `scripts/frontend/README.md` — 모듈 구조(진입 · `names.js` 의 뜻: **줄 순서 = 실행 순서** · 모듈끼리 직접 import 하지 않는 이유 한 줄) · 새 화면 JS 는 새 모듈 파일 + `names.js` 에 한 줄(기본은 맨 끝) · 다른 모듈의 `let` 을 바꾸려면 setter. 3단계 리포트의 「뒤 단계에서 다시 고칠 문장」 표를 처리하고, 남는 것은 다시 표로.
   「이 변경 전에 갈라진 브랜치」 절차는 **이번에 정하지 않는다**(마지막 단계) — 지금 문서의 그 명령은 지우고 「마지막 PR 때 `scripts/…` 로 안내」 자리표시 없이 **절 자체를 빼고** 리포트에 「마지막 단계에서 다시 넣을 것」으로 적는다.

## 4. 먼저 읽을 핵심 파일

- `scripts/frontend/split/split-front.mjs` · `split.config.json` · `split.counts.json` · `compare-js.mjs` · `scripts/split-front.sh` · `tests/split-front.test.mjs`
- `scripts/frontend/build-js.mjs` · `port-generated-edits.mjs` · `eslint.config.mjs` · `effect-boundary.mjs` · `package.json`(prettier 대상)
- 통짜: `git show c8100058:backend/day/static/day.js`(= 지금 `core.js` + 꼬리 3개를 이은 것)
- `scripts/frontend/tests/production.mjs` · `res-dom.mjs` — 시험이 생성물에서 이름으로 잘라 쓰는 방식(setter 이름을 `globals` 로 넣어야 하는 시험이 생긴다)
- `scripts/devtools/verification_cases.py` 의 `MUTATIONS`(읽기만)

## 5. allowed_paths — 이 밖은 건드리지 마라

- `scripts/frontend/split/**` · `scripts/split-front.sh` · `scripts/frontend/build-js.mjs` · `port-generated-edits.mjs` · `scripts/frontend/tests/` · `package.json`(스크립트 · 대상 · prettier 설정) · `eslint.config.mjs` · prettier 설정 파일
- `backend/day/js/**` — **스크립트 출력으로만** · 생성물 `backend/day/static/day.js` — **빌드 결과로만**
- `backend/tests/` — 이 변경으로 깨지는 것만, 필요한 만큼
- `AGENTS.md` · `README.md` · `docs/development/*.md` · `scripts/frontend/README.md`
- **건드리지 않는다**: `scripts/devtools/`(전부) · `.agents/` · 템플릿 · 파이썬 앱 코드 · CSS(`backend/day/styles/` · `day.css`) · `deploy/` · `.github/` · `medikit.*` · `htmx*`

## 6. 구현 단계

1. 시작 sha · `git status`. 기준선(지금 `static/day.js`)을 scratchpad 에.
2. **작은 실험 둘 먼저**(scratchpad · 10분 안): ⓐ `names.js` 모양에서 Rollup 이 적힌 순서대로 늘어놓는가(설계 2) ⓑ `strict: true` + `intro` 가드 + `indent: "  "` + `banner` 머리 주석의 생성물 머리 모양(설계 6 · 9). 결과를 리포트에. 안 되면 멈추고 `[질문]`.
3. 분석: 교차 대입 26자리의 모양 · 읽는 순간 실행문의 뒤 모듈 참조 · 구획 → 모듈 경계(이름 기준) 표를 만든다(조사 스크립트 재사용).
4. 변환을 하나씩 더하며 매번 관문(계약 2)으로 확인: 벗기기 · 내어쓰기 → 모듈 나누기 + names.js → export/import → setter → rename → 가드 · 엄격 · 머리 주석.
5. lint · format(78) · 시험 → 깨지는 것 최소 수정.
6. 되돌려 붙이기 도구(계약 6).
7. 다시 돌리기 시연(계약 7) → 문서(계약 8) → 리포트.

리포트: `/Users/kknaks/orca/workspaces/kknaks_profile/clownfish/orchestration/work/day-front-refactor/fe-stage4-report.md`
— 맨 위에 **허용한 동작 차이**(가드 범위) · 시작 sha · 실험 둘의 결과 · 모듈 표(이름 · 줄 수 · export 수 · import 수) · 계약 1~8 증거 · **차이 목록 원문**(계약 2) · setter 17개와 26자리 전후 · rename 표 · 고친 시험 표 · 시연 결과 · 못 한 것 · 발견 · 「마지막 단계에서 할 것」.

## 7. 범위 제약 — 하지 말 것

- **모듈 파일을 손으로 고치지 않는다** — 스크립트 · 설정을 고쳐 다시 낸다. Prettier `--write` 를 원본에 돌리지 않는다.
- **동작을 바꾸지 않는다**(설계 6 의 가드 범위 하나 빼고). 함수를 고치거나 합치거나 「정리」하지 않는다. 순환을 「풀지」 않는다. 버그 · 개선할 점은 리포트 「발견」에만.
- **`scripts/devtools/verification_*.py` · `.agents/…/source-map.json` 과 그것이 적은 파이썬 파일을 고치지 않는다** — 형식 검증 영수증(`test_verification_sync.py`)이 깨진다.
- **시험 · 빌드는 한 번에 하나. 병렬 금지.** 이 컴퓨터는 오늘 병렬 시험으로 메모리 17GB · load 50 까지 갔다.
  - JS 시험: `cd scripts/frontend && node --test --test-concurrency=2 tests/*.test.mjs` 만 · 전체는 **최대 3회**, 그 사이에는 관련 파일만. `npm run test` · `npm run check` 금지.
  - 파이썬: `cd backend && uv run pytest -q -p no:xdist -m "not infra" <관련 파일>` — `tests/architecture` · `tests/deploy` · `tests/devtools/test_verification_sync.py` · `day.js` 를 읽는 시험 파일만. 전체 pytest 금지.
  - `scripts/check.sh` · `scripts/test.sh` 전체 금지 — 코디가 한다.
  - 돌리기 전 `memory_pressure | tail -1` 여유 40% 아래면 기다린다.
- 로컬 스택 · 서버 · 배포 금지. **커밋 · push 금지**. canonical `/Users/kknaks/git/CENTURION_DAY` 는 읽기(fetch · show)만.
- 새 의존성 금지(파서는 `rollup/parseAst` · espree · eslint-scope 가 이미 있다). 화면 문구를 지어 넣지 않는다.
- 막히면 30분 넘게 혼자 돌지 말고 `[질문]`. 특히 설계 2 · 4 · 6 이 실측으로 안 될 때.

## 8. 검증

```
uv run pytest -q <네가 만든 화면 테스트만>(TestClient 로 전체 페이지 · HX 조각 렌더 확인) — 1회. CSS 를 다시 빌드했다면 빌드 명령 1회. 인라인 스크립트 0 · 손 CSS 0(grep). 사용자 포트·프로세스를 건드리지 않는다. 실행 못 한 검증은 사유와 함께 pending
```

- 이 단계의 관문: 계약 2(기대 생성물과 글자 같음 · 차이 목록이 설계의 ⓐ~ⓕ 뿐) · 결정성(두 번 돌려 깨끗) · JS 시험 전체 · `test_verification_sync.py` · 돌연변이 대상 글자 1번.
- 통과할 때까지 고친다. 못 고치면 이유와 함께 보고한다.
- 기존에 이미 깨져 있던 무관한 실패는 "무관"으로 분리해 보고한다.

## 9. 완료 보고 — **문구 변경 금지**

> **⚠ 핸들은 dispatch preamble 의 값을 믿어라.** 아래 명령에 박힌 코디handle 은 **브리프 작성 시점** 값이라 오래됐을 수 있다 — 세션이 재연결되면 핸들이 바뀐다(2026-07-28·29 두 번 겪음). preamble 의 코디네이터 핸들과 아래 값이 다르면 **preamble 이 맞다.** 두 곳에 다 보내지 말고 preamble 쪽으로만 보내라.


- **커밋·push·PR 하지 마라.** 워크트리에 변경만 남긴다. 검증·PR 은 코디네이터가 한다.
- 끝나면 **아래 두 명령을 모두** 실행한다. 하나만 하면 안 된다.

```bash
# (1) 인박스 적재 — 태스크 완료 처리·영구 기록. 코디네이터를 깨우지 않는다.
orca orchestration send \
  --to term_18fe1d70-c899-4706-b269-267df35fb1f1 --from term_f1ed0f93-5c58-4d85-b11f-31de555075fd \
  --type worker_done \
  --task-id <이 태스크의 taskId — dispatch 로 받은 context 에 들어 있다> \
  --dispatch-id <이 태스크의 dispatchId — dispatch 로 받은 context 에 들어 있다> \
  --subject "frontend 완료: <한 줄>" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_18fe1d70-c899-4706-b269-267df35fb1f1 \
  --text "[worker_done] frontend 완료 — <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_18fe1d70-c899-4706-b269-267df35fb1f1 --text "[질문] frontend: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
