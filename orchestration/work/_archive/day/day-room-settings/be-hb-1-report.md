# day-room-board 2판 backend — 원내 현황 서버(WP-4 · WP-5 · WP-7 서버 · WP-8 서버) 결과 보고

- 워크트리 `CENTURION_DAY/day-room-settings` · 브랜치 `kknaksss/day-room-settings` · HEAD `1d527c15` 위 미커밋(커밋 · push · PR 안 함)
- 정본: DAY-SPEC-011(고침 1) · 000 개정 ⑩ · 002 ㊳ · 006 ⑲ · 007 고침 14 · 조사 `survey-board-impl-report.md`
- 화면 파일(templates · static · styles · 화면 라우터 · menu) **안 만짐**

## 상태: done (서버) — 화면 · 라우터는 frontend

## 1. 수행 — 파일

### WP-4 데이터
- 새 `backend/migrations/versions/20261208_0042_staff_away.py`(revision `0042_staff_away` ← `0041_room_type`): 표 `staff_away`(id · hospital_id · staff_id · started_at · ended_at · started_by_staff_id · ended_by_staff_id · 시각 3) + 부분 유일 인덱스 `uq_staff_away_staff_id_open`(staff_id · `ended_at IS NULL AND deleted_at IS NULL`). downgrade = 인덱스 · 표 삭제. `sync_contracts` 무변화.
- 고침 `day/models/staff.py`(`StaffAway`) · `models/__init__.py` · `identifiers.py`(`StaffAwayId`).

### WP-5 원내 현황 조회 · 자리 비움
- 새 `dtos/hospital_board.py` · `queries/hospital_board.py`(판 밖 재료 4쿼리 — 직무 · 상담 원장 · DAY 시작 기록(`task.start` · `task.quick_start` actor) · 오늘 열린 자리 비움) · `policies/hospital_board.py`(`HospitalBoardPolicy` — 방에 앉히기 · 붙은 직원 · 직원 상태 · 한 사람 한 곳 · 직원 탭 묶음 · 방 상세 · 자리 비움 막힘) · `services/hospital_board.py`(page · room_detail · set_away · set_back).
- 판 세계 넓힘(기본값 있음 — 기존 호출 무변화): `dtos/board.py` `BoardVisitData` += `flow_step_at` · `zone_id`(접수 → 지금 → 예약) · `info_counselor_id` · `BoardTaskData` += `option_title` · `round_current` · `round_total` · `BoardStaffData` += `job_role_id` · `is_active` · `BoardRoomData` += `zone_id` · `zone_title` · `zone_order` · `capacity` — `queries/board.py`(`load_world` · `load_tasks` · `load_staff` · 방 목록 ⨝ zone) 가 채움. `load_world` 가 `reservation_status` 도 채움(전엔 방별 순 때만).
- 신호: 자리 비움 · 복귀 커밋 뒤 `board_events.board_changed` · 설정 「시술실 관리」 저장(DAY 전용 · 연결 없는 병원 · KOS 쓰기 6초 대기 뒤)도 `board_changed`(`services/room_settings.py` — 011 §2 「신호를 새로 내는 쓰기」).

### WP-7 서버 — 예약 현황 「원내 현황」 = 고객 탭 데이터(006 개정 ⑲)
- `policies/reservation_inhouse.py`: `AMOUNT_STAGES` = 상담 대기 ~ 귀가 대기(접수만 금액 없음 · 0 원 포함) · 국적 = 모든 단계 · 카드 += `english_name`(`customer.name`) · `step_since`(`visit.flow_step_at`) · `room_title` · `doctor_name`(시술 줄 담당 원장 → 없으면 상담 원장 · 접수 = 없음) · `INHOUSE_STEPS`. **정렬 · 대상 · 칩 · 수납 판정 그대로**(N9). `payment_done` 계약 칸은 남김(화면 배지만 뺌 — 템플릿 몫).
- `queries/reservation_inhouse.py` · `queries/reservations.py`(표 행 재사용 경로) += `flow_step_at` · 방 이름 · `queries/reservation_staff.consultation_doctors`(새 · 1쿼리).
- `services/reservations.board_view`: 원장 = 시술 현황판 `task_doctor` 판정(`doctor_world` + `doctor_names` · 원내 방문만) — 원내 현황 화면도 같은 함수(큰 판 세계)로 부름 = **같은 값**.
- 계약: `presentation/reservation_inhouse.inhouse_view` dict += `english_name` · `step_since`(ISO) · `room_title` · `doctor_name` · 앱 JSON `schemas/reservations.InhouseItem` += `englishName` · `stepSince` · `roomTitle` · `doctorName`(앱은 안 그림 — 칸만 더함).

### WP-8 서버 — 방 고르기 공통
- 새 `policies/room_picker.py`(`PickRoom` · `PickZone` · `ordered` · `zones` · `initial_zone`) — 구역 순서 → 구역 안 `sort_order` → 이름 · 정원 NULL = 1 · `available` = used < capacity · 「사용 가능 / 불가」로 다시 묶지 않음.
- 시술 현황 이동 · 점유 이동(`presentation/board.rooms_view`): 순서를 위 규칙으로(전: 빈 방 먼저) · 줄 += `zoneId` · `zoneTitle` · `used`(= `takenBy` 수 · 「배정됨」 판정 그대로) · `capacity` · `available` · 카드(`card_view`) += `zoneId`(처음 탭). 앱 JSON(`AvailableRoomView` · `CardView`)도 같은 칸 더함(OQ-HB-14 — 앱 코드 무변화 · 순서만 바뀜). `AvailableRoomView` 는 700줄 상한 때문에 `schemas/board_room_view.py` 로 옮김 + `dtos/board_views.py` 생성물 갱신(`scripts.devtools.contracts --write`).
- 예약 상세 관리실(`queries/reservation_treatments.rooms`): **모든 구역**(전: 방문 구역만 · 고침 14 ①) · 같은 순서 · 줄 += `zone_id` · `zone_title` · `used`(「사용 중」 판정 그대로 · 방문 수) · `capacity` · `available`(`empty` 칸은 남김). `services/reservation_detail_care` 응답 `consult.room_zone` = 처음 탭(방문 구역 · 목록에 없으면 첫 구역). 관리실 쓰기 「목록에 없는 방」 400 = 모든 구역 목록 밖(`reservation_care_writes._room_ext`).

## 2. 검증

| 명령 | 결과 |
|---|---|
| `./scripts/test.sh backend/tests/day backend/tests/architecture backend/tests/migrations`(격리 인프라 · infra 포함) | **3373 passed · 2 failed** → 둘(`test_constraints` 부분 유일 목록에 `staff_away.staff_id` · `test_enum_labels` enum 수 61 — `occupant_kind` 는 1판 누락) 고쳐 그 두 파일 **76 passed** |
| `./scripts/test.sh` 새 · 고친 DB 시험(`test_hospital_board_db` 4 · `migrations/*` · `test_reservation_inhouse_queries` · `test_room_settings_db` · `board/test_board_room_view_api` · `test_reservation_queries`) | 통과(중간 회차 101 중 5 실패 → 고쳐 재실행 통과 — 아래) |
| `uv run mypy`(프로젝트 전체) · `ruff check backend` · `ruff format --check` | 통과 |
| 전체 `scripts/check.sh` · 화면 · 실물 | 안 함(브리프 금지 · 다음 단계) |

새 시험: `tests/day/test_hospital_board_rules.py`(8 · 순수 — 혼합 방 앉히기 · 귀가 대기 빠짐 · 빈 관리실 · 고객 방 N4 · 놓지 않은 방 N5 · 붙은 직원 상담 대기 / 상담 진행(N1) / 시술 진행 원장 + DAY 시작 간호만(코디 안 붙음 · H2) · 직원 방 = 직무 − 자리 비움 − 시술 중 − 호출 중 · 직원 탭 묶음 태그 순 · 배지 · 방 상세 시술 줄 「상품명 – 진료항목」 · 남은 것 먼저 · 방 고르기 공통) · `tests/day/test_hospital_board_db.py`(4 · infra — away/back 열린 행 하나 · OQ-HB-2 · 어제 행 다음 0시로 닫음(H1) · 상담 중 400 · 다른 병원 404 · event_log · 화면 한 장 · 방 상세 · 판 밖 재료 쿼리 4개 고정) · `tests/migrations/test_staff_away_migration.py`(1 · up · 열린 행 유일 · 닫힌 행 옆 새 행 · down · up).

고친 시험(스펙이 바꾼 동작): `test_reservation_inhouse_rules.py`(금액 상담 대기부터 · 국적 모든 단계 · 새 칸 · 원장 규칙 시험 1 더함) · `test_reservation_inhouse_queries.py`(쿼리 수 6 → 7 · 18 → 23 · 13 → 18 — 상담 원장 1 + 원장 판정 세계 4 · 방문 수와 무관) · `board/test_board_rules_rooms.py` · `board/test_board_room_view_api.py`(빈 방 먼저 → 구역 안 순서 · used/capacity) · `test_room_settings_db.py`(rooms() 인자) · `test_column_snapshot.py` · `test_models.py`(room · zone 칸 · `room_type` · `room_type_job_role` · `staff_away` — **1판에서 빠뜨린 스냅샷 갱신 포함**) · `migrations/test_alembic.py`(HEAD 0042) · `test_room_type_migration.py`(head 비교).

### 2-1. 최종 회차
- Taut 지적 4(DTO `dict` 칸 3 → `Mapping` · `test_constraints.py` 711줄 → `staff_away` 사례를 `constraint_request_rows.py` 로) 고친 뒤 `./scripts/test.sh test_constraints · test_hospital_board_rules · test_hospital_board_db · tests/architecture` **481 passed**.
- `check_structure()` 통과(925 파일) · `taut audit` 완전 · `taut check` diagnostics **0** · `uv run mypy`(924 파일) · `ruff check backend scripts` · `ruff format --check` 통과.

## 3. frontend 계약

### 원내 현황 — `day.services.hospital_board`(권한 `board` view 는 라우터가 — OQ-HB-1)

| 함수 | 인자 | 반환 · 오류 |
|---|---|---|
| `page(session, current, zone_id: ZoneId \| None, now)` | 쿼리 `zone`(없거나 모르는 구역 = 첫 구역 · OQ-HB-9) | `HospitalBoardData` |
| `room_detail(session, current, room_id: RoomId, now)` | 방 상세 탭 | `RoomDetailData` · 없는 방 404 |
| `set_away(session, current, staff_id: StaffId, now)` | [자리 비움] | `bool`(새로 비웠으면 True · 이미면 False · OQ-HB-2) · 상담 중 · 시술 중 400 `invalid_request`(field `staff_id`) · 다른 병원 · 비활성 · 시스템 404 · 커밋 뒤 `board_changed` |
| `set_back(session, current, staff_id: StaffId, now)` | [복귀] | `bool`(닫았으면 True · 아니면 False) · 404 같음 · `board_changed` |

- **`HospitalBoardData`**: `now` · `zones: tuple[RoomSettingsZoneData]`(구역 순서 · 탭에 숫자 없음) · `zone_id`(고른 구역) · `grid_cols` · `grid_rows`(NULL → 8 × 9) · `rooms: tuple[RoomCellData]`(고른 구역의 **놓인 방만**) · `staff_groups: tuple[StaffGroupData]` · `customers: InhouseData`(= 예약 현황 `inhouse` — `presentation.reservation_inhouse.inhouse_view(...)` 로 같은 dict) · `staff_names: dict[StaffId, str]`.
- **`RoomCellData`**: `id` · `title` · `grid_x/y/w/h` · `kind: OccupantKind | None`(None = 타입 없음) · `capacity` · `staff: tuple[StaffId]`(직원 방 — 이름 순 · 이름은 `staff_names`) · `customers: tuple[CustomerBlockData]`(혼합 · 고객 방 · n분 긴 순) · `holds: tuple[str]`(「점유 중 · {이름}」의 이름) · 속성 `mixed` · `empty`(「빈 관리실」) · `openable`(이름 단추 켜짐 = 혼합 ∧ 고객 있음). 트윈 좌우 · 점선 자리 = 화면 계산(`grid_w ≥ 2 ∧ capacity > 1` · 정원 − 고객 수).
- **`CustomerBlockData`**: `visit_id` · `name`(한국어 · `name_pronunciation` → `name`) · `english_name` · `nationality`(국가 글자) · `flow_step` · `stage_label`(접수 · 상담 대기 · 상담 진행 · 시술 대기 · 시술 진행 · 귀가 대기) · `since`(n분 = now − since) · `attached: tuple[AttachedStaffData]`.
- **`AttachedStaffData`**: `staff_id` · `name` · `badge`(「실장」 · 「원장」 · 간호 · 관리 = KOS 직무 이름) · `activity`("consult" · "procedure" · None — 방 상세 「상담 중 {n}분」 · 「시술 중 {n}분」) · `since`.
- **`StaffGroupData`**: `job_role_id` · `name` · `rows: tuple[StaffRowData]`(이름 순) — 묶음 순서 = 첫 태그 doctor → counselor → coordinator → nurse → skincare · 그 밖 뒤 이름 순 · 직원 0명 직무 · 직무 없는 직원 안 보임(OQ-HB-3). 머리 인원 = `len(rows)`.
- **`StaffRowData`**: `id` · `name` · `badges: tuple[StaffBadgeData(key, label, since)]`(key = consult · procedure · calling · away · working · 「근무 중」 = since None) · `room_title`(상담 중 · 시술 중일 때 · 자리 비움 아님) · `away`(버튼 [복귀]) · `can_away`(False = [자리 비움] 꺼짐).
- **`RoomDetailData`**: `id` · `title` · `in_use`(「사용 중」 = 고객 있음) · `customers: tuple[RoomCustomerDetailData]` · `holds`. **`RoomCustomerDetailData`**: `block` · `card: InhouseItemData | None`(고객 탭 카드와 같은 값 — 방 이름 포함) · `counselor_name` · `consultation_doctor_name` · `order_memo` · `procedures: tuple[ProcedureLineData(task_id, title, round_current, round_total, state, state_label, doctor_name)]`(남은 것 먼저 · 「시술 전 · 중 · 종료」). 섹션 빈 값 「—」은 화면.
- 실시간: 병원 채널 `board` · `reservation` 신호(새 채널 없음) — 자리 비움 · 복귀 · 설정 저장이 `board` 를 냄.

### 예약 현황 「원내 현황」 탭(= 고객 탭) — 기존 `board_view` 의 `inhouse`
- 아이템 dict 새 칸: `english_name` · `step_since`(ISO · n분 = 지금 − 이 값) · `room_title` · `doctor_name` · `nationality` = 모든 단계(빈 글자 가능) · `amounts` = 상담 대기부터(접수만 None) · 칩 `count` 는 전부터 있음. 「수납 완료」 배지는 그리지 말 것(`payment_done` 칸은 남음). 상담 줄 = 「{counselor_name} 실장 · {doctor_name} 원장」 · 둘 다 없으면 「미정」.

### 방 고르기 팝오버 공통
- 시술 현황 스냅샷 `rooms[]`: `id` · `title` · `takenBy` · **`zoneId` · `zoneTitle` · `used` · `capacity` · `available`** — 이미 구역 순서 → 구역 안 순서. 처음 탭 = 카드 `zoneId`(목록에 그 구역이 없으면 첫 구역). 구역 탭은 목록에 방이 있는 구역 2개 이상일 때만. 「옮기는 카드 자신」은 지금처럼 화면이 `takenBy` 에서 빼고 셈(used 도 −1).
- 예약 상세 `consult.rooms[]`: `id` · `name` · `empty`(옛 칸) · **`zone_id` · `zone_title` · `used` · `capacity` · `available`** · **`consult.room_zone`** = 처음 탭. 머리 「빈 방 n개」 · 「비어 있음」 글자 없앰(고침 14).
- 구역 묶기 순수 함수가 필요하면 `day.policies.room_picker.zones` · `initial_zone`.

## 4. 스펙과 다르게 · 빈칸을 정한 곳

| 곳 | 한 것 | 이유 |
|---|---|---|
| 혼합 방 고객이 고객 방 범위에도 걸림(예: 방 있는 접수 + 접수 받는 대기실) | **혼합 방에만**(고객 방에서 뺌) | 한 고객 = 한 칸(규칙 5 정신) · 스펙은 겹침을 고객 방끼리만 정함(N4) |
| 고객 방 앉히기 대상 방 | 놓이지 않은 방도 순서 후보 — 첫 방이 놓이지 않았으면 도면에 안 보임 | N4 「구역 순서 → 방 순서 첫 방」을 그대로 · N5 |
| 원내 카드 원장 | 시술 줄 담당 원장(시술 줄 시작 순 첫 줄의 `task_doctor`) → 없으면 상담 원장 · 접수 카드 = 없음 | 006 ⑲ ④ 가 둘을 나열만 함 — 뒤 단계(시술)를 앞에 |
| 원내 방문 「붙은 원장」(시술 진행) | 진행 중 줄의 `task_doctor` + KOS 집도의 중 원장 목록 직원 | `doctor_status` 와 같은 판정(스펙 지시) |
| 「호출 중」 | 원장 대상(`target_staff_id`) 열린 호출 · 그 호출에 수락 행 없음 · n분 = 가장 이른 열린 호출 | 전체 호출(대상 없음)은 아무에게도 안 붙음 |
| 직원 방 「한 사람 한 곳」 | 호출 중 원장도 직원 방에서 뺌 | 스펙 표 그대로(상담 · 시술 · 호출 중) |
| 자리 비움 동시 누름 | 유일 인덱스 충돌 = 롤백 · False(오류 없음) | OQ-HB-2 기본값과 같게 |
| `set_back` 이 어제 열린 행만 있을 때 | 바꾸지 않음(False) | 오늘은 이미 근무 중 · 다음 away 가 닫음(H1) |
| 방 상세 「점유 중」 | 혼합 · 타입 없는 방만 · 귀가 대기 카드 제외 | 스펙 표(혼합 칸) |
| 시술 현황 `used` | `takenBy` 수(옮기는 카드 자신 포함) | 화면이 자신을 빼는 지금 규칙 그대로 |
| 원내 원장 판정 세계 | `board_view` 가 원내 방문만 담은 작은 판 세계를 한 번 더 읽음(쿼리 +4 · 방문 수와 무관) | 같은 판정 재사용 · 표의 담당의 세계는 보는 날짜 · 단계가 달라 그대로 못 씀 |
| `AvailableRoomView` 위치 | `schemas/board_responses.py` → `schemas/board_room_view.py` | 700줄 상한(구조 시험) |

## 5. 이슈 · 코디가 확인할 것
1. 1판 때 `test_column_snapshot.py` · `test_models.py` · `test_enum_labels.py`(room · zone 칸 · `room_type` · `room_type_job_role` · `occupant_kind`) 갱신을 빠뜨렸다(PR #336 `1d527c15` 에 그대로 — 그 커밋 단독이면 이 셋이 실패) — 이번에 같이 고침.
2. 화면 라우터가 할 일: 권한 `board` view · `/hospital-board` 경로 · SSE(`board` · `reservation`) · 예약 상세 / 판 팝오버가 새 칸 사용 · 예약 현황 템플릿 「수납 완료」 배지 뺌 · 칩 건수.
3. 앱: 방 옮기기 목록 순서가 구역 → 구역 안 순서로 바뀜(OQ-HB-14 · 앱 코드 무변화).

## 6. 검수 W1 서버 몫 (추가)
- `services/hospital_board.page_with_detail(session, current, zone_id: ZoneId | None, room_id: RoomId | None, now) -> tuple[HospitalBoardData, RoomDetailData | None]` — 판정(`_policy`) 한 번으로 `page(zone_id)` · `room_detail(room_id)` 를 같이 돌려줌(같은 순간 값 · 쿼리 한 벌). `room_id` None = 상세 None · 없는 방 = `NotFound`(404). 기존 `page` · `room_detail` 그대로.
- 시험 `tests/day/test_hospital_board_db.py::test_page_with_detail_는_판정_한_번_쿼리_수는_page_와_같다`(infra — 쿼리 수 = `page` 와 같음 · 상세 고객 = 도면 칸 고객 · None · 404) · 파일 5 passed · ruff · mypy 통과.
