# day-front-refactor 4단계(코어 큰 IIFE → 구획별 모듈 · 옮기는 스크립트 변환 확장) 결과 보고

## 상태: done (커밋 · push · PR 없음 — 워크트리에 변경만)

## ⚠ 허용한 동작 차이(유일)

- **가드 범위**: `data-day-mounted` 가드가 이제 Rollup `output.intro` 로 래퍼 맨 앞(`'use strict'` 뒤)에 있어 **꼬리 3개(직원 설정 · 시술실 관리 · 원내 현황)까지 덮는다**. 같은 문서에서 `day.js` 가 두 번 평가될 때만 달라진다 — 통짜는 두 번째에 꼬리 리스너가 한 벌 더 걸렸고, 이제는 아무것도 걸리지 않는다. 시험 `split-js.test.mjs` 「…the guard covers the whole file」이 통짜(`document:keydown` · `window:resize` 두 번째 등록 있음)와 생성물(없음)을 같은 가짜 문서에서 돌려 확인.
- 엄격 모드: `output.strict: true` — 생성물 둘째 줄 `'use strict';` 가 래퍼 맨 앞(가드보다 앞 · 검수 §6-2 함정 피함). 꼬리 3개가 엄격 모드로 가는 것은 검수 §6-1 실측대로 뜻 변화 없음.

## 시작 상태

- 워크트리 `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-front-refactor` · 브랜치 `kknaksss/day-front-refactor`
- **시작 sha `0f5336fa`**(`git log -4` = `0f5336fa` · `016a1574` · `c8100058` · `54f65ae3`) · `git status` 깨끗
- 기준선: 시작 시점 `static/day.js`(scratchpad `base/day.js.gen`) · 통짜 `c8100058:backend/day/static/day.js`(`base/mono.js` · 13,591줄). `origin/dev` = `c8100058`(fetch 로 확인 · 그 사이 dev 안 바뀜)

## 실험 둘(구현 전 · scratchpad)

ⓐ **`names.js` 모양에서 Rollup 이 적힌 순서대로 늘어놓는가 — 된다.** 모듈 4개(`a.js` → `b.js`(내보낼 것 없음 · `import ""`) → `sub/c.js` → `d.js`), 모든 모듈이 `names.js` 에서만 가져옴, `a` 가 뒤 모듈 `d` 의 함수를 부름 · `d` 가 `c` 의 setter 를 부름. 생성물 순서 = a → b → c → d(`names.js` 줄 순서) · `export` 가 떼짐 · 경고는 `CIRCULAR_DEPENDENCY` 4개뿐이고 모두 `names.js → X → names.js`.
ⓑ **`strict: true` + `intro` 가드 + `indent: "  "` + `banner` 머리 주석 — 된다.** 생성물 머리:
```
/* banner fp */
/**
 * head doc
 */
(function () {
  'use strict';

  if (document.documentElement.hasAttribute("data-day-mounted")) return;
  document.documentElement.setAttribute("data-day-mounted", "");

  <모듈들>
```
가드가 `'use strict'` 뒤 · 배너는 들여써지지 않음 · import 줄과 그 뒤 빈 줄은 Rollup 이 지움 · 템플릿 리터럴 범위 안 줄은 다시 들여쓰지 않음(Rollup `TemplateLiteral.render` 가 indent 제외 범위를 단다 · 여러 줄 문자열도).
실제 생성물 62~68줄: 통짜 63~68 과 `(() => {` → `(function () {` · `"use strict";` → `'use strict';` 두 줄만 다르고 가드 두 줄은 같은 자리.

## 실측으로 설계와 달라진 것 — 코디 답 받아 반영

| # | 무엇 | 코디 결정 | 반영 |
|---|---|---|---|
| Q1 | 꼬리 머리 주석(통짜 0칸 · 8줄)은 모듈 맨 앞 주석이 되고 Rollup 이 2칸 들여쓴다 | 차이 ⓒ' 로 허용 · 그 줄만 · 줄 수 출력 · 다시 돌릴 때 자동 · 시험이 읽는지 확인 | 관문이 `js.top` 머리 주석 범위만 +2칸 허용 · `--list` 에 모듈별 줄 수(직원 1 · 시술실 3 · 원내 4). **git grep: 그 8줄 글자를 읽는 시험 0**(`원내 현황(DAY-SPEC-011` · `남은 높이 ÷ 방 있는 줄 수` 가 `hospital-board.test.mjs` 5–6줄 · `settings-rooms-v4` 가 `room_settings_copy.py` 에 나오지만 둘 다 시험 자체의 머리 주석/출처 글자 — 생성물을 읽는 것 아님) |
| Q2 | 템플릿 `${…}` 식 안 줄(통짜 2876~2880 · `res/board.js`) — Rollup 은 다시 안 들여쓰는데 Prettier 는 2칸 덜 원함 | (가) 차이 ⓖ 로 허용 · AST 로 「줄 앞 공백이 TemplateElement 글자가 아니라 `${}` 식 코드」일 때만 · 중첩 템플릿 글자 줄이 끼면 멈춤 | `split-js.mjs` §4: 템플릿마다 「범위 안 · 자기 quasi 밖」 줄 = 식 줄 → 내어씀(ⓖ) · 그 줄이 다른 문자열/템플릿 글자 줄이면 멈춤. 지금 5줄 |
| Q3 | 선언 앞 `export ` 가 78 을 넘기는 줄 2개(`resHm` · `sortable`) | **모든 모듈에서 모듈 끝 `export { … };` 목록 하나로 통일**(선언 순) | 통일함(30분 안). 원본 줄 글자 = 생성물 줄 글자(+2칸) → 되돌려 붙이기 도구가 `export` 접두어를 다룰 일이 없어짐 |
| Q4 | 여러 줄 대입(`resNoticeKeep =⏎ …`)의 setter 호출 | Prettier 모양 좋다 | `setResNoticeKeep(⏎ … ,⏎  );` — 닫는 줄 1줄 늘어남(ⓔ 안) |

## 모듈 표(37모듈 + `index.js` · `names.js` · `header-comment.js` = 40파일 · `names.js` 순서 = 실행 순서)

| 파일 | 줄 | export | import |
|---|---|---|---|
| index.js | 1 | 0 | 0 |
| names.js | 37 | 0 | 0 |
| header-comment.js | 62 | 0 | 0 |
| runtime.js | 236 | 1 | 0 |
| payment-return.js | 150 | 0 | 2 |
| request-progress.js | 40 | 0 | 1 |
| dom-helpers.js | 7 | 3 | 0 |
| ui/tip.js | 68 | 3 | 2 |
| ui/pop.js | 203 | 7 | 5 |
| ui/checks.js | 39 | 1 | 1 |
| ui/elapsed.js | 135 | 2 | 1 |
| ui/tabs.js | 24 | 1 | 1 |
| ui/motion.js | 69 | 5 | 2 |
| ui/sort.js | 133 | 5 | 8 |
| board/doctor-call.js | 56 | 2 | 0 |
| board/refresh.js | 438 | 2 | 13 |
| board/card-pick.js | 23 | 2 | 1 |
| board/search.js | 79 | 3 | 2 |
| board/chart-save.js | 386 | 9 | 7 |
| board/write-pending.js | 189 | 3 | 10 |
| ui/clear.js | 7 | 1 | 0 |
| ui/toast.js | 53 | 1 | 2 |
| res/board.js | 762 | 48 | 4 |
| res/detail.js | 452 | 27 | 14 |
| shared/phone.js | 82 | 3 | 0 |
| res/phone.js | 149 | 2 | 12 |
| res/request.js | 1385 | 9 | 45 |
| res/detail-v9.js | 173 | 4 | 18 |
| res/detail-stages.js | 645 | 8 | 58 |
| mount.js | 453 | 3 | 28 |
| customer-chart.js | 1592 | 0 | 9 |
| questionnaire.js | 1301 | 1 | 6 |
| agency.js | 2699 | 1 | 7 |
| notify.js | 113 | 2 | 2 |
| mount-swap.js | 39 | 0 | 1 |
| res/display-link.js | 102 | 0 | 7 |
| boot.js | 90 | 0 | 17 |
| staff-settings.js | 310 | 0 | 0 |
| room-settings.js | 1049 | 0 | 0 |
| hospital-board.js | 307 | 0 | 0 |

가장 큰 모듈: `agency.js` 2,699 · `customer-chart.js` 1,592 · `res/request.js` 1,385 · `questionnaire.js` 1,301 · `room-settings.js` 1,049(줄 · import/export 줄 포함). `core.js` 는 없어짐.
- `names.js` = `export * from` 28줄 + `import` 9줄(내보낼 이름 없음: payment-return.js · request-progress.js · customer-chart.js · mount-swap.js · res/display-link.js · boot.js · staff-settings.js · room-settings.js · hospital-board.js). `index.js` = `import "./names.js";` 한 줄 — **주석 없음**(브리프 「+ 주석」은 하지 않음: 진입 · names.js 의 주석은 생성물 끝에 남아 차이가 생긴다. 뜻은 AGENTS.md 에).
- 모듈 경계(설정 `split.config.json`): 안 머리 28개 → 모듈(G10 메모 → `mount.js` · 「웹 원장 호출 OS 알림」(주석만 있는 S23) → `customer-chart.js`) + 이름 기준 경계 7개 `from: openedPayments`(payment-return) · `createRequestProgress`(request-progress) · `$el`(dom-helpers) · `resCustPhoneInit`(res/phone — shared/phone 둘째 반) · `NOTIFY_KIND`(notify) · `after: startNotify`(mount-swap — 첫 문장이 이름 없는 리스너라 「이 선언 다음 문장부터」) · `booted`(boot). 코어 첫 모듈 = `runtime.js`(js.top 의 `module`).
- `shared/phone.js` = 순수 6개(`phoneDigits` ~ `phoneApply`) · `res/phone.js` = `resCustPhoneInit` 부터(예약 상태 쓰는 뒷부분). 조사의 「순수」 `resJson`(3475)은 뒷부분 사이에 있어 이어진 범위 규칙상 `res/phone.js` 에 감 — 문진이 `resJson` 을 `res/phone.js` 에서 가져온다(동작 같음 · 발견 2).

## 계약 1 — 스크립트 확장(`scripts/frontend/split/`)

| 파일 | 무엇 |
|---|---|
| `split-js.mjs`(새 · 908줄) | JS 변환 전부: 벗길 IIFE 목록(js.top) · 껍데기 · 지시문 · 가드 빼기 · 머리 문서 → `header-comment.js` · 구획 → 모듈(안 머리 · 이름 경계) · 2칸 내어쓰기(문자열 글자 줄 제외 · ⓖ) · eslint-scope 로 모듈 사이 이름 → export 목록 · import 줄 · setter · rename · 기대 생성물 · 낸 모듈 자체 검사 |
| `common.mjs`(새) | 오류 · 줄 셈 · 제목 · 설정 검사(새 키 `boundaries` · `rename`) · claim — split-front / split-js 공용 |
| `split-front.mjs` | JS 부분을 `split-js.mjs` 로 넘김 · 수 기록에 `jsSetters`(새 setter 알림) |
| `compare-js.mjs` | 관문을 「기대 생성물과 글자 단위 비교」로 바꿈 + `describeDiff`(`--list`) |
| `split.config.json` | `js.order` 37 · `js.top[0]` = `{doc, directive, intro, module: runtime.js}` · `inner` 모듈 · `boundaries` 7 · `rename` 2 |
| `split.counts.json` · `outputs.json` | `--write-counts` 1회로 갱신(새 구획 키 · setter 17) |
| `scripts/split-front.sh` | 설명 · 관문에 `--list` |

- **3단계 성질 유지**: 결정적(두 번 돌림 → 출력 + 생성물 + json 해시 같음 `6f3670d6…` · 두 번째 `outputs unchanged`) · 빠짐없이(`js: 13591 lines = 13557 assigned + 34 boundary blank (all covered, no overlap)` — assigned = 모듈 줄 + 머리 문서 62 + 빠지는 줄 12) · 모르면 멈춤 · 이전 출력만 지움(옛 `core.js` 지워짐 · `outputs.json` 기준) · 수 기록 알림.
- 「최상위는 머리 달린 IIFE 만」 → 「벗길 IIFE 목록 = 설정 js.top」(목록 밖 최상위 문장 → 멈춤).
- **새 멈춤**(시험 「JS: unknown shapes stop…」에 하나씩): 떨어진 두 범위를 가진 모듈 · 안 머리 순서 다름 · 이름 경계가 0/2개 문장에 맞음 · 새 이름 겹침(rename 제안 — 뒤 모듈 쪽) · 꼬리와 겹치는 새 코어 선언 · `+=`/`++`/구조 분해 교차 대입 · const 교차 대입 · 읽는 순간 뒤 모듈 let/const/class 읽기(TDZ) · 템플릿 식 안 글자 줄 · 가드 글자가 `build-js.mjs` `INTRO` 와 다름 · 전역 참조가 합쳐진 스코프의 이름에 잡힘 · 낸 모듈 자체 검사(모듈로 안 읽힘 · `names.js` 밖 import · 안 쓰는 import · 가져온 이름 대입 · 빠진 import).
- 실측: 지금 통짜에서 TDZ 0 · 못 바꾸는 교차 대입 0 · 값 쓰는 대입 0 · 새 겹침 0(`drag` · `leaveAction` 만 → rename).

## 계약 2 — 생성물 대조 관문 · 차이 목록 원문

`scripts/split-front.sh c8100058` → `generated day.js = monolith + explained differences (13643 lines)` · CSS `different 0`. 기대 생성물 = 통짜에 같은 글자 변환을 적용한 것(지문 해시 값만 안 봄) · 번들과 줄 단위 **글자 같음**(공백 정규화 없음). 다르면 exit 1 + 첫 자리 `{"line", "expected", "generated"}`.

`node scripts/frontend/split/compare-js.mjs <통짜> backend/day/static/day.js --list` 원문:
```
generated day.js = monolith + explained differences (13643 lines)
  ⓐ wrapper: 4 lines (fingerprint · "(function () {" · "  'use strict';" · "})();")
  ⓑ core: 3 lines gone (IIFE head 63 · tail 11916 · "use strict" 64) · guard 2 lines 66,67 from Rollup intro (same place)
  ⓒ tails: 6 lines gone (heads 11919,12234,13287 · tails 12229,13281,13591)
  ⓒ' tail header comments indented by 2: 8 lines (staff-settings.js 1 · room-settings.js 3 · hospital-board.js 4)
  ⓓ rename: 19 lines
      day.js:12466  let rsLeaveAction = null;
      day.js:12472  rsLeaveAction = action;
      day.js:12500  let rsDrag = null;
      day.js:12669  rsDrag ||
      day.js:12676  rsDrag = {
      day.js:12691  rsDrag = {
      day.js:12716  rsDrag = {
      day.js:12748  const d = rsDrag;
      day.js:12817  const d = rsDrag;
      day.js:12818  rsDrag = null;
      day.js:12860  const d = rsDrag;
      day.js:12862  rsDrag = null;
      day.js:12866  rsDrag = null;
      day.js:12986  if (rsDrag) {
      day.js:12987  const d = rsDrag;
      day.js:12988  rsDrag = null;
      day.js:13123  const action = rsLeaveAction;
      day.js:13124  rsLeaveAction = null;
      day.js:13133  rsLeaveAction = null;
  ⓔ setters: 17 (51 lines) · assignments → setter calls: 28 lines
      setDrag after day.js:1012 (ui/sort.js) ← boot.js:11883
      setRefreshDeferred after day.js:1183 (board/refresh.js) ← boot.js:11885
      setResNoticeKeep after day.js:2321 (res/board.js) ← res/detail-stages.js:5286 · res/detail-stages.js:5542
      setResFilter after day.js:2364 (res/board.js) ← res/detail-stages.js:5403
      setResSide after day.js:2365 (res/board.js) ← res/detail-stages.js:5444
      setResInCat after day.js:2366 (res/board.js) ← res/detail-stages.js:5381
      setResInY after day.js:2368 (res/board.js) ← res/detail-stages.js:5427 · res/detail-stages.js:5441
      setResScroll after day.js:2371 (res/board.js) ← res/detail-stages.js:5552
      setResNavDate after day.js:2398 (res/board.js) ← res/detail-stages.js:5278 · res/detail-stages.js:5564
      setResDrag after day.js:3000 (res/detail.js) ← res/request.js:4273 · res/request.js:4305
      setResMoving after day.js:3001 (res/detail.js) ← res/request.js:4243 · res/request.js:4697
      setResPollMissed after day.js:3002 (res/detail.js) ← res/request.js:3972 · res/request.js:3976 · res/detail-stages.js:5507 · res/detail-stages.js:5533
      setResFlash after day.js:3003 (res/detail.js) ← res/request.js:3825 · res/request.js:4875
      setResPvHide after day.js:3004 (res/detail.js) ← res/request.js:4749
      setResKeep after day.js:3033 (res/detail.js) ← res/phone.js:3575
      setResDetailWant after day.js:3146 (res/detail.js) ← res/display-link.js:11812
      setResFocus after day.js:4967 (res/detail-v9.js) ← res/detail-stages.js:5273
      day.js:3575  if (id) resKeep = resSnapshot(id);  →  if (id) setResKeep(resSnapshot(id));
      day.js:3825  if (visitId) resFlash = visitId; // 다음 표 조각에서 그 카드로 스크롤 + 반짝임(SPEC-007 RB-13 · 시안 closeTo)  →  if (visitId) setResFlash(visitId); // 다음 표 조각에서 그 카드로 스크롤 + 반짝임(SPEC-007 RB-13 · 시안 closeTo)
      day.js:3972  resPollMissed = true;  →  setResPollMissed(true);
      day.js:3976  resPollMissed = false;  →  setResPollMissed(false);
      day.js:4243  resMoving = null;  →  setResMoving(null);
      day.js:4273  resDrag = {  →  setResDrag({
      day.js:4281  };  →  });
      day.js:4305  resDrag = null;  →  setResDrag(null);
      day.js:4697  resMoving = id;  →  setResMoving(id);
      day.js:4749  resPvHide = !resPvHide;  →  setResPvHide(!resPvHide);
      day.js:4875  resFlash = null;  →  setResFlash(null);
      day.js:5273  resFocus = null;  →  setResFocus(null);
      day.js:5278  if (resNavDate === resCurrentDate()) resNavDate = null;  →  if (resNavDate === resCurrentDate()) setResNavDate(null);
      day.js:5286  resNoticeKeep = null;  →  setResNoticeKeep(null);
      day.js:5381  resInCat = chip.getAttribute("data-day-res-in-chip") || "all";  →  setResInCat(chip.getAttribute("data-day-res-in-chip") || "all");
      day.js:5403  resFilter = pick.getAttribute("data-day-res-filter") || "";  →  setResFilter(pick.getAttribute("data-day-res-filter") || "");
      day.js:5427  resInY = wrap.scrollTop;  →  setResInY(wrap.scrollTop);
      day.js:5441  resInY = 0;  →  setResInY(0);
      day.js:5444  resSide = e.detail.value;  →  setResSide(e.detail.value);
      day.js:5507  resPollMissed = true;  →  setResPollMissed(true);
      day.js:5533  resPollMissed = true;  →  setResPollMissed(true);
      day.js:5542  resNoticeKeep =  →  setResNoticeKeep(
      day.js:5550  : null;  →  : null,
    );
      day.js:5552  resScroll = wrap ? [wrap.scrollLeft, wrap.scrollTop] : null;  →  setResScroll(wrap ? [wrap.scrollLeft, wrap.scrollTop] : null);
      day.js:5564  resNavDate = null;  →  setResNavDate(null);
      day.js:11812  resDetailWant = null;  →  setResDetailWant(null);
      day.js:11883  drag = null;  →  setDrag(null);
      day.js:11885  refreshDeferred = true;  →  setRefreshDeferred(true);
  ⓕ module boundaries without exactly one blank line: 4
      day.js:303 runtime.js | payment-return.js: 0 → 1 blank
      day.js:3365 res/detail.js | shared/phone.js: 0 → 1 blank
      day.js:3445 shared/phone.js | res/phone.js: 0 → 1 blank
      day.js:11753 mount-swap.js | res/display-link.js: 0 → 1 blank
  ⓖ template ${…} expression lines 2 spaces shorter: 5
      day.js:2875 (res/board.js)  .map(
      day.js:2876 (res/board.js)  (r) =>
      day.js:2877 (res/board.js)  `var(--ms-gray-200) ${r.top}px ${r.top + 1}px, transparent ${r.top + 1}px ${r.top + r.h}px`,
      day.js:2878 (res/board.js)  )
      day.js:2879 (res/board.js)  .join(", ")})`,
```
(ⓐ ~ ⓕ = 브리프 목록 · ⓒ' · ⓖ = 코디 답 Q1 · Q2. 이 밖의 차이 0.)

## 계약 3 — 결과

`backend/day/js/**` 40파일(위 표) · 전부 `scripts/split-front.sh c8100058` 출력(손으로 안 고침 · Prettier `--write` 를 원본에 안 돌림). `core.js` 없어짐. `split-front.sh c8100058 --check` → `outputs unchanged` exit 0.

## 계약 4 — 빌드 · 검사

- `build-js.mjs`: `indent: "  "` · `strict: true` · `intro: INTRO`(가드 2줄 — 상수 `INTRO` 가 정본 · split 이 통짜 글자와 대조) · 배너 = 지문 줄 + `header-comment.js` · 순환 경고는 `ids` 가 `[X, Y, X]` 이고 `names.js` 를 포함할 때만 허용 · 그 밖 경고 = 실패 · 지문 = 원본 `*.js` 전부(그대로). `build-js.mjs --check` exit 0.
- lint: `npm run lint`(eslint `sourceType: module` · recommended(`no-undef` · `no-import-assign` · `no-unused-vars`) · `day/owned-effects` 그대로 + stylelint) exit 0.
- format: 새 `scripts/frontend/prettier.config.mjs`(overrides `../../backend/day/js/**/*.js` → `printWidth: 78` · 그 밖 기본 80) · `format:check` 에 `--config prettier.config.mjs`. **원본 바꿀 것 0**(「All matched files use Prettier code style!」).

## 계약 5 — 시험

| 무엇 | 결과 |
|---|---|
| JS 전체(`node --test --test-concurrency=2 tests/*.test.mjs`) — 2회 돌림 | 1회차 236/263(아래 고친 시험 · 도구 시험) → **2회차 267/267** |
| 파이썬 `tests/architecture` · `tests/deploy` · `test_verification_sync.py` · day.js/js 를 읽는 `tests/day` 25파일 | **795 passed**, 11 deselected(infra) |
| 문서 수정 뒤: architecture + 문서 읽는 devtools 5(`test_verification_sync` · maintenance · workflow 3) | **526 passed** |
| shellcheck `split-front.sh` · 템플릿 `<script>` grep · 템플릿/CSS/devtools/.agents 변경 | 통과 · 0 · 0 |

**돌연변이 대상 글자**(`verification_cases.py` `MUTATIONS` 중 `static/day.js` 것 — 1개 `closed-dialog`: `'!dialog._dayChartDiscard &&\n    chartUnsaved(dialog);'`): 생성물 **1번** · 통짜 1번 · 3단계 생성물 1번. `scripts/devtools/verification_*.py` · `source-map.json` 안 건드림.

고친 시험(동작 시험은 최소 — 모두 setter · rename 때문):

| 파일:줄 | 전 → 후 | 이유 |
|---|---|---|
| `layout-lifecycle.test.mjs:332-333` | globals 에 `setDrag` · `setRefreshDeferred`(`(v) => (globals.x = v)`) 추가 | boot 의 `drag = null` · `refreshDeferred = true` 가 setter 호출로 |
| `res-order.test.mjs` `world()` | `setResPollMissed` · `setResNoticeKeep` · `setResScroll` · `setResNavDate` 추가 | `resBeforeRequest/Swap/AfterRequest` 의 교차 대입 |
| `res-debounce.test.mjs` `world()` | 같은 4개(`g.`) | 같음 |
| `room-settings.test.mjs:169 · 184 · 205 · 211 · 220` | `leaveAction` → `rsLeaveAction` · `drag:` → `rsDrag:` | rename |
| `port-generated-edits.test.mjs` | 고정본을 4단계 모양(머리 문서 · names.js · 모듈 3개 · 하위 폴더 · 템플릿)으로 · 시험 11 → 14 | 계약 6 |
| `split-front.test.mjs` | JS 시험 5개를 새 파일로 옮김 · 고정본을 `split-fixture.mjs` 로 · 수 기록 · 머리 시험 키만 | 계약 1 |
| `split-js.test.mjs`(새) · `split-fixture.mjs`(새) | 시험 6 | 계약 1 · 2 |

파이썬 시험 고친 것 0.

## 계약 6 — 되돌려 붙이기 도구(`port-generated-edits.mjs`)

- 생성물 줄 ↔ 원본 줄 = 「같음(0칸 · 템플릿 안 · ⓖ)」 또는 「원본 + 2칸」으로 대응 · 덩어리의 칸 수(섞이면 못 옮김)만큼 넣을 줄을 내어써 옮김 · 그보다 얕게 들여쓴 새 줄 = 「not indented by 2」 못 옮김.
- 배너의 머리 문서 주석 → `header-comment.js`(소스맵에 없어 글자로 잇는다).
- 래퍼(지문 · `(function () {` · `'use strict'` · 가드 intro · `})();`) · 두 모듈 경계 = 못 옮김(그대로).
- **브리프와 다른 점**: 「import 줄 · rename 줄 · setter 로 바뀐 줄에 걸친 수정은 못 옮김」 — import 줄 · export 목록은 생성물에 없어 대상 자체가 아니고, rename 줄 · setter 줄 · setter 호출 줄은 이제 **원본 줄 + 2칸 = 생성물 줄**이라(export 목록 통일 덕) 그대로 옮기고 다시 빌드 대조로 확인된다. 실측(실제 트리 사본): `rsDrag` 줄 · `setResKeep(…)` 줄 · 머리 문서 줄 · 새 주석 줄 → 4 hunk 옮김 · 다시 빌드 = 고친 생성물. 막아야 하면 말해 달라.
- 시험 14/14: 줄 고침 · 새 함수 · 지움 · 끝에 덧붙임 · 래퍼/intro 고침 거부 · 머리 문서 → header-comment.js · 얕은 새 줄 거부 · dry-run · 모듈 3개(하위 폴더 · export 목록 그대로) · 템플릿 안 줄 · 두 모듈 걸침 거부 · 지문 다름 거부/`--force` · 점 파일 · CRLF/상한.

## 계약 7 — 다시 돌리기 시연(scratchpad 사본 `…/scratchpad/demo` · 새 git · 가짜 통짜는 plumbing 커밋)

- **(가) `origin/dev`**(fetch = `c8100058` · 사본 블롭 `f9460300c69b` = 실제): `scripts/split-front.sh origin-dev` exit 0 · JS/CSS `outputs unchanged` · 관문 통과 · `git status` 변경 0.
- **(나)① 코어 「토스트」 구획 끝에 `function demoToastLabel()` + boot 구획에서 부르는 리스너** → exit 0 · `written: ~ boot.js · ~ ui/toast.js` · `ui/toast.js` 끝 `export { showToasts, demoToastLabel };` · `boot.js` import 목록에 `demoToastLabel` · 관문 통과(13,648줄).
- **(나)② boot 에서 `ui/tip` 의 `tipOwner = null`(새 교차 대입)** → exit 0 · `js new setter: setTipOwner (tipOwner of ui/tip.js ← boot.js)` · `ui/tip.js` 에 `function setTipOwner(value) {…}` + export · boot 은 `setTipOwner(null);` · 관문 통과(13,649줄).
- **(나)③ 코어 IIFE 안 새 구획 머리** → exit 1 · `new section header at day.js:11913: "데모 새 구획" — add {"match": "데모 새 구획", "module": "<name>.js"} to js.inner (in file order) in split.config.json` · 아무것도 안 씀.
- **(나)④ 꼬리와 겹치는 새 코어 선언 `const opener`** → exit 1 · `name opener is declared at the top of ui/toast.js and staff-settings.js — they share one scope after the split; add {"module": "staff-settings.js", "from": "opener", "to": "<new name>"} to js.rename`.

## 계약 8 — 문서

- `AGENTS.md`: 폴더 표 `js/` · 「웹 화면」 — 진입 `index.js` → `names.js`(줄 순서 = 실행 순서 · 코드 · 주석 금지) · **모듈끼리 직접 import 금지(이유: Rollup 이 import 의존 순서로 늘어놓아 뒤 모듈이 앞으로 끌려온다)** · export 는 모듈 끝 목록 · 새 화면 JS = 새 모듈 + `names.js` 한 줄(기본 맨 끝) · 다른 모듈 `let` = setter · 원본 0칸 · 78 · strict/가드는 빌드.
- `README.md` 「웹 자산」 · `medikit-htmx-design-guide.md` · `refactoring-conventions.md`(원본 진입) · `quality-gates.md`(printWidth 78) · `frontend-engineering.md`(시험 globals 에 setter) · `scripts/frontend/README.md`(build-js 옵션 · port 도구 · split-front · compare-js · prettier.config).
- **「생성물 전에 갈라진 브랜치」 절은 뺐다**(AGENTS.md · README.md 의 `core.js` + `git apply --reject` 명령 · 가이드의 「생성물 전환 전 브랜치 명령은 AGENTS.md」 문구). → 「마지막 단계에서 다시 넣을 것」.

3단계 「뒤 단계에서 다시 고칠 문장」 표 처리:

| 문장 | 처리 |
|---|---|
| AGENTS · README 생성물 전 브랜치 → `core.js` + `git apply --reject` | 절째 뺌(마지막 단계) |
| AGENTS 폴더 표 `index.js(import 만) · core.js` | 고침 |
| `split-front.mjs` 「IIFE 안은 가르지 않음」 검사 · README 「모듈 나누기 PR」 | 검사는 「벗길 IIFE 목록 = 설정」으로 바꿈 · README 문장(「모듈 나누기 PR 이 dev 에 들어가면 쓸 일 없음」)은 맞는 말이라 둠 |
| `scripts/frontend/README.md` `split-front.sh` 항목 | 고침(지우는 것은 마지막 PR 뒤) |
| `ui.html:1` · `kit_page.html:19` · `theme.dart:1` · `reservation_table.dart` 의 `styles/app.css` 언급 | 범위 밖(템플릿 · 앱) — 남김 |

남는 것:

| 파일 | 문장 | 왜 |
|---|---|---|
| AGENTS.md · README.md | 「생성물 전에 갈라진 브랜치」 절(빠짐) | 마지막 단계에서 모듈 상태 기준으로 다시 정함 |
| `scripts/frontend/README.md` · `split-front.sh` 머리 | split-front 항목 | 마지막 PR 뒤 지움 |
| 템플릿 · 앱 4곳 | `styles/app.css` 언급 | 문구 결정 · 범위 밖 |

## 바꾼 파일

- 손: `scripts/frontend/split/{split-js.mjs(새), common.mjs(새), split-front.mjs, compare-js.mjs, split.config.json}` · `scripts/split-front.sh` · `scripts/frontend/{build-js.mjs, port-generated-edits.mjs, prettier.config.mjs(새), package.json(format:check --config)}` · `scripts/frontend/tests/{split-js.test.mjs(새), split-fixture.mjs(새), split-front.test.mjs, port-generated-edits.test.mjs, layout-lifecycle.test.mjs, res-order.test.mjs, res-debounce.test.mjs, room-settings.test.mjs}` · 문서 7개.
- 스크립트 출력: `backend/day/js/**`(40파일 · `core.js` 지움) · `split.counts.json` · `outputs.json`.
- 빌드 결과: `backend/day/static/day.js`.
- 안 건드림: `scripts/devtools/` · `.agents/` · 템플릿 · 파이썬 앱 코드 · CSS · `deploy/` · `.github/` · `medikit.*` · `htmx*` · `backend/tests/`(고칠 것 없었음).

## 못 한 것 · pending

- `npm run check`/`test` · `scripts/check.sh` · `scripts/test.sh` · 전체 pytest · Taut — 코디 몫(브리프).
- 브라우저 실행 · 화면 TestClient 새 시험 — 화면을 바꾸지 않음(템플릿 변경 0). 생성물은 설명되는 차이 목록뿐(가드 범위 외 동작 차이 0)이라 기존 화면 시험(795 안)으로 대신.
- `verification_*` 돌연변이 실제 실행(로컬 스택 필요) — 대상 글자 1번 확인으로 대신.
- node: 이 컴퓨터 PATH 의 node 는 v20.20(engines `>=22.15`) — 3단계와 같은 환경에서 돌림. 리눅스 · node 22 바이트 확인은 마지막 단계(코디 메모).

## 발견(고치지 않음)

1. `index.js` · `names.js` 에 주석을 두면 그 글자가 생성물 끝(모든 모듈 뒤 · `})();` 앞)에 남는다 — 그래서 두 파일은 주석 없이 낸다(뜻은 AGENTS.md).
2. 조사가 「순수」로 본 `resJson` 은 `res/phone.js`(예약 상태 쓰는 쪽)에 들어갔다 — 통짜에서 그 뒤 범위 사이에 있어서. 문진은 `names.js` 를 거쳐 가져오므로 실행 순서 · 동작은 같다. 옮기려면 dev 에서 자리를 옮겨야 한다.
3. 쓰기만 하는 교차 `let`(예 `mode` 류 — 실제는 `resFilter` · `resInCat` · `resScroll` · `refreshDeferred` · `resKeep` · `resDetailWant` …)은 이름은 안 내보내고 setter 만 내보낸다(필요한 것만).
4. 「웹 원장 호출 OS 알림」 머리(주석만 · S23)는 내용(알림 코드)이 `notify.js` 에 있는데 머리 주석 줄은 이어진 범위 규칙상 `customer-chart.js` 맨 앞에 남는다.
5. ⓖ 로 생성물 5줄(2875–2879)이 통짜보다 2칸 얕다 — 코드 공백이라 동작 같음 · 그 줄을 읽는 시험 · 돌연변이 0(git grep).
6. `split-js.mjs` 는 908줄 — 파이썬 1000줄 규칙 대상은 아니지만 커지면 나눌 후보.

## 마지막 단계에서 할 것(검수 §6-10 합침 · 추가 지시 02 기준으로 다시 씀)

1. 최신 dev 통짜에 `scripts/split-front.sh origin/dev` 다시 돌림 — exit 0 만 보지 말고 **`npm run lint` · `format:check` 도 돌린다**(값 쓰는 대입 · 78 반례 · lint 로만 드러나는 것). 새 setter · 수 기록 「check」 목록 · ⓒ' · ⓖ 줄 수 확인.
2. 다시 돌린 생성물에서 `verification_cases.py` `MUTATIONS` 의 `static/day.js` 대상 글자(`closed-dialog`)가 **1번** 나오는지 다시 센다.
3. dev 에 새로 생긴 교차 `+=` · `++` · 구조 분해 대입 · 시술실 `{ drag }` 줄임 속성 · 템플릿 `${}` 안 여러 줄 글자 · 화살표 스코프 `this`/`arguments` 는 「dev 에서 고쳐라」로 멈춘다 — **dev PR 이 하나 더 필요할 수 있으니** 마지막 날 전에 `--check` 로 미리 한 번 돌려 본다.
4. 「이 변경 전에 갈라진 브랜치」 절차를 다시 정해 AGENTS.md · README.md 에 넣고 실제로 돌려 봄 — 권하는 길: **그 브랜치를 옛 통짜에 적용 → 그 통짜에 `split-front.mjs` → 같은 base 통짜의 split 결과와 모듈 diff → 그 diff 를 적용**(setter · rename · 2칸을 사람이 맞출 일이 없다). 가장 싼 것은 마지막 날 전에 머지시키는 것.
5. 리눅스 · node 22.15 에서 `build-js.mjs --check` · `split-front.sh --check` 바이트 확인 + `--check` **두 번**(결정성).
6. W1 장치(lint `no-restricted-imports` · `test_web_rules` 의 `index.js`/`names.js` 모양 · 「모든 모듈이 names.js 에 한 번」)는 이번에 넣었다 — 마지막 PR 에 같이 들어가는지만 확인(통짜가 없어지면 관문 · `checkModules` 도 없어진다).
7. 편집기 Prettier(W3) — `backend/day/js/.prettierrc.json` 로 해결(이번) · 모듈 상태에서 처음 개발하는 사람 안내는 AGENTS.md · quality-gates.md 에 있음.
8. `scripts/frontend/README.md` · `split-front.sh` 의 split 항목 · `split/` 폴더 정리(마지막 PR 뒤).

---

## 추가 지시 02 반영 (검수 WARN W1~W4)

상태: done · 커밋 없음. 모듈은 손으로 안 고침 — `scripts/split-front.sh c8100058` 재실행 결과 JS · CSS `outputs unchanged`(이번 고침은 지금 통짜의 출력 글자를 바꾸지 않는다).

| # | 파일 | 고친 것 | 확인 |
|---|---|---|---|
| W1-1 | `scripts/frontend/eslint.config.mjs` | `backend/day/js/**`(`names.js` · `index.js` 제외)에 `no-restricted-imports` `patterns: [{ regex: "^(?!(?:\\./\|(?:\\.\\./)+)names\\.js$)" }]` — `import … from` · `import "…"` · `export … from` 모두 | 실측: 검수 재현대로 `ui/tip.js` 맨 위에 `import { syncPick as _sp } from "../board/doctor-call.js";` → `no-restricted-imports` 오류(1:1) · 되돌림. 시험 「lint: modules import only from names.js …」(ESLint API · 저장소 설정): 직접 import · `import "./x.js"` · `export * from "./y.js"` = 오류 줄 [1, 2, 4] · `./names.js` · `../names.js` 통과 · `names.js` 자체 통과 |
| W1-2 | `backend/tests/architecture/test_web_rules.py` 새 시험 `test_JS_진입은_names_js_한_줄이고_names_js_는_모든_모듈을_한_번씩_늘어놓는다` | `index.js` == `import "./names.js";\n` · `names.js` 는 `export * from "./…";` / `import "./…";` 줄만(빈 줄 · 주석 · 코드 금지) · 같은 모듈 두 번 금지 · `backend/day/js/**/*.js`(점 파일 · 점 폴더 · `index.js` · `names.js` · `header-comment.js` 제외) 집합 == `names.js` 집합 | 26 passed. 탐침: `js/zz-probe.js` 를 만들면 `빠짐 ['zz-probe.js']` 로 실패(확인 뒤 지움). ruff · format · mypy 통과 |
| W1 문서 | `AGENTS.md` 「웹 화면」 · `scripts/frontend/README.md` | 「이 규칙은 lint(`no-restricted-imports`)와 `test_web_rules.py` 가 지킨다」 | — |
| W2 | `split/split-js.mjs` `groupedOnly()` | 대입 바로 바깥의 `(`…`)` 가 그 대입만 싸는 묶음 괄호면(espree 토큰: 앞 토큰이 이름 · `)` · `]` · `?.` · `if`/`while`/`for`/`switch`/`catch`/`with`/`function`/`super`/`import` 가 아님) 바깥 괄호를 호출 괄호로: `if ((x = e))` → `if (setX(e))` · `() => (x = e)` → `() => setX(e)`(옛 화살표 갈래를 이것으로 합침). `if (x = e)` · `f(x = e)` 는 그 괄호가 문법 괄호라 안 건드림 | 시험 「an assignment whose value is used — the grouping parentheses become the call parentheses」: `if ((mode = "busy")) …` → `if (setMode("busy")) …` · setter 는 `return (mode = value);` · 그 모듈이 `prettier.check`(printWidth 78) 통과 · 관문 EQUAL |
| W3 | `backend/day/js/.prettierrc.json`(새 · 손 파일) `{ "printWidth": 78 }` · `scripts/frontend/prettier.config.mjs` 지움 · `package.json` `format:check` 에서 `--config` 뺌 | 한 곳만 남김 | `prettier --find-config-path backend/day/js/res/board.js` → `backend/day/js/.prettierrc.json`(레포 루트 · `scripts/frontend` 어디서든) · `.mjs` 는 설정 없음(기본 80) · `format:check` 바꿀 것 0 · `build-js.mjs --check` exit 0(점 파일이라 지문 그대로) · `split-front.sh c8100058` 뒤에도 파일 남음(옛 출력 지우기는 `.js` 만 · 「left alone」 알림도 없음). 문서: `quality-gates.md` · `scripts/frontend/README.md` 「손으로 둔 파일(split 출력 아님)」 · AGENTS.md 경로 |
| W4 | `split/split-js.mjs` 1단계 | 벗길 화살표 IIFE 스코프(중첩 화살표 포함 · 일반 `function` · 클래스 필드 · static 블록 안 제외)의 `this` · `arguments`(속성 이름 `a.arguments` · `{ arguments: 1 }` 제외) · `new.target` → 멈춤 「… in the arrow scope of <모듈> — its meaning changes when the IIFE is unwrapped …; rewrite it in dev」 | 시험 「this, arguments or new.target in the unwrapped arrow scope stop the split」: `const self = this;` · `() => arguments.length` 멈춤 · `function own() { return [this, arguments.length]; }` · `{ arguments: 1 }.arguments` 는 통과. 지금 통짜 0건(재실행 통과) · README 멈춤 목록에 더함 |

### 확인(끝)

| 무엇 | 결과 |
|---|---|
| `scripts/split-front.sh c8100058` | JS · CSS `outputs unchanged` · `generated day.js = monolith + explained differences (13643 lines)` · CSS `different 0` |
| `build-js.mjs --check` · `npm run lint` · `format:check` | exit 0 · exit 0 · 「All matched files use Prettier code style!」 |
| 스크립트 시험 3파일(`split-js` 9 · `split-front` · `port-generated-edits` 14) | 통과(JS 전체 안) |
| `test_web_rules.py` | 26 passed |
| JS 전체 1회(`--test-concurrency=2`) | **270/270**(267 + 새 3) |

바꾼 파일(이번): `scripts/frontend/{eslint.config.mjs, package.json, split/split-js.mjs, tests/split-js.test.mjs, README.md}` · `scripts/frontend/prettier.config.mjs`(지움) · `backend/day/js/.prettierrc.json`(새) · `backend/tests/architecture/test_web_rules.py` · `AGENTS.md` · `docs/development/quality-gates.md` · 리포트. 모듈 · 생성물 글자 변화 0.

발견: `split-js.mjs` 는 이제 약 1,000줄(파이썬 규칙 대상 아님) — 마지막 단계 뒤 지울 도구라 나누지 않음.
