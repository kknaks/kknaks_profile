# 원내 현황 시안 — 구현 가능성 조사 (화면 요소 ↔ 데이터 원천 · read-only)

- 조사일: 2026-12-08 · researcher 워커 · task_8bb8fdd2ef35
- 코드: CENTURION_DAY 워크트리 `day-room-settings` = **`1d527c15`**(#335 시술실 관리 · dev `6536b08f` 위 · 머지 전). 아래 `파일:줄` 은 모두 `backend/day/` 기준 이 sha 다. 읽기만 했다.
- 시안(정본): `design/hospital-board-v2.html` · `design/hb-journey.js` · `design/board-data.js` · `design/rooms-data.js` · 비교 `design/customer-card-compare.html`(줄 머리 `cond` = 시안이 가정한 데이터 조건 · 1219-1221 · 1288-1344 · 1397-1437).
- 결정: `_RESUME.md` §2 12-07 ~ 12-08 행.
- 앞 조사 인용(다시 캐지 않음): `survey-room-db-report.md` = **DB §n** · `survey-room-type-report.md` = **TYPE §n** · `survey-impl-report.md` = **IMPL §n** · `survey-board-wire-report.md` = **WIRE §n**.
- DB: dev(`day_dev`) · ssh `day-db` 터널 · `default_transaction_read_only=on` 확인 · 개수만. dev alembic = `0040`(0041 room_type 은 아직 dev DB 에 없다).
- 개인정보 · 비밀값 없음. 직무 이름(병원 설정값)만 옮겼다.
- 판정 낱말: **있음**(지금 칸 · 쿼리로 그대로) · **가공**(칸은 있고 묶음 · 계산 · 쿼리가 새로) · **새로 필요**(저장할 칸 · 표가 없다) · **원천 없음**(DAY 가 받을 길이 없다 — 추정 금지).

---

## 0. 요약

1. **도면 · 고객 블록 · 고객 탭 · 방 상세는 거의 전부 지금 DB 로 된다(있음 · 가공).** 방 · 구역 · grid · 룸 타입 · 정원은 #335 가 넣은 칸이고, 고객 · 상태 · 방 · 상담사 · 시술 줄 · 호출 · 점유는 시술 현황 `load_world` 가 이미 한 번에 읽는다. 새로 짤 것은 「방 → 고객 · 직원」 묶는 presentation 과 화면이다.
2. **「상태 n분」은 칸 하나로 된다 — `visit.flow_step_at`**(`models/visit.py:102`). KOS 동기화는 KOS 의 단계 바뀐 시각(`flowStepUpdatedDateTimeUtc` · `emr/kos/mapper.py:599`)을 이 칸에 쓰고, DAY 조작은 같은 칸에 `now` 를 쓴다(`services/board_transactions.py:466-480`). dev 에서 원내 6단계 방문 888건 모두 값이 있다. 다만 **지금 예약 현황 원내 현황 쿼리는 이 칸을 읽지 않는다.**
3. **원천이 약하거나 없는 것 셋:** ① **원장 상담**(상담 진행 중 원장) — DAY 원장 호출은 늘 시술 줄에 붙고(dev 호출 94건 전부 시술 대기 · 시술 진행 때), 상담 단계 원장은 `consultation.doctor_id`(KOS 상담 기록 · 시각 없음 · dev 32/485)뿐이다. ② **시술 진행의 「붙은 간호 · 관리」** — DAY [시작]을 누른 줄만 안다(KOS 는 시작을 모른다 · TYPE §3-2). ③ **같은 단계가 여러 방 규칙에 걸릴 때 어느 칸에 앉히나** — 고객 타입 방 `customer_scope` 와 혼합 방 `visit.room_id` 가 겹친다(§1 ⑨ ~ ⑪).
4. **새로 저장할 것은 둘뿐이다: 자리 비움 · 오늘 출근(스케줄).** 둘 다 DAY 전용(KOS 쓰기 없음)이다. 스케줄의 실데이터 열쇠(KOS 계정 id)는 `external_ref(entity_type='staff')` 로 DAY `staff.id` 에 그대로 이어진다(dev staff 85/85 연결 · DAY 직원 = KOS `account/v2/get-accounts` · `emr/kos/__init__.py:90`).
5. **실시간은 기존 병원 채널(`board_events`)로 된다.** 예약 현황 SSE 와 같은 꼴로 붙이면 된다. **신호를 안 내는 변화:** KOS 수납 · 구매 동기화(`emr_sale_sync`) · 설정 「시술실 관리」 저장 · (새로 만들) 자리 비움 · 스케줄. 앞 둘은 지금 예약 현황 원내 현황 금액도 같은 상태다.

---

## 1. 도면 방 칸

| # | 요소(시안) | 원천 | 지금 읽는 쿼리 | 판정 |
|---|---|---|---|---|
| ① | 구역 탭 · 순서 | `zone.title · sort_order`(KOS 동기화) | `queries/room_settings.py:60` `load`(설정 화면용 · #335) | 있음 |
| ② | 도면 모눈 열 × 행 | `zone.grid_cols · grid_rows`(`models/room.py:67-68` · NULL = 8 × 9 · OQ-RS-7) | 같은 `load` | 있음 |
| ③ | 방 자리 · 크기 | `room.grid_x/y/w/h`(`models/room.py:85-88` · `grid_x` NULL = 도면에 안 놓임 · w/h NULL = 1) | 같은 `load` | 있음 |
| ④ | 룸 타입(직원 / 고객 / 혼합) | `room.room_type_id`(`:83`) → `room_type.occupant_kind · customer_scope`(`:96-104`) · 직무 `room_type_job_role`(`:107-113` · 읽을 때 `job_role.deleted_at IS NULL`) | 같은 `load` | 있음 |
| ⑤ | 정원 · 트윈 2칸 · 빈 침대 점선 | `room.capacity`(`:84`) · `grid_w = 2` | 같은 `load` | 있음. 시안 규칙 「`w ≥ 2 ∧ cap > 1` 이면 좌우 2칸 · 빈 침대 = 점선」(`hospital-board-v2.html` roomBody)은 화면 계산 |
| ⑥ | 타입 없는 방 | `room_type_id IS NULL` | — | 있음. 결정 = 「혼합처럼」(배정 목록 기준 · `_RESUME` §2 12-07) — 원내 현황도 같은 규칙인지는 시안이 따른다(`mixed = !t \|\| …`) |
| ⑦ | 혼합 방 고객 | `visit.room_id = 방`(`models/visit.py:110`) · 오늘 · 취소/노쇼 제외 | `queries/board.py:101-113` `load_world`(방문 ⨝ 고객 ⨝ 방 이름) · 「방별 순」 `presentation/board_room_view.py:86-133` 이 방 → 방문을 이미 묶는다 | 가공(방 칸용 묶음 새로 · §1 ⑨) |
| ⑧ | 빈 관리실(이름 비활성) | 위 고객 0 ∧ 점유 0 | 계산 | 가공 |
| ⑨ | **어느 단계를 방에 앉히나** | 두 규칙이 있다. ⓐ 코드 `ROOM_TAKEN_STEPS` = 접수 · 상담 대기 · 상담 진행 · 시술 대기 · 시술 진행(귀가 대기 뺌 · `policies/board_rule_values.py:29-42`) ⓑ 룸 타입 `customer_scope`(시안 시술실 = 상담 대기 · 상담 · 시술 대기 · 시술 — 접수 없음 · `rooms-data.js` t6) | — | **정할 것**(§9 N3). 비교 파일 「접수(방 있음)」 줄(1292)은 방에 앉히지만 시안 타입 t6 범위에는 접수가 없다 |
| ⑩ | 점유 중 · {이름} | 「열린 방 배정 작업의 방 ≠ 카드 지금 방」(`policies/board_room_rules.py:40-54` `hold_room` · 귀가 대기는 안 셈) | `load_world`(작업) · `board_room_view.py:112-120` | 있음 |
| ⑪ | 귀가 대기 → 방에서 빠져 접수대기로 | 혼합 방: `ROOM_TAKEN_STEPS` 에 귀가 대기 없음 → 방 칸에서 빠진다(위 ⑨ⓐ). 고객 방: `flow_step ∈ customer_scope`(접수대기 t4 = 접수 · 귀가 대기) | `load_world` 방문 `flow_step` | 가공. **고객 타입 방이 둘 이상이고 범위가 겹치면 어느 방에 둘지 규칙이 없다**(§9 N4). dev 귀가 대기 69건 중 62건은 `room_id` 가 남아 있다 — 혼합 방 거름을 `room_id` 만으로 하면 다시 방에 앉는다 |
| ⑫ | 고객 방 한 줄(이름 · 상태 · n분) | 위 ⑪ · n분 = §2 ⑤ | — | 가공 |
| ⑬ | 직원 방(의국 · 데스크) 이름 | 타입 직무 ∋ `staff.job_role_id` ∧ 활성 ∧ 시스템 아님 ∧ **오늘 출근** ∧ 자리 비움 아님 ∧ 다른 방 응대 중 아님(결정 design-35) | `load_staff`(`queries/board.py:438-453`)는 `job_role_id` 를 싣지 않는다(IMPL §6-2) | 직무 거름 = 가공 · **출근 · 자리 비움 = 새로 필요**(§6) |
| ⑭ | 놓이지 않은 방 · 「미사용」 구역 방에 앉은 고객 | `grid_x IS NULL` 방은 그리지 않는다(시안 `ROOMS = x != null`) | — | **그 방의 고객은 도면에 안 보인다**(고객 탭엔 보임). 처리 규칙 없음(§9 N5) |

---

## 2. 고객 블록(방 칸 · 공용 `block`)

| # | 요소 | 원천 | 지금 읽는 곳 | 판정 |
|---|---|---|---|---|
| ① | 한국어 이름(볼드) | `customer.name_pronunciation`(`models/customer.py:55`) | `load_world` `phonetic_name`(`queries/board.py:152`) · 원내 현황 탭 `name = name_pronunciation or name`(`policies/reservation_inhouse.py:145`) | 있음. 발음 이름이 비면 무엇을 쓰나는 지금 규칙(성명으로 대신)을 따른다 |
| ② | 국적(회색) | `customer.nationality`(코드 · `:61`) → `nation_name`(`policies/reservation_detail.py:178`) | `load_world` `nationality` · 원내 현황 탭은 **접수 단계만** 싣는다(`policies/reservation_inhouse.py:155`) | 있음(단계 조건만 바꿈) |
| ③ | 영문 성명 | `customer.name`(`:54`) | `load_world` `customer_name` | 있음 |
| ④ | 상태 배지 | `visit.flow_step` | `load_world` | 있음 |
| ⑤ | **상태 n분** | **`visit.flow_step_at`**(`models/visit.py:102`) | `load_world` 는 `Visit` 행 전체를 읽어 값은 손에 있다(`queries/board.py:104`) — `BoardVisitData` 에 싣지 않을 뿐. 원내 현황 탭 `_visits`(`queries/reservation_inhouse.py:69-80`)는 이 칸을 안 읽는다 | 가공(칸 싣기만) |

⑤ 세부 — 「KOS 가 바꾼 시각 · DAY 가 바꾼 시각을 같은 칸으로 모을 수 있나」:

| 누가 바꿨나 | 어디에 쓰나 | 근거 |
|---|---|---|
| KOS(동기화) | `visit.flow_step_at` = KOS `flowStepUpdatedDateTimeUtc`. KOS 가 시각을 안 주면 동기화가 그 회차 읽기 시작 시각(`snapshot_started_at`). 이력은 `visit_flow_log(source=external, changed_at = flow_step_at or now)` | `emr/kos/mapper.py:599` · `emr/sync_schedules.py:255-262 · 278 · 308 · 320-333` |
| DAY 조작(판 · 예약 상세) | 같은 칸 `flow_step_at = now` + `visit_flow_log(source=day, actor_staff_id)` | `services/board_transactions.py:466-480` |
| 차티 상담 시작(ext) | 같은 칸(`started_at`) | `services/ext_charty.py:97 · 137 · 168` |
| 반영 대기 쓰기가 있는 동안 | 동기화는 앞 값을 둔다(`hold_step`) — 덮이지 않음 | `emr/sync_schedules.py:276-278` |

→ **이미 한 칸에 모인다.** 새 칸 · 새 계산이 필요 없다. 주의 둘: ⓐ DAY 쓰기는 KOS 확인 뒤 다음 동기화에서 KOS 시각으로 다시 덮일 수 있다(같은 순간이라 몇 초 차이 · 확인 안 됨: KOS 가 쓰기 받은 시각을 `flowStepUpdatedDateTimeUtc` 로 돌려주는지). ⓑ 시술 현황 「방별 순」은 `flow_step_at` 대신 `visit_flow_log` 최신 행을 따로 읽는다(`queries/board.py:291-339` `load_room_view`) — 같은 값을 두 원천에서 읽는 셈이다. 원내 현황은 하나를 고르면 된다(§9 N8).

dev 값(개수): 원내 6단계 방문 = 접수 232 · 상담 대기 64 · 상담 진행 375 · 시술 대기 100 · 시술 진행 48 · 귀가 대기 69 — **`flow_step_at` 빈 행 0**. `visit_flow_log` 출처 = external 2,001 · day 129.

---

## 3. 방에 붙은 직원(결정 표 규칙 · `hb-journey.js` `attached` · `activity`)

| 단계 | 시안 규칙 | 원천 | KOS 에서 바뀐 경우 | n분(하는 일 시간) | 판정 |
|---|---|---|---|---|---|
| 상담 대기 | [실장] 배정 상담사 | `consultation.counselor_id` 첫 줄(상담 시작 순) → 없으면 `visit.consultation_info_counselor_id`(`queries/board.py:65-80` · `policies/reservation_staff.py:28` `counselor_name`) | **잡힌다.** DAY 예약 상세 [상담 대기] · 상담사 바꾸기도 KOS 상담 쓰기 → 확인 → 동기화로 같은 `consultation` 행에 온다(`services/reservation_care_writes.py:328-365`). KOS 에서 직접 바꾼 것도 동기화 `_apply_consultations` 로 온다(DB §7-1 ①) | 시안 = 배지 없음 | 있음 |
| 상담 진행 · 실장 | [실장] 상담 중 n분 | 위와 같은 상담사 | 같음 | `flow_step_at`(상담 진행 된 때). `consultation.started_at` 은 **상담 기록이 생긴 때**라(상담 대기에 이미 생김) 쓰면 안 된다 — 확인: dev 상담 485건 모두 `started_at` 있음 · 상담 대기 방문에도 있음 | 있음 |
| 상담 진행 · 원장 | [원장] 상담 중 n분(「원장 상담 = 호출 수락」) | **DAY 에 「상담 중 원장 호출 · 수락」 길이 없다.** 원장 호출은 늘 시술 줄에 붙는다(`doctor_call_task` · `services/kos_calls.py` 머리말 ①~⑧). dev 호출 97건 중 단계가 확인된 94건 = 시술 대기 76 · 시술 진행 18 · **상담 0** · 줄 없는 호출 3. 남는 원천 = `consultation.doctor_id`(KOS 상담 기록의 「상담 의사」 · dev 32/485) · `visit.consultation_info_doctor_id`(dev 22/1603) — **둘 다 시각 없고, 상담이 끝나도 남는다** | KOS 상담 기록에 의사를 넣으면 동기화로 온다 | 원천 없음(시각) | **원천 약함**(§9 N1) |
| 시술 대기 | 없음(호출 원장 · 준비 간호 안 보임) | — | — | — | 있음(그리지 않음) |
| 시술 진행 · 원장 | [원장] 시술 중 n분 | `doctor_status` = 진행 중 줄의 집도의 · 수락 원장(`policies/board_rules.py:150-165`) · 줄 = `visit_task.started_at` 있음 ∧ 미완료 | **KOS 수락은 잡힌다**: KOS 에서 READY 로 바뀌고 원장 집도의면 DAY 수락 행 + 바로 시작(`task.auto_start` · `services/kos_calls.py` 머리말 ⑤ · `services/board_tasks.begin_task`). KOS 에는 「진행 중」 상태가 없다(`ready · not_started · done · canceled` · TYPE §3-2) | `visit_task.started_at`(`models/task.py:135`) 또는 `flow_step_at` — 시안은 `c.min`(= 상태 n분) | 있음(진행 = DAY 시작 줄만) |
| 시술 진행 · 간호 / 피부관리 | [간호]/[피부관리] 시작한 사람 | **시작한 직원은 `visit_task_staff` 에 바로 안 남는다.** 남는 곳 = `event_log(type ∈ task.start · task.quick_start, actor_staff_id, payload.taskId)` · 완료 때 KOS 담당자 쓰기 → 동기화 뒤 `visit_task_staff(role=assignee)`(DB §7-1 ④) | **못 잡는다.** KOS 에서 시작한 줄은 DAY 에 시작 기록이 없다(prod 시술 진행 줄 123 중 `started_at` 45 · DB §7) | `visit_task.started_at` | 가공(`event_log` 읽기 새로) · KOS 시작분은 원천 없음(§9 N2) |
| 귀가 대기 · 접수 | 없음 | — | — | — | 있음 |

dev `event_log`(개수): `task.start` 120 · `task.quick_start` 30 · `call.create` 79 · `call.accept` 58 — 모두 `actor_staff_id` 있음(호출 1건 빼고). KOS 에서 건 호출의 `called_by_staff_id` 는 시스템 계정이다(`_RESUME` §2 12-07 · `kos_calls.py` ⑧).

---

## 4. 고객 탭(= 예약 현황 오른쪽 「원내 현황」 갈아 끼움)

지금 경로: `services/reservations.py:85-106` → `queries/reservation_inhouse.py:115` `inhouse_rows` → `policies/reservation_inhouse.py:121` `inhouse` → `presentation/reservation_inhouse.py:12` `inhouse_view` → `templates/partials/reservations_parts.html:211-258`(`inhouse_panel` · `inhouse_card`). 앱 계약에도 실린다: `schemas/reservations.py:133-136 · 160 · 210`(`GET /api/reservations` · 앱은 이 칸을 그리지 않음 — `app/` 에 `inhouse` 0건).

| # | 요소(시안 `card`) | 원천 | 지금 | 바꿀 곳 | 판정 |
|---|---|---|---|---|---|
| ① | 칩 건수 「접수 · 3」 | `InhouseChipData.count` 이미 계산(`policies/reservation_inhouse.py:163-170`) · 계약에도 있음(`schemas/reservations.py:212-213`) | 템플릿이 `chip.label` 만 그린다(`reservations_parts.html:217`) | 템플릿 한 줄 | 있음 |
| ② | 한국어 이름 + 영문 성명 | `name_pronunciation` · `name` | `name` 하나로 합쳐 싣는다(`policies/reservation_inhouse.py:145`) | DTO · policy · view · 계약 칸 추가 | 가공 |
| ③ | 상태 · **n분** | `flow_step_at` | 안 읽음(`queries/reservation_inhouse.py:69-80` · 표에서 넘겨받는 `_from_board` 도 `ReservationVisitRowData` 라 이 칸 없음 · `:40-56`) | 쿼리 2곳(`_visits` · 예약 표 방문 행) · DTO · view | 가공 |
| ④ | 관리실(방 이름) | `visit.room_id → room.title` | 안 읽음 | 쿼리 ⨝ room · DTO | 가공 |
| ⑤ | 국적(모든 단계) | `customer.nationality` | 접수만(`:155`) | policy 조건 | 있음 |
| ⑥ | 상담 줄 「실장 · 원장」 | 실장 = 있음(`counselor_of` · `:63`). 원장 = 시술 줄 담당 원장(`load_tasks` 집도의 · `doctor_call_accept`) + 상담 원장(§3 N1) | 실장만 | 쿼리(원장) 새로 · 원장 쪽은 `queries/board.py` `load_tasks`(`:342`) · `load_calls`(`:386`) 재사용 가능 | 가공(시술 원장) · 상담 원장 = 원천 약함 |
| ⑦ | **금액 3줄을 상담 대기부터** | `visit_amounts`(`policies/reservation_amounts.py:62`) — 수납 · 구매 · 거래 · 수납필요 줄 | `AMOUNT_STAGES = {시술 대기, 시술 진행, 귀가 대기}`(`policies/reservation_inhouse.py:53`) · `amounts = … if state in AMOUNT_STAGES else None`(`:140`) · 템플릿 `{% if c.amounts %}`(`reservations_parts.html:250-254`) | policy 상수 1곳(「접수 아니면 늘」 · 0 원 포함) · 모듈 머리말(`:10`) · 시험 `tests/day/test_reservation_inhouse_rules.py` · 예약 상세 수납(`policies/reservation_treatments.py:8` 「수납 = 원내 현황 금액」은 같은 함수만 씀 — 단계 조건 없음) | 있음(조건만) |
| ⑧ | 「수납 완료」 배지 뺌 · 「수납 필요」만 | `payment_done`(`policies/reservation_inhouse.py:150-153`) | 템플릿이 둘 다 그린다(`reservations_parts.html:240-241`) | 템플릿 1줄(계약 칸 `paymentDone` 은 둘지 뺄지 · 앱 계약) | 있음 |
| ⑨ | 순서 | 지금 = 「전체」 수납 필요 먼저 → 단계 → 예약 시각(`:126-148`). 시안 원내 현황 고객 탭 = 진행 시간 긴 순(`custList` `byMin`) | — | 예약 현황 순서를 바꿀지(§9 N9) | 정할 것 |
| ⑩ | 카드 누름 → 예약 상세 | 지금 카드는 누르기 없음(R47 · `reservations_parts.html:208-209`) | — | 시안 `card` 에도 동작 없음 | 있음(그대로) |

금액 뜻: `total`(결제 총액) = 수납 + 미수 · 수납 = 그날 실입금(선불카드 · 시술권 차감 제외) · 미수 = 수납필요 옵션가 + VAT + 결제 전 잔액(`policies/reservation_amounts.py` · 사용자 결정 11-23). 상담 진행 중엔 구매 · 수납필요 줄이 없으면 0 원이 나온다(결정 「금액 없으면 0 원」과 맞음).

---

## 5. 방 상세 탭(`hb-journey.js` `panel` · `journey`)

| # | 섹션 · 요소 | 원천 | 지금 읽는 곳 | 판정 |
|---|---|---|---|---|
| ① | 머리: 방 이름 · 「사용 중」(모두 귀가 대기면 비움) · 닫기 | 방 · 방문 단계 | §1 | 가공 |
| ② | 고객 카드 = 고객 탭 카드 그대로 | §4 | — | 가공(§4 와 같은 값) |
| ③ | 상담 · 실장 | §3 상담사 | `counselor_rows` | 있음 |
| ④ | 상담 · 원장(「상담했으면」 `t.dc`) | §3 N1 | — | 원천 약함 |
| ⑤ | 상담 · 오더 메모 | `visit.procedure_order_note`(`models/visit.py:107` · KOS 동기화 · 반영 대기 중엔 DAY 값 둠 `sync_schedules.py:313`) | `load_world` `order_memo`(`queries/board.py:157`) | 있음 |
| ⑥ | 시술 = **오늘 받는 시술만** | 오늘 방문의 살아 있는 `visit_task`(「방 배정」 뺌 · `is_room_assign`). 예약 상세 「오늘 ✓」(`policies/reservation_treatments.py:122` `today = bool(states)`)도 **그 방문 작업이 붙은 줄**이다 — 같은 원천 | `load_tasks`(`queries/board.py:342-381`) | 가공 |
| ⑦ | 줄 = 상품명 – 진료항목 | `visit_task.option_title` · `medical_service_title` · `title`(스냅샷 · `models/task.py:102-104`) | `load_tasks` 는 `title` 만 싣는다 | 가공(DTO 칸 둘 추가). 시안 `n`(상품) · `med`(진료항목)과 세 칸의 대응은 예약 상세 `snapshot_lines`(`policies/reservation_treatments.py:195~`)가 쓰는 쪽을 따르면 된다 — **어느 칸이 「상품명」인지 화면 대조는 확인 안 됨** |
| ⑧ | 회차 n/m | `visit_task.ticket_round_current · ticket_round_total`(`models/task.py:110-111`) | 안 실음 | 가공 |
| ⑨ | 상태 배지 시술 전 / 시술 중 / 시술 종료 | `status = done` → 종료 · `started_at` 있음 → 중 · 그 밖 → 전(예약 상세 `_task_state` `policies/reservation_treatments.py:95-98` 와 같은 꼴) | `load_tasks` | 있음. **KOS 에서만 진행한 줄은 「시술 전」으로 보인다**(시작 기록 없음 · §3) |
| ⑩ | [원장] 담당 원장 | `BoardRules.task_doctor`(`policies/board_rules.py:139-148` — 유효 호출의 수락 원장 → 없으면 KOS 집도의) | `load_tasks` · `load_calls` | 있음 |
| ⑪ | 직원(지금 붙은 사람 + 하는 일 n분) | §3 | — | 가공(+ N1 · N2) |
| ⑫ | 점유 칸 「점유 중 · {이름}」 | §1 ⑩ | — | 있음 |

---

## 6. 직원 탭

| # | 요소 | 원천 | 판정 |
|---|---|---|---|
| ① | 묶음 = KOS 직무 그대로 | `staff.job_role_id → job_role.name`(`models/staff.py:56 · 65-76` · KOS 주인). dev 살아 있는 직무 15개 · 활성 직원 있는 것 14개(경영지원 · 관리자 · 간호 · 마케팅 · 코디 · 피부관리 · 상담총괄실장 · CS팀 · 마취과 · 대표원장 · 상담실장 · 원장 · ADMIN · 촬영팀 · OWNER 0명). 시안 묶음 6(원장 · 총괄실장 · 상담실장 · 코디 · 간호 · 피부관리)은 가짜 이름이다 | 가공(`load_staff` 에 `job_role_id` · 이름 싣기). **묶음 순서 칸이 없다**(job_role 에 정렬 칸 없음) → §9 N10 |
| ② | 직원 목록 = 오늘 출근자 | 스케줄 | **새로 필요**(§6-2) |
| ③ | 상태 「상담 중 n분」(실장 · 원장) | 실장 = 상담 진행 방문의 상담사(§3) · n = `flow_step_at`. 원장 = §3 N1 | 가공 · 원장 상담 = 원천 약함 |
| ④ | 「시술 중 n분」 | 원장 = `doctor_status = doing`(`board_rules.py:150-165`) · 간호/관리 = 시작한 직원(§3 N2) · n = `visit_task.started_at` | 가공 |
| ⑤ | 「호출 중 n분」(원장) | `doctor_call.target_staff_id` · `closed_at IS NULL` · 그 호출에 수락 없음 · n = `doctor_call.created_at`(`models/task.py:223-236`) · 전체 호출(`kind=all`)은 대상 없음 | `load_calls`(`queries/board.py:386-430`) | 있음(가공) |
| ⑥ | 위치(방 이름) | 위 ③ ~ ⑤ 의 방문 `room_title` · `doctor_status` 가 방 이름을 이미 돌려준다 | 있음 |
| ⑦ | 「근무 중」 | 출근 ∧ ③ ~ ⑤ ∧ 자리 비움 없음 | 가공(출근 필요) |
| ⑧ | **자리 비움 n분 · [자리 비움] / [복귀]** · 상담 중 · 시술 중이면 못 누름 | DAY 에 칸 · 표 · 이벤트 종류 없음(`models` · `enums` grep 0) | **새로 필요**(§6-1) |
| ⑨ | 한 사람은 한 곳(직원 방 = 출근 − 자리 비움 − 다른 방 응대 중) | ② · ③ ~ ⑤ · ⑧ 계산 | 가공 |

### 6-1. 자리 비움 — 최소안(결정 아님 · 선택지)

PRD 2-2: 그날 상태만 · 다음 날 모두 근무 중 · 누구나 누구 줄이든 누름 · 상담 중 · 시술 중이면 못 누름(WIRE §2). 다른 화면 반영(실장 고르기 「(자리 비움)」 · 원장 호출 목록에서 뺌)은 결정 ⑦ 범위 밖.

| 안 | 저장 | 쓰기 경로 | 영향 |
|---|---|---|---|
| **A. 새 표 `staff_away`** | `id · hospital_id · staff_id(FK) · started_at · ended_at NULL · started_by_staff_id · ended_by_staff_id` + 공통 시각 · `live_unique` 와 같은 꼴의 부분 유일 인덱스 「`staff_id` · `ended_at IS NULL` · 살아 있는 행」(열린 자리 비움 하나) | `POST /hospital-board/staff/{id}/away` · `…/back` → 직원 잠금(또는 유일 인덱스 충돌) → 상담 중 · 시술 중 검사(`load_world` 규칙) → 행 INSERT / `ended_at` UPDATE + `event_log(type=staff.away / staff.back)` 커밋 → `board_events.board_changed`. **DAY 전용 쓰기 = 큐 없이 바로 confirmed**(스펙 §2.2.0 · IMPL §4-1) | 「다음 날 리셋」= 읽을 때 `started_at ≥ 오늘 0시` 만 본다(지운 작업 없음). 하루 기록이 남아 나중 「휴게 2시간」 고도화(`_RESUME` §2 12-07)에 쓸 수 있다. 동시 누름은 인덱스가 막는다(AGENTS 「사전 조회만으로 보호하지 않는다」) |
| B. `event_log` 만 | 새 표 없음. 상태 = 그 직원 오늘 마지막 `staff.away / back` 이벤트 | 위와 같은 라우트 · event 행만 | migration 없음. 대신 「지금 자리 비움인가」가 매번 이벤트 최신 행 찾기 · 동시 누름 막을 제약이 없다(잠금 따로 필요) · `event_log` 에 `staff_id` 칸이 없어 payload 로 찾음(`actor_staff_id` 는 누른 사람) |
| C. `staff` 에 칸 `away_since` | `staff += away_since timestamptz NULL`(동기화 `SPECS` 밖) | UPDATE 한 칸 | 가장 작다. 다음 날 리셋 = `away_since < 오늘 0시` 면 무시. 이력 없음. `staff` 는 KOS 가 주인인 표라 DAY 전용 칸을 얹는 선례는 room · zone(#335)뿐이다 |

### 6-2. 오늘 출근(스케줄) — 최소안(결정 아님)

- 결정 ⑦: 스케줄 테이블 = **날짜별 출근 기록**(가짜 JSON 구조 = 출근자). 스케줄 화면 결정(day-staff-schedule `_RESUME` §2): 엑셀 입력 칸 = **휴무자**. → 입력(휴무)과 저장(출근)이 다를 수 있다.
- 가짜 JSON `orchestration/work/day-staff-schedule/fake-schedule-2026-12.json`: `{_note, roles{doctor·counselor·coordinator·nurse·skin}, holidayKinds[6]{name, when(종일·오전·오후)}, roster{직군:[{name, fullName}]}(6·6·6·6·5), days[31]{date, 직군별 [{name}], memo[]}}`. **직원 열쇠가 이름뿐**이다.
- 실데이터 열쇠: 근무표 아티팩트 매핑의 KOS 계정 id(WIRE §4-1). DAY 직원 = KOS 내부 `account/v2/queries/get-accounts`(`emr/kos/__init__.py:12 · 90 · 291` · `emr/kos/mapper.py:234`)라 **KOS 계정 id = 직원 외부 id**다. 잇는 길 = `external_ref(entity_type='staff', vendor, external_id) → entity_id = staff.id`. dev: 살아 있는 직원 85 중 85 연결.

| 칸 | 최소안 | 선택지 · 영향 |
|---|---|---|
| 표 | `staff_shift(id · hospital_id · staff_id FK · work_date date · part NULL · source · 공통 시각)` · 살아 있는 행 유일 (`hospital_id`, `staff_id`, `work_date`) | 행 = 「그날 출근한 직원」(결정 ⑦ · 가짜 JSON 과 같은 꼴). 원내 현황 = `work_date = 오늘` 한 번 읽기 |
| 직원 열쇠 | `staff_id` | 이름 열쇠는 동명이인(후보 2건 실재 · WIRE §4-1) · 별칭(「총괄」)에서 깨진다 |
| 반나절 | `part ∈ (all · am · pm)` 또는 칸 없음 | 칸 없음 = 반차 직원도 하루 종일 보임. 있으면 「오후반차는 오후에 안 보임」을 계산할 수 있다(기준 시각은 또 정해야 함) |
| 휴무 종류 | 출근 표에는 안 둠(휴무 = 출근 행 없음) | 스케줄 화면이 휴무 종류(대휴 · 연차 · 반차 …)를 보여야 하면 따로 「휴무 행」이 필요하다 — 이 경우 행 = 직원 × 날짜 × 종류(출근 · 휴무 종류)로 넓히는 안(WIRE §4-3 A) |
| 확정 여부 | 없음 | PRD 「확정된 달 · {n}월 근무표 확정 전」은 범위 밖(결정 ⑦) |
| 직무 | 저장 안 함(`staff.job_role_id` 따름) | 「그날 실장으로 일한 코디 계정」(실재 1건)은 코디 묶음으로 간다 |
| 쓰기 | 스케줄 화면(day-staff-schedule) · 엑셀 올리기 · KOS 쓰기 없음 | 저장 뒤 `board_events.board_changed`(원내 현황 다시 그림) |

---

## 7. 실시간 갱신

- **채널**: 병원마다 Redis pub/sub 하나(`services/board_events.py:1-15 · 97-104`). 메시지 `board`(판이 바뀜 · version) · `reservation` · `display` · `kos_failed` · `write_settled`.
- **붙이는 법**: 예약 현황 `GET /reservations/stream`(`routers/reservations_streams.py:1-20 · 107-128`)이 시술 현황 스트림(`routers/board_streams.py:100-133`)을 본떠 같은 채널을 듣는다. 원내 현황도 같은 꼴(`board` · `reservation` 이면 다시 받기)로 붙이면 된다 — 새 채널 불필요. 예약 현황 셸 안 「원내 현황」 탭은 이미 이 스트림으로 다시 그린다.
- **신호를 내는 변화**: 판 조작(`board_transactions.py:399 · 426 · 432`) · 예약 상세 쓰기(`reservation_care_writes.py:192` · `reservation_writes.py:311`) · 일정 동기화가 값을 바꿨을 때(`emr_sync.py:376-385` — KOS 일정 응답 지문 `changed_since_last` · 10초 주기 `tasks/emr.py:3`) · 쓰기 큐 확인 · 실패(`write_confirm.py:507-513`) · 기준 정보 동기화 뒤(`emr_sync.py:276`) · 여권 스캔(`passport_scan.py:362`).
  - KOS 에서 바꾼 단계 · 방 · 상담사 · 시술 줄 · 호출 = 일정 응답 안이라 **지문이 바뀌면 신호가 난다.**
- **신호를 안 내는 변화**:

| 변화 | 왜 | 영향 |
|---|---|---|
| KOS 수납 · 구매 · 거래(오늘 구매 동기화 `emr_sale_sync` · 일정 태스크가 따로 발행) | `emr_sale_sync.py` · `visit_payment_sync.py` · `ext_refresh.py` 에 `board_events` 호출 0 | 금액 3줄 · 「수납 필요」가 다음 다른 신호까지 낡는다. **지금 예약 현황 원내 현황도 같다.** 예약 현황 스트림은 10초 틱에 다시 그리지 않는다(세션 확인만 · `reservations_streams.py:117-129`) · 시술 현황 스트림은 10초마다 `board` 를 보낸다(`board_streams.py:131-133`) |
| 설정 「시술실 관리」 저장(방 이름 · 순서 · 도면 · 타입 · 정원) | `services/room_settings*.py` 에 `board_events` 0. KOS 확인분은 다음 기준 정보 회차(1시간 · `tasks/emr.py:5`) 뒤에야 `board_changed` | 도면이 바로 안 바뀐다(설정 쓰기에 신호 한 줄 더하면 됨) |
| 자리 비움 · 스케줄(새로) | 아직 없음 | 쓰기 함수에서 `board_changed` 를 부르면 된다 |
| n분 흐름 | 값 변화가 아니라 시간 흐름 | 화면이 `flow_step_at` 으로 계산하거나 주기적으로 다시 받음(시술 현황 = 10초 틱) |

---

## 8. 구현 표면 목록(같은 파일 이름 규칙 · AGENTS 「기능 하나를 고치면 같은 파일 이름」)

| 층 | 새로 / 바꿈 | 내용 |
|---|---|---|
| 메뉴 | 바꿈 `menu.py:31-44` | `HREFS` 에 `hospital_board` 경로(예: `/hospital-board`) — 지금 키만 있고 경로 없음 |
| 권한 | 정할 것 | 볼 권한 키가 없다(`policies/permissions.py:11-21` = board · reservation …). 기존 키 재사용 vs 새 키 + `default_permissions.seed`(§9 N11) |
| 라우터 | 새 `routers/hospital_board.py`(+ `main.py` `web_routers`) | `GET /hospital-board`(전체 · HX 조각) · `GET /hospital-board/rooms/{id}`(상세 탭 조각) · `GET /hospital-board/stream`(SSE) · `POST …/staff/{id}/away` · `…/back` |
| 서비스 | 새 `services/hospital_board.py` · `services/staff_away.py`(또는 같은 파일) | 화면 묶음 · 자리 비움 쓰기 · 신호 |
| 쿼리 | 새 `queries/hospital_board.py` | `load_world` 재사용(방문 · 상담사 · 작업 · 호출 · 수락 · 점유) + 도면(`queries/room_settings.load` 재사용) + 직원 `job_role_id` · 직무 이름 + 오늘 출근 + 오늘 자리 비움 + 시작한 직원(`event_log task.start/quick_start`) + 금액(`inhouse_rows` 재사용) |
| 쿼리 바꿈 | `queries/board.py:438-453` `load_staff` | `BoardStaffData` 에 `job_role_id`(+ 이름) — 시술 현황 회귀 시험 범위 |
| DTO | 새 `dtos/hospital_board.py` · 바꿈 `dtos/board.py`(`BoardVisitData` += `flow_step_at` · `BoardTaskData` += `option_title · medical_service_title · round`) · `dtos/reservation_inhouse.py`(+ 방 · `flow_step_at` · 성명 분리 · 원장) · `dtos/reservation.py` `ReservationVisitRowData`(표 → 원내 넘김 칸) | |
| 정책 | 새 `policies/hospital_board.py` | 방 칸 앉히기(§9 N3 · N4) · 붙은 직원(§3) · 직원 상태 · 한 사람 한 곳 · 빈 관리실 |
| 정책 바꿈 | `policies/reservation_inhouse.py:53 · 140 · 145-156` | `AMOUNT_STAGES` → 「접수 아니면 늘」 · 국적 모든 단계 · 이름 분리 · (순서 N9) |
| presentation | 새 `presentation/hospital_board.py` · 바꿈 `presentation/reservation_inhouse.py` | |
| 계약 | 바꿈 `schemas/reservations.py:95-136 · 210-216` | 원내 현황 줄 새 칸(앱 계약 · 앱은 안 그림) — 칸 추가는 계약 변경 |
| 템플릿 | 새 `templates/hospital_board.html` · `partials/hospital_board_*.html` · 바꿈 `partials/reservations_parts.html:211-258` | 칩 건수 · 카드 새 칸 · 「수납 완료」 배지 뺌 — 고객 탭과 예약 현황이 같은 매크로를 쓰게 |
| JS · CSS | 바꿈 `static/day.js`(`data-day-*` 위임 · 칩 거름 `:2531-2536 · 5121-5123` 재사용) · `styles/app.css` → 빌드 `static/day.css` | 도면 격자 · 탭 · 상세 탭 · 자리 비움 버튼 |
| migration | 새 `0042`(0041 = #335 room_type 다음) | 자리 비움 표(§6-1 A) · 스케줄 표(§6-2) — 둘 다 `sync_contracts` 밖 |
| 신호 | 바꿈 `services/room_settings*.py` · (선택) `emr_sale_sync` | §7 「안 내는 변화」 |
| 시험 | `tests/day/test_reservation_inhouse_rules.py` · `test_reservation_inhouse_queries.py`(쿼리 수 고정) · `web/test_reservations_screen.py` · 새 원내 현황 규칙 · 쿼리 수 · 화면 · 문구(`tests/architecture/test_screen_copy.py`) | |

---

## 9. 원천 없음 · 추정 필요 · 정할 것 — 선택지 + 영향(결정 아님)

| # | 무엇 | 선택지 | 영향 |
|---|---|---|---|
| N1 | **상담 진행 중 원장**(방 칸 [원장] · 직원 탭 「상담 중」 · 상세 상담 원장) | ⓐ 안 보임(실장만) ⓑ `consultation.doctor_id` 가 있으면 상담 진행 동안 [원장] 표시(n분 = 상태 n분) ⓒ DAY 에 「상담 원장 호출 · 수락」을 새로 만든다(범위 밖 기능) | ⓐ 원천대로 · 시안 「왕 리나」 견본은 안 나옴. ⓑ KOS 상담 기록에 의사를 넣는 병원에서만 보이고, 실제로 방에 들어왔는지는 모른다(추정에 가까움 · 「실제 API 필드로만」 규칙과 부딪힘). ⓒ 새 쓰기 · 새 화면 |
| N2 | **KOS 에서 시작한 시술의 간호 · 관리 · 원장** | ⓐ DAY [시작] · KOS 수락 자동 시작 줄만(지금 원천) ⓑ `visit_task_staff(assignee)`(KOS 담당자)를 「붙은 사람」으로 씀 | ⓐ 시술 진행인데 붙은 사람이 비는 방이 생긴다(prod 진행 줄 123 중 시작 기록 45). ⓑ KOS 담당자는 미리 정해 둔 사람일 수 있다(진행 중인지 모름) |
| N3 | 혼합 방에 앉히는 단계 | ⓐ `ROOM_TAKEN_STEPS`(접수 포함 · 귀가 대기 뺌) ⓑ 룸 타입 `customer_scope` ⓒ 둘 다(교집합) | ⓐ 배정 목록 · 점유와 같은 기준 · 방 있는 접수(dev 3건)가 방에 앉음. ⓑ 설정값대로지만 t6 엔 접수가 없어 방 있는 접수 고객은 도면에서 사라짐(고객 탭엔 있음) |
| N4 | 고객 타입 방 둘 이상 · 범위 겹침 · 범위 밖 단계 | ⓐ 순서(구역 · `sort_order`) 첫 방 ⓑ 설정에서 겹침을 막음 ⓒ 겹치면 모두에 보임 | 지금 설정(#335)은 겹침을 막지 않는다(확인: 시안 타입 데이터만 봄 · 설정 검사 코드는 확인 안 됨). 방 없는 상담 대기 · 상담(KOS 단계 변경)은 기본값 「고객 탭에만」(`_RESUME` §2) — 고객 방 범위에 상담 대기가 들어가면 그 방에도 앉는다 |
| N5 | 놓이지 않은 방 · 다른 구역 방에 앉은 고객 | ⓐ 안 보임(고객 탭만) ⓑ 고객 방으로 보냄 | ⓐ 「미사용」 구역 방(시안 13개)에 배정된 고객은 도면에서 사라진다 |
| N6 | **오늘 출근** | §6-2 표 | 없으면 직원 방 · 직원 탭 목록을 못 만든다(「활성 직원 전부」로 대신하면 추정) |
| N7 | **자리 비움** | §6-1 A · B · C | — |
| N8 | 상태 n분 원천 하나 | ⓐ `visit.flow_step_at` ⓑ `visit_flow_log` 지금 단계 최신 행(`load_room_view` 방식) | 같은 값이 보통이다. ⓐ 쿼리 0개 추가. ⓑ 반영 대기 중(`hold_step`) 행 차이가 있을 수 있다 — 확인 안 됨 |
| N9 | 고객 탭 순서 | ⓐ 지금 예약 현황 순서(수납 필요 → 단계 → 예약 시각) ⓑ 시안 진행 시간 긴 순 | 고객 탭 = 예약 현황 원내 현황 하나로 갈아 끼우기로 했으므로 한쪽을 바꾸면 둘 다 바뀐다 |
| N10 | 직원 탭 묶음 순서 · 원장 묶음 범위 | ⓐ `job_role.name` 이름 순 ⓑ 직무 태그 순(doctor → counselor → coordinator → nurse → skincare) ⓒ 설정 칸 새로 | 직무에 정렬 칸이 없다. 「관리자」 같은 다태그 직무 · 직원 0명 직무 처리도 같이 정해야 함 |
| N11 | 원내 현황 볼 권한 | ⓐ `board` 재사용 ⓑ `reservation` 재사용 ⓒ 새 키 | ⓒ 면 `default_permissions` 시드 · 설정 「직무 권한」 화면 목록에 한 줄 |
| N12 | 시술 줄 「상품명 – 진료항목」 칸 대응 | `option_title` · `medical_service_title` · `title` 중 무엇 | 예약 상세 시술 목록이 쓰는 칸을 따르면 같다. 화면 대조는 확인 안 됨 |
| N13 | 금액 신호 | ⓐ 지금처럼(다른 신호 때 갱신) ⓑ `emr_sale_sync` 에서 값이 바뀌면 `board_changed` | ⓑ 는 예약 현황 · 시술 현황도 같이 다시 그린다(신호 늘어남) |

---

## 확인 안 됨

- KOS 가 DAY 단계 쓰기를 받은 뒤 `flowStepUpdatedDateTimeUtc` 를 쓰기 받은 시각으로 주는지(§2 ⑤ ⓐ).
- 설정 「시술실 관리」가 고객 타입 방끼리 `customer_scope` 겹침을 막는지(N4 · 설정 검사 코드는 안 읽음).
- 시안 시술 줄 `n` · `med` 가 `visit_task` 의 어느 스냅샷 칸인지(N12).
- prod 값(이번엔 dev 만 셈). 원장 호출 단계 분포 · `consultation.doctor_id` 비율은 prod 에서 다를 수 있다.
- 근무표 매핑의 「계정 id」가 `account/v2/get-accounts` 의 id 와 같은 값 공간인지는 코드로만 봤다(같은 KOS 계정 목록) — 실제 id 대조는 안 함(개인정보라 레포 밖 매핑에만 있음).

## 검증

- 코드: `day-room-settings` `1d527c15` 에서 `git grep` · `sed` 로만 읽음(체크아웃 · 수정 없음).
- DB(dev · read only · 개수만): `visit` 단계별 `flow_step_at` · `room_id` 수 · `visit_flow_log` 출처별 수 · `consultation` `started_at · counselor_id · doctor_id` 수 · `event_log` `task.* · call.*` 수 · `doctor_call` 호출 때 단계 분포 · `external_ref` staff 연결 수 · `job_role` 이름별 활성 직원 수 · `alembic_version`.
- 시안: `hospital-board-v2.html` 장면 정의(`SCENES` S1 · S2 · S2b · S3 · S3b · S4 · S5 · S6) · `hb-journey.js` `attached` · `activity` · `block` · `card` · `panel` · `customer-card-compare.html` `cond` 줄 · `board-data.js` · `rooms-data.js` 읽음. 브라우저 렌더는 하지 않았다(코드로 요소를 셈).
- 실명 · 전화 · 계정 id · 비밀값 없음.
