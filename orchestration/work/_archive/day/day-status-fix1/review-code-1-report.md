# 리뷰 리포트 — day-status-fix1 / code 1 (2026-12-09)

대상: `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-status-fix1` · branch `kknaksss/day-status-fix1` · HEAD = base `4a507d0c` · 미커밋 diff 28 파일(+588 −108) + 새 시험 3 파일. 읽기만 했다(리포 파일 수정 0 · 로컬 스택 · KOS 호출 0).
기준: Issue #352 · #353 · SPEC(mediness#987 워크트리) spec-007 고침 21 · 003 ㉗ · 000 ⑲ · 011 고침 5 · 010 ⑥ · `_RESUME.md` §2 범위 표 · `code-1-contract-names.md` · 워커 보고 be · fe · app.

## 판정: FAIL (FAIL 1 · WARN 4)

A(A1 ~ A6) · B1 · B2 · B3 ② ④ · B4 의 「사이드만」 갈래는 SPEC 대로 들어왔다. 계약 이름은 코디가 고정한 그대로다. 막는 것은 **B3 ③ 부분 교체 경로에서 n분이 멈추는 것** 하나다. 시험은 이것을 보지 못한다.

---

## FAIL

### F1 — B3 ③ 부분 교체로 끼운 방 칸 · 사이드의 「n분」이 멈춘다 (경과 시계에 등록되지 않음)

- 자리: `backend/day/static/day.js:12819-12824`(`hbAdopt`) · `:12827-12861`(`hbMerge`) · `:12851` · `:12856`
- 원인 사슬:
  - 경과 글자(`.day-elapsed[data-day-since]`)는 `elapsed.register(root)` 로 등록된 요소만 1초마다 다시 그린다(`day.js:828-900`). 다시 훑는 경로는 없다.
  - `register` 를 부르는 곳은 공용 `init(root)` 하나다(`day.js:5664`). `init` 은 `htmx:afterSwap` · `htmx:oobAfterSwap` 에서만 돈다(`day.js:11102-11114` · `:11124`).
  - `hbMerge` 경로는 `e.detail.shouldSwap = false` 로 htmx 교체를 막는다. 그래서 `afterSwap` 이 오지 않고, `init` 도 돌지 않는다. 그 뒤 `replaceWith` 로 직접 끼운다.
  - `hbAdopt` 는 `htmx.process` 와 `htmx:load` 만 부른다. `htmx:load` 를 듣는 쪽에는 경과 등록이 없다(`htmx:load` 리스너는 `rqOpenOnLoad` · `hbOnFocusLoad` 둘뿐).
- 결과: 신호가 와서 **바뀐 방 칸**(고객 단계 · 붙은 직원 `mins()` — `hospital_board_plan.html:42` · `:56`)과 **사이드**(`hospital_board_side.html` · `hospital_board_detail.html` 의 `mins()`)는 서버가 그린 n분 글자에서 멈춘다. 옛 요소는 `isConnected` 검사로 시계에서 빠진다. 멈춘 글자는 다음 통째 교체(구역 탭 · 모양 변경)가 와야 풀린다.
- 근거: SPEC-011 §2 「실시간 갱신」 줄 238 「n분은 값이 바뀌지 않아도 흐른다 — **화면이 시각으로 계산한다**(고침 5 B3 ③)」 · Functional Rule 10 「n분 = 화면 계산」 · 케이스 줄 305 「n분만 흐름 → 화면이 n분 글자만 바꿈」 · 범위 표 B3 ③.
- 고칠 방향: 부분 교체로 끼운 요소마다 통째 교체와 같은 초기화를 태운다. 예를 들어 `hbAdopt` 가 끼운 뒤 공용 `init(el)`(최소한 `elapsed.register(el)`)을 부르게 하는 갈고리를 둔다. hb IIFE 에서 `init` 이 보이지 않으면 공용 쪽에 「끼움」 이벤트를 하나 두고 듣게 한다. `rsAdopt`(`:12561`)도 같은 갈고리를 쓰면 아래 W3 의 autofocus 도 같이 풀린다. 시험은 JS 행동 시험으로 둔다. `scripts/frontend/tests/hospital-board.test.mjs` 꼴로, 한 방만 바뀐 응답을 merge 한 뒤 그 칸의 `.day-elapsed` 가 1분 뒤 바뀌는지 본다.
- 사용자가 실물에서 만날 자리: 고객이 방에 들어오거나 단계가 바뀐 바로 그 칸이 「0분」에서 멈춘다. 다른 칸은 계속 흐른다. 방 상세가 열려 있으면 사이드의 「시술 중 n분」 · 「상담 중 n분」도 멈춘다. 원내 현황에서 가장 자주 보는 값이 조용히 틀린다.

---

## WARN

### W1 — B3 ② ③ · B4 의 JS 행동을 시험이 「글자 있음」으로만 본다 (조용히 통과하는 자리)

- 자리: `backend/tests/day/web/test_day_status_fix1_screen.py:322-329`. `"hbMerge" in js` · `"rsMerge" in js` · `addEventListener("htmx:afterSwap", …) in js` 같은 문자열 검사뿐이다.
- 판 번호 건너뛰기(`hbOnRefreshRequest`), 바뀐 방만 교체(`hbSig` · `hbMerge`), 시술실 관리 사이드만(`rsMerge`), 사이드 스크롤 유지는 행동 시험이 0이다. 이미 DOM 행동 시험 틀이 있다(`scripts/frontend/tests/hospital-board.test.mjs` — hb-fix-4 · hb-fix-5 가 htmx 이벤트를 쏘아 확인함). 그런데 쓰지 않았다. F1 이 초록으로 지나간 이유가 이것이다.
- 근거: 범위 표 B3 ② ③ · Issue #353 완료 조건 「신호 수 vs 실제 교체 수」 · reviewer rules 「빈 단언 · 조용히 통과하는 자리」.
- 고칠 방향: node 시험을 추가한다. 같은 판 신호는 `beforeRequest` 를 취소하는지, 한 방만 다른 응답은 그 칸만 `replaceWith` 되는지, n분만 다른 응답은 교체 0인지, 모양이 다르면 통째 교체인지, B4 같은 구역에서 방을 누르면 plan 노드가 그대로인지(`===`) 본다. FE 허용 경로에 `scripts/frontend/tests` 가 없었으면 코디가 경로를 연다.

### W2 — A2 `nowrap` 이 제자리(static) 목록에서는 가로로 넘친다 (고객 필터)

- 자리: `backend/day/styles/app.css:1027-1029`(`.day-combo__opt > span { white-space: nowrap }`). 맞물리는 자리는 `app.css:4861-4866`(`.cc-filter-box .day-combo__list:not([hidden]) { position: static; width: 100% }`)이다.
- 고객 필터의 「시술 필터」 · 「담당의 필터」(`customer_filters.html:23` · `:26`) 목록은 떠 있는 팝오버가 아니고 필터 상자 안에서 폭 100% 로 자리를 차지한다. 그래서 「글자만큼 넓어짐」이 될 수 없다. 긴 시술 이름은 이제 줄바꿈 없이 목록 안 가로 스크롤 · 잘림이 된다. 예전에는 꺾여서 다 보였다. 떠 있는 목록도 같은 문제가 있다. 글자가 `innerWidth − 24` 를 넘으면 말줄임 없이 가로 스크롤이 생긴다(`day.js:589` maxWidth).
- 근거: spec-007 §3 고침 21 A2 「쓰는 화면 전부 렌더 검수」 · delivery-1 A 완료 조건 목록에 「고객 필터」가 있음. FE 보고 「미결 — 렌더 캡처 QA 몫」.
- 고칠 방향: 이 자리를 QA 렌더 검수 필수 항목으로 둔다. 넘치면 제자리 목록(`.cc-filter-box`)이나 상한을 넘는 경우에 span `min-width:0; overflow:hidden; text-overflow:ellipsis` 를 준다. 글자를 꺾을지 말줄임할지는 SPEC 이 정하지 않았다(A2 는 「한 줄」만 말함). 코디가 판단한다.

### W3 — B4 부분 교체 경로가 htmx 교체 부수효과를 건너뛴다 (방 추가 · 타입 추가 이름 칸 autofocus)

- 자리: `backend/day/static/day.js:12561-12566`(`rsAdopt`) · `:12640-12653`(`rsOnBeforeSwap` 이 `shouldSwap=false`). 템플릿 `room_settings_side.html:81` · `:146` 은 `autofocus` 를 단다(new_room · new_type).
- 「방 추가」 · 「타입 추가」는 `data-day-rs-go` → `go(url, true)` 로 간다. 방은 `data-day-rs-new` 때문에 plan 만 갈아 끼우고, 타입은 모양이 같아 merge 된다. 두 경우 모두 사이드는 `replaceWith` 로 들어간다. htmx 교체가 아니어서 `[autofocus]` 포커스가 일어나지 않는다. 예전 통째 교체에서는 이름 칸에 바로 커서가 있었다.
- 근거: SPEC-010 개정 ⑥ — 사이드만 받는 것은 도면 · 줌 · 스크롤을 지키려는 것이다. 사이드 안 동작은 「지금 그대로」(S11g · S12c 그대로). 바뀌어도 된다는 문장은 없다.
- 고칠 방향: F1 과 같은 「끼운 뒤 초기화」 갈고리에서 끼운 조각의 `[autofocus]` 에 `focus()` 를 준다.

### W4 — B4 `rsPartial` 이 요청 하나에 묶이지 않은 전역 깃발이다 (저장 뒤 전체 교체가 깨질 수 있음)

- 자리: `backend/day/static/day.js:11840-11853`(`let rsPartial` · `go()` 가 세움) · `:12640-12645`(다음 `#room-settings` beforeSwap 이 소비).
- `go(url, true)` 요청이 네트워크 오류 · 중단으로 `beforeSwap` 없이 끝나면 깃발이 `true` 로 남는다. 그 다음 `#room-settings` 교체(저장 · 되돌리기 응답)가 merge 된다. 반대로 `reload()`(false) 직후 방을 누르면(true), 먼저 도착한 저장 응답이 partial 로 처리된다.
- 근거: SPEC-010 「화면 다시 그리기」 「저장 뒤 = 지금처럼 전체 교체(저장이 도면을 바꿀 수 있음)」 · Rule 13.
- 고칠 방향: 깃발을 요청에 싣는다. 예: `htmx.ajax` 에 `headers: {"X-Day-Rs-Partial": "1"}` 를 주고 `e.detail.requestConfig.headers` 로 판정한다. 또는 `htmx:sendError` · `htmx:afterRequest` 에서 지운다. 저장과 방 누르기가 겹칠 때 어느 쪽이 이기는지 시험에 넣는다.

---

## 범위 표 대조

| # | 결과 | 근거 · 자리 |
|---|---|---|
| A1 | 같음 | 성명 칸 = 두 칸 줄 반(`reservations_detail.html:184` kv_pair · `app.css` `.is-pair > .day-res-dt__v` grid 1fr 1fr) |
| A2 | 같음 · W2 | `day.js:582-589` minWidth = 트리거 · width auto · maxWidth = 화면 − 24 · 왼쪽 맞춤 유지(`:613`). 쓰는 곳 = 템플릿 12 파일(`ui.combobox` · `pick` · `f_select` · rs 사이드 자체 콤보가 모두 `.day-combo__list` → `placePop` 한 곳). 제자리 목록 = `.cc-filter-box`(W2) · kit `open=true` 견본(`day-pop--static`) |
| A3 | 같음 | ① grid 1fr 1fr · 들여쓰기 입력 8 = 콤보 8(`.day-input--ss` padding 8 · `.day-combo--ss` 8) ② 줄 순서 이름/발음 → 연락처 → SNS → 생년월일/성별 → 국적 · `.day-res-bk__ct` 반반 · 콤보 12 = 글 칸 12 ③ `cc-profile-pair--half` 세 짝 · 우편번호/주소 compact 그대로 · 입력 16 = 콤보 16. **세 모달 모두 같은 기준 — 빠진 것 없음** |
| A4 | 같음 | 보기 `{이름} / {발음 또는 —}` · 줄 이름 외국인 「성명(여권)/발음」 · 그 밖(내국인 · 국적 빈 고객 OQ-D90) 「이름/발음」 · 수정 두 칸 · 허용 칸(`reservation_customer.py:47-59`) · `profile_patch` 빈 값 None · 한도 150(`customer_profile.LIMITS`) · NUL 400 · 같으면 패치 없음 · `visitor_personal` 한 행(mapper `phoneticName` 기존) · 반영 대기 = 수정 단추 잠김(`reservations_detail.html:175`) + 서버 `require_ready` 409 · 연결 없음 = `apply_profile` 바로 · 앱 `phoneticName` null 기본 |
| A5 | 같음 | 웹 `reservations_detail.html:238` `{{ rv.date }} {{ rv.start }}` · 앱 `reservation_detail.dart:441` · `{시작}-{끝}` 잔존 grep 0(웹 템플릿 · 앱 lib) · 서버 `reservation.end` 그대로 |
| A6 | 같음(실물 미측정) | ① `.day-input--ss` padding 8 · ② 이름 칸 12 + 오른쪽 32. 실제 보이는지는 렌더 측정 필요(아래 실물 자리) |
| B1 | 같음 | `policies/hospital_board.py` `role_badge` · 고정 `COUNSELOR_BADGE` · `DOCTOR_BADGE` 삭제 · 시술 줄 `doctor_badge` · 템플릿 빈 글 = 이름만(`hospital_board_plan.html:42` · `hospital_board_detail.html:36` · `:46`). 고정 「원장」 · 「실장」 잔존 = 상담 섹션 역할 글자(`hospital_board_detail.html:24-25` — W1 처분 「그대로」) · 다른 화면(`base.html:59` · `board_chart_parts.html:20` · `customers_list.html:20`)은 B1 범위 밖 |
| B2 | 같음 | 코드 변경 없음 · 시험 고정 |
| B3 ① | 같음 | `hbOnAfterSwap`(`day.js:12889-12896`) 문서에서 `#hospital-board-main` 을 다시 찾음 · 첫 로드 `hbBoot` 유지 · merge 경로는 끼운 즉시 `hbPlace` |
| B3 ② | 같음 | 판 번호를 판보다 먼저 읽음(`routers/hospital_board.py:115`) · 신호 판 ≤ 가진 판 = `beforeRequest` 취소 · 본문 없음 · 가진 판 모름 = 받음 · 연결 직후 첫 이벤트 = current_version → 건너뜀 |
| B3 ③ | **다름 — F1** | 비교는 맞음(n분 · is-selected/is-focus · style · htmx 클래스 뺌 · 모양 다르면 통째). 끼운 칸의 n분 계산이 멈춤 |
| B3 ④ | 같음 | `reservations_streams.py:134` `board_only` · `reservation` 종류는 다른 날짜 최신화 전용(`board_events.reservation_changed`). 판 번호는 계속 올라가서 다음 `board` 신호가 받음 |
| B4 | 같음 · W3 · W4 | 방 누르기 · 목록 줄 · 칩 · 사이드바 탭 = merge(plan 노드 유지 · 클래스 · 자식만) · 구역 탭 = `dayRsPlan` 다름 → 통째 + 사이드 스크롤 유지 · 저장 · 되돌리기 = `reload()` 통째 · guard 먼저 그대로 · `HX-Replace-Url` 반영 · 열린 dialog 유지 |

## 계약 · 경계

- 계약 이름(`code-1-contract-names.md` 1 ~ 4) = 그대로. `detail.customer.name_pronunciation` · `customer_form.name_pronunciation` · form `name_pronunciation` · 앱 `customer.phoneticName` · `doctor_badge` · `data-day-hb-version` · `board_only`.
- 층 경계: BE 는 `routers/reservation_customer.py` 허용 칸만 고쳤다(지시서 허용). FE 는 `routers/hospital_board.py` · `reservations_streams.py` 를 고쳤다(코디 고정). `tests/architecture/test_screen_copy.py` 한 줄은 코디 허락(FE 보고). migration 없음. 새 KOS 경로 없음. ext `end` · 서버 `reservation.end` 그대로.
- 웹 규칙: 인라인 `<script` · `style=` 0. 빌드된 CSS(`day.css`)는 `app.css` 와 짝이 맞고 source-sha 가 갱신됐다. 새 화면 글자는 SPEC 글자뿐(「성명(여권)/발음」 · 「이름/발음」 · 「—」 · aria 「발음」).
- 계층: router 가 DB 를 직접 만지지 않음(`board_events.current_version` = service). policies 는 순수 함수를 유지한다.

## 직원이 실물에서 만날 자리

1. **(F1)** 원내 현황에서 방금 바뀐 방 칸 · 열린 방 상세의 n분이 멈춘다. 다른 칸은 흐르니 어긋나 보인다.
2. **(W3)** 시술실 관리 「방 추가」 · 「타입 추가」를 누른 뒤 이름 칸에 커서가 없다. 한 번 더 눌러야 입력된다.
3. **(W2)** 고객 목록 필터의 시술 · 담당의 목록에서 긴 이름이 잘리거나 목록에 가로 스크롤이 생긴다.
4. **A6 ① 미측정**: 예약 상세 수정 「생년월일/성별」 반 칸 안에는 `ms-input` gap 16 + 달력 단추 16 + 좌우 8 이 들어간다. 「YYYY.MM.DD」 가 다 보이는지는 모달 폭에 달렸다 — QA 가 1440 · 좁은 창 두 폭에서 캡처로 확인한다.
5. 예약 상세 수정의 첫 줄이 이제 내국인에게도 있다. 내국인 이름 수정이 KOS `profile.name` 을 쓴다(OQ-D83 닫음 · 의도대로). 실수로 이름을 고치면 KOS 에 반영된다는 점을 사용자 보고 때 알린다.
6. 모든 떠 있는 콤보 목록이 트리거보다 넓어질 수 있다(의도). 화면 오른쪽 끝 콤보는 목록이 왼쪽으로 당겨진다.
7. 원내 현황 붙은 직원 배지가 「관리자」 · 「상담총괄실장」 같은 실제 직무 이름이 된다. 직무 없는 직원은 이름만 나온다.

## 참고 (기존 부채 · 사소)

- 원내 현황 응답 순서 경쟁(기존): 구역 탭 요청(`data-day-hb-go` · hx-sync 없음)이 진행 중일 때 옛 주소로 나간 SSE 다시 받기 응답이 늦게 오면 옛 구역으로 되돌아간다. 예전 통째 교체에서도 같았다. 이번 merge 는 사이드만 방 누르기 직후의 늦은 응답에서 고른 칸 `is-selected` 를 옛 사이드와 섞을 수 있다(낮음).
- 같은 판 건너뛰기가 `beforeRequest` 에서 취소되므로 `hx-sync=replace` 가 진행 중 요청을 먼저 끊는 순서인지 확인하면 좋다. 지금 버전 체계(신호마다 판이 오름)에서는 진행 중일 때 ≤ 가진 판 신호가 올 길이 사실상 없다.
- 주석 어긋남: `reservations_detail.html:182` 「수정 칸 4줄」(이제 5줄) · `hospital_board_detail.html:4` 「[원장] 이름」(이제 직무 이름).
- `.day-input--ss` padding 변경은 전역 클래스다. 쓰는 곳은 예약 상세 수정 칸과 kit 「E06 헤더 검색 28」 견본뿐이다(grep).
- `profile_patch` 발음 NUL 오류의 detail 글이 「too long」이다(화면 글자 아님 · 사소).
- 진행 중 오류: infra 시험(`board/test_reservation_pronunciation_flow.py`)은 이 검수 환경에 DB 가 없어 4 skipped 다. BE 보고의 격리 인프라 4 passed 를 인용한다.

## 검증 수치 (이 검수에서 1회 실행)

| 명령 | 결과 |
|---|---|
| `cd backend && uv run pytest -q tests/day/test_hospital_board_rules.py tests/day/test_reservation_pronunciation_rules.py tests/day/web/test_day_status_fix1_screen.py tests/day/web/test_reservation_detail_screen.py tests/day/web/test_reservation_fix3_screen.py tests/architecture/test_screen_copy.py` | **82 passed** |
| `uv run pytest -q tests/day/board/test_reservation_pronunciation_flow.py`(DB 없음) | 4 skipped(infra — BE 보고 격리 4 passed) |
| `uv run ruff check` · `ruff format --check`(바뀐 · 새 .py 15) | 0 · 15 formatted |
| `uv run mypy backend/day` | Success: 485 source files |
| `app/ flutter analyze`(fvm 3.44.8) | No issues found |
| grep `{시작}-{끝}` 잔존(웹 템플릿 · 앱 lib) | 0 |
| grep 고정 배지 `COUNSELOR_BADGE` · `DOCTOR_BADGE` · `job("원장")` | 0 |
| 검수 뒤 `git status` | 검수가 만든 변경 0(리포 파일 그대로) |
