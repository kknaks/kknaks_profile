# day-room-settings (Delivery #335) backend — WP-0 · WP-1 · WP-2 서버 · WP-3 결과 보고

- 워크트리 `CENTURION_DAY/day-room-settings` · 브랜치 `kknaksss/day-room-settings` · base origin/dev `6536b08f` · 커밋 없음(미커밋 변경)
- 정본: DAY-SPEC-010 · 000 개정 ⑨ · 002 ㊲ · 007 고침 13 · 008 ④(mediness `day-room-settings-spec`) · 구현 힌트 `survey-impl-report.md`

## 상태: done (WP-0 · WP-1 · WP-2 서버 · WP-3) — 화면(라우터 · 템플릿 · JS · CSS · menu)은 frontend 몫

## 1. 쓰는 곳 전수 grep (변경 전 · `6536b08f`)

| 찾은 것 | 곳 | 이번 처리 |
|---|---|---|
| `Room` · `Zone` 칸 사용(`Room.x` · `Zone.x`) | `emr/sync_tables.py` · `queries/board.py` · `queries/chat.py`(채팅방 ChatRoom — 무관) · `queries/reservation_treatments.py` · `services/{board_listing, chat_* (무관), ext_availability, ext_catalog, ext_detail, ext_reservations, notification_cancel, notifications, reservation_care_writes, reservation_detail_care}.py` · 템플릿 2 | 이름 · 순서 읽기만인 곳은 그대로. 배정 목록 4곳만 고침(아래 WP-3) |
| 방 목록 쿼리 `select(Room.id, Room.title…)` | `queries/board.py:262-268`(world.rooms) · `queries/reservation_treatments.py:142`(접수 관리실) · `services/ext_catalog.py:170`(ext `/rooms`) · `services/board_listing.py:33`(제목) · 단건 제목 4곳(`notification_cancel:153` · `notifications:457` · `reservation_care_writes:405` · `reservation_detail_care:82`) | 앞 3곳 거름 · 나머지 무변화 |
| `sort_order`(room · zone) | `sync_tables.py:58 · 70` · `queries/board.py:264-266` · `reservation_treatments.py:142` · `ext_catalog.py:172` · `ext_availability.py:74` · `policies/board_room_rules.py:163` | 무변화(OQ-RS-15 그대로) |
| `world.rooms` / `w.rooms` | `queries/board.py:268` · `presentation/board.py:83 · 88 · 357` · `presentation/board_room_view.py:80 · 124 · 125` · `policies/board_room_rules.py:165` · `services/board_rooms.py:106` · `routers/kit_board.py:305` | `BoardRoomData.assignable` 추가(기본 True) — 방 옮기기(83) · 방별 순(124) · 이동 검사(106)만 거름 · 원래 방 이름 · 「시술 완료」 묶음(357) · kit 은 그대로 |
| `Skipped("assign_room")` | `board_calls.py:90` · `board_rooms.py:152 · 265` | 무변화(카드 방은 KOS 가 정함 · 조사 §7-2) |
| `KIND_SENDERS` | `emr/kos/__init__.py:169 · 380 · 404` | 종류 6 추가 |
| `CHECKS` | `services/write_kinds.py` · `write_confirm.py:73-77 · 251` | 확인 함수 6 추가 |
| `confirmed_since` | `staff_role_management.py:308` · `emr_sync.py:262` · `auth.py:111 · 570` | 구역 · 방용 `room_settings_writes.confirmed_since` 새로 · `emr_sync.run_master` 에 가드 |
| `apply_master(` | `emr/sync_master.py:66` · `emr_sync.py:264` · 시험 4파일 | `keep_rooms` 키워드(기본 False — 기존 호출 무변화) |
| ext rooms | `routers/api/ext.py` → `services/ext_catalog.rooms` · `schemas/ext_directory.ExtRoomList` | 거름 + 설명 글자 갱신 |

## 2. 수행 — 파일

### WP-0 데이터
- 새 `backend/migrations/versions/20261207_0041_room_type.py`(revision `0041_room_type` ← `0040_pen_chart_request_key`): enum `occupant_kind`(staff · customer · mixed) · 표 `room_type`(id · hospital_id · name · occupant_kind · customer_scope `flow_step[]` NOT NULL · sort_order · 시각 3) · `room_type_job_role`(room_type_id, job_role_id 복합 PK · 시각 3) · `room` += room_type_id(FK) · capacity · grid_x/y/w/h · `zone` += grid_cols/rows — **새 칸 전부 NULL 허용 · server_default 없음** · `sync_contracts` 무변화. downgrade = 역순 삭제.
- 고침 `day/models/room.py`(Zone · Room 칸 · `RoomType` · `RoomTypeJobRole`) · `models/__init__.py` · `identifiers.py`(`RoomTypeId`) · `enums/room.py`(`OccupantKind`) · `tests/migrations/test_alembic.py`(HEAD = 0041).

### WP-1 KOS 쓰기
- `emr/write_kinds.py` — `ZONE_CREATE/RENAME/REORDER` · `ROOM_CREATE/RENAME/REORDER`(값 `zone_create` …) · `ZONE_WRITES` · `ROOM_WRITES` · `ROOM_SETTINGS_WRITES` · 보낸 결과 키 `REORDER_FAILED="reorderFailed"` · `SENT_ORDER="sentOrder"` · `SENT_ORDERS="orders"`.
- `emr/base.py` — `fetch_zones()` · `fetch_zone_rooms(zone)`(기본 `WriteNotSupportedError`) · `emr/factory.py` — `supports_room_settings(vendor)`(KOS 만).
- 새 `emr/kos/rooms_management.py`(`KosRoomsManagement` mixin · HAR 경로 · page `reservation/zone` · `reservation/room`):
  - Z1 · R1 = create → (보내기 직전 KOS 읽기) reorder 전부 · 새 것 맨 끝 1..N · 반환 = create `data` + `sentOrder` · **reorder 실패는 예외 없이 `reorderFailed: true`** · create 응답에 id 없음 = `EmrError`(상태 없음 → unknown) · create 4xx 는 그대로 올림(→ failed).
  - Z2 `update-zone {id,title}` · R2 `update-room {id,title,roomCategoryIds}` — `roomCategoryIds` = 보내기 직전 `get-rooms {zoneId}` 의 그 방 값 그대로(`zoneId` 안 보냄 · 방 없거나 모양 다르면 보내지 않고 409).
  - Z3 · R3 = `reorder_plan(화면 순서, 지금 KOS 순서)` — 화면 순서(지금 KOS 에 있는 것) 앞 · 화면에 없던 KOS 것 뒤 · 1..N · 반환 `{orders: [...]}`.
- `emr/kos/__init__.py` — `KosAdapter` 가 mixin 상속 · `KIND_SENDERS` 6.
- 새 `services/room_settings_writes.py` — 확인 함수 `check_zone_create/rename/reorder` · `check_room_create/rename/reorder`(`Refs.link` → `sync_tables.ZONE/ROOM.write` → `expect.day` DAY 칸 → `event_log.payload.zone_id/room_id`) · `confirmed_since`. `services/write_kinds.CHECKS` 6 등록.
- `emr/sync_master.py` — `apply_master(..., keep_rooms=False)` · 구역 · 방 쓰기를 `_apply_rooms` 로 뺌 · `keep_rooms` 면 구역은 `refs.lookup` 만(정원 구역 연결 그대로). `services/emr_sync.run_master` — `room_settings_writes.confirmed_since(read_started)` 면 `keep_rooms=True`.
- 순서 키: 방 = `zone:{zone_id}` · 구역 = `zones:{hospital_id}`(`queries/room_settings.zone_key` · `zones_key`).

### WP-2 서버 쪽
- 새 `dtos/room_settings.py` · `policies/room_settings.py` · `queries/room_settings.py` · `queries/room_assignable.py` · `presentation/room_settings.py` · `services/room_settings.py`(613줄).

### WP-3 배정 목록 거름
- `queries/room_assignable.assignable_room()` = `NOT EXISTS(살아 있는 비혼합 room_type)` — 타입 NULL · 지운 타입 · 혼합 = 배정 대상.
- `queries/reservation_treatments.rooms`(접수 관리실) · `services/ext_catalog.rooms`(ext `/rooms`) where 에 추가 · `queries/board.py` 가 `BoardRoomData.assignable` 실음 → `presentation/board.rooms_view`(방 옮기기) · `presentation/board_room_view.room_columns`(방별 순) 거름 · `services/board_rooms.room_move` 목록 밖 = 400 `invalid_request`(`field=room_id`) · `dtos/board.BoardRoomData.assignable=True` · `schemas/ext_directory.ExtRoomList.rooms` 설명 글자.

## 3. 검증

| 명령 | 결과 |
|---|---|
| `PYTHONPATH=. uv run pytest -m "not infra"` 새 순수 시험 3파일(rules · KOS 발송 · 판 거름) | 23 passed |
| `./scripts/test.sh` 새 DB 시험(`test_room_settings_db.py` 12 · `test_room_type_migration.py` 1 · `test_board_room_type_move.py` 1) — 격리 인프라(공유 DB 아님) | 14 passed |
| 회귀 `./scripts/test.sh backend/tests/day/emr backend/tests/day/board backend/tests/architecture backend/tests/migrations tests/day/auth/test_staff_role_management.py test_ext_reads · test_ext_contract · test_reservation_queries` + 새 시험 | **1686 passed** |
| 회귀 `./scripts/test.sh notifications/test_kos_calls_* · test_agency_flow · test_charty_hardening · test_consultation_checkout · test_reservation_{care,fix1,signal}_rules · tests/day/web · test_ext_writes` | **400 passed** |
| `uv run mypy`(프로젝트 전체 912 파일) · `ruff check backend scripts` · `ruff format --check` | 통과 |
| `check_structure()`(구조 · Jinja) · `taut audit` · `taut check`(스냅샷 미러) | 통과 · Taut diagnostics 0 |
| 전체 `scripts/check.sh` · 프런트 검사 · 실물 e2e(A6) | **안 함**(브리프 금지 · QA 몫) — pending |

새 시험 37개: A1(동기화 INSERT 새 칸 NULL · upsert 가 새 칸 안 지움 · migration up/동기화식 INSERT/down/up) · A2(R1 확인 = link + 행 + DAY 칸 + payload · 회차가 먼저 이었으면 같은 DAY id · reorderFailed 면 순서 안 봄 · 안 맞으면 안 씀 · R2 섞인 저장 · Z1 · 가드가 구역 · 방만 버리고 정원 무변화 · `confirmed_since` · 큐 행 kind · order_key · body · `expect.day` · 반영 대기 중 R3 · D1 409 · KOS 발송 경로/본문/reorderFailed/4xx/id 없음/roomCategoryIds/목록 순서) · A3(연결 없는 병원 바로 confirmed · 400 8가지 · 타입 저장 규칙 10 · 삭제) · A4(접수 관리실 · ext = 혼합 + 없음 + 지운 타입 · 방 옮기기 · 방별 순 거름 · 원래 방 이름 유지 · 목록 밖 이동 400).

## 4. frontend 계약 (서비스 · 조회 · DTO)

모든 함수 `day.services.room_settings` · 인자 `(session: AsyncSession, current: CurrentSessionData, ...)`. **접근 판정은 라우터가** — 기존 `routers/staff_settings._admin` · `_writable_admin`(쿠키 웹 세션) 과 같은 꼴로(OQ-RS-9). 결과 = `RoomSettingsWriteData`. 오류: 400 `InvalidRequest`(`invalid_request` · `field` = `name` · `grid` · `capacity` · `room_type_id` · `job_role_ids` · `zone_ids` · `room_ids` · `zone_id` · `room_id`) · 404 `NotFound` · 409 `BoardConflict(code=conflict)`(반영 대기 · `day.errors.write_pending`) · 403 `Forbidden`(연결 업체가 지원 안 함).

| 함수 | 인자 | 동작 |
|---|---|---|
| `page(session, current)` | — | `RoomSettingsData` 한 장 |
| `create_zone(…, title: str, grid_cols: int, grid_rows: int)` | S3 | 연결 있음 = Z1 큐 · 없음 = 바로 |
| `update_zone(…, zone_id, title, grid_cols, grid_rows)` | S10 | 이름 같음 = D2 바로 · 다름 = Z2(가로 × 세로 같은 저장) · 줄이기 막힘 400 |
| `reorder_zones(…, zone_ids: Sequence[ZoneId])` | S9 | 살아 있는 구역 전부 한 번씩(아니면 400) · Z3 |
| `create_room(…, zone_id, title, room_type_id: RoomTypeId \| None, capacity: int \| None, rect: GridRect \| None)` | S4 저장 | R1(자리 · 크기 · 타입 · 정원 = 같은 저장) · 첫 빈 칸은 화면이 `policies.room_settings.first_empty_cell(cols, rows, taken)` 로 계산 가능 |
| `update_room(…, room_id, title, room_type_id, capacity)` | S5 · S12 | 이름 같음 = D3 바로 · 다름 = R2 |
| `reorder_rooms(…, zone_id, room_ids: Sequence[RoomId])` | S8 | 그 구역 살아 있는 방 전부 · R3 |
| `place_room(…, room_id, rect: GridRect)` | S2 · S6 | D1 — 도면 안 · 겹침 없음(아니면 400) |
| `save_room_type(…, room_type_id \| None, name, occupant_kind: OccupantKind, job_role_ids: Sequence[JobRoleId], customer_scope: Sequence[FlowStep])` | S11 | D4 추가 · 고침 · 종류에 맞는 값만 남김 |
| `delete_room_type(…, room_type_id)` | S11e | 쓰는 방 있으면 400 · 소프트 딜리트 |
| `read_write(…, event_id: EventLogId)` | 결과 다시 보기 | 그 직원의 구역 · 방 쓰기만(아니면 404) |

- `GridRect(x, y, w, h)` = `day.policies.room_settings.GridRect`(1부터 · 칸 수).
- **`RoomSettingsWriteData`**(`dtos/room_settings.py`): `event_id: EventLogId | None`(DAY 전용 · 연결 없음 = None) · `kind: str` · `status: WriteStatus`(confirmed · pending · unknown · failed) · `error_kind: str | None`(`staff_login_required` · `kos_rejected` · `unknown_timeout` …) · `zone_id` · `room_id` · `room_type_id`(새로 만든 것 포함 — confirmed 때). → 기존 설정 결과 모달 조각(`staff_settings_write_result.html`) 글자 그대로 · 제목 `presentation.room_settings.RESULT_TITLE`(「시술실 관리」 · OQ-RS-18). **주의**: 기존 `GET /settings/changes/{event_id}` 는 `staff_role_management.read_write`(직무 종류만) — 구역 · 방 쓰기는 `room_settings.read_write` 를 부르는 경로가 필요(라우터에서 종류로 가르거나 새 경로).
- **`RoomSettingsData`**: `zones: tuple[RoomSettingsZoneData]`(id · title · sort_order · is_default · grid_cols · grid_rows(NULL → 8 × 9) · room_count · busy(반영 대기 — 그동안 D1 ~ D3 409)) · `rooms: tuple[RoomSettingsRoomData]`(id · zone_id · title · sort_order · room_type_id(지운 타입 = None) · capacity · grid_x · grid_y(None = 도면에 놓지 않은 방) · grid_w · grid_h(NULL → 1) · `.placed`) — 정렬 sort_order → title → id · `zone_rooms(zone_id)` · `room_types: tuple[RoomTypeSettingsData]`(id · name · occupant_kind · job_role_ids(살아 있는 직무만 · 이름 순) · customer_scope · sort_order · room_count(병원 전체 살아 있는 방)) · `job_roles: tuple[JobRoleOptionData(id, name)]`(이름 순 · OQ-RS-16) · `connected: bool`.
- 화면 글자 · 규칙(`presentation/room_settings.py`): `PAGE_TITLE` · `RESULT_TITLE` · `NO_NAME`(「이름 없음」) · `NO_TYPE`(「선택 안 됨」) · `EMPTY`(「—」) · `UNPLACED`(「도면에 놓지 않은 방」) · `DISCARD_CONFIRM` · `KIND_LABELS` · `STEP_LABELS`(8 · 칩 순서) · `capacity_options()` · `room_cell_lines(room, types_by_id, role_names)`(S1 칸 글자) · `type_summary(type, role_names)`(OQ-RS-8) · `delete_blocked_text(n)` · `delete_confirm_text(name)` · `room_list_title` · `room_detail_title` · `type_detail_title`. 순수 규칙(`policies/room_settings.py`): `grid_size` · `rect_of` · `inside` · `overlaps` · `placement_ok` · `outside_after_resize`(S10c 빨간 테 대상) · `first_empty_cell` · `clean_name` · `capacity_ok` · `type_values` · `assignable` · `DEFAULT_GRID_COLS/ROWS` · `CAPACITY_MIN/MAX`.
- 방 삭제 · 방 구역 옮기기 · 구역 기본 바꾸기 · 구역 삭제 함수는 **없다**(경로도 만들지 말 것).

## 5. 계약 대조 — 스펙과 다르게 · 스펙이 비어 정한 곳

| 곳 | 한 것 | 이유 |
|---|---|---|
| 409 범위 | KOS 쓰기가 DAY 칸을 같이 싣는 저장(Z2 · R1 · R2)도 D1 ~ D3 처럼 `zone:{id}` + `zones:{h}` 둘 다 봄(순수 Z1 · Z3 · R3 는 자기 키만) | 섞인 저장의 DAY 칸이 확인 때 쓰이므로 D 규칙(§3 「반영 대기 중 DAY 전용 쓰기」)과 같게 — 더 엄격한 쪽 |
| 연결 있는 병원인데 외부 id 없는 구역 · 방 | 400 `invalid_request`(「… is not linked to the crm」) | 스펙 빈칸 · 기존 L1 `room is not linked to the crm` 과 같은 꼴(모든 방 = KOS 방이라 실제로는 없음) |
| 업체가 구역 · 방 쓰기 미지원(Vegas) | 403 `Forbidden` | 조용히 건너뛰지 않음(AGENTS.md) |
| `room_type_job_role` | 시각 3칸(`deleted_at` 포함 · `job_role_permission` 꼴) · 풀면 소프트 딜리트 · 다시 고르면 되살림 | 스펙 표는 created/updated 만 — 레포 소프트 딜리트 관례 |
| `room_type.customer_scope` | NOT NULL(빈 배열) | 스펙 「필수」 비움 — 직원 = 빈 값을 빈 배열로 |
| 새 칸 NULL vs default | 전부 NULL 허용(default 없음) | OQ-RS-7 「구현이 정함」 — 화면 값은 DTO 가 8 × 9 · 1 로 채움 |
| 구역 가로 · 세로 서버 검사 | 1 미만 = 400 | OQ-RS-11 은 화면 보정 — 서버는 데이터 정의(1 이상)만 |
| DAY 전용 · 연결 없는 병원 쓰기 | `event_log` 남기지 않음 · `event_id=None` | 큐 행 없음 · 바로 confirmed(§2.2.0) |
| 확인 함수가 다른 행 순서도 반영 | Z1 · Z3 = 이은 구역 전부 · R1 · R3 = 그 구역 이은 방 전부의 순서를 다시 읽은 KOS 값으로 | reorder 가 다른 행 순서를 바꾸므로 사본을 KOS 와 맞춤(동기화와 같은 칸만) |
| reorder 본문 | 외부 id 없는 DAY 행은 빼고 보냄 · 보낼 때 KOS 읽기로 다시 짬 | 규칙 7 |
| ext `/rooms` 스키마 설명 | 「고객 배정 대상 방(혼합 룸 타입 · 타입 없는 방)」 | 008 개정 ④ 범위 변화 반영 · OpenAPI 설명만 바뀜 |
| R1 · Z1 확인의 「순서 = 끝」 | 보낸 `sentOrder` 와 같으면 맞음 | 보낸 값을 기준으로(그 사이 KOS 웹 추가가 있어도 보낸 순서로 판정) |

## 6. 이슈 · 코디가 확인할 것

1. frontend: `GET /settings/changes/{event_id}` 가 직무 쓰기만 읽는다 — 구역 · 방 쓰기 다시 보기는 `room_settings.read_write` 로(위 §4 주의).
2. 실물 미확인(A6 · QA): OQ-RS-1(KOS 권한) · 2(roomCategoryIds) · 3(reorder 전부) · 5(create 2xx + reorder 실패 · 5xx) — 코드는 기본값대로.
3. `services/room_settings.py` 613줄(700 상한 안).
4. 커밋 · push · PR 안 함. 전체 `check.sh` · 프런트 검사 · 실물 e2e 는 다음 단계.
