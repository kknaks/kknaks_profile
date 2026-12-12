# day-front-refactor 3단계(옮기는 스크립트 · 꼬리 3개 JS · CSS 전부 나누기) 결과 보고

## 상태: done (커밋 · push · PR 없음 — 워크트리에 변경만)

- 워크트리 `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-front-refactor` · 브랜치 `kknaksss/day-front-refactor`
- **시작 sha `016a1574`**(2단계 커밋 · `git log -3` = `016a1574` · `c8100058` · `54f65ae3`) · 시작 시 `git status` 깨끗함
- 기준선: 시작 시점 `static/day.js` · `static/day.css` · `styles/app.css` · `js/index.js` 를 scratchpad 에 복사
- 통짜 입력: merge-base `c8100058`(= `origin/dev`, fetch 로 확인 · `ls-remote` `c8100058f063`)의 `backend/day/static/day.js`(지금 `index.js` 와 `cmp` 같음) · `backend/day/styles/app.css`(우리 판과 17줄 `@source` 한 줄만 다름)

## 수행 — 바꾼 파일

| 파일 | 무엇 | 어떻게 |
|---|---|---|
| `scripts/frontend/split/split-front.mjs` (새 · 601줄) | 통짜 → 모듈 옮기기(JS · CSS) · 검증 · 쓰기 | 손 |
| `scripts/frontend/split/split.config.json` (새) | 머리 → 모듈 · CSS 표시 → 파일 · 파일별 접두어 · 진입 바꿔 쓸 줄 | 손(접두어 목록은 1회 계산해 넣음) |
| `scripts/frontend/split/compare-css.mjs` (새) | 생성 CSS 두 벌 구조 대조 | 손 |
| `scripts/split-front.sh` (새 · 실행 권한) | 입구 `<git-ref> [--check]` — 옛 자리 통짜를 꺼내 나누고 CSS · JS 빌드 | 손 |
| `scripts/frontend/tests/split-front.test.mjs` (새) | 시험 10개 | 손 |
| `backend/day/js/index.js` | `import` 4줄만 | **스크립트 출력** |
| `backend/day/js/core.js` · `staff-settings.js` · `room-settings.js` · `hospital-board.js` (새) | 11,916 · 312 · 1,051 · 309줄 | **스크립트 출력** |
| `backend/day/styles/app.css` | 머리 24줄(+`@source` 새 값) + `@import` 16줄 | **스크립트 출력** |
| `backend/day/styles/*.css` 16개 (새) | tokens · base · kit · login · res-board · customer-chart · res-detail · res-book · res-display-link · questionnaire · res-request · agency · customer-chart-catalog · staff-settings · room-settings · hospital-board | **스크립트 출력** |
| `backend/day/static/day.js` · `day.css` | 다시 빌드 | **빌드 결과** |
| `backend/day/styles/build.mjs` | 지문 = 폴더의 `*.css` 전부 · 배너 `원본: day/styles/*.css` · 머리 주석 1줄 | 손 |
| `scripts/frontend/package.json` | `lint`: eslint 에 `scripts/frontend/split/*.mjs` · stylelint `"backend/day/styles/*.css"` / `format:check`: `"../../backend/day/styles/*.css"` · `./split/*.mjs` / 새 줄 `"split-front"` | 손 |
| `backend/tests/architecture/test_web_rules.py` | CSS 지문 시험 = build.mjs 와 같은 계산 · docstring 토큰 위치 | 손 |
| `backend/tests/day/web/board_page_fixtures.py` | 새 도우미 `styles_source()`(진입 + `@import` 순서대로 원본 전체) | 손 |
| `backend/tests/day/web/test_*.py` 5개 | app.css 읽기 12자리 → `styles_source()` | 손(아래 표) |
| `AGENTS.md` · `README.md` · `docs/development/medikit-htmx-design-guide.md` · `quality-gates.md` · `scripts/frontend/README.md` | 계약 6 | 손 |

건드리지 않음: 템플릿 · 파이썬 앱 코드 · `deploy/` · `.github/` · `medikit.*` · `htmx*` · `port-generated-edits.mjs` · `scripts/devtools/verification_*.py` · `source-map.json` 파일 · eslint/stylelint 설정 파일(대상 글롭은 package.json 에 있어 거기서만).

## 계약 대조 — 줄마다 증거

### 1. 스크립트 — 같음

- 위치 `scripts/frontend/split/`(`split-front.mjs` · `split.config.json` · `compare-css.mjs`) · 입구 `scripts/split-front.sh <git-ref> [--check]`. 의존성 추가 0 — JS 파싱은 직접 의존인 `rollup/parseAst`, CSS 는 `postcss`.
- **배정**: JS = 최상위 문장 단위. 최상위 주석은 모두 머리(`js.top`), IIFE 몸 안의 `// ──` 줄은 구획 머리(`js.inner`). 머리 제목은 주석 기호 · `─` 를 뗀 첫 줄이고 설정 `match` 가 그 **앞부분**이면 맞음(둘 이상이면 모호함으로 멈춤). 머리 없는 최상위 문장은 앞 구획을 따라간다. 이번 판은 IIFE 를 가르지 않으므로 안 머리의 모듈 ≠ 그 IIFE 의 모듈이면 멈춘다. CSS = 최상위 노드 단위 · 표시 3종(`header` = `/* ───` 머리 · `comment` = 주석 앞부분 · `selector` = 선택자 앞부분) 을 차례로 찾고 표시~다음 표시가 그 파일. 선택자 · 주석 표시는 바로 붙은 앞 주석을 데려간다.
- **멈춤**(아무 파일도 안 쓰고 exit 1 · 「설정에 무엇을 더할지」): 설정에 없는 새 머리(JS 최상위 · IIFE 안 · CSS `/* ───`) · 없어진 머리/표시 · 모호한 match · 첫 머리 앞 문장 · 마지막 문장 뒤 글자 · 모듈/파일이 이어지지 않음 · 순서가 `js.order` 와 다름 · 진입 머리에 규칙 · 바꿔 쓸 진입 줄이 1번이 아님 · **파일 목록에 없는 CSS 접두어**(첫 클래스의 `day-<둘째 마디>` 또는 첫 마디 · 클래스 없으면 `(element)`) · CR 줄끝 · 래퍼 있는 입력 · 이미 나뉜 CSS(`@import "./`).
- **래퍼 거부**: 첫 줄에 `source-sha256:` 또는 둘째 줄 `(function () {` 이면 거부 — `scripts/split-front.sh HEAD` → `day.js: this is a Rollup-generated bundle (banner / wrapper found) — the input must be the monolithic day.js from dev …` exit 1. ref 없이 → usage exit 2.
- **빠짐없이**(스스로 세고 출력): `js: 13591 lines = 13588 assigned + 3 boundary blank (all covered, no overlap)` · `css: 12397 lines = 12381 assigned + 16 boundary blank (all covered, no overlap)`. 경계 빈 줄 = 모듈/파일 사이의 빈 줄(Prettier 가 파일 끝 빈 줄을 지우므로 어느 파일에도 넣지 않고 셈 · Rollup 은 모듈 사이에 빈 줄 하나를 다시 넣는다). 빈 줄이 아닌 주인 없는 줄은 멈춤. JS 는 추가로 「모듈을 빈 줄 하나로 이으면 입력과 같은가」를 대조(`rejoin_equal` = true).
- **결정적**: `scripts/split-front.sh c8100058` 두 번 → 출력 + 생성물 sha256 `00852ad4…` 세 번 같음 · `git status --porcelain` sha 같음 · 두 번째부터 `outputs unchanged`. `--check` → `outputs unchanged` exit 0.
- **쓰기**: 다 나눠 검증한 뒤에만 쓴다. 출력 폴더의 옛 출력(`js/**/*.js` · `styles/*.css`) 중 이번 출력에 없는 것은 지운다(설정에서 모듈을 빼도 찌꺼기가 안 남음 · `.mjs`/`.json` 은 안 건드림).
- **시험** `scripts/frontend/tests/split-front.test.mjs` **10/10**:

| 시험 | 확인 |
|---|---|
| JS 배정 · 진입 · 빠짐없음 | 머리별 모듈 · `index.js` = import 3줄 · assigned+blank = 전체 · 다시 이으면 통짜 |
| JS 생성물 같음 | 나뉜 모듈 빌드 = 통짜 한 파일 빌드(지문 줄 빼고) |
| 기존 구획 안 새 함수 · 리스너 | 코어 · 꼬리 각자 모듈로 |
| 멈춤 | 새 최상위 머리(`to js.top`) · 새 안 머리(`js.inner`) · 머리 없어짐 · 머리 앞 문장 · 끝 뒤 주석 · IIFE 안 모듈 다름 |
| 래퍼 거부 | 배너+래퍼 입력 · CRLF |
| CSS 배정 · 진입 | header/selector/comment 표시 · `@source` 바꿔 씀 · `@import` 순서 · 파일 끝 빈 줄 없음 · 접두어 집계 |
| CSS 멈춤 | 기존 접두어 = 자동 · 새 접두어 1건만 멈춤(문구에 추가할 키) · 새 머리 · 없어진 표시 · 머리에 규칙 · `@source` 없음 · 이미 나뉜 입력 |
| 접두어 규칙 | `day-res-dt__x`→`day-res` · `cc-list-item`→`cc` · 요소 · `is` |
| 결정적 · 옛 출력 지움 | 같은 바이트 · 두 번째 쓰기 0 · `--check` 0 · `stale.css` 지움 · `build.mjs` 남김 |
| compare-css | 공백만 다르면 같음 · 순서 · 선언 · 선택자 · 미디어 조건이 다르면 다름 |

### 2. JS 결과 — 같음(관문)

`index.js`:
```js
import "./core.js";
import "./staff-settings.js";
import "./room-settings.js";
import "./hospital-board.js";
```
`core.js` = 통짜 1–11916줄(머리 문서 주석 + 큰 IIFE 통째) · `staff-settings.js` = 11918–12229 · `room-settings.js` = 12231–13281 · `hospital-board.js` = 13283–13591(꼬리는 앞 `/* … */` 블록 주석 + IIFE 껍데기 · 들여쓰기 그대로). 모듈끼리 import/export 0.

`diff <기준선 day.js(016a1574)> backend/day/static/day.js` 원문(전부):
```
1c1
< /* 생성 파일 — 손으로 고치지 않는다. 원본: day/js/ · rollup 4.68.5 · scripts/build-js.sh · source-sha256:5a571334dd09edf6d532ba03200469c4924b6a91a33292bbfa0a0a1c8b033b55 */
---
> /* 생성 파일 — 손으로 고치지 않는다. 원본: day/js/ · rollup 4.68.5 · scripts/build-js.sh · source-sha256:39b4b5415f1b64ab1de27c478bd50e876c57c8e8c600d9a55e0a1fbfd95cda8d */
```
Rollup 옵션 · `build-js.mjs` 수정 0 — 모듈 사이에 Rollup 이 넣는 빈 줄 하나 = 통짜의 경계 빈 줄 하나. 실행 순서: import 순서 = 통짜 순서(코어 → 직원 → 시술실 → 원내) · 생성물 글자가 같으므로 실행 순서도 같다. `build-js.mjs --check` exit 0.

### 3. CSS 결과 — 같음(관문)

- 진입 `app.css` = 통짜 1–24줄(머리 주석 · `@import tailwind` 2 · `@config` · `@source` 2 · `@font-face`) — `@source "../static/day.js";` → `@source "../js/**/*.js";`(설정 `entryReplace` 로 씀 · 1단계 글꼴 줄은 dev 글자 그대로) + 빈 줄 + `@import "./<파일>.css";` 16줄(통짜 순서). 같은 폴더 · 하위 폴더 없음.
- 파일별 줄: tokens 234 · base 2,432 · kit 199 · login 192 · res-board 1,093 · customer-chart 2,806 · res-detail 866 · res-book 476 · res-display-link 123 · questionnaire 614 · res-request 714 · agency 1,150 · customer-chart-catalog 255 · staff-settings 445 · room-settings 395 · hospital-board 363.
- 조사 §3-1 과 다른 경계 1곳: **staff-settings 시작을 11219(접두어가 바뀌는 자리) 대신 11193 주석 「Staff settings use the customer directory and the shared compact dialog.」로** — 글자로 다시 찾을 수 있는 기준이 주석이라서. 그 사이 26줄(설정 화면 셸 `.day-app:has(...settings)` · `.day-main[data-day-menu="settings"]` 2 · `.day-combo--ss/--s` 트리거)이 조사 후보의 「고객 차트 2」 대신 staff-settings.css 로 간다(순서는 같음).
- 고객 차트는 떨어진 두 덩어리라 **두 파일**(`customer-chart.css` = 4177–6987 · `customer-chart-catalog.css` = 10937–11192). 한 파일로 합치면 규칙 순서(= 우선순위)가 바뀐다 → 합치지 않음. 경계 = 선택자 표시 `.cc-list`(예약 현황 머리 뒤 첫 `.cc-list` 규칙) · `.cc-catalog-tools`(에이전시 머리 뒤).
- **구조 대조**(`node scripts/frontend/split/compare-css.mjs <기준선 day.css> backend/day/static/day.css`):
  ```
  entries 2240 → 2240 · rules 2182 → 2182 · declarations 7426 → 7426 · different 0
  ```
  글자 diff 는 787줄(+224 −563) — 가져온 파일의 여러 줄 선택자를 Tailwind 가 한 줄로 합친 것 + 지문 줄(조사 §3-2 와 같은 모양).
- `build.mjs` 지문 = `styles/*.css` 전부(점 파일 제외 · 이름 순 · `이름\0내용\0` sha256) · 배너 `원본: day/styles/*.css`. `build.mjs --check` exit 0. `test_web_rules.py` CSS 지문 시험이 같은 계산으로 대조(통과).
- Stylelint · Prettier 대상 = `backend/day/styles/*.css` 전부 — `npm run lint` exit 0 · `format:check` 「All matched files use Prettier code style!」.

고친 시험(app.css 글자를 읽던 12자리 · 뜻 그대로 — 「styles 폴더의 원본 CSS 전체(진입 + `@import` 순서)」를 읽게):

| 파일:줄(고친 뒤) | 전 → 후 |
|---|---|
| `test_board_feedback.py:159` | `(…/"../styles/app.css").read_text()` → `styles_source()` |
| `test_board_feedback.py:553` | `Path(…"/../styles/app.css").read_text(…)` → `styles_source()` |
| `test_board_feedback.py:583-585` | `for name in ("styles/app.css", "static/day.css")` 경로 읽기 → `for text in (styles_source(), built)`(built = day.css) |
| `test_board_page_board_controller.py:127 · 143` | → `styles_source()` (2) |
| `test_board_page_rendering.py:420 · 512 · 532 · 592` | → `styles_source()` (4) · 안 쓰게 된 `Path` import 지움 |
| `test_board_room_view_page.py:243 · 383` | `" ".join((…app.css).read_text().split())` → `" ".join(styles_source().split())` (2) |
| `test_reservation_bugfix_screen.py:260` | `(DAY/"styles"/"app.css").read_text(…)` → `styles_source()` |
| `board_page_fixtures.py:45-51` | 새 `styles_source()` |
| `test_web_rules.py:87-95` | app.css 한 파일 sha256 → `*.css` 전부(build.mjs 와 같은 계산) |
| `test_web_rules.py:6` docstring | 토큰 위치 `app.css` → `tokens.css` |

`test_static_assets.py:123`(글꼴 url 판)은 `@font-face` 가 진입에 남아 그대로 통과 — 고치지 않음.

### 4. 다시 돌리기 시연 — 같음(관문)

scratchpad 사본(`…/scratchpad/demo` — 이 브랜치 상태를 복사 · 새 git · node_modules 는 심볼릭 링크)에서. 가짜 통짜는 plumbing 으로 커밋만 만들고 ref 를 붙였다(작업 트리 안 건드림).

**(가) `origin/dev`** — 실제 `origin/dev` 를 fetch(= `c8100058` · 그 사이 dev 안 바뀜). 사본의 `origin/dev` 블롭 = 실제 블롭(`f9460300c69b` · `24f263580fef`). `scripts/split-front.sh origin/dev` → JS 13591 = 13588 + 3 · CSS 12397 = 12381 + 16 · 둘 다 `outputs unchanged` · 빌드 뒤 `git status` 변경 0 → **같음**.

**(나)① 기존 구획 안 새 함수 · 리스너**(코어 「토스트」 구획 끝에 함수 + 리스너 5줄 · 시술실 관리 꼬리 안 리스너 1줄) → exit 0 · `written: ~ core.js · ~ room-settings.js` · 각자 제 모듈의 그 자리에 들어감(diff: `core.js @@ -2291,2 +2291,7` · `room-settings.js @@ -1046,2 +1046,3`) · 생성물 = 그 통짜를 한 파일로 묶은 것과 지문 줄 빼고 같음(`true`).

**(나)② 파일 끝에 새 머리 + 새 구획** → exit 1 · 아무것도 안 씀:
```
split-front: stopped — 1 problem(s); nothing was written
  new top-level header at day.js:13593: "새 화면 — 데모 구획(머리가 설정에 없음)" — add {"match": "새 화면 — 데모 구획(머리가 설정에 없음)", "module": "<name>.js"} to js.top in split.config.json
```
설정에 `{"match": "새 화면 — 데모 구획", "module": "demo-screen.js"}` + `js.order` 끝에 더해 `--config` 로 다시 → exit 0 · `+ demo-screen.js · ~ index.js` · `index.js` 끝에 `import "./demo-screen.js";`.

**(나)③ app.css 새 규칙** — ⓐ 기존 접두어 `.day-hb-demo-row`(원내 현황 끝) → exit 0 · `written: ~ hospital-board.css`(끝에 3줄). ⓑ 새 접두어 `.day-demo-x` 를 더하면 → exit 1:
```
split-front: stopped — 1 problem(s); nothing was written
  app.css:12401: rule ".day-demo-x" has prefix day-demo which is not listed for hospital-board.css — add "day-demo" to css.prefixes["hospital-board.css"], or add a marker that starts a file for it
```

### 5. 시험 · 검사 — 같음

| 무엇 | 결과 |
|---|---|
| JS 시험 전체 1회(`node --test --test-concurrency=2 tests/*.test.mjs`) | **259/259**(2단계 249 + 새 10) |
| 파이썬 `PYTHONPATH=. uv run pytest -q -p no:xdist -m "not infra" backend/tests/architecture backend/tests/deploy` + `day.js`·`app.css`·`day.css`·`styles_source` 를 읽는 `backend/tests/day` 시험 23파일 | **818 passed**, 11 deselected(infra) |
| 문서 수정 뒤 다시: architecture + 문서를 읽는 devtools 시험 5(`test_verification_sync` 포함) + board 2 | **525 passed**, 8 deselected |
| `build.mjs --check` · `build-js.mjs --check` | exit 0 · exit 0 |
| `npm run lint`(eslint 원본 · split · stylelint 나뉜 CSS) · `format:check` | exit 0 · 통과 |
| ruff check · ruff format --check(`tests/architecture` · `tests/day/web`) · mypy(바꾼 7파일 · 루트 설정) | 통과 · `Success: no issues found in 7 source files` |
| shellcheck `scripts/split-front.sh` | 통과 |
| `scripts/port-js-edits.sh --dry-run`(이 트리) | `day.js matches the source build; nothing to port` |
| 인라인 스크립트 `grep -rln "<script>" backend/day/templates` · 템플릿 diff | 0 · 0 |
| 손 CSS | 나뉜 CSS · `day.css` 는 스크립트 · 빌드로만(`split-front.sh c8100058 --check` = unchanged · `build.mjs --check` 통과) |

돌리지 않음(브리프): `npm run check`/`test` · `scripts/check.sh` · `scripts/test.sh` · 전체 pytest — 코디 몫. 화면 TestClient 새 시험: 화면을 바꾸지 않아 없음 — 기존 화면 시험(818 안)으로 대신.

### 6. 문서 — 같음

- `AGENTS.md`: 폴더 표 `js/`(진입 index.js(import 만) · core.js · 화면별 모듈) · `styles/`(app.css(진입 · @import) · <화면·구획>.css) · `scripts/frontend`(통짜 → 모듈 옮기기(split/)). 「웹 화면」: 진입 = 실행 순서대로 import 만 · 새 모듈은 import 한 줄(줄 순서 = 실행 순서) · **CSS 원본은 여러 파일 · 새 화면 CSS 는 새 파일 + 진입에 `@import` 한 줄 · 하위 폴더 금지 · `@import` 순서 = 우선순위** · 생성물 전 브랜치 명령을 `index.js` → `core.js` + `git apply --reject`(꼬리 덩어리는 `.rej` → 그 모듈로 손으로) — 시연: 코어 덩어리 적용 · 시술실 덩어리 `core.js.rej`(확인함).
- `README.md` 「웹 자산」: 같은 내용(JS 진입 · CSS 여러 파일 · 3-way 명령).
- `medikit-htmx-design-guide.md`: JS 진입 import 만 · CSS 원본 진입 + 나뉜 파일 · 새 파일 + `@import` · 하위 폴더 금지 · 순서.
- `quality-gates.md`: CSS 지문 = `styles/*.css` 전부 · Stylelint · Prettier 대상.
- `scripts/frontend/README.md`: `split-front.sh` 사용법 · 배정 기준 · 멈춤 · 결정성 · `--check` · 손으로 고치지 않음 · **모듈 나누기 PR 이 dev 에 들어가면 쓸 일 없음** · `compare-css.mjs`.

## 설정 파일의 모양(`scripts/frontend/split/split.config.json` — 머리 → 모듈 표 전체)

**JS 최상위 머리(`js.top`) → 모듈** (순서 `js.order` = core.js → staff-settings.js → room-settings.js → hospital-board.js)

| match(머리 제목 앞부분) | 모듈 |
|---|---|
| `DAY 화면 동작` | `core.js` |
| `Staff settings share` | `staff-settings.js` |
| `설정 「시술실 관리」` | `room-settings.js` |
| `원내 현황(DAY-SPEC-011` | `hospital-board.js` |

**JS IIFE 안 머리(`js.inner` · `// ──`) → 모듈** — 이번 판은 IIFE 를 가르지 않아 모두 그 IIFE 의 모듈

| match | 모듈 |
|---|---|
| `G3 툴팁` | `core.js` |
| `G16 팝오버` | `core.js` |
| `G11 전체 선택` | `core.js` |
| `G13 실시간 경과` | `core.js` |
| `G2 탭` | `core.js` |
| `움직임(FLIP)` | `core.js` |
| `G9 끌어서 순서` | `core.js` |
| `의사 호출 창` | `core.js` |
| `판 다시 받기` | `core.js` |
| `카드 고르기` | `core.js` |
| `찾기(시술 완료 탭` | `core.js` |
| `차트 탭 저장` | `core.js` |
| `쓰기 반영 대기` | `core.js` |
| `입력 지우기 X` | `core.js` |
| `토스트` | `core.js` |
| `예약 현황` | `core.js` |
| `예약 상세 · 등록 창` | `core.js` |
| `연락처 번호 칸` | `core.js` |
| `예약 요청 스레드` | `core.js` |
| `시안 v9 대조 보강` | `core.js` |
| `예약 상세 2 ~ 4판` | `core.js` |
| `조각이 들어올 때` | `core.js` |
| `G10 메모` | `core.js` |
| `웹 원장 호출 OS 알림` | `core.js` |
| `Customer chart` | `core.js` |
| `고객 문진 웹` | `core.js` |
| `에이전시 요청 페이지` | `core.js` |
| `예약 상세 띄우기 진행` | `core.js` |
| `도면 끌기` | `room-settings.js` |
| `누르기 — 고르기` | `room-settings.js` |
| `순서 끌기` | `room-settings.js` |

**CSS 표시(`css.markers`, 파일 순서) → 파일**

| 종류 | match | 파일 | 그 파일 접두어 수 |
|---|---|---|---|
| header | `DAY 토큰` | `tokens.css` | 1 |
| header | `바탕` | `base.css` | 58 |
| header | `G1 CRM 셸` | `base.css` | 58 |
| header | `버튼 확장` | `base.css` | 58 |
| header | `입력 확장` | `base.css` | 58 |
| header | `G11 체크박스 혼합` | `base.css` | 58 |
| header | `G2 탭 · 세그먼트` | `base.css` | 58 |
| header | `G3 툴팁` | `base.css` | 58 |
| header | `G16 팝오버` | `base.css` | 58 |
| header | `G4 아코디언` | `base.css` | 58 |
| header | `토스트` | `base.css` | 58 |
| header | `G5 밀집 카드` | `base.css` | 58 |
| header | `G6 사각 상태 배지` | `base.css` | 58 |
| header | `G9 끌어서 순서` | `base.css` | 58 |
| header | `G10 접히는 메모` | `base.css` | 58 |
| header | `G12 시술 줄` | `base.css` | 58 |
| header | `G13 실시간 경과` | `base.css` | 58 |
| header | `G14 하단 액션 바` | `base.css` | 58 |
| header | `G17 의사 아바타` | `base.css` | 58 |
| header | `빈 상태` | `base.css` | 58 |
| header | `모달 확장` | `base.css` | 58 |
| header | `견본 페이지(dev)` | `kit.css` | 3 |
| header | `로그인 (DAY-SPEC-001` | `login.css` | 2 |
| header | `예약 현황(DAY-SPEC-006` | `res-board.css` | 5 |
| selector | `.cc-list` | `customer-chart.css` | 6 |
| header | `예약 상세 모달` | `res-detail.css` | 2 |
| header | `예약 등록 / 변경 창` | `res-book.css` | 1 |
| header | `예약 상세 띄우기 진행` | `res-display-link.css` | 1 |
| header | `고객 문진 웹` | `questionnaire.css` | 3 |
| header | `예약 요청 스레드` | `res-request.css` | 2 |
| header | `에이전시 요청 페이지` | `agency.css` | 1 |
| selector | `.cc-catalog-tools` | `customer-chart-catalog.css` | 2 |
| comment | `Staff settings use the customer directory` | `staff-settings.css` | 5 |
| header | `설정 「시술실 관리」` | `room-settings.css` | 5 |
| header | `원내 현황(DAY-SPEC-011` | `hospital-board.css` | 6 |

`css.entryReplace`: `@source "../static/day.js";` → `@source "../js/**/*.js";`

**CSS 파일별 접두어(`css.prefixes`)**

- `tokens.css`: (element)
- `base.css`: (element) · day-acc · day-actionbar · day-app · day-avatar · day-badge · day-board · day-btn · day-call · day-card · day-chart · day-combo · day-confirm · day-content · day-cust · day-date · day-divider · day-dots · day-elapsed · day-empty · day-grip · day-header · day-hospital · day-ic · day-icon · day-inbox · day-input · day-line · day-linkrow · day-main · day-mark · day-memo · day-menu · day-modal · day-opt · day-page · day-payment · day-photos · day-pick · day-pop · day-proc · day-rail · day-room · day-roompick · day-search · day-seg · day-selall · day-stage · day-tab · day-tabs · day-textarea · day-time · day-tip · day-toast · day-toasts · day-vital · is · ms
- `kit.css`: day-kit · day-sw · htmx
- `login.css`: day-legal · day-login
- `res-board.css`: (element) · day-btn · day-ic · day-page · day-res
- `customer-chart.css`: (element) · cc · day-content · day-res · day-tabs · day-textarea
- `res-detail.css`: day-confirm · day-res
- `res-book.css`: day-res
- `res-display-link.css`: day-res
- `questionnaire.css`: (element) · day-combo · day-q
- `res-request.css`: day-res · day-rq
- `agency.css`: day-ag
- `customer-chart-catalog.css`: (element) · cc
- `staff-settings.css`: day-app · day-combo · day-main · day-settings · is
- `room-settings.css`: day-card · day-combo · day-rs · day-seg · day-switch
- `hospital-board.css`: day-board · day-card · day-hb · day-pick · day-res · is

## 4단계(코어 쪼개기)에서 스크립트에 더해야 할 변환 — 본 것

1. **IIFE 안 구획 → 모듈**: 지금 `js.inner` 가 모두 `core.js`. 모듈을 바꾸면 「IIFE 안을 가르는 것은 아직 안 된다」로 멈추게 해 두었다 → 이 검사를 풀고, IIFE 몸의 최상위 문장 단위로 구획을 모듈에 나누는 변환(머리 문서 주석 · `"use strict"` · 가드의 자리)을 더한다. S00 · S26 · S27 처럼 머리 제목과 내용이 어긋나는 구획(조사 §1-1)은 「이름 예외」(선언 이름 → 모듈)를 설정에 더해야 한다.
2. **이름 주고받기**: 모듈 경계를 건너는 이름(module-map `edges`)에 `export`/`import` 를 붙이는 변환 · 교차 대입 `let` 17개의 setter(plan §1 #7).
3. **가드**: `if (document.documentElement.hasAttribute("data-day-mounted")) return;` 는 ES 모듈 최상위에 둘 수 없다(재 보기에서 주석으로 바꿔 재야 했음).
4. **생성물 글자를 지키는 길 — 재 보기만 함**(scratchpad · 바꾼 것 커밋 안 함): `core.js` 의 IIFE 머리 · 꼬리 줄을 빼고 몸 전체를 2칸 내어쓴 뒤(몸 줄 중 2칸으로 시작하지 않는 비어 있지 않은 줄 **0**) Rollup `output.indent: "  "` 로 빌드(`indent: true` 와 결과 같음)해 지금 생성물과 줄 대조:
   - 코어 몸 11,848줄은 **같다**. 다른 곳: ① 머리 문서 주석 62줄이 2칸 들여써짐(모듈 맨 앞 주석도 래퍼 안으로 들여씀) ② IIFE 머리 · 꼬리 2줄이 빠짐 ③ 가드 줄 ④ **템플릿 문자열 안 `${…}` 식 한 곳(지금 2877–2881 · 5줄)** — Rollup(magic-string)이 템플릿 리터럴 범위 안은 들여쓰지 않아 내어쓴 2칸이 돌아오지 않는다.
   - **꼬리 3개는 전부 2칸 밀린다**(IIFE 껍데기를 둔 채면 1,670줄 · 지금은 `indent:false` 라 0칸) — 같게 하려면 꼬리도 껍데기를 벗기고 내어써야 한다.
   - 결론: 「코어 내어쓰기 + `indent: "  "`」는 코어 몸은 글자까지 같게 만들 수 있지만, 머리 주석 · 템플릿 문자열 식 5줄 · 꼬리 전부는 그대로는 안 맞는다. 생성물 글자를 완전히 지키려면 (가) 꼬리도 같은 변환을 하고 (나) 템플릿 안 줄은 내어쓰지 않는 변환(파서로 템플릿 범위를 빼고 내어쓰기)과 (다) 머리 주석은 따로 두는 처리가 필요하다. 파이썬 들여쓰기 정규식 시험(`test_day_status_fix1_screen.py` 등)은 생성물 글자를 보므로 이 길이 맞으면 손댈 일이 없다.
5. **이름 겹침(재 보기만)**: 코어 최상위 이름 442 · 꼬리 IIFE 몸 최상위 이름 직원 19 · 시술실 94 · 원내 38.
   - 코어 ∩ 시술실 관리 = **`drag`** 1 · 직원 설정 ∩ 시술실 관리 = **`leaveAction`** 1 · 그 밖 0.
   - 꼬리를 IIFE 그대로 두면 겹침이 문제되지 않는다(스코프가 따로). 꼬리 껍데기를 벗겨 한 묶음 스코프로 올리면 Rollup 이 `drag$1` · `leaveAction$1` 로 이름을 바꿔 생성물 글자가 달라진다 → 그때는 꼬리 쪽 이름을 원본에서 바꾸거나(동작 불변 · 손 커밋) 꼬리는 IIFE 로 둔다.

## 못 한 것 · pending

- `npm run check`/`test` · `scripts/check.sh` · `scripts/test.sh` · 전체 pytest — 브리프대로 코디 몫. 구성 단계는 각각 돌려 통과(위 표).
- 브라우저 실행(로컬 스택) — 금지 범위. 생성물 JS 는 글자까지 같고 CSS 는 구조 대조 0 이라 화면 동작 차이 근거 없음.
- `verification_*` 돌연변이 검증 실제 실행 — 로컬 스택 필요. 생성물 글자(들여쓰기 포함)가 2단계와 같아 그 파일 · 영수증은 손대지 않음(`test_verification_sync.py` 통과).

## 발견(고치지 않음 · 한 줄씩)

1. 진입 `app.css` 머리 주석(dev 글자)이 「새 색 · 치수는 아래 `:root` 토큰 블록에만」 · 「static/day.css(이 파일)」이라고 쓰는데 토큰은 이제 `tokens.css` 에 있다. 나뉜 파일은 손으로 못 고치므로 dev 쪽 문장을 고치거나 설정 `entryReplace` 로 바꿔 써야 한다 — 문구라 결정 필요.
2. CSS 접두어 검사는 「그 파일 목록」 기준이라, dev 가 **파일 끝**(원내 현황 뒤)에 원내 현황 목록에 있는 접두어(`day-res` · `day-card` · `day-board` · `day-pick` · `is`)의 새 규칙을 머리 없이 붙이면 `hospital-board.css` 로 조용히 들어간다(규칙 순서는 같으므로 동작은 같음). JS 도 머리 없는 최상위 문장은 앞 구획(원내 현황)을 따라간다(정한 규칙).
3. 생성물 전 브랜치 명령(AGENTS · README)은 지금 모양(`core.js` = 옛 day.js 1–11916 글자 · 줄 번호 같음)에서만 깔끔하다. 4 · 5단계에서 코어가 나뉘면 다시 정해야 한다(2단계 「발견 2」와 같은 줄기).
4. `staff-settings.css` 앞 26줄 중 `.day-combo--ss/--s`(예약 상세 고객 정보 수정 칸 콤보 · 「고침 7 F3」)는 내용상 공용 부품이다 — 통짜에서 그 자리에 있었기 때문(순서 유지). 옮기려면 dev 에서 자리를 옮겨야 한다.
5. Tailwind 가 `backend/day` 전체를 자동으로 훑는 것(2단계 발견 1)은 그대로 — `@source` 를 바꿔 쓴 것은 뜻만 분명히 한 것.
6. `port-generated-edits.mjs` 는 4모듈 트리에서도 동작(사본에서 생성물에 코어 2줄 · 시술실 1줄을 넣고 돌림 → `day.js:after 2294 → core.js:before 2292` · `day.js:after 13279 → room-settings.js:before 1047` · `2 hunk(s) ported`). 고칠 것 없음.
7. `split.config.json` 은 Prettier 대상에 넣지 않았다(손으로 고칠 설정 · 2칸 JSON).

## 뒤 단계에서 다시 고칠 문장(3단계 시점에만 맞는 말)

| 파일 | 문장 | 왜 |
|---|---|---|
| `AGENTS.md` 「웹 화면」 · `README.md` 「웹 자산」 | 생성물 전 브랜치 → `core.js` + `git apply --reject` · 「줄 번호도 같다」 | 4 · 5단계에서 코어가 나뉘면 틀린다 |
| `AGENTS.md` 폴더 표 | `js/ … 진입 index.js(import 만) · core.js · 화면별 모듈` | 가드를 진입에 두면(plan §1 #9) 「import 만」이 바뀐다 |
| `split-front.mjs` 의 「IIFE 안을 가르지 않음」 검사 · README 「모듈 나누기 PR」 | 4단계 변환 | 위 「4단계 변환」 |
| `scripts/frontend/README.md` | `split-front.sh` 항목 | 마지막 PR 뒤 지운다 |

---

## 추가 지시 02 반영 (검수 F1 · W1~W8 · 안 머리 순서)

상태: done · 커밋 없음(워크트리 변경만). 모듈 · 나뉜 CSS 는 손으로 안 고침 — 스크립트 · 설정을 고쳐 `scripts/split-front.sh c8100058` 로 다시 냄(이번에 바뀐 출력은 진입 `app.css` 머리 주석 2줄뿐 · W5).

| # | 파일:줄 | 고친 것 | 시험 · 확인 |
|---|---|---|---|
| F1-1 | `split/split-front.mjs:222-240` | 최상위 문장은 모두 「머리 달린 IIFE」 — IIFE 가 아니면 `day.js:<줄>-<줄>: top-level <종류 이름> is not an IIFE — …(Rollup may rename them silently)…`, 머리가 없으면 `… has no header comment …` 로 멈춤(무엇이 · 몇 줄에). 「머리 없는 문장은 앞 구획을 따라간다」(옛 167-169) 삭제 | 시험 「headerless top-level declaration shared across IIFEs …」: 검수 재현 입력(직원 IIFE 뒤 최상위 `function daySharedHelper` + 다음 꼬리 IIFE 에서 호출) → 2건으로 멈춤. 「new header …」 시험: 맨 앞 `const early` · 끝에 머리 없는 새 IIFE → 멈춤(W1 JS 쪽) |
| F1-2 | 새 `split/compare-js.mjs` · `scripts/split-front.sh:30` | 빌드 뒤 생성 `day.js` = `[배너, "(function () {", "", …통짜…, "", "})();"]` 인지 대조(공백만 있는 줄 = 빈 줄) · 다르면 exit 1 + 첫 자리(통짜 줄 · 두 글자) | 같은 시험에서 검사를 거치지 않은 옛 배정으로 모듈을 손으로 만들어 빌드 → 생성물에 `function daySharedHelper$1()` · `compareBundle` = false · 첫 자리 글자에 `daySharedHelper$1`. 정상 경로는 `compareBundle(JS, bundle) = true`(「bundle … equals …」 시험) |
| W1 | `split-front.mjs:242-300`(JS 구획 셈) · `:535-560`(CSS 선택자 목록) · `:620-675` `countsOf` · `countChanges` · `:760-775` · 새 `split/split.counts.json` | 수 기록: JS = 구획(`<모듈>§top:<match>` · `<모듈>§inner:<match>` 35개)별 IIFE 몸 최상위 문장 수 + 선언 이름, CSS = 파일 16개별 규칙 수 + 선택자. `--write-counts` 로만 씀. 다시 돌릴 때 수가 달라진 구획 · 파일을 `check — …` 목록으로(실패 아님) — 늘어난 · 줄어든 이름 · 선택자까지 | 시험 「count record …」: 같으면 0건 · 코어 구획에 `function gamma` + CSS 끝 `.day-settings-tail` → `js core.js§inner:베타 구획: statements 1 → 2 (+ gamma)` · `css staff.css: rules 1 → 2 (+ .day-settings-tail)` |
| W2 | `scripts/split-front.sh:24-31` | 그 ref 의 `day.css`(통짜 빌드)도 꺼내 빌드 뒤 `compare-css.mjs` 자동 실행 · 다르면 exit 1(`set -e`). `--check` 는 쓰지도 빌드하지도 않고 관문만 | `scripts/split-front.sh c8100058` → `generated day.js = wrapper + monolith (13591 lines)` · `entries 9706 → 9706 · rules 2182 → 2182 · declarations 7426 → 7426 · different 0` |
| W3 | `split/compare-css.mjs:10-57` | 따옴표 밖에서만 공백 묶음(문자열 · 속성 선택자 값 · `url("…")` 글자 그대로) · 항목 = (종류, 문맥, 글자)를 원본 순서대로 — 선언 · 중첩 규칙 · at-rule 이 섞인 순서 유지 | 「compare-css …」 시험: 검수 표의 「같다고 함」 3줄(`content:"a  b"` · `url("x  y.png")` · `[data-x="a > b"]`) + 중첩/선언 섞인 순서 → 모두 「다름」, 따옴표 밖 공백만 다르면 「같음」. 실제 관문은 그대로 0(항목 수가 9,706 으로 늘어난 것은 선언도 한 항목씩 세서) |
| W4 | `backend/tests/architecture/test_web_rules.py:100-119` | `test_CSS_원본_파일은_모두_진입이_한_번씩_가져온다` — 진입 밖 `styles/*.css` 집합 == 진입의 `@import "./<이름>.css";` 집합 · 각 1번 · 그 밖 모양(작은따옴표 · `./` 없음)의 로컬 import 금지 | 통과. `styles/zz-probe.css` 를 만들면 실패(확인 뒤 지움) |
| W5 | `split.config.json` `css.entryReplace` 2줄 · `AGENTS.md` 「웹 화면」 CSS 항목 · `README.md` 「웹 자산」 · `medikit-htmx-design-guide.md` CSS 줄 · `scripts/frontend/README.md` | 진입 머리 주석: 「static/day.css(이 파일)」 → 「static/day.css(이 진입 + 아래 @import 파일)」 · 「새 색 · 치수는 아래 `:root` 토큰 블록에만」 → 「tokens.css 의 토큰 블록에만」. 문서: 새 화면 CSS 의 `@import` 는 **목록 맨 끝에 한 줄**(앞에 넣으면 우선순위가 바뀐다) · 진입이 안 가져온 파일은 시험이 잡는다 | 진입 `app.css` 1-11줄 확인 · `compare-css` 0(주석이라 생성물 같음) |
| W6 | `split-front.mjs:66-82` `titleOfLines` · `:85-114` `validateConfig` · JS 최상위 `:247` · 안 머리 `:283-287` · CSS `commentText` | 제목 = 주석의 첫 비어 있지 않은 글자 줄(`/*` 만 · `─` 만 있는 줄 건너뜀). 글자가 전혀 없으면 「has no text — give the comment a title line」. 설정의 빈 `match` · 빈 표시 · 빈 `module`/`file` 은 읽을 때 거부 | 「headers: …」 시험: `/*\n * 꼬리 하나 — 직원\n */` → 제대로 배정 · `/* ───── */` → no text · `match: ""` · 공백 header → 거부 |
| W7 | `split-front.mjs:466-469` · `split.config.json` | 선택자 표시 = 선택자 전체 일치(공백 묶음만 무시). 설정 `.cc-catalog-tools` → `.cc-catalog-tools, .cc-catalog-head, .cc-catalog-foot, .cc-catalog-kinds` | 「selector marker matches the whole selector」 시험: `.cc-listing` 은 표시가 아님 · 두 줄 선택자는 전체를 적어야 맞음 |
| W8 | `split-front.mjs:676-712` `writeOutputs({previous})` · `:735-760` · 새 `split/outputs.json` | 지우는 대상 = 이전 실행이 쓴 출력 목록(`outputs.json` · 출력 폴더별)에 있고 이번 출력에 없는 것만. 목록에 없는 파일은 `left alone: <이름> (not written by split-front before …)` 로 알리고 남김. `--check` 는 목록을 안 씀 | 「only outputs of the previous run are removed」 시험: `stale.css`(이전 목록) 지움 · `hand.css` 남기고 unknown · `build.mjs` 그대로 |
| 안 머리 순서 | `split-front.mjs:318-327` | `js.inner` 순서 ≠ 통짜 순서면 `section header order differs from js.inner at position N: day.js has "…", js.inner has "…"` 로 멈춤 | 「new header …」 시험에서 두 항목 자리 바꿈 → 멈춤 |

### 다시 돌린 결과(`scripts/split-front.sh c8100058`)

- 첫 실행은 `--write-counts`(수 기록 생성 · `outputs.json` 생성): `css: written: ~ app.css`(머리 주석 2줄) · JS `outputs unchanged` · 관문 둘 통과.
- 다시 실행: JS · CSS `outputs unchanged` · check 목록 0 · 관문 둘 통과 · 출력 + 생성물 + json 의 해시 · `git status` 같음(결정적). `--check` exit 0.
- 생성물 `static/day.js` vs 2단계 커밋(`git diff HEAD -- backend/day/static/day.js`) = **지문 줄 1줄만**(`5a571334…` → `39b4b541…` — JS 원본 글자 그대로라 지문도 앞 보고와 같음).
- `compare-css`(그 ref 의 `day.css` vs 지금): `rules 2182 → 2182 · declarations 7426 → 7426 · different 0`.

### 시험 · 검사

| 무엇 | 결과 |
|---|---|
| `tests/split-front.test.mjs` | **14/14**(10 → 14: F1 재현 · 제목/빈 match · 선택자 완전 일치 · 수 기록. 기존 시험은 새 동작에 맞게 단언 수정) |
| JS 전체 1회(`--test-concurrency=2`) | **263/263**(259 + 새 4) |
| 파이썬 architecture · deploy · `test_verification_sync` · day.js/app.css/day.css 읽는 23파일 | **835 passed**, 11 deselected |
| `npm run lint` · `format:check` · shellcheck · ruff · mypy(`test_web_rules.py`) | 통과 |

### 「뒤 단계에서 다시 고칠 문장」 표에 더함(W5 — 범위 밖이라 안 고침 · 코디 결정)

| 파일:줄 | 문장 | 왜 |
|---|---|---|
| `backend/day/templates/ui.html:1` | 「값은 styles/app.css 토큰」 | 토큰은 이제 `tokens.css` |
| `backend/day/templates/partials/kit_page.html:19` | 화면 글자 「styles/app.css `html[data-product="crm"]`」 | 같음(화면에 보이는 글자 — 문구 결정 필요) |
| `app/lib/ui/theme.dart:1` | `styles/app.css` 언급 | 같음 |
| `app/lib/ui/reservation_table.dart:14 · 37 · 50` | `styles/app.css` 규칙 언급 | 규칙은 이제 `res-*.css` |
| `scripts/frontend/split/split-front.mjs` 「IIFE 만 · IIFE 안은 가르지 않음」 검사 | 4단계에서 IIFE 를 벗기면 「벗길 IIFE 목록 = 설정」으로 바꾼다(검수 §6-4) |

### 발견(새로)

1. 수 기록 `split.counts.json` 은 99KB(선언 이름 · 선택자 전부) — 설정과 따로 둔 것은 손으로 고치는 설정에 기계가 쓰는 큰 목록을 섞지 않기 위해서(지시의 「설정에 적어 둔다」를 「설정 옆 기록 파일」로 해석 · `--write-counts` 로만 갱신). 둘 다 Prettier 대상 밖.
2. `compare-css` 항목 수가 2,240 → 9,706 으로 바뀐 것은 선언을 따로 세서다(규칙 2,182 · 선언 7,426 은 그대로).
3. 검수 §6 의 4단계 의견(가드를 `intro` 로 두면 `"use strict"` 가 꺼짐 · 겹치는 이름은 앞 모듈이 `$1`)은 4단계 전제로 넘긴다 — 이번 범위에서 고친 것 없음.
