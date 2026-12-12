# 리뷰 리포트 — day-front-refactor 3단계 / code (2026-12-11)

검수 대상: 워크트리 `day-front-refactor` 미커밋 변경(base `016a1574`). 파일 수정 0 — 실험은 전부 scratchpad 사본
(`/private/tmp/claude-501/-Users-kknaks-orca-workspaces-CENTURION-DAY-day-front-refactor/adf04352-1890-4627-ac81-d643d318feef/scratchpad/r` — 스크립트 · 원본 복사본 · `node_modules` 심볼릭 링크).
돌린 것: `node --test --test-concurrency=2 tests/split-front.test.mjs` 1회(10/10) · 사본에서 `split-front.mjs --check`(통짜 `c8100058` → `outputs unchanged` JS · CSS) · 시나리오 하네스 · `compare-css` 작은 입력 · tail 엄격 모드 AST 검사 · Rollup 4단계 모양 1회.

## 판정: FAIL (고칠 것은 작다 — 스크립트에 검사 1~2개)

FAIL 사유는 하나: 브리프 정의 「조용히 틀리는 경로가 실제로 재현됨」(F1). 계약 1~6 자체는 지켜졌고(아래 §1), CSS 쪽은 구조상 줄 빠짐 · 순서 바뀜이 날 수 없다.

## FAIL

**F1. 꼬리 IIFE 사이 · 파일 끝에 머리 없이 붙인 최상위 선언을 다른 IIFE 가 쓰면, 나뉜 뒤 빌드에서 이름이 바뀌어 실행 때 `ReferenceError` — 나누기 exit 0 · 빌드 경고 0**
- 자리: `scripts/frontend/split/split-front.mjs:167-169`(머리 없는 최상위 문장 → 앞 구획의 모듈) + 모듈 범위(ES 모듈은 각자 스코프)
- 재현(사본): 통짜 12229줄(직원 설정 IIFE 끝) 뒤에 `function daySharedHelper() { return 42; }`, 원내 현황 IIFE 안에서 `daySharedHelper()` 호출.
  통짜(classic script)에서는 최상위 함수가 전역이라 동작한다. `splitJs` → OK(`staff-settings.js` 314줄) → `buildDayJs`(경고 0) 결과:
  ```
  bundle: function daySharedHelper$1() { return 42; }
  bundle: const HB = "#hospital-board-main"; window.__x = daySharedHelper();
  ```
  Rollup 이 `hospital-board.js` 의 미해결 이름(전역으로 봄)을 지키려고 선언 쪽을 `$1` 로 바꾼다 → 원내 현황이 깨진다. 생성물 ≠ 통짜인데 아무것도 멈추지 않는다.
- 같은 뿌리: 최상위 `var`/`function`/`let` 은 통짜에서 `window` 전역이지만 래퍼 안에서는 아니다(2단계부터의 성질 · 지금 통짜에는 그런 문장이 0 — 최상위 문장 4개 = 전부 머리 달린 IIFE).
- 고칠 방향(둘 중 하나면 충분 · 둘 다 값쌈):
  1. `splitJs` 에서 **최상위 문장은 모두 「머리 달린 IIFE」여야 한다** — 아니면 멈춤(지금 통짜 4문장 모두 해당 → 오탐 0). 이것으로 F1 과 W1(끝에 머리 없이 붙인 새 IIFE)이 함께 잡힌다.
  2. `split-front.sh` 빌드 뒤 **생성물 = 래퍼 + 통짜 대조**: 지금 생성물은 `[배너, "(function () {", "", …통짜…, "", "})();"]` 모양이라 `day.js` 의 4번째 줄 ~ 끝에서 3번째 줄 = 입력 통짜(빈 줄만 다를 수 있음). 사본 하네스로 확인 — 정상 시나리오 7개 모두 `true`, F1 만 `false`. JS 「다시 이으면 같다」(`rejoin_equal`)는 모듈 글자만 보고 번들은 안 보므로 이것을 못 잡는다.

## WARN

**W1. 머리 없이 끝에 붙은 것이 조용히 원내 현황으로 감(워커 발견 2) — 지금은 동작 같음 · 4/5단계에서 위험**
- `split-front.mjs:167-169`(JS) · CSS 는 마지막 표시 뒤 전부 `hospital-board.css`(`:404-409`) — 재현: 시나리오 (b) 끝에 새 IIFE → `hospital-board.js` 313줄 · 번들 = 통짜(동작 같음). CSS `tail` `.day-res-tail-new` → `hospital-board.css`(접두어 `day-res` 가 허용 목록이라 통과). 새 접두어(`.day-zzz-tail`)는 멈춘다.
- 방향: JS 는 F1-1 로 해결. CSS 는 설정에 파일별 **규칙 수(또는 마지막 선택자)** 를 적어 두고 늘면 「확인하라」 목록(실패 아님)을 출력. 4단계에서 IIFE 껍데기를 벗기기 전에 반드시.

**W2. CSS 쪽 「다시 이으면 같다」 대조 · 생성물 대조가 스크립트에 없다 — 관문 `compare-css` 가 손으로만 돈다**
- `split-front.sh:22-26` 은 나눈 뒤 빌드만 한다. 마지막 날 `compare-css` 를 잊으면 CSS 관문이 없다.
- 구조상 CSS 는 줄 구간 자르기라 빠짐 · 순서 바뀜이 날 수 없음을 코드로 확인했다(`:404-417` 구간은 표시 순서 · `fillSeparators` 로 비지 않은 주인 없는 줄은 멈춤 · `@import` 는 구간 순서). 그래도 관문은 자동이어야 한다.
- 방향: `split-front.sh` 끝에 `node scripts/frontend/split/compare-css.mjs <(git show "$ref:backend/day/static/day.css") backend/day/static/day.css`(dev 의 `day.css` = 통짜 빌드 · dev 검사가 보증) + F1-2 의 JS 대조. 실패면 exit 1.

**W3. `compare-css` 의 정규화가 과한 자리 · 못 보는 자리**(`compare-css.mjs:11-12, 21-29`) — 작은 입력 1회씩:

| 입력 차이 | 결과 |
|---|---|
| 같은 선택자 규칙 둘 자리 바꿈 · 다른 `@media` · 선언 순서 · `!important` · `@layer a, b` 순서 · `@property` 값 · `@keyframes` 단계 · 값 대소문자 · `@layer` 블록 이동 | 잡음 |
| 문자열 안 공백 `content:"a  b"` vs `"a b"` · `url("x  y.png")` | **같다고 함**(`squash` 가 문자열 안 공백도 묶음) |
| 속성 선택자 값 `[data-x="a > b"]` vs `"a>b"` | **같다고 함**(`squashSelector` 가 따옴표 안 결합자 공백도 뗌) |
| 중첩 규칙과 선언의 섞인 순서 | **같다고 함**(선언을 먼저 모으고 중첩 규칙을 뒤에) |
| 값 안 주석 | 같다고 함(뜻 없음 — 정상) |

- 이번 변환(줄 자르기 + Tailwind 줄바꿈 정리)에서는 이 차이가 생길 길이 없어 결과 `different 0` 은 믿을 만하다. 방향: 따옴표 밖에서만 공백을 묶도록(문자열 토큰 보존) — 관문 도구로 남길 것이면.

**W4. 진입에 `@import` 안 한 CSS 파일(파일만 만들고 import 를 잊음)을 아무것도 안 잡는다**
- `build.mjs` 지문(`:51-58`)과 `test_web_rules.py:89-92` 는 폴더의 `*.css` **전부**를 보므로 지문은 맞고, Tailwind 는 그 파일을 안 읽어 스타일이 빠진 채 초록. `styles_source()`(`board_page_fixtures.py:45-51`)도 `@import` 한 것만 읽는다.
- `styles_source()` 정규식이 `^@import "\./…";$` 만 받아서 `@import './x.css';`(작은따옴표) · `@import "x.css";` 는 조용히 빠진다(부정 단언 `… not in css` 가 그 파일 내용을 못 봄). 지금 진입은 스크립트 출력이라 모양이 고정이지만 PR 뒤에는 사람이 고친다.
- 방향: `test_web_rules.py` 에 「`styles/*.css` 중 `app.css` 밖의 파일 집합 == 진입이 `@import "./…"` 하는 집합(각 1번)」 시험 하나. `styles_source()` 는 그 시험이 모양을 지키면 그대로 둬도 된다.

**W5. 문서 — PR 뒤 틀린 말이 되는데 「뒤 단계에서 다시 고칠 문장」 표에 없는 것**
- `backend/day/templates/ui.html:1` 「값은 styles/app.css 토큰」 · `backend/day/templates/partials/kit_page.html:19` 화면 글자 「styles/app.css `html[data-product="crm"]`」 · `app/lib/ui/theme.dart:1` · `app/lib/ui/reservation_table.dart:14,37,50` — 토큰 · 규칙은 이제 `tokens.css` · `res-*.css`. 템플릿 · 앱은 이 워커 범위 밖이라 고치지 않은 것은 맞다 → **표에 더하고 코디가 처리 결정**.
- 진입 `app.css` 머리 주석(dev 글자 — 「새 색 · 치수는 아래 `:root` 토큰 블록」 · 「static/day.css(이 파일)」)은 워커 발견 1 에 있음.
- 새 화면 CSS 의 `@import` **자리**가 문서에 없다(AGENTS.md 「웹 화면」 · README 284 · design-guide 10). 순서 = 우선순위라고만 쓰여 있어 사람이 중간에 넣을 수 있다 → 「기본은 맨 끝에 한 줄」 한 마디.
- 나머지 문서는 지금 결과와 맞다(진입 import 만 · 새 모듈 + import 한 줄 · 새 CSS 파일 + import · 하위 폴더 금지 · 지문 범위 · split-front.sh 수명).

**W6. 머리 제목 = 주석의 첫 줄만**(`split-front.mjs:58-65, 155`) — `/*` 만 있는 줄로 시작하는 머리(시나리오 e3)는 제목이 `""` 이 되고, 안내문이 `{"match": ""}` 를 더하라고 한다. 그대로 넣으면 모든 머리의 앞부분이 돼 모호함으로 멈춘다(조용히 틀리지는 않음). 방향: 첫 비어 있지 않은 글자 줄을 제목으로 · 빈 match 는 설정 읽을 때 거부.

**W7. 선택자 표시가 앞부분 일치**(`split-front.mjs:354` `startsWith`) — `.cc-list` 표시는 `.cc-listing` · `.cc-list-x` 에도 걸려 경계가 당겨진다(시나리오 j2 재현). 지금 데이터에서는 당겨진 구간의 `day-btn` · `day-ic` 접두어가 `customer-chart.css` 목록에 없어 **멈춘다**(우연한 안전). 순서는 그대로라 동작은 같다. 방향: 선택자 표시는 완전 일치(`selector === ".cc-list"`).

**W8. 옛 출력 지우기가 `js/` 하위 폴더까지 `*.js` 전부**(`split-front.mjs:494-507`, `recursive: ext === ".js"`) — 지금은 전부 스크립트 출력이라 문제 없음. 4/5단계에서 손으로 쓴 모듈(이름 주고받기 도우미 등)을 `js/` 에 두면 다음 실행에서 지운다(조용히 — `written: - x.js` 한 줄만). CSS 는 같은 폴더 `*.css` 만이라 `build.mjs` · `*.json` · `tailwind.config.mjs` 안전(시험도 확인). 방향: 지우는 대상을 「설정이 아는 이름 + 이전 출력 목록」으로 한정하거나 4단계 전에 손 파일 자리를 정한다.

## 1. 계약 1~6 대조(짧게)

| 계약 | 판정 | 근거 |
|---|---|---|
| 1 스크립트 · 입구 · 결정적 · 빠짐없이 · 멈춤 · 시험 | 같음(F1 · W1 별도) | 시험 10/10(`duration_ms 112`). 사본 `--check` 통짜 `c8100058` → JS 13591 = 13588 + 3 · CSS 12397 = 12381 + 16 · `outputs unchanged`. 「빠짐없이」는 별도 검증이라기보다 구성으로 보장(구간이 순서대로 · 비지 않은 주인 없는 줄 → 멈춤 `:271-283`) — 출력의 `COVERAGE MISMATCH` 는 닿을 수 없는 분기. 겹침은 구성상 불가(`:270` 주석과 같음). 실패 시: `main` 이 JS · CSS 둘 다 나눈 뒤에 쓴다(`:538-539`) — 확인. |
| 2 JS 결과 · 생성물 같음 | 같음 | 코디 확인 인용. `index.js` import 4줄 · 하네스로 빈 통짜 시나리오 번들 = 래퍼 + 통짜 확인. |
| 3 CSS 결과 · 구조 대조 · 지문 · 시험 12자리 | 같음(W3 · W4 별도) | 코디 확인 인용(`different 0`). `build.mjs` 지문 = `styles/*.css` 전부 · 파이썬 시험 같은 계산(정렬 규칙 같음 — 이름이 ASCII). |
| 4 다시 돌리기 시연 | 같음 | 아래 §2 가 같은 경로를 더 넓게 찔렀다. |
| 5 시험 · 검사 | 코디 몫(이 검수에서 전체 안 돌림) | |
| 6 문서 | 대체로 같음(W5) | |

범위(§5 · §7): `git status` 변경 41개 — `scripts/devtools/verification_*.py` · `source-map.json` · 템플릿 · 파이썬 앱 코드 · `deploy/` · `.github/` 변경 0. 코어 안 쪼갬(`core.js` = 머리 문서 주석 + IIFE 통째 11,916줄). 규칙 · 선언 순서 변경 0(구성상 + 코디 `compare-css`). 시험 고침 12자리는 뜻 그대로(§4).

## 2. 찔러 본 시나리오(사본 · 각 1회)

「번들 대조」= 나눈 모듈을 `buildDayJs` 로 묶은 결과의 래퍼 안 = 입력 통짜인가.

| # | 입력(통짜를 이렇게 고침) | 기대 | 실제 |
|---|---|---|---|
| a | 꼬리 IIFE 사이에 머리 없는 최상위 `function` | 멈춤 또는 맞게 | **조용히** `staff-settings.js` 로 · 번들 대조 true(다른 곳에서 안 쓰면 동작 같음) |
| a2 | a + 그 함수를 원내 현황 IIFE 에서 호출 | 멈춤 | **조용히 틀림 — F1**(번들에서 `daySharedHelper$1` · 번들 대조 false) |
| b | 파일 끝에 머리 없는 새 IIFE | 멈춤이 바람직 | 조용히 `hospital-board.js`(313줄) · 번들 대조 true — W1 |
| c1 | 머리 제목 뒤에 글 덧붙임(`원내 현황(DAY-SPEC-011 보강) · …`) | 맞게 | 맞게(앞부분 일치) |
| c2 · c3 | 제목 앞/가운데 낱말 바꿈 | 멈춤 | 멈춤 — 「new header … add {…}」 + 「header gone」 |
| d1 | 코어 안 `// ── G3 툴팁` 머리 지움 | 멈춤 | 멈춤 — `section header gone: "G3 툴팁"` |
| d2 | 코어 안 두 구획(G3 툴팁 ↔ G16 팝오버) 순서 바꿈 | 맞게(코어 통째) | 맞게 · 번들 대조 true(안 머리 순서는 검사 안 함 — 4단계에서 필요) |
| e1 | 코어 IIFE 빈틈의 블록 주석 안에 `// ── 옛 구획` 줄 | 무시가 바람직 | 멈춤(새 안 머리로 봄 — 시끄러운 오탐 · 무해) |
| e2 | 템플릿 문자열 안 `// ── 가짜 머리` | 무시 | 무시 · 번들 대조 true |
| e3 | 꼬리 사이에 `/*` 만 있는 줄로 시작하는 여러 줄 주석 | 멈춤 | 멈춤 · 제목 `""` 안내 — W6 |
| f | 파일 머리 문서 주석에 줄 추가 | 맞게 | 맞게(`core.js` 11917줄) · 번들 대조 true |
| f2 | 파일 맨 앞에 `// @ts-check` | 멈춤 | 멈춤(새 머리 + `DAY 화면 동작` 사라짐) |
| g1 | 모듈 경계에 탭 · 공백만 있는 줄 | 맞게 | 맞게 · `rejoin_equal: false`(note 만) · 번들은 빈 줄만 다름 |
| g2 | 파일 끝 줄바꿈 없음 | 멈춤 | 멈춤 `does not end with a newline` |
| g3 | 머리 주석 기호 뒤 탭 | 맞게 | 맞게 |
| h | `base.css` 구획 **중간**에 `.day-res-new` | 멈춤 | 멈춤(`day-res` 가 base 목록에 없음) |
| h2 | 같은 자리 새 접두어 `.day-zzz-new` | 멈춤 | 멈춤 |
| i1 · i2 | `@media` · `@container` · `@supports`>`@media` · `@layer` 안 새 접두어 규칙 · `@keyframes day-zzz-spin` | 멈춤 | at-rule 안 규칙 3개 모두 멈춤 · `@keyframes` 는 검사 밖(이름만이라 무해) |
| j | `kit` 끝에 `.cc-list-new-thing`(`.cc-list` 표시 앞) | 멈춤 | 멈춤(`cc` 가 kit 목록에 없음) |
| j2 | 예약 현황 머리 바로 뒤 `.cc-listing` | 멈춤 | 경계가 **당겨짐** → 당겨진 `day-btn` 규칙이 접두어 검사에 걸려 멈춤 — W7 |
| k | 주석 표시 글자 바꿈(`use` → `reuse`) | 멈춤 | 멈춤 `marker gone` |
| l1 · l2 | 진입 머리 `@font-face` 앞에 `@custom-media` · `:root{}` | 멈춤 | 멈춤 `before the first section` |
| m | 진입 머리에 `@import "./extra.css"` | 멈춤 | 멈춤 `already split` |
| m2 | 진입 머리에 `@import "extra.css"`(`./` 없이) | 맞게 | 진입에 남김 · 계속(정상 — dev 가 넣은 import) |
| tail | 파일 끝 `.day-res-tail-new`(기존 접두어) | 확인 목록이 바람직 | 조용히 `hospital-board.css` — W1 |
| tail2 | 파일 끝 새 접두어 | 멈춤 | 멈춤 |

## 3. `compare-css` — W3 표 참고. 결론: 이번 관문(`different 0`)은 믿을 만하다. 도구 자체는 문자열 · 속성 선택자 안 공백을 과하게 묶는다.

## 4. 고친 파이썬 시험

- `styles_source()` 는 진입 + `@import "./…"` 를 **가져오는 순서대로** `"\n"` 으로 이어 읽는다(`board_page_fixtures.py:45-51`) — 진입 순서 = 통짜 순서이므로 `^\.day-opt \{` 같은 `re.M` 정규식 · 「A 가 B 보다 앞」류도 뜻 그대로.
- 부정 단언(`".day-proc:hover .day-proc__more" not in css` · `test_board_page_rendering.py:422` 등)은 원본 전체를 보므로 여러 파일로 퍼져도 맞다. 단 import 안 된 파일 · 다른 따옴표 모양은 못 본다(W4).
- `test_board_feedback.py:583-585` 원본 + 생성물 둘 다 보는 뜻 유지. `test_web_rules.py:87-95` 지문 = `build.mjs` 계산과 같음(점 파일 제외 · 이름 순 · `이름\0내용\0`).
- 전에 잡던 것을 못 잡게 된 자리: 없음(전에는 `app.css` 한 파일 = 전체였고 지금은 진입이 import 한 전체). 새로 생긴 빈틈은 W4 하나.

## 5. 지문 · `--check`

- `build.mjs:51-58` 은 `styles/*.css` 전부(점 파일 제외)를 본다 — 확인. 하위 폴더 · import 안 된 파일 문제는 W4.
- `split-front.sh --check` 는 **나눈 출력만** 대조하고 빌드 결과는 안 본다(`:23`) — 생성물은 `build*.mjs --check` 가 본다. 문제 아님.

## 6. 4단계 설계 의견(워커 「4단계 변환」 4 · 5)

1. **엄격 모드 — 꼬리 3개는 한 스코프로 합쳐도 뜻이 안 바뀐다(실측)**: AST 로 블록 안 함수 선언 · 선언 없는 대입/증감 · `this` · `arguments` · `with` · `delete 이름` · `eval` 을 찾음 → 3파일 모두 0(검사기는 표본 `if (a) { function f(){} } x = 1; …this…` 로 잡는 것 확인). `grep -cE "\bthis\b|\barguments\b|\beval\b|\bwith *\("` = 0 · 0 · 0.
2. **`output.intro` 로 가드를 래퍼 맨 앞에 두면 코어의 `"use strict"` 가 조용히 꺼진다 — 위험**: Rollup 1회(`iife` · `strict:false` · `indent:"  "` · intro = 가드) 결과
   ```
   (function () {

     if (document.documentElement.hasAttribute("data-day-mounted")) return;

     "use strict";
   ```
   지시문은 함수 몸의 **첫 문장들**일 때만 지시문이다 — 가드 뒤로 밀리면 그냥 문자열 식이 되어 코어가 비엄격으로 돈다(오류 없이). 반대로 코어 지시문이 래퍼 맨 앞이면 꼬리까지 엄격이 된다(1번 실측으로 꼬리는 무해). 방향: `intro` 를 `"use strict";\n<가드>` 로 하거나 `output.strict: true` 로 래퍼 맨 앞에 두고 원본 지시문은 지운다 — 어느 쪽이든 생성물 둘째~넷째 줄 글자가 바뀌므로 파이썬 글자 시험 · `verification_*` 영향 확인 필요.
3. **이름 겹침 `drag` · `leaveAction` — 바뀌는 쪽은 앞 모듈이다**: 같은 실험에서 `a.js`(먼저 import) 의 `drag` 가 `drag$1` 로, 뒤 모듈은 그대로였다. 즉 꼬리를 벗기면 **코어 쪽 `drag` 가 바뀔 수 있다** → 코어 생성물 글자(돌연변이 검증 대상)가 흔들린다. 워커 안(「꼬리 쪽 이름을 원본에서 바꾼다」)이 맞고, 그것을 4단계 **전제 조건**으로 적어 두길 권한다(설정 · 변환으로 꼬리 이름을 바꾸는 것은 「동작 불변 손 커밋」이 dev 에 먼저 들어가야 다시 돌리기와 맞는다).
4. 「코어 내어쓰기 + `indent:"  "`」의 템플릿 리터럴 5줄 · 머리 주석 62줄 문제는 워커 재 보기와 같은 결론. 추가: F1-1(최상위 = 머리 달린 IIFE) 검사는 4단계에서 IIFE 를 벗기는 변환과 함께 「벗길 IIFE 목록 = 설정」으로 바꾸면 된다.
5. 4단계에서는 안 머리 **순서** 검사가 필요하다(시나리오 d2 — 지금은 코어 통째라 무해).

## 직원이 실물에서 만날 자리

- 지금 커밋될 결과물: 없음(생성물 JS 글자 같음 · CSS 구조 같음).
- 마지막 날 다시 돌릴 때: F1(최상위 공유 선언 → 원내 현황 등 화면 JS 전체 정지 가능) · W2(CSS 관문을 손으로 안 돌리면 확인 없음) · W4(PR 뒤 새 CSS 파일 import 누락 → 그 화면 스타일 없음).

## 참고(기존 부채 · 범위 밖)

- 워커 리포트의 `customer-chart.css = 4177–6987` 은 실제 통짜에서 `.cc-list` 가 4181줄(앞 빈 줄 제외) — 리포트 숫자 오차일 뿐 출력과 무관.
- `split.config.json` 이 Prettier 대상 밖(워커 발견 7) — 동의.
