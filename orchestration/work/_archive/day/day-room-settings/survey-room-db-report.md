# 방 · 구역 DB 구조 조사 (read-only)

- 조사일: 2026-12-07 · researcher 워커 · task_1eb78f80fe90
- 코드 정본: CENTURION_DAY `origin/dev` = **`bd2d104e`**(2026-12-07 11:32 · #331 머지). `git fetch origin dev` 만 했고, 체크아웃은 바꾸지 않았다. 아래 `파일:줄` 은 모두 이 sha 기준이다.
- 기획: mediness `origin/main` = `b87a2e6a` · `products/day/00-baseline/planning/데이(CC)-기획안-·-설정.md`
- DB: dev(`day_dev`) · prod(`day_prod`) — libpq 서비스 `day-dev` · `day-prod`, ssh `day-db` 터널(15432), `PGOPTIONS='-c default_transaction_read_only=on'`(접속마다 `show default_transaction_read_only` = `on` 확인). SELECT 만 실행했다. 비밀값은 `~/.pgpass` 에만 있고 이 리포트에는 없다.
- 개인정보: 방 · 구역 이름과 개수 · 분포만 옮겼다. 고객 값은 옮기지 않았다.

---

## 요약

1. **room 에 위치 · 크기 칸이 없다.** 칸은 `id · hospital_id · zone_id · title · sort_order` 와 공통 시각 칸뿐이다. 인덱스는 PK · FK 뿐이고 유일 제약은 없다. 0002(2026-11-05) 이후 room · zone 테이블 자체는 바뀐 적이 없다.
2. **KOS 기준 정보 동기화가 1시간마다 room 의 `zone_id · title · sort_order · deleted_at`, zone 의 `title · sort_order · is_default · deleted_at` 을 조건 없이 덮어쓴다.** DAY 에서 고친 값은 다음 회차에 되돌아가고, DAY 에서 지운 KOS 방은 되살아난다.
3. **KOS 에 없는 DAY 전용 방(`external_ref` 없음)은 동기화가 건드리지 않아 살아남는다.** 다만 그 방으로는 KOS 쓰기를 못 한다. 접수 방 배정은 거부되고, 방 이동은 DAY 에만 반영된다. 그 뒤 일정 동기화가 `visit.room_id` 를 KOS 값으로 덮는다.
4. **방 순서(`room.sort_order`)는 구역을 가리지 않고 병원 전체를 하나로 줄 세운다.** `sort_order → title → id` 순이다. 바꾸면 시술 현황 「방별 순」 · 방 옮기기 목록 · 「시술 완료」 탭 묶음 · 카드 정렬 · 접수 관리실 목록 · ext `/rooms` 가 같이 바뀐다.
5. **실제 값:** dev 「KOS 데모 지점」은 구역 2개(4층 28 · 미사용 13)이고, 4층 방 28개는 `sort_order` 가 전부 0 이다. prod 「세라미크 명동점」은 구역 1개(4층)에 방 28개가 있고 `sort_order` 는 1~28 이다. 삭제된 행은 둘 다 0 이고, `external_ref` 가 없는 방도 0 이다.
6. **고객 위치:** 방은 시술 대기 · 진행(그리고 귀가 대기 · 완료의 마지막 방)에서만 거의 다 채워진다. 접수 · 상담 대기 · 상담 고객은 대부분 방이 없다. 구역(`current_zone_id`)만 있고 그 값도 전부 「4층」 하나다. 방이 없는 고객이 데스크 · 대기실 등 어디에 있는지는 지금 데이터로 알 수 없다. 아는 것은 내원 상태(`flow_step`)뿐이다.

---

## 1. 테이블 — Zone · Room

### 1-1. 칸 · 제약 · 인덱스

| 테이블 | 칸 | 근거 |
|---|---|---|
| `zone` | `id uuid PK` · `hospital_id uuid FK hospital NOT NULL` · `title varchar NOT NULL` · `sort_order int NOT NULL` · `is_default bool NOT NULL` · `created_at` · `updated_at`(DB 가 채움) · `deleted_at`(소프트 딜리트) | `backend/day/models/room.py:48-57` · 공통 칸 `backend/day/models/_columns.py`(`Timestamps`) |
| `room` | `id uuid PK` · `hospital_id uuid FK hospital NOT NULL` · `zone_id uuid FK zone NOT NULL` · `title varchar NOT NULL` · `sort_order int NOT NULL` · `created_at` · `updated_at` · `deleted_at` | `backend/day/models/room.py:60-69` |

- docstring 은 Zone 「구역(층)」, Room 「시술 현황판의 칸」이다(`room.py:49` · `:61`).
- **제약:** PK(`pk_zone` · `pk_room`)와 FK(`fk_zone_hospital_id_hospital` · `fk_room_hospital_id_hospital` · `fk_room_zone_id_zone`)뿐이다. `(hospital_id, title)` 이나 `(zone_id, sort_order)` 같은 유일 제약은 없다. 다른 표가 쓰는 `live_unique` 를 여기엔 쓰지 않았다.
- **인덱스:** PK 말고는 없다. `git grep -n -E '\("(room|zone)",' origin/dev -- backend/migrations` = 0건.
- **KOS id 칸은 없다.** KOS id 는 `external_ref(entity_type='room'|'zone')` 에만 둔다(`backend/day/models/customer.py:122-146` · 유일 = `(hospital_id, vendor, entity_type, external_id) WHERE deleted_at IS NULL`).

### 1-2. alembic 이력

마이그레이션 폴더는 `backend/migrations/versions/`(브리프의 `backend/alembic/versions/` 는 없다).

| 리비전 | 날짜 | room · zone 관련 변화 | 근거 |
|---|---|---|---|
| 0002 `data_model_first_data_model` | 2026-11-05 | `zone`(582줄~) · `room`(787줄~) 생성. 지금 칸과 같다. 같은 회차에 `visit.room_id` · `visit.reception_zone_id` · `visit.current_zone_id`(1092-1139줄), `visit_task.room_id`(1510 · 1530줄), `staff.default_zone_id`(822 · 842줄), `reservation_group_capacity.zone_id`(732줄), `visit_occupied_resource.zone_id`(1419줄) FK 도 생성 | `20261105_0002_data_model_first_data_model.py` |
| 0008 `chart_room` | 2026-11-10 | `visit_task.started_room_id`(FK room) 추가 — 「진행한 방」 | `20261110_0008_chart_room.py:8 · 44-49` |
| 0012 `kos_keys` | 2026-11-20 | `visit.reservation_zone_id`(FK zone) 추가 | `20261120_0012_kos_keys.py:984 · 1003` |
| 그 밖(0001 ~ 0040) | — | room · zone 테이블 칸 변화 없음 | `git grep -n -E '"room"\|"zone"\|room_id\|zone_id' origin/dev -- backend/migrations/versions` 결과에서 chat 관련 줄을 뺀 것 |

`room.py` 의 git 이력은 3건이다(`git log origin/dev -- backend/day/models/room.py`): `91728737`(11-09 v2 1차) · `51d93df7`(11-18 식별자 타입) · `f724b149`(11-20 KOS 키 보충 · 예약 규칙 표 추가). Zone · Room 칸은 바뀌지 않았다.

### 1-3. 위치 · 크기 칸 — 없음. 선례

`git grep -n -E "sort_order|grid|pos_x|position|width|height|layout|col_span|row_span" origin/dev -- backend/day/models` 로 찾았다.

| 선례 | 무엇 | 근거 | 이번 일과의 거리 |
|---|---|---|---|
| `sort_order int` | 거의 모든 목록 표(agreement · menu · visit_task · reservation_rule_component …)에 있다. `live_unique(…, sort_order)` 로 묶은 곳도 있다(`room.py:128` · `purchase.py:177`) | 위 grep | 순서만 담는다 |
| `board_card_order(hospital_id, board_date, visit_id) PK · position int` | **DAY 에만 있는 화면 배치 표.** 하루 · 병원별 카드 드래그 순서를 KOS 표와 떼어 따로 둔다 | `backend/day/models/task.py:265-275` | 「KOS 가 덮는 표 옆에 DAY 배치 표를 따로 둔다」는 선례에 가장 가깝다 |
| `chat_attachment.width · height int` | 첨부 이미지 픽셀 크기 | `backend/day/models/chat.py:99-100` | 레이아웃 뜻이 아니다 |
| x · y · 행 · 열 · span 칸 | **없음** | 위 grep 0건 | — |

---

## 2. KOS 동기화 — 무엇을 덮나

### 2-1. 경로 · 주기

- KOS 읽기 경로: 구역 = 내부 `schedule/zone/v1/queries/get-zones`, 방 = 내부 `schedule/zone/room/v1/queries/get-rooms`(구역마다) — `backend/day/emr/kos/__init__.py:7-9 · 83-84 · 236-243`
- 매핑: zone ← `id · title · order · isDefault`, room ← `id · zoneId · title · order`(`backend/day/emr/kos/mapper.py:142-158`). **KOS 방에는 이 넷 말고 다른 칸을 받지 않는다.** 방 종류 · 침대 수 · 위치는 없다.
- 주기: 기준 정보 태스크 `day.emr.sync_master` 가 `SYNC_MASTER_INTERVAL_SECONDS`(3600초) 마다 병원별로 돈다(`backend/day/tasks/emr.py:5 · 56-71 · 262`). 요청 발행에는 별도 쿨다운도 있다(`backend/day/services/emr_sync.py:123-140`).
- 적용: `apply_master`(`backend/day/emr/sync_master.py:66-144`)

### 2-2. 덮는 칸

| 표 | 쓰는 칸(INSERT … ON CONFLICT(id) DO UPDATE) | 근거 |
|---|---|---|
| zone | `title · sort_order · is_default · deleted_at(=NULL)` + `updated_at=now()` | `sync_tables.py:53-62` · `sync_master.py:85-99` · `sync_persistence.py:22-35` |
| room | `zone_id · title · sort_order · deleted_at(=NULL)` + `updated_at=now()` | `sync_tables.py:64-73` · `sync_master.py:121-136` |

- `SyncTable.write` 는 **비교 없이 무조건 덮어쓴다.** 바뀐 것만 쓰는 가드나 「DAY 가 고쳤으면 건너뜀」 가드가 없다(`sync_persistence.py:22-35`). 그래서 dev · prod 모든 방의 `updated_at` 이 오늘(12-07)이다. **`updated_at` 으로는 DAY 에서 고쳤는지 알 수 없다.**
- 덮는 칸은 손으로 쓴 목록(`scripts/devtools/sync_contracts.py:12-22` `SPECS["Zone"]` · `SPECS["Room"]`)에서 만든다. **room 에 새 칸을 더하더라도 이 목록에 넣지 않으면 동기화가 덮지 않는다.**
- 구역을 모르는 방은 건너뛴다(`sync_master.py:110-116`).

### 2-3. 사라짐 처리

- `_mark_absent_master` → `Refs.mark_absent`(`sync_references.py:317-347 · 389-402`): **그 종류의 `external_ref` 중** 이번 응답에 없던 연결을 `is_present_in_source=false` 로 바꾸고, 그 DAY 행에 `deleted_at=now` 를 넣는다.
- 응답이 비었거나 전부 매핑에 실패하면 사라짐 처리를 하지 않는다(`absence_keep` · `sync_references.py:377-386`).

### 2-4. DAY 가 방 · 구역을 만들거나 고치면

| DAY 동작 | 다음 동기화 결과 | 근거 |
|---|---|---|
| KOS 방(연결 있음)의 이름 · 순서 · 구역 고침 | **KOS 값으로 되돌아간다**(1시간 안) | 2-2 |
| KOS 방을 DAY 에서 지움(`deleted_at`) | **되살아난다**(`deleted_at=None` 으로 씀) | `sync_master.py:131` |
| KOS 구역의 이름 · 순서 · 기본 고침 | 되돌아간다 | `sync_master.py:92-95` |
| **DAY 전용 방 새로 만듦**(`external_ref` 없음) | **건드리지 않는다 — 살아남는다.** upsert 는 KOS 응답의 행만 쓰고, `mark_absent` 는 `external_ref` 가 있는 행만 본다 | `sync_master.py:117-136` · `sync_references.py:331-347` |
| DAY 전용 방을 KOS 구역에 둠 | 방은 살아남는다. KOS 가 그 구역을 지우면 구역에 `deleted_at` 이 붙지만 방에 연쇄는 없다(FK 만 있고 연쇄 삭제 코드는 없다) | 같은 곳 · `mark_absent` 는 그 표만 바꾼다 |
| 「KOS 에 없는 방」이 나중에 KOS 에 생김 | 다른 행(새 uuid)으로 따로 들어온다. 이름으로 잇는 코드는 없다 | `Refs.link` 는 외부 id 로만 잇는다(`sync_references.py:230-315`) |

지금 **운영 코드에서 room · zone 에 쓰는 곳은 동기화 하나뿐이다.** `git grep -n -E "(insert|update|delete)\((Room|Zone)\)|Room\(|Zone\(" origin/dev -- backend scripts` 결과 운영 코드 0건, 시험 코드만 있다(`tests/day/factories.py:97` 등). 설정 화면 API 도 없다.

### 2-5. DAY 전용 방의 KOS 쓰기 영향(지금 코드 기준)

| 동작 | DAY 전용 방이면 | 근거 |
|---|---|---|
| 예약 상세 접수 「관리실 배정」 | **거부**(`InvalidRequest "room is not linked to the crm"`) | `services/reservation_care_writes.py:199-215` |
| 시술 현황 방 이동(이동) | DAY 의 `visit.room_id` · 작업 `room_id` 는 바뀌지만 KOS 쓰기는 `Skipped("assign_room")` | `services/board_rooms.py:105-152` |
| 시술 현황 방 이동(점유 유지) | 외부 id 가 없으면 409 conflict | `services/board_rooms.py:95-96 · 173-179` |
| 자동 「방 배정」 · 점유 유지 회차 | 건너뛰고(`no_room` 카운트) 1시간에 한 번 경고 | `services/board_room_assign.py:119-123 · 433-436` · 시험 `tests/day/board/test_board_room_rule_2.py:198-218`(「연결 없음」 방) |
| 일정 동기화 | `visit.room_id = ref(rooms, KOS 카드 방)` 로 덮는다. DAY 전용 방은 KOS 에 없으니 **KOS 쪽 방(또는 NULL)으로 돌아간다.** 점유 유지 중(`hold_room`)일 때만 앞 값을 지킨다 | `emr/sync_schedules.py:145 · 314-316` |

---

## 3. 방을 쓰는 곳 — 전수

### 3-1. grep 명령 · 건수(`origin/dev` `bd2d104e`)

| # | 명령 | 건수 |
|---|---|---|
| G1 | `git grep -n -P '(?<![A-Za-z_])(Room\|Zone)(?![A-Za-z_])' origin/dev -- backend` | 127줄(시험 포함) · 운영 코드 74줄 |
| G2 | `git grep -n -P '(?<![A-Za-z_])(room_id\|zone_id\|started_room_id\|current_zone_id\|reception_zone_id\|reservation_zone_id\|default_zone_id)(?![A-Za-z_])' origin/dev -- backend app` | 565줄 · chat 줄을 빼면 **424줄 / 91파일**(운영 · 시험 · 마이그레이션) |
| G3 | `git grep -n -i -E "room\|zone" origin/dev -- app \| grep -v -i -E "chat\|zoneinfo\|timezone"` | 714줄(Flutter 앱 · 시험 포함) |
| G4 | `git grep -n -i -E "room" origin/dev -- backend/day/templates backend/day/static \| grep -v -i chat` | 172줄(웹 템플릿 · JS) |
| G5 | `git grep -n -E "room_rank\|w\.rooms\.values" origin/dev -- backend/day` | 5곳(방 순서를 쓰는 곳) |

G1 에서 `chat.py` docstring 의 `Room`(채팅방) 2줄은 방 · 구역과 무관하다.

### 3-2. 운영 코드에서 Room · Zone 표를 읽는 곳(G1 운영 코드 74줄 전부 분류)

| # | 곳 | 무엇 | 정렬 기준 | 「방 순서」가 바뀌면 바뀌는 화면 |
|---|---|---|---|---|
| R1 | `queries/board.py:263-268` `load_world` | 판의 방 목록 `world.rooms`(지운 방 뺌 · **구역 무관 병원 전체**) | `Room.sort_order, Room.title, Room.id` | R2 ~ R5 의 원천 |
| R2 | `presentation/board_room_view.py:86-132` · `policies/board_room_rules.py:160-168` `room_rank` | 시술 현황 **「방별 순」 탭 방 칸**(웹 · 앱 `roomView` 같은 값 · 앱은 서버 순서 그대로 `app/lib/model/board.dart:436`). 지운 방에 앉은 방문이 있으면 그 칸이 맨 뒤 | `(0, sort_order, title, id)` · 지운 방 `(1, 0, title, id)` | 시술 현황 방별 순(웹 · 앱) |
| R3 | `policies/board_room_rules.py:149-157` | 카드 정렬 「방별 순」 | `(is_home, room_rank)` | 시술 현황 카드 순 |
| R4 | `presentation/board.py:78-85` | **방 옮기기 목록**(빈 방 먼저 → 배정됨, 묶음 안은 방 순) | `w.rooms` 순 → `bool(takenBy)` | 방 이동 시트(웹 · 앱 `app/lib/ui/room_move.dart`) |
| R5 | `presentation/board.py:352-362` | **「시술 완료」 탭** 묶음 순서(원래 방 순 · 방 없는 묶음은 끝) | `enumerate(w.rooms)` | 시술 완료 탭 |
| R6 | `queries/board.py:106-110` · `services/board_listing.py:33-36` | 카드 · 목록의 방 이름(`outerjoin Room`) | — | 이름만 |
| R7 | `queries/board.py:291-310` `load_room_view` | 지운 방 이름(`gone_rooms`) | — | 이름만 |
| R8 | `queries/reservation_treatments.py:89-146` `rooms()` ← `services/reservation_detail_care.py:121` · `services/reservation_care_writes.py:208` | **예약 상세 접수 「관리실」 목록 · 검증.** 그 방문의 구역(`reception → current → reservation zone` · `reservation_detail_care.py:24-26`)만 보인다 | `Room.sort_order, Room.title, Room.id` → 빈 방 먼저 | 예약 상세 접수 관리실 목록 |
| R9 | `services/ext_catalog.py:168-176` ← `routers/api/ext.py:424-427` `GET /rooms` | **외부 연동(ext) 방 목록** — 연동처(charty 등)에 나간다 | `Room.sort_order, Room.title, Room.id` | 연동처 화면(우리 밖) |
| R10 | `services/ext_reservations.py:153-168` | ext 예약 목록의 방 | — | 이름만 |
| R11 | `services/ext_detail.py:234-240` | ext 예약 상세의 예약 구역 이름(`Visit.reservation_zone_id`) | — | 이름만 |
| R12 | `services/ext_availability.py:66-74` | ext 예약 가능 시간 — 구역별 정원 | `Zone.is_default desc, Zone.sort_order, Zone.id` | **구역 순서**가 바뀌면 고르는 구역이 바뀔 수 있다 |
| R13 | `services/notifications.py:457` · `notification_cancel.py:153` · `reservation_care_writes.py:405` · `reservation_detail_care.py:82` | 알림 · 응답의 방 이름 | — | 이름만 |
| R14 | `emr/sync_master.py` · `sync_tables.py` · `sync_references.py:74` | 동기화(2절) | — | — |

### 3-3. `room_id` · `zone_id` 칸을 가진 표(FK)

| 칸 | 채우는 곳 | 근거 |
|---|---|---|
| `visit.room_id` (카드 방) | KOS 일정 동기화(카드 방 = 방이 있는 작업 중 `roomAssignedDateTimeUtc` 가 가장 늦은 것) · DAY 방 이동 · 접수 관리실 배정 | `emr/kos/mapper.py:396-416 · 543` · `sync_schedules.py:314-316` · `board_rooms.py:121` · `reservation_care_writes.py:404` |
| `visit.reception_zone_id` · `current_zone_id` · `reservation_zone_id` | KOS 일정 동기화 | `sync_schedules.py:132-144 · 310-311` · `mapper.py:601-607` |
| `visit_task.room_id` · `room_assigned_at` | KOS 동기화 · 방 이동 | `sync_tables.py:158-166` · `board_rooms.py:117-120` |
| `visit_task.started_room_id` | [시작] 때 카드 방 | 0008 · `models/task.py` |
| `staff.default_zone_id` | KOS 키 보충 | `models/staff.py` · prod 8/95 명 채움 · dev 0/84 |
| `reservation_group_capacity.zone_id` | KOS 동기화(그룹 × 구역 정원) | `sync_master.py:175-201` |
| `visit_occupied_resource.zone_id` | KOS 동기화(예약이 잡은 구역) | `sync_tables.py:263` |

G2 의 나머지 운영 파일(board_room_assign · board_room_hold · board_tasks · board_calls · board_quick_start · board_home · customers · reservation_writes · reservation_write_base · kit_board 라우터 · schemas/events · day.js · reservations_detail.html)은 위 칸을 읽고 옮기는 곳이다. 방 순서를 쓰지 않는다(정렬은 G5 5곳뿐).

---

## 4. 실제 값(SELECT 만)

### 4-1. 병원 · 구역 · 방

```sql
-- 구역마다 살아 있는 방 · 지운 방 · KOS 연결
select z.hospital_id, z.title, z.sort_order, z.is_default, (z.deleted_at is not null),
  (select count(*) from room r where r.zone_id=z.id and r.deleted_at is null),
  (select count(*) from room r where r.zone_id=z.id and r.deleted_at is not null),
  exists(select 1 from external_ref e where e.entity_type='zone' and e.entity_id=z.id and e.deleted_at is null)
from zone z order by z.hospital_id, z.sort_order, z.title;
-- KOS 연결 없는 방
select count(*) from room r where not exists(select 1 from external_ref e
  where e.entity_type='room' and e.entity_id=r.id and e.deleted_at is null);
```

| DB | 병원 | 구역(순서 · 기본) | 살아 있는 방 | 지운 방 | `sort_order` 분포 | 연결 없는 방 |
|---|---|---|---|---|---|---|
| dev | KOS 데모 지점(1곳) | 4층(0 · 기본) | 28 | 0 | **전부 0** | 0 |
| dev | 〃 | 미사용(0 · 아님) | 13 | 0 | 1 ~ 13(겹침 없음) | 0 |
| prod | 세라미크 명동점(1곳) | 4층(0 · 기본) | 28 | 0 | 1 ~ 28(겹침 없음) | 0 |

- `external_ref` room · zone 은 전부 `is_present_in_source = true` 다(dev room 41 · zone 2, prod room 28 · zone 1).
- 같은 병원에 이름이 같은 방은 dev · prod 모두 0건이다.
- **dev 판 순서:** R1 정렬이 구역을 보지 않으므로 4층 28개(0 · 이름순)가 먼저 오고, 그 뒤에 미사용 13개(1 ~ 13)가 붙는다. 미사용 구역 방도 방 옮기기 목록 · 방별 순 칸 · ext `/rooms` 에 나온다(R2 · R4 · R9 는 구역으로 거르지 않는다).
- 방 이름: dev 4층 = `A-룸1~9 · A-레이저실 · A-시술실1~3 · A-회복실1~3 · A-트윈 1-1/1-2 · B-룸11~16 · B-트윈2-1/2-2/3-1/3-2`, dev 미사용 = `VIP실 · 상담실1 · 2 · 중간대기실(관리-간호) · 중간대기실(간호-관리) · 리클라이너 · 시술실1 · 2 · 레이저실1 · 2 · 피부관리1 · 2 · 수면실`, prod 4층 = dev 4층과 같은 28개에 구분자만 `_` 다(`A_룸1` …). prod 순서는 `A_룸1~9 → A_레이저실 → A_트윈 → A_시술실 · 회복실 번갈아 → B_룸 → B_트윈` 이다.
- 기준판 스냅샷(`reference/2026-12-03-day-design/data/natural/room.json` · `zone.json`)은 dev 41행 · 2구역과 같다(4층 0 × 28 · 미사용 1~13).
- 기획 주의 1(설정 578줄)은 「명동점 4층 구역 하나 · 방 30개」라고 적었는데 **prod DB 는 28개**다.

### 4-2. 구역을 가리키는 다른 표

| | dev | prod |
|---|---|---|
| `visit.current_zone_id` 의 구역(최근 30일 · 앞으로 잡힌 예약 포함) | 4층 283 | 4층 419 |
| `current_zone_id ≠ reception_zone_id` | 0 | 0 |
| 카드 방이 속한 구역 | 4층 202(미사용 0) | 4층 394 |
| `reservation_group_capacity` | 미사용 1 · 4층 13 | 4층 6 |
| `visit_occupied_resource` | 미사용 242 · 4층 1371 | 4층 553 |

dev 「미사용」 구역 방에 고객이 앉은 적은 없다. 그런데 예약 정원 · 점유에는 미사용 구역이 쓰인다.

---

## 5. 고객 위치 — 내원 상태별 방 · 구역

### 5-1. 코드

- 상태 8개 = KOS `flowStep` 그대로(`enums/visit.py:18-28`): 예약 · 접수 · 상담 대기 · 상담 · 시술 대기 · 시술 · 귀가 대기(`procedure_done`) · 귀가 완료(`completed`).
- `visit.room_id` = KOS 카드 방(방이 있는 작업 중 가장 늦게 배정된 것 · `mapper.py:396-416`). **상태와 상관없이 KOS 작업에 방이 있으면 채워진다.**
- 방 점유로 치는 상태 `ROOM_TAKEN_STEPS` = 시술 대기 · 시술 + 상담 · 상담 대기 · 접수(`policies/board_rule_values.py:30-42`). 「방별 순」 칸에 앉는 방문은 시술 대기 · 진행 카드와, 방이 있는 접수 · 상담 대기 · 상담(`PRE_BOARD_STEPS` · `board_room_view.py:56-66`)이다. 귀가 대기(`is_home`)는 판 방 칸에서 빠진다(`board_room_view.py:91`).
- 접수 때 「관리실 배정」으로 방이 정해진다(`reservation_care_writes.py:381-407`). 기획 CC-23 목적(설정 508줄)도 「접수 때 고른 관리실이 고객의 현재 배정 관리실」이다.

### 5-2. 실제 값

조건: `visit.deleted_at is null and reserved_start_at >= now() - interval '30 days'`. 앞으로 잡힌 예약도 들어간다. dev 432건(11-09 ~ 01-26), prod 550건(11-12 ~ 12-08).

```sql
select v.flow_step, count(*),
 count(*) filter (where v.room_id is not null),
 count(*) filter (where v.current_zone_id is not null),
 count(*) filter (where exists(select 1 from visit_task t where t.visit_id=v.id and t.deleted_at is null and t.room_id is not null)),
 count(*) filter (where exists(select 1 from visit_task t where t.visit_id=v.id and t.deleted_at is null
                  and t.is_room_assign and t.status not in ('done','canceled')))
from visit v where … group by v.flow_step;
```

| 상태 | dev 건수 | dev 방 있음 | dev 구역 있음 | dev 열린 「방 배정」 | prod 건수 | prod 방 있음 | prod 구역 있음 |
|---|---|---|---|---|---|---|---|
| 예약 | 148 | 0 | 4 | 0 | 143 | 4 | 12 |
| 접수 | 22 | 2 | 21 | 0 | 0 | — | — |
| 상담 대기 | 40 | 9 | 39 | 5 | 0 | — | — |
| 상담 | 16 | 1 | 15 | 1 | 2 | 2 | 2 |
| 시술 대기 | 86 | 83 | 86 | 38 | 4 | 4 | 4 |
| 시술 | 27 | 27 | 27 | 15 | 2 | 2 | 2 |
| 귀가 대기 | 42 | 39 | 41 | 0 | 9 | 9 | 9 |
| 귀가 완료 | 51 | 41 | 50 | 0 | 390 | 373 | 390 |

`visit.room_id` 가 있는 건수와 「작업 중 방 있음」 건수는 모든 상태에서 같다.

### 5-3. 방이 없는 고객은 어디에 있다고 알 수 있나

- 지금 DB 로 알 수 있는 것은 **내원 상태(`flow_step`)와 구역(`current_zone_id`)뿐이다.** 구역은 dev · prod 모두 「4층」 하나라 위치를 가르지 못한다.
- 데스크 · 접수대기실 · 인포 · 상담실 같은 「방이 아닌 자리」를 담는 칸은 없다. KOS 도 그런 값을 주지 않는다(mapper 가 받는 칸 = 2-1).
- 그래서 「접수했는데 방 없음 = 대기실」 같은 판단은 **상태에서 끌어낸 추정이다.** DB 에 그 사실이 있는 것은 아니다.

---

## 6. 기존 기획 · 시안과 DB 의 어긋남

### 6-1. 설정 시안 re1(`reference/2026-12-03-day-design/pages/settings/`)

| 시안 | 보이는 것 | DB 와 |
|---|---|---|
| `settings-rooms.html`(편집 기본) | 구역 카드 2개(4층 28 · 기본 / 미사용 13) · 구역마다 「수정」 · 「방 추가」 · 방 칩(이름만) · 「구역 추가」 | 칩 순서 = 구역 안 `sort_order → 이름`. **4층 칩은 sort_order 가 전부 0 이라 이름순이다.** 판(R1)은 구역을 가리지 않고 줄 세우는데 시안은 구역별로 나눈다 |
| `settings-rooms-kos.html` | 같은 읽기 화면 + 배너 「KOS 연동 · 마지막 동기화 …」(43줄) · 버튼 없음 | 지금 코드와 맞다(편집 API 없음 · 동기화가 주인) |
| `settings-rooms-zone.html` 구역 수정 모달 | 이름* · 순서 · 기본 · 삭제(54-55줄) | 칸은 zone 과 맞다. 다만 KOS 연결 구역을 저장하면 **1시간 안에 되돌아간다**(2-4). 「기본」을 둘 이상 켜는 것을 막는 제약이 DB 에 없다 |
| `settings-rooms-edit.html` 방 수정 모달 | 이름* · 순서 · 구역(4층 / 미사용) · 삭제(54-61줄) | 칸은 room 과 맞다. **위치 · 크기 입력이 없다.** KOS 방이면 저장해도 되돌아가고, 삭제해도 되살아난다. 「순서」 입력값이 `0` 이라 4층은 모든 방이 같은 순서다 |

### 6-2. 기획 CC-23 「관리실 정보 등록」(설정 502-580줄 · CC-23-2 582줄~)

| 기획 항목 | 기획 | DB 지금 |
|---|---|---|
| 관리실 이름(545 · 565줄) | **KOS 방 이름 그대로** · 자동 | `room.title` = KOS `title` 을 덮어쓴다 — 맞다. 사용자 결정(설정에서 이름을 고친다)과는 어긋난다 |
| 구역(546줄) | 운영 담당이 고름(목업 A구역 · B구역) · CC 에 저장 | `room.zone_id` = KOS `zoneId` 가 덮는다. KOS 구역은 「4층」 하나다. **A · B 는 구역이 아니라 방 이름 앞글자(`A-` · `B-`)다** |
| 방 종류(547줄 · CC-23-2) | KOS 방 종류 값을 불러와 고름 | **칸 없음.** KOS mapper 도 방 종류를 받지 않는다(2-1). KOS 에 그런 값이 있는지는 확인 안 됨 |
| 침대 수(548 · 572줄) | 1 ~ 4 · 침대 수만큼 고객 | **칸 없음** |
| 사용 여부(549 · 567줄) | 지우지 않고 사용을 끈다 | **칸 없음.** `deleted_at` 만 있고 동기화가 되살린다 |
| 짝 KOS 방(550 · 566줄) | 관리실 ↔ KOS 방 짝 · 1:1 | 별도 표 없음. `room` 자체가 KOS 방 사본이다(`external_ref` 1:1) |
| 순서 · 고친 운영 담당 · 시각(552 · 570 · 571줄) | 순서 = 관리실 배정 · 이동 목록 · 시술 현황 「배치순」 | `sort_order` 만 있고 KOS 가 덮는다. 고친 사람 칸은 없다(`event_log` 는 있음) |
| 평면도 위치 | 언급만 있다(CC 원내 현황 · 개요 141줄 「병원 평면도 한 장」) | **칸 없음** |

### 6-3. 원내 현황 v2 시안(`orchestration/work/day-room-board/design/hospital-board-v2.html` · `design-2-report.md` ⑤ 57-77줄)

- 평면도 27칸과 DB 방 이름이 맞는 칸은 0개였다(⑤ 표). 이 조사로 확인한 사실은 셋이다. ① DB 방은 dev · prod 모두 「4층」 한 구역 28개다. ② 「데스크 · 접수대기실 · 인포」에 대응하는 행이 room 에 없다. ③ 「회복실 · 레이저실」은 DB 에는 있고 평면도에는 없다.
- ⑤ 질문 1(평면도는 어느 지점인가)은 **확인 안 됨**. DB 로는 가릴 수 없다.

---

## 7. 방 안 사람 — 고객 · 직원 · 직원 상태(코디 추가 질문 · `research-2-instructions.md`)

같은 `origin/dev` `bd2d104e` 와 dev DB(SELECT 만)로 봤다. 실제 값 조건은 5-2 와 같다(최근 30일 + 앞으로 잡힌 예약 · 「방 배정」 작업 제외). prod 는 보지 않았다.

### 7-1. 네 장면 — 무엇이 어디에 남나

관련 표:
- `consultation(visit_id, started_at, counselor_id, doctor_id)` — `models/visit.py:175-193`
- `visit.requested_counselor_id` · `consultation_info_counselor_id` — `models/visit.py:92 · 120`
- `visit_task_staff(task_id, staff_id, role ∈ assignee · doctor · called_doctor)` — `models/task.py:213-220` · `enums/task.py:27-30`
- `doctor_call(visit_id, kind ∈ one · all, target_staff_id, called_by_staff_id, closed_at)` · `doctor_call_task` · `doctor_call_accept(call_id, task_id, doctor_staff_id, accepted_at)` — `models/task.py:223-253`
- `visit_task.started_at · started_room_id · completed_at · doctor_called_at · doctor_assigned_at · status` — `models/task.py:100 · 130-138`
- `visit_task_chart_log.staff_id`(「그때 담당자 — 간호관리 = DAY 만 · 의사 = 집도의」) — `models/task.py:205-206`
- `event_log`(actor · 종류 · payload)

**어느 표에도 「직원 ↔ 방」 칸은 없다.** 직원이 어느 방에 있는지는 「직원 → 작업(또는 상담 · 호출) → 방문 → `visit.room_id`」로만 끌어낼 수 있다.

| 장면 | 「이 방에 이 고객」 | 「이 방에 이 직원」 | 생김 · 지워짐 | 근거 |
|---|---|---|---|---|
| ① 예약 현황에서 상담사 · 관리실 배정(접수) | `visit.room_id` = 고른 관리실(DAY 가 바로 씀) + KOS `assign_room` 쓰기 | 상담사는 **DAY 에 바로 쓰지 않는다.** KOS 상담 기록 쓰기(`ConsultationCounselorWriteData` · 있으면 첫 상담 기록 수정, 없으면 새로)만 쌓는다. DAY 의 `consultation.counselor_id` 는 다음 일정 동기화가 KOS 에서 가져와 채운다. 화면은 `consultation` 첫 줄 → 없으면 `visit.consultation_info_counselor_id` 순으로 상담사를 읽는다 | 접수 때 생긴다. 상담사 바꾸기 = `PUT …/counselor`(상담 대기만). 상담사가 방을 떠나는 시점을 담는 칸은 없다 | `services/reservation_care_writes.py:218-275 · 328-331 · 345-365 · 381-407` · `services/reservation_detail_care.py:36-50` · `queries/board.py:65-76 · 135-158` |
| ② 상담 · 시술 정보 KOS 입력 → 시술 현황 반영 | 시술 줄(`visit_task`)이 KOS 일정 동기화로 생긴다. 카드 방 = 방이 있는 작업 중 가장 늦게 배정된 것 | KOS 작업의 `assignees` · `doctors` · `calledDoctors` → `visit_task_staff`(assignee · doctor · called_doctor). 동기화 때마다 KOS 에 없는 짝은 `deleted_at` | KOS 값이 바뀔 때 생기고 지워진다. 반영 중인 DAY 쓰기가 있으면 그 역할은 건너뛴다(`held_roles`) | `emr/sync_tasks.py:405-460` · `emr/kos/mapper.py:396-416 · 487-488` |
| ③ 의사 호출 → 수락 | 고객은 그대로 카드 방(`visit.room_id`) | 호출 = `doctor_call` + `doctor_call_task` 행(호출 시각 = `created_at`). 수락 = `doctor_call_accept(doctor_staff_id, accepted_at)` 행 + KOS `accept_doctor` 쓰기. 받을 수 있는 줄은 **수락하면 바로 시작한다**(`start_on_accept` → `begin_task` = `started_at` · `started_room_id` = 그 순간 카드 방 · 첫 시작이면 고객 단계 시술). 집도의는 KOS 반영 뒤 동기화로 `visit_task_staff` doctor 가 된다. KOS 에서 받은 호출 · 수락도 같은 표에 쓴다(`kos_calls.py`) | 호출 취소 · 재호출 = `doctor_call.closed_at`. 원장 변경 = `doctor_call_accept.doctor_staff_id` 를 바꾼다. 시작 취소 = `started_at` · `started_room_id` 를 비운다. 시술 끝 = 작업 `status=done` · `completed_at`. **의사가 방을 나간 시각을 따로 담는 칸은 없다**(완료 시각이 대신할 뿐) | `services/board_calls.py:156-165 · 222-232 · 264-330 · 362-390` · `services/kos_calls.py:273-283 · 334 · 376` · `services/board_tasks.py:84-107 · 196-206 · 315-335` |
| ④ 의사 없이 간호 · 관리가 바로 시작 | 그대로 카드 방 | [시작] · 빠른 시작 모두 `started_at` · `started_room_id` 를 쓴다. 빠른 시작은 집도의 자리에 **병원 시스템 계정**을 넣는다(`_set_task_doctor`). **시작한 간호 · 관리 직원은 DAY `visit_task_staff` 에 바로 쓰지 않는다.** 남는 곳은 ⓐ `event_log`(`task.start` · `task.quick_start` 의 actor = 누른 직원) ⓑ 완료 때 KOS 담당자 쓰기(`_assignee_for` = 누른 직원의 KOS id, 없으면 시스템 계정) → 동기화 뒤 `visit_task_staff` assignee ⓒ 차트 이력 `visit_task_chart_log.staff_id`(간호관리 담당자 · DAY 만) | 시작 취소면 `started_*` 를 비운다. 담당자 짝은 KOS 동기화가 바꾼다 | `services/board_tasks.py:84-122` · `services/board_quick_start.py:50-130 · 166-174` · `services/board_transactions.py:285-291` |

dev 실제 값(행 수):

```sql
-- 내원 상태별: 작업 · 시작됨 · 진행한 방 · 완료 / 역할별 직원 짝이 있는 작업
select v.flow_step, count(*), count(*) filter (where t.started_at is not null),
  count(*) filter (where t.started_room_id is not null), count(*) filter (where t.status='done')
from visit v join visit_task t on t.visit_id=v.id and t.deleted_at is null and not t.is_room_assign
where v.deleted_at is null and v.reserved_start_at >= now() - interval '30 days' group by 1;
-- (짝) … join visit_task_staff s on s.task_id=t.id and s.deleted_at is null group by flow_step, s.role
```

| 상태 | 작업 | 시작됨 | 진행한 방 | 완료 | assignee 짝 | doctor 짝 | called_doctor 짝 | 상담사 있는 방문(`consultation`) / 방문 |
|---|---|---|---|---|---|---|---|---|
| 예약 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 1 / 148 |
| 접수 | 24 | 0 | 0 | 2 | 2 | 0 | 2 | 5 / 22 |
| 상담 대기 | 26 | 0 | 0 | 9 | 8 | 7 | 0 | 6 / 40 |
| 상담 | 9 | 0 | 0 | 1 | 0 | 1 | 0 | 1 / 16 |
| 시술 대기 | 306 | 2 | 2 | 3 | 80 | 50 | 2 | 14 / 86 |
| 시술 | 123 | 45 | 45 | 25 | 84 | 105 | 0 | 4 / 27 |
| 귀가 대기 | 143 | 79 | 69 | 138 | 113 | 136 | 0 | 8 / 42 |
| 귀가 완료 | 117 | 27 | 27 | 94 | 90 | 91 | 0 | 11 / 51 |

- 상담 단계 방문의 상담사 칸: 상담 대기 40건 중 `consultation_info_counselor_id` 6 · `requested_counselor_id` 8, 상담 16건 중 1 · 4. **상담 중인 고객의 상담사가 DB 에 거의 없다**(dev 데모 데이터 기준).
- 호출(`doctor_call` · 살아 있는 행): one 20건(닫힘 2 · 지정 의사 20), all 74건(닫힘 21). 수락 184행 · 호출 58건 · 의사 9명.
- 시술 진행 중인 작업 123개 중 `started_at` 이 있는 것은 45개다. 나머지는 KOS 에서 진행으로 바뀌어 DAY 시작 기록이 없는 것으로 보이지만, 이것은 **확인 안 됨**이다.

### 7-2. 「지금 이 방에 누가 있나」 쿼리

- **한 번에 뽑는 쿼리는 없다.** 원내 현황 화면도 아직 없다. 레일 메뉴에 `("hospital_board", "원내 현황")` 이 있지만 경로(`HREFS`)가 없다(`backend/day/menu.py:33 · 39-44`). 예약 현황 오른쪽 패널 「원내 현황」(`queries/reservation_inhouse.py` · `services/reservations.py:85-106`)은 오늘 방문 카드 목록이다. 방 · 직원으로 묶지 않고 상담사 이름만 싣는다.
- **가장 가까운 것은 시술 현황 판의 `load_world` + `room_columns` 다.**
  - `queries/board.py` `load_world` 는 오늘 방문 · 카드 방 이름 · 작업 · 집도의(`visit_task_staff` doctor · 357-360줄) · 호출 · 수락(412-414줄) · 상담사(`counselor_rows` 65-76 · 135-158줄) · 직원과 직무 태그(`load_staff` 438-449줄) · 방 목록(263-268줄)을 한 번에 읽는다.
  - `presentation/board_room_view.py:86-132` `room_columns` 가 방 → 그 방에 앉은 방문(카드 방 · 방 있는 접수 · 상담 단계) · 점유 유지 칸을 만든다(「방별 순」 탭).
  - 그 칸에 직원은 없다. 고객과 카드 값만 있다.
- 따로 짠다면 조인 대상은 다음과 같다(결정 아님 · 재료 목록). 기준은 `visit`(오늘 · `room_id`) → `room`. 고객은 `visit.customer_id → customer`, 상태는 `visit.flow_step`. 상담사는 `consultation.counselor_id`(첫 줄) 또는 `visit.consultation_info_counselor_id`. 의사는 `visit_task_staff`(doctor · called_doctor) 또는 `doctor_call_accept.doctor_staff_id`(살아 있는 `doctor_call`, `closed_at IS NULL`). 간호 · 관리는 `visit_task_staff`(assignee) 또는 `event_log` `task.start` · `task.quick_start` actor. 진행 중 판정은 `visit_task.started_at IS NOT NULL AND status <> done`. 직무는 `staff.job_role_id → job_role.tags`.

### 7-3. 직원 「지금 상태」 · 출근 · 스케줄

- **출근 · 근무 스케줄 데이터는 없다.** `git grep -n "__tablename__" origin/dev -- backend/day/models` 에 schedule · shift · attend · duty · roster 표가 0건이다(걸린 것은 `visit_etc_work_staff` 하나로 무관). 기획 CC-21 근무 스케줄(설정 500줄)은 다른 문서로 넘겨져 있고 구현이 없다.
- 직원 표에 있는 것은 `staff.is_active` · `is_system_account` · `job_role_id` · `default_zone_id`(`models/staff.py:44-62`)와 직무 `job_role.tags`(`models/staff.py:65-77`)뿐이다. 「지금 응대 중 · 대기」 칸은 없다.
- 「응대 중」은 7-2 재료(진행 중 작업의 assignee · doctor, 수락한 의사, 상담사)에서 **끌어낼 수만 있다.** 「대기」는 「그 직원이 걸린 진행 중 일이 없음」으로만 셀 수 있다. 출근 여부를 모르므로 「출근했는데 대기」와 「안 나옴」을 가르지 못한다.
- 로그인 세션(`login_session`)은 있다. dev 오늘 로그인한 직원은 1명이다. 출근 대용으로 쓸 수 있는지는 정할 것이다(아래).
- dev 직원 직무 태그 분포(살아 있는 행 · 전체 / `is_active`): 태그 없음 6/3, admin 24/21, 모든 태그 묶음(시스템 계정 1 포함) 12/8, admin+nurse+skincare+call_counselor+coordinator 1/1, call_counselor 3/2, call_counselor+counselor+coordinator 7/5, counselor 4/2, counselor+admin 5/3, doctor 5/2, doctor+admin 2/2, nurse 8/7, skincare 7/4. **한 직원이 태그를 여럿 가진다.** 「직무별」 묶음은 태그 하나로 갈리지 않는다. 판은 간호 · 관리를 `NURSE_TAGS = {nurse, skincare}`(`queries/board.py:62`)로 묶는다.

### 7-4. 정할 것(§7 에서 나온 것 · 결정 아님)

| # | 무엇 | 선택지 · 영향 |
|---|---|---|
| 7-a | 방 안 직원의 원천 | ⓐ KOS 사본(`visit_task_staff` · `consultation`): 반영 지연이 있고, 상담사가 비어 있는 경우가 많다(dev) ⓑ DAY 동작 기록(`event_log` actor · `doctor_call_accept`): 누른 즉시 알지만 KOS 에서 한 일은 빠진다 ⓒ 둘을 합침: 우선순위 규칙이 필요하다 |
| 7-b | 직원이 「방을 나감」의 기준 | 칸이 없다. 작업 완료 · 상담 단계 끝 · 호출 닫힘 중 무엇으로 볼지. 아니면 새 칸을 둘지 |
| 7-c | 오른쪽 패널 「오늘 출근」 | 스케줄 표가 없다. ⓐ 스케줄 기능 전까지 `is_active` 전원 ⓑ 오늘 로그인(`login_session`) ⓒ 새 출근 표 |
| 7-d | 「직무별」 묶음 기준 | 태그가 여럿이다. 직무(`job_role.name`) 단위인지, 태그 우선순위 단위인지 |

---

## 확인 안 됨

| 무엇 | 사유 |
|---|---|
| stg DB 값 | 브리프 범위가 dev · prod 라 보지 않았다 |
| KOS 에 방 종류 · 침대 수 · 위치 값이 있는지 | KOS 응답 원문 · HAR 을 보지 않았다. 지금 mapper 가 받는 칸만 확인했다(2-1) |
| 평면도 이미지가 어느 지점 · 층인가 | DB 에 평면도 정보가 없다 |
| 기획 「방 30개」와 prod 28개의 차이 원인 | KOS 원문을 보지 않았다 |
| 앱이 방 옮기기 목록을 따로 다시 정렬하는지 | `app/lib/model/board.dart:436`(roomView 「서버 순서 그대로」)만 확인했다. `room_move.dart` 의 정렬 코드는 grep(`sort\|order`)에 걸린 줄이 없어 따로 정렬하지 않는 것으로 보이지만, 다 읽지는 않았다 |

---

## 사용자가 정할 것

결정하지 않는다. 선택지와 각 선택지가 닿는 범위만 적는다.

### ① 격자 위치 · 크기를 어디에 저장하나

| 안 | 내용 | 영향 범위 |
|---|---|---|
| A. room 에 칸 추가 | `room.grid_x · grid_y · grid_w · grid_h`(이름 예시) | 마이그레이션 1개. `sync_contracts.py` `SPECS["Room"]` 에 넣지 않으면 동기화가 덮지 않는다(2-2). 방 하나 = 평면도 자리 하나로 묶이고, 방이 아닌 칸(③)은 담지 못한다. KOS 분리 뒤에도 그대로 쓴다 |
| B. 별도 배치 표(DAY 전용) | 예) `floor_cell(id, hospital_id, zone_id, room_id NULL 허용, kind, label, x, y, w, h, sort_order)` | `board_card_order` 같은 「KOS 표 옆 DAY 표」 선례가 있다(1-3). `room_id NULL` 이면 데스크 · 대기실 칸(③)도 담는다. room 은 KOS 사본으로 남아 동기화 충돌이 없다. 읽는 곳(R1 · 원내 현황)이 표 하나를 더 조인한다 |
| C. 구역마다 격자 크기 | `zone.grid_cols · grid_rows`(또는 B 표의 구역 행) | A · B 어느 쪽과도 같이 쓸 수 있다. dev 「미사용」 구역처럼 평면도가 없는 구역을 어떻게 둘지(④)와 묶인다 |

### ② 설정에서 고친 이름 · 순서 · 구역이 KOS 동기화를 이기게 하려면

| 안 | 바꿀 것 | 영향 범위 |
|---|---|---|
| A. 동기화 칸에서 빼기 | `SPECS["Room"]` 에서 `title · sort_order · zone_id` 를 뺀다(INSERT 때만 KOS 값 · UPDATE 안 함). zone 도 같은 식 | `sync_contracts.py` → 생성물 `sync_tables.py` · 시험 `tests/architecture/test_sync_contracts.py`. **KOS 에서 바꾼 이름이 더는 DAY 에 오지 않는다** — 기획 정책 1 · 5(565 · 569줄 「KOS 이름 그대로」)와 반대다. `deleted_at=None` 덮기도 빼야 DAY 삭제 · 「사용 끔」이 유지된다 |
| B. DAY 값 칸을 따로 두기 | `room.display_title · display_order`(NULL = KOS 값) 처럼 KOS 칸과 DAY 칸을 나눈다 | 동기화는 그대로 둔다. 읽는 곳 R1 · R2 · R4 · R5 · R8 · R9 정렬과 R6 · R10 · R13 이름(3-2 표)이 「DAY 값 있으면 DAY 값」으로 바뀐다. KOS 이름이 바뀌어도 원본이 남는다 |
| C. 칸별로 「DAY 가 고쳤나」 표시 | 고친 칸이 있으면 동기화가 그 칸을 건너뛴다(조건부 UPDATE) | `SyncTable.write` 는 지금 조건 없는 upsert 다(`sync_persistence.py:22-35`). 표 단위 공통 코드라 바꾸면 다른 동기화 표에도 닿는다 |
| D. KOS 분리(연말) 때까지 KOS 를 주인으로 둠 | 지금은 설정 = 읽기(`-kos` 시안), 분리 뒤 편집 | 코드 변화 없음. 사용자 결정(설정에서 이름 · 순서를 정한다)과 시기가 어긋난다 |

공통 주의: **구역(`zone_id`)을 DAY 에서 바꾸면** 접수 관리실 목록(R8 · 방문 구역의 방만)과 예약 정원 · 점유(`reservation_group_capacity` · `visit_occupied_resource` — KOS 구역 기준)가 서로 다른 구역을 볼 수 있다.

### ③ 데스크 · 접수대기실처럼 KOS 방이 아닌 칸을 둘 수 있나

| 안 | 내용 | 영향 범위 |
|---|---|---|
| A. room 에 DAY 전용 행 | `external_ref` 없는 room 을 만든다 | 동기화에서 살아남는다(2-4). 다만 R2 · R4 · R8 · R9 목록에 나오고, 방 이동 · 접수 배정 대상이 되면 KOS 쓰기가 안 된다(2-5 — 접수 배정은 거부, 이동은 DAY 에만 반영되고 일정 동기화가 되돌림). 목록에서 거를 칸(예: `kind`)이 필요하다 |
| B. 배치 표(① B)의 `room_id NULL` 칸 | 그림용 칸으로만 둔다 | 방 목록 · KOS 쓰기에 닿지 않는다. **고객이 그 칸에 있다는 사실은 DB 에 없다**(5-3). 칸에 고객을 앉히려면 상태 → 칸 규칙(예: 접수 · 방 없음 → 접수대기실)을 따로 정해야 한다 |
| C. 두지 않음 | 평면도 = room 만 | 방이 없는 고객(접수 · 상담 대기 대부분)을 평면도 밖(목록 · 띠)에 보인다 |

### ④ 「미사용」 구역을 평면도에서 어떻게 다루나

사실: dev 에만 있다(prod 없음). 방 13개에 고객이 앉은 적은 0건이다. 예약 정원 1행 · 점유 242행은 있다(4-2). 지금 판 목록(R2 · R4)과 ext `/rooms`(R9)에는 미사용 방도 나온다.

| 안 | 영향 범위 |
|---|---|
| A. 평면도에서 숨김(구역 단위) | 구역에 「평면도 표시」 같은 값이 필요하다(zone 칸 또는 ① C). 이름 「미사용」은 KOS 가 덮는 `title` 이라 이름으로 거르면 안 된다 |
| B. 평면도에 다른 탭 · 층으로 그림 | ① C 구역별 격자가 필요하다 |
| C. 방 목록에서도 뺌 | R1 · R8 · R9 거름 규칙이 바뀐다. 방 이동 · 접수 목록 · 연동처 목록에서 사라진다 |

### ⑤ (조사 중 나온 것) 방 순서의 범위

- 지금 `sort_order` 는 병원 전체를 한 줄로 세운다(R1). KOS 는 구역 안 순서를 주는 것으로 보이는데(dev 4층 전부 0 · 미사용 1 ~ 13), 이건 확인 안 됨이다.
- 설정에서 정하는 「방 순서」가 **구역 안 순서**인지 **병원 전체 순서**인지 정해야 한다. 구역 안이면 R1 정렬을 `zone.sort_order → room.sort_order` 로 바꿔야 하고, 그러면 R2 ~ R5 · R8 · R9 가 같이 바뀐다.
- 기획(설정 552 · 570줄)은 순서 하나를 「관리실 배정 · 이동 목록 · 시술 현황 배치순」에 같이 쓴다고 적었다. 원내 현황 평면도 배치(위치)와 이 순서를 따로 둘지도 정해야 한다.

---

## 검증

| 항목 | 결과 |
|---|---|
| 질문 1 ~ 7 답 + 근거 | 1절 ~ 7절 · 근거 `파일:줄`(`bd2d104e`) · SQL · 확인 못 한 것은 「확인 안 됨」 표 |
| grep 명령 · 건수 | 3-1 표(G1 ~ G5) |
| 비밀값 | 0(접속은 libpq 서비스 이름만 · 비밀번호 · 키 없음) |
| 개인정보 | 0(고객 값 없음 · 방 · 구역 이름과 개수만) |
| DB 쓰기 | 0(`default_transaction_read_only=on` 확인 · SELECT 만) |
| CENTURION_DAY | `git fetch origin dev` 만 · 체크아웃 · 작업트리 변경 없음 |
