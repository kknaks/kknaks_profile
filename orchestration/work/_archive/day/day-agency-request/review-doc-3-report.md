# 리뷰 리포트 — day-agency-request / doc 검수 3 · SPEC-008 개정 ① 고침 6 (2026-11-29)

- 역할: day `reviewer_doc` · read-only · 대상 = spec 워크트리 `day-agency-request-spec` 커밋 `f76526aa`(PR #973 위 · `spec-008` 28줄 · `log.md` 3줄)
- 대조: `planner-fix-6-instructions.md` · `be-fix-4-addendum.md`(줄 시작 = `row_starts`) · DAY-SPEC-006(`spec-006-reservation-board.md`) · 코드 `CENTURION_DAY/day-agency-request` — `backend/day/policies/reservations.py`(워크트리 · BE 미커밋 변경 = `_hours` → `opening_hours` 이름만) · `policies/reservation_layout.py:127-135` `row_starts` · `policies/reservation_detail.py:223-235` `slots` · `services/reservation_detail.py:288-311` `_book_values` · `templates/partials/reservations_book.html:25`
- 줄 번호 = 워크트리 현재 파일(「008」 = `products/day/20-spec/spec-008-reservation-request.md` · 「006」 = `spec-006-reservation-board.md`)

## 판정: **WARN** (FAIL 0 · WARN 3)

고침 6 은 코디 지시를 빠짐없이 옮겼다. 다만 지시에 적힌 셈(「든 정시」 · 「운영 끝 뒤 회색」)이 실제 예약 현황 코드와 두 군데에서 다르다. SPEC 이 「예약 현황과 같은 기준」이라고 적었으니 사용자가 말한 「동일」과는 어긋난다(W3-1 · W3-2). 보충(row_starts)은 SPEC 에 빠져 있다(W3-3).

| # | 파일:줄 | 무엇이 | 근거 | 고칠 방향 |
|---|---|---|---|---|
| W3-1 | 008:303(AG-T2) · 008:434(U-A7) · 008:712(A4 `rows`) · 008:942(케이스 「09:30 그룹 → `rows` = 9시 ~ 23시」) · 머리 008:52 | **운영 시작이 정각이 아닐 때 줄 경계가 예약 현황과 다르다.** SPEC 은 줄 = 「가장 이른 운영 시작이 **든 정시**부터」(09:30 → 09:00 · 10:00 …)라고 적었다. 예약 현황은 줄 = **운영 시작 분부터 1시간씩**(09:30 · 10:30 …)이고, 마지막 줄은 24:00 에서 잘린다. 그런데 SPEC 은 이 셈을 「예약 현황 `_hours` · `DEFAULT_OPEN_MIN` 과 같음」이라고 적었다. `_hours` 는 분 값을 줄 뿐이고, 줄을 만드는 건 `row_starts(open_min, …)` 다(내림 없음) | `reservations.py:343-346` `grid = row_starts(open_min …)` · `reservation_layout.py:129-133` `range(first, DAY_MINUTES, ROW_MINUTES)` · 006:635 「오픈이 정각이 아님(09:30) → 행 경계 = 09:30 · 10:30 …」(Rule 15 ⓙ) · 006:63 ② | 둘 중 하나를 코디가 고른다. ⓐ 정말 같게: `rows[].hour`(정수)를 `startMin`(분)으로 바꾸고 줄 = `row_starts` 경계로 한다. 그러면 `counts` 도 그 경계로 센다(U-6 의 정시 셈과는 달라짐). ⓑ 정시 줄을 그대로 둠: 「예약 현황과 같음」을 「줄 시작 = 예약 현황 오픈 시각이 든 정시(정각 아닌 오픈은 예약 현황과 경계가 다름 · 받아들임)」로 고쳐 적는다. 지금 글은 「같다」고 하면서 셈은 다르다 |
| W3-2 | 008:303 · 008:434 · 008:712(`closed` 정의) · 008:942 · 008:943 | **회색 판정이 예약 현황보다 넓다.** SPEC 은 ① 운영 끝 뒤와 ② 그 요일 시간표 행이 없는 그룹도 회색으로 칠한다. 그러면서 「DAY-SPEC-006 예약 현황 회색과 같은 판정」이라고 적었다. 예약 현황 기준은 이렇다. 「운영 끝 뒤는 회색이 아니다」(시안 L318 · 「Figma 실수 — 없앰」). 「그 요일 시간표 행이 없으면 회색 없음 · 휴무만」. 지난 날도 운영 끝까지만 칠한다. SPEC 의 A4 줄은 `gray_spans` 에 두 조건을 더한다고 정확히 적었다. 다만 화면 글(AG-T2 · U-A7)은 「같은 판정」이라고 해서 서로 어긋난다 | `reservations.py:137-159` `gray_spans` docstring 「시간표 행 없음 = … 회색 없음(휴무만). 운영 끝 뒤는 회색이 아니다」 · 006:204 ⑤ · 006:206 · 006:404 「행 없음 = 회색 없음(R33)」 | 코디 지시(「운영 시간 밖 · 휴무」)는 더 넓게 칠하는 쪽이다. 그걸 따른다면 AG-T2 · U-A7 의 「같은 판정」을 「예약 현황 회색(`gray_spans`) + 운영 끝 뒤 + 시간표 행 없음(에이전시는 못 고르는 칸이라 더 칠함 · 고침 6)」으로 고쳐 적는다. 정말 같게 하려면 두 조건을 뺀다. 이 경우 회색 아닌 칸을 눌러도 `times` 가 없을 수 있고, 이건 「시각 비움」 줄(008:436)이 이미 감싼다. 덤: 「운영 끝 뒤」가 한 시간을 **다** 덮어야 회색인지 글로 적는다(케이스 008:942 는 그렇게 읽힘 · 예: 끝 17:30 → 17시 줄 열림) |
| W3-3 | 008:712(A4 `rows`) · 008:303 · 008:434 · 케이스(008:942 ~ 946) | **보충(`be-fix-4-addendum.md`)이 SPEC 에 없다.** 예약 현황은 운영 시작보다 이른 예약이 있으면 줄을 1시간씩 위로 늘린다(`row_starts` 의 `earliest_start`). SPEC A4 `rows` 는 「가장 이른 `start_time` 이 든 정시부터」만 적었다. 이른 예약이 있는 날에 SPEC 대로 구현하면 그 예약이 표에 안 나오고, BE 보충대로 구현하면 SPEC 과 다르다 | `reservation_layout.py:129-132` `while first > earliest_start: first -= ROW_MINUTES` · `reservations.py:343-346` · 006:633 「오픈 전 예약이 있으면 오픈 시각에서 1시간씩 앞으로」(Rule 15 ⓘ) · 보충 「그런 칸은 회색이어도 숫자는 셈 · `closed` 판정만 지금 규칙 그대로(회색이면 숫자 없음)」 | A4 `rows` 줄에 「줄 시작 = 운영 시작 · 그날 가장 이른 예약(취소 · 노쇼 빼는지도 적을 것 — 예약 현황 `seat_visits` 기준) 중 이른 쪽이 든 정시(예약 현황 `row_starts` 와 같은 셈)」를 더한다. 케이스 한 줄도 더한다(예: 오픈 09:30 · 07:40 예약 → `rows` 7시부터 · 7 ~ 8시 칸 `closed` true · `counts` 는 셈). W3-1 의 ⓐ/ⓑ 고르기와 함께 정한다(ⓐ면 경계 = 08:30 · 07:30 …) |

## 축별 결과

| 축 | 결과 | 메모 |
|---|---|---|
| ① 고침 6 ↔ 예약 현황 줄 · 회색 | **WARN** | 맞는 것: 켜진 시간표 · `start_time` 있는 것만 · 가장 이른 시작 · 없으면 08:00(`DEFAULT_OPEN_MIN` `reservations.py:54`) · 24:00 전까지 · 꺼진 요일 = 하루 전부 · 쉬는 시간 · 휴무 · 오늘 = 지금 든 정시 전(`now_min // 60 * 60` `:157`) · 지난 날 회색 · `closed` 를 서버가 셈(화면이 다시 셈 안 함 — 006 R45 와 같은 꼴). 다른 것 = W3-1(정각 아닌 오픈 경계) · W3-2(운영 끝 뒤 · 행 없음) · W3-3(이른 예약 늘림). 머리 008:52 가 든 `time_gray_spans`(왼쪽 시간 칸 회색)는 본문 어디에도 쓰이지 않는다. 에이전시 표는 칸 회색만 쓰니 근거 목록에서 빼도 된다(지적 아님) |
| ① `times` | PASS(메모) | `slots`(`reservation_detail.py:223-235` — 시작부터 간격씩 · 시작 + 간격 ≤ 끝 · 시작/끝 없으면 빈 목록)와 같은 셈. `_book_values`(`services/reservation_detail.py:295-300`)처럼 켜진 · 지워지지 않은 시간표만 씀. 병원 등록 창은 휴무 · 지난 시각을 빼지 않는다. SPEC 은 「같은 셈 … 에서 휴무 · 지난 시각 뺌」이라고 **뺀다고 적었으니** 말은 맞다(코디 지시 그대로). E1 서버 검사(지난 시각 400)와도 맞물림 |
| ① 폼 `day-combo` · 그룹에 묶인 시각 | PASS | 병원 등록 = `day-combo__opt` + `data-day-res-slot-group`(그룹 다르면 `hidden`) · `day.js:3554-3555`(origin/dev) — 008:299 · :436-437 · 케이스 008:947-948 과 같은 동작 |
| ② A4 하위 호환 · 링키 | PASS | 칸을 더하기만 함(`groups[].times` · `rows[].closed`) · 기존 `groupId` · `name` · `hour` · `counts` 그대로(008:712). `rows` 범위가 10 ~ 22 고정에서 바뀌긴 했지만 A4 는 개정 ① 에서 새로 생긴 경로이고 #973 이 머지 전이라 이미 쓰는 호출자가 없다. 링키 쪽 변화 0 — 링키가 부르는 E1 ~ E8 · `/availability`(「안 건드림」 008:712) · `/clinics/{id}/staff` 는 이번 diff 에 없음. W3-1 ⓐ를 고르면 `hour` → `startMin` 으로 칸 모양이 바뀌니 그때 하위 호환을 다시 볼 것 |
| ③ 병원 2열 U-6 안 바뀜 | PASS | diff 덩어리 = 008:49 · :294 · :346 · :372 · :427 · :704 · :934 뿐 · U-6(008:121 RW-22 · :238 · 「10:00 ~ 22:00」) 그대로 · 코드 `read_day` `FIRST_HOUR` ~ `LAST_HOUR` 그대로. U-A7 의 「병원 2열과 **같은 숫자**」(008:433)는 두 표에 다 있는 시간 줄에서는 맞다. 에이전시 표에만 있는 줄(8 · 9 · 23시 등)은 같은 셈을 넓힌 것이다. 단 W3-1 ⓐ면 경계가 달라져 이 말이 깨지니 그때 고칠 것 |
| ④ 새 화면 글자 0 | PASS | 글자 표(008:378)는 「지난 시각 「—」」에 취소선만 그었다 · 회색 = 글자 없음 · 「시각 비움」 · 「못 고름」 = 글자 없음 · 비움 목록(008:381) 그대로 · 시안 표 줄(008:351)도 새 글자 없음 |
| ⑤ 보충 `row_starts` | **WARN(W3-3)** | 위 표 |
| 기록 · lint | PASS | 머리 고침 이력(008:52) · 시안 차이 표(008:351) · 케이스 7줄(008:942-948) · `log.md:17` 한 줄 · `last_updated` 2026-11-29. `python3 scripts/lint-pipeline.py --strict` → exit 0 · 0 error · 263 warning · **products/day 줄 0** |

## 참고(지적 아님)

- 머리 008:52 가 든 이름 `_hours` 는 origin/dev 이름이다. BE 워크트리에서는 `opening_hours` 로 바꾸는 중이다(미커밋 diff). spec-sync 때 맞추면 된다.
- 지난 날 `counts` 는 그대로 세고 `closed` 로 숨긴다(008:945). W3-3 의 「회색이어도 숫자는 셈」과 같은 꼴이라 맞다.
