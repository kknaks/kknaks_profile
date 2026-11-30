# 리뷰 리포트 — day-agency-request / 코드 검수 2 · 고침 6 ~ 8 (2026-11-29)

- 역할: day `reviewer` · read-only. 코드 워크트리 `CENTURION_DAY/day-agency-request`(미커밋)는 고치지 않았다. 검수 전후 `git status` 는 61줄로 같다.
- 정본: SPEC-008 개정 ① 고침 6 ~ 8(spec 워크트리 `ef2233fd` · 008:52-56 · :303 · :307 · :437-441 · :716 · 케이스 :946-956), 코디 지시 `be-fix-4-instructions.md` · `be-fix-4-addendum.md` · `fix6-addendum-2.md` · `fe-fix-4-instructions.md`, BE 보고 `be-fix-4-report.md`, FE 보고 `frontend-wp3-report.md` 「고침 6」.
- 줄 번호는 지금 워크트리 파일 기준이다.

## 판정: **WARN** (FAIL 0 · WARN 5 — 모두 가벼움 · 실물 E2E 를 막지 않음)

| # | 파일:줄 | 무엇이 | 근거 | 제안 |
|---|---|---|---|---|
| W1 | `tests/day/test_agency_day_summary.py` · `test_agency_day_rules.py:77` | **「예약 현황과 같다」를 직접 보여 주는 시험이 없다.** 같은 DB 상태에서 예약 현황 `board()` 의 `rows` · 열 `gray_spans` 를 A4 의 `rows[].startMin` · `closed` 와 나란히 맞춰 보는 시험이 없다. 지금 시험은 손으로 셈한 기대값(07:00 ~ 23:00 · closed 표)과 비교한다. 규칙 시험 :77 의 `found.gray == board.gray_spans(...)` 는 같은 함수를 두 번 부른 것이라 증명이 되지 않는다. 코드는 같은 함수를 부르므로 지금은 같다(아래 축 1). 다만 나중에 `board()` 의 줄 늘림 기준(`_seat_visits` 필터)이 바뀌어도 A4 시험은 깨지지 않는다 | `reservations.py:343-346`(`grid = row_starts(..., min(seat_visits))`) ↔ `reservation_hours.py` `earliest_start`(별도 SQL) | infra 시험 하나 더: 같은 `w.hospital` · 같은 날을 `queries.reservations.day_rows` → `policies.reservations.board()` 로 그려 `[r.start_min for r in board.rows]` == A4 `startMin`, 열마다 `gray_spans` 로 셈한 「전부 덮임」 == A4 `closed` 를 단언한다(07:40 취소 예약 경우 포함) |
| W2 | `services/agency_reads.py:82` → `queries/reservation_hours.py` `earliest_start` | **줄을 늘리는 이른 예약을 예약 현황과 다른 SQL 로 읽는다.** 예약 현황은 `day_rows` 방문(Customer inner join · `deleted_at` · 날짜 창) → `_seat_visits`(살아 있는 그룹)를 쓴다. A4 는 `min(reserved_start_at)` + 살아 있는 그룹 join 을 쓰고 Customer join 이 없다. `Visit.customer_id` 는 `nullable=False`(`models/visit.py:82`)라 **지금 결과는 같다**. 하지만 「다시 짓지 말고 불러 써라」의 글자로 보면 이 한 곳만 새로 지은 셈이다 | review-doc-4 「참고」 끝 줄과 같은 자리 | 이번 판은 그대로 두어도 된다. W1 의 대조 시험이 있으면 갈라짐을 잡는다. 나중에 `_seat_visits` 기준이 바뀔 때 같이 고치도록 `earliest_start` docstring 에 「`_seat_visits` 와 같은 거름 — 바꾸면 같이」 한 줄 |
| W3 | `static/day.js:7164`(`mine = m >= start && m < start + 60`) | **FE 의 줄 구간이 SPEC 고침 8 ③과 한 경우에서 다르다.** SPEC 008:440 · :716 · 케이스 :954 는 `[startMin, 다음 줄 startMin)` 이다. FE 는 칸 누르기의 「그 줄 첫 `times`」(:7180)와 고른 줄 강조에 `[startMin, +60)` 을 쓴다. 자정에서 잘린 첫 줄(예: 00:30 오픈 · 00:10 예약 → 줄 0 · 30 · 90)에서 0 줄을 누르면 00:40 같은 **다음 줄의 시각**이 들어가고, 두 줄이 같이 강조된다. 아주 드물다 | `agency_day.py:41-42`(BE = 다음 줄 시작) · FE 보고 「그 줄 [startMin, +60)」 | `sum.rows` 의 다음 줄 `startMin`(마지막 = 1440)을 끝으로 쓴다. 시험 픽스처에 30분짜리 첫 줄 하나 |
| W4 | `presentation/agency_text.py:131` `"past": "—"` | **`T.past` 잔재.** day.js 에는 이제 쓰는 곳이 없다(`.past` grep 0 · 6062 ~ 8670). 하지만 글자 표와 페이지 설정에는 「—」가 남아 있다. 사용자가 「이거는 머야?」라고 짚은 글자다 | grep | 키를 지운다. 화면 글자 시험이 키 목록을 고정하면 거기서도 뺀다 |
| W5 | `static/day.js:7448-7460`(날짜 · 시각 콤보 한 `label` 안) | **시각 콤보에 접근 이름이 없다.** 병원 `pick` 매크로는 트리거에 `aria-label` 을 둔다(`reservations_book.html:20`). 에이전시 콤보는 `aria-label` 없이 `label.day-ag-fld` 로 감싸기만 한다. `label` 은 첫 labelable 자손에만 이름을 준다. 그래서 「내원 일시」 칸의 시각 트리거는 화면 읽기에서 지금 값(「선택」)으로만 읽힌다. 「연락처」 칸(:7406-7421)에서는 국가번호 콤보가 이름을 가져가므로 번호 입력은 placeholder 로만 읽힌다. 눈에 보이는 동작은 같다 | `ui.html:136` `aria-label` 선택 인자 · pick :20 | `combo_` 가 `aria-label` 을 받게 하고 있는 글자(`T.visitAt` · `T.group` 등)를 넘긴다. 새 글자는 없다 |

## 축별 결과

| # | 축 | 결과 | 근거 |
|---|---|---|---|
| 1 | A4 가 예약 현황 함수를 불러 쓰는가 | **PASS**(W2 한 곳 빼고) | 줄 = `reservation_layout.row_starts`(`agency_day.py:41`) · 운영 시작 = `reservations.opening_hours`(`:40` · `_hours` 이름만 바꿈 · 동작 같음 diff 확인) · 회색 = `reservations.gray_spans`(`:81`) · 날 창 = `day_window` · 시작 시각 = `reservation_detail.slots`(`:85` · 병원 등록 `services/reservation_detail.py:299` 와 같은 함수 · 같은 인자). 시간표 · 휴무 = 예약 현황 `day_rows` 에서 뗀 `timetable_rows` · `day_off_rows` 를 둘이 같이 부름(`agency_reads.py:66-68` · `queries/reservations.py:132-133`). 줄 끝 = 다음 줄 시작 · 마지막 24:00 = 예약 현황 `layout_rows`(`reservation_layout.py:260-263`)와 같음 |
| 1a | 같은 날 · 같은 병원이면 줄 경계 · 회색이 같은가 | 코드상 같음 · **시험 증명 없음(W1)** | 이른 예약: 예약 현황 = 살아 있는 그룹 방문 · 시작 `max(0, …)` · 취소 · 노쇼 포함. A4 = 같은 거름(W2) · `max(0, …)`(`agency_reads.py:85`). 그룹 열 순서 = 둘 다 `sort_order, created_at, id`. `today`/`now_min` = 둘 다 병원 시각 `local_now` 로 셈 |
| 1b | 병원 2열 U-6 | **PASS** | `FIRST_HOUR, LAST_HOUR = 10, 22` 그대로 · `hour_counts` 는 `counted_starts`(같은 거름: 지워지지 않음 · 그날 · 취소 · 노쇼 뺌) 위에 정시로 묶음 · `test_reservation_requests_screen` 통과 |
| 1c | 예약 현황 회귀(`queries.reservations` 에서 뗀 함수) | **PASS** | 뗀 두 쿼리는 원래 식과 글자로 같다(`live_group` 서브쿼리 → `_live_groups(hospital_id)` · 거름 · 창 같음). `opening_hours` 는 이름만 바뀜. `reservation_detail.kos_phone` 삭제는 고침 5(phone)의 일이고 호출자 0(grep). `test_reservation_queries`(쿼리 수 포함) · `test_reservation_rules` · `web/test_reservations_screen` · companion · detail 화면 통과 |
| 2 | SPEC 고침 8 글 ↔ BE | **PASS** | ① `times` = `slots` 중 `gray_spans`(쉬는 시간 포함)에 든 시작 · 지금 이전 뺌 = `agency_day.py:92` · 008:716 · 케이스 :952. ② 줄 늘림 = 취소 · 노쇼 포함 = `earliest_start`(상태 거름 없음) · 케이스 :953 · infra 시험 07:40 취소 → 07:00 줄 · `counts` 0. ③ 구간 `[startMin, 다음 줄)` = `rows` zip · `counts` 의 `begin <= minute < end`. 케이스 :946 ~ :954 를 손으로 따져 봄: 09:30 오픈 → 09:30 · 10:30 … · 23:30 ✓ / 꺼짐 = 전부 closed · 행 없음 = 휴무만 ✓ / 오늘 14:20 → 14:00 전 회색 · 13:30 줄 열림 ✓ / 지난 날 = 운영 끝까지 · times 빈 목록(`start <= now`) ✓ / 00:30 오픈 · 00:10 → 0 · 30 · 90 ✓. 작은 차이: SPEC 「지금보다 이른 시작 뺌」 ↔ 코드 `start <= now`(바로 지금과 같은 시작도 뺌 · 초 단위라 실제 차이 없음) |
| 3a | 에이전시 폼 select 0개 | **PASS** | `startAgency`(day.js 6062 ~ 8670) · `agency.html` 에서 `"select"` · `<select` grep 0. 콤보 10개(`combo_` 호출 :7399 ~ :7500 = 국적 · 성별 · 국가번호 · SNS · 날짜 · 시각 · 그룹 · 원장 · 상담사 · 통역) |
| 3b | day-combo = 병원 예약 등록과 같은 부품 | **PASS**(W5 접근 이름 빼고) | DOM = `ui.html:134-144` combobox · `reservations_book.html:18-27` pick 과 같음(div[data-day-combo] · hidden input · trigger[data-day-pop] · `.day-pop.day-combo__list[role=listbox]` · `.day-combo__opt[aria-selected]` + check). 열기 · ↑↓ · 바깥 · 체크 = 문서 공용 `togglePop`(:452) · `pickOption`(:530)이 맡음(새 부품 없음). 아이콘 별칭 `combo-chevron` → `chevron-down-20` 16 · `combo-check` → `check` 16(`agency.html:14-15`) = pick 과 같은 크기 |
| 3c | 시각 = 그룹 times · 그룹 바꾸면 비움 · 그룹 없으면 못 고름 | **PASS** | `timesOf`(:7075) = 폼 날짜 A4 의 그 그룹 `times` · `fitTime`(:7084) = 그룹 바뀜(:7265) · 날짜 A4 도착(:7072) 때 목록에 없으면 비움 · 시각 트리거 `disabled = !v.group`(:7459). 참고: 고친 요청 불러오기처럼 지금 값이 목록에 없으면 그 값을 목록에 하나 더함(:7348-7349 · 지난 시각은 보내기 전 `errPast` 가 막음) |
| 3d | closed 칸 = 예약 현황 회색 클래스 · 못 누름 | **PASS** | `td.day-ag-off > div.day-res-gray`(:7174-7177 · 예약 현황 `reservations_parts.html:124` 와 같은 클래스) · 버튼 · 숫자 없음. CSS = `.day-res-gray`(app.css:3361 · absolute · `--ms-gray-100`) + `td.day-ag-off { position: relative; height: 40px }` · `.day-ag-off > .day-res-gray { inset: 4px 2px; border-radius: 4px }`(:8671-8678 · 토큰만 · 새 색 없음) |
| 3e | `T.past` / `isPast` 잔재 | **WARN(W4)** | `T.past` 쓰임 0 · 글자 표에 키 남음. `isPast` 는 카드 「늦음」(:6804) · 보내기 전 `errPast`(:6964)에만 남음 = 고침 6 범위 밖 · 정상 |
| 3f | 새 화면 글자 0 · 손 CSS · 인라인 0 | **PASS** | agency 영역 day.js 에 `style=` · `.style.` · `innerHTML` 0 · `agency.html` 0. CSS 는 원본 `styles/app.css` 에만 더함(빌드된 `day.css` 는 FE 가 다시 빌드 · CSS `--check` 는 코디 `check.sh` 몫). 새 글자 키 없음(쓰는 키 = `choose` · `visitAt` · `group` 등 기존) |
| 4 | FE ↔ BE 계약 | **PASS**(W3 구간 빼고) | BE 스키마 `ExtDayGroup{groupId, name, times: list[str]}` · `ExtDayRow{startMin: int, counts: list[int], closed: list[bool]}`(`schemas/ext_agency.py:80-98`). FE 픽스처(`agency-form.test.mjs:18-25`) = `{groupId, name, times:["HH:MM"]}` · `{startMin, counts, closed}` — 이름 · 모양 같음. FE 는 `times` 를 `.slice(0, 5)` 로 읽어 BE `f"{start:%H:%M}"` 와 맞음. 픽스처는 손으로 만든 것이라 BE 응답에서 나온 것은 아님 — 옛 `hour` 응답이면 줄 머리가 00:00(FE 보고 「주의」) · BE 는 이미 `startMin` 만 냄 |

## 시험 (관련만 · 전체 `check.sh` 는 코디)

- `scripts/test.sh -q`(격리 인프라): agency_day_rules · agency_day_summary · agency_flow · agency_rules · ext_contract · reservation_detail_rules · reservation_queries · reservation_request_flow · reservation_request_rules · reservation_rules · web/agency_page · web/reservation_page · web/reservations_screen · web/reservation_requests_screen · web/reservations_companion_screen · web/reservation_detail_screen · architecture 전체 → **584 passed · 0 failed**.
- `node --test tests/*.test.mjs`(scripts/frontend) → **149 passed · 0 failed**(agency-form 3 포함).
- 로컬 compose · 사용자 포트 11040 · 공유 DB 는 쓰지 않았다.

## 실제로 쓸 때 부딪힐 자리

1. **쉬는 시간 · 휴무 시각이 에이전시 목록에서는 빠지고 병원 등록 목록에는 보인다**(고침 8 결정 · 병원 화면 안 바꿈). 병원 직원이 에이전시 요청을 받아 「13:00 은 왜 못 골랐지」라고 물을 수 있다. 의도된 차이다.
2. **오늘 11:20 이면 11시 줄은 열려 있어도 11:00 · 11:10 은 시각 목록에 없다.** 칸을 누르면 그 줄 첫 남은 시각(11:30)이 들어간다. 남은 시각이 없으면 비운다. 예약 현황과 같은 판정이다.
3. **운영 끝 뒤 줄은 회색이 아니라 숫자 0 이 보이고, 누르면 시각을 비운다**(예약 현황 그대로 · SPEC 케이스 :946). 처음 보는 사람은 「눌렀는데 시각이 안 들어간다」고 느낄 수 있다.
4. 30초 갱신 중에 시각이 지나도 이미 고른 시각은 지우지 않는다. 보낼 때 `errPast` 가 막는다.
5. 07:40 취소 예약 하나가 표 맨 위에 07:00 · 08:00 회색 줄 두 개를 만든다(예약 현황과 같음).

## BE 반영 (W1 · W2 · 미커밋)

- **W1** — `tests/day/test_agency_day_summary.py::test_A4_줄_닫힘이_예약_현황_board_와_같다_대조`(infra). 같은 병원 · 같은 날을 `queries.reservations.day_rows` → `policies.reservations.board()` 로 그리고 A4(키 호출)와 맞춘다: `[r.start_min for r in board.rows]` == `startMin` · 열 순서 == `groups` · 줄마다 열 `gray_spans` 가 `[start_min, end_min)` 를 다 덮음 == `closed`. 상황 = 시간표 없는 그룹 · 09:30 ~ 19:00 그룹 · 12:00 ~ 15:30 휴무 그룹 · 07:40 취소 예약 · 앞날 + 지난 날(같은 요일). 기대값을 손으로 셈하지 않는다 — 줄 첫 시작만 따로 확인(앞날 07:30 · 지난 날 09:30).
- **W2** — `queries/reservation_hours.py` `earliest_start` docstring 에 「`_seat_visits`(+ `day_rows` 방문 거름)와 같은 거름 — 바꾸면 같이 · 대조 시험이 갈라짐을 잡는다」.
- 검증: `scripts/test.sh -q` agency_day_summary · agency_day_rules · agency_flow · reservation_queries → 17 passed · ruff · ruff format · mypy 통과. W3 ~ W5 = FE 몫(안 건드림).

## FE 반영 — W3 · W4 · W5 (frontend · task_9fb50b6bf5ca · 미커밋)
- W3: static/day.js sumView 줄 구간 = [startMin, 다음 줄 startMin) · 마지막 줄 = 1440(BE agency_day 와 같음). 칸 누르기 「그 줄 첫 times」 · 고른 줄 강조(is-req) 둘 다 이 구간. 시험 agency-form.test.mjs 새 1개 = 줄 0 · 30 · 90(30분짜리 첫 줄): 0 줄 누르면 시각 비움(00:40 안 들어감) · 30 줄 = 00:30 · 그 줄만 강조 · 마지막 줄 = 01:40.
- W4: presentation/agency_text.py "past": "—" 지움. 화면 글자 시험은 키 목록을 고정하지 않음(표를 읽음) — 고칠 곳 없음. /agency 고정본(fixtures/agency-page.html) 다시 씀(설정 글자에서 past 빠짐).
- W5: 콤보 트리거 · 목록에 aria-label(병원 pick 처럼) — 있는 글자만: 국적 · 성별 · 연락처(국가번호) · SNS · 내원 일시(날짜 · 시각 둘 다 — 따로 쓸 글자 없음) · 예약 그룹 · 지정 원장 · 지정 상담사 · 통역 언어. 번호 입력 = 「연락처 번호」(T.contact + T.number) · SNS 아이디 입력 = 「SNS 아이디」(T.sns + T.account). 새 글자 0. 시험 = 첫 시험에 이름 단언 추가.
- 검증: node 150 passed(에이전시 4) · web 301 passed · test_screen_copy 3 passed · eslint · stylelint · prettier · ruff 통과.
