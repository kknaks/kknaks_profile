# 시술실 관리 · 원내 현황 — 구현 전 조사 + KOS 쓰기 방식 (read-only)

- 조사일: 2026-12-07 · researcher 워커 · task_7539921fa5ce
- 코드 정본: CENTURION_DAY `origin/dev` = **`6536b08f`**(2026-12-07 15:46 · #334 「설정 직무 생성 · 배정」 머지). `git fetch origin dev` 만 했고 체크아웃은 바꾸지 않았다. 아래 `파일:줄` 은 모두 이 sha 기준이다.
  - 앞 조사 두 개는 `bd2d104e` 기준이다. 그 사이 커밋은 #332(문서) · #334(직무 관리) 둘이다. #334 가 바꾼 40개 파일에는 room · zone · 동기화(`sync_master` · `sync_tables` · `sync_references` · `sync_schedules`) · 판(`board_*`) · 예약 파일이 없다(`git diff --stat bd2d104e 6536b08f`). 그래서 **앞 리포트의 그 파일 줄 번호는 지금도 맞다.** 다만 쓰기 원칙(§4)과 `Skipped` 의 결과(§7)는 앞 리포트 뒤에 바뀐 것을 반영했다.
- 스펙: mediness `origin/main` = `b87a2e6a` · `products/day/20-spec/spec-000-data-model.md`(§2.2 「DAY ↔ KOS 쓰기 원칙」 241~435줄 · §06 1337줄~)
- KOS 원문: 메인 로컬 `reference/2026-12-02-kos-har/방구역생성수정순서조정.har`(데모 지점 · 12-07) · `INDEX.md:33 · 259-266`
- DB: dev(`day_dev`) · prod(`day_prod`). libpq 서비스 `day-dev` · `day-prod`, ssh `day-db` 터널(15432), `PGOPTIONS='-c default_transaction_read_only=on'`(접속마다 `on` 확인). SELECT 만, 개수만 셌다.
- 앞 리포트 인용: `survey-room-db-report.md` = **「DB §n」**, `survey-room-type-report.md` = **「TYPE §n」**.
- 개인정보 · 비밀값: 없다. HAR 에서는 경로 · 본문 키 · 응답 키 · 개수만 옮겼다. 테넌트 id · 토큰 · 헤더 값은 옮기지 않았다.

---

## 요약

1. **alembic head = `0040_pen_chart_request_key`**(dev · prod DB 둘 다 같은 값). 결정된 새 칸을 넣으려면 마이그레이션 `0041` 하나가 필요하다. 부딪히는 제약 · 인덱스는 없다(room · zone 은 PK · FK 뿐). 다만 **동기화 INSERT 가 새 칸을 모른다.** 그래서 room · zone 의 새 칸은 NULL 허용이거나 `server_default` 가 있어야 한다(§1-3).
2. **동기화가 덮는 칸은 room `zone_id · title · sort_order · deleted_at`, zone `title · sort_order · is_default · deleted_at` 뿐이다**(`scripts/devtools/sync_contracts.py:13-22`). external_ref 가 없는 행은 upsert 도 사라짐 처리도 건드리지 않는다. 새 칸은 이 목록 밖이라 지워지지 않는다(§2).
3. **zone · room 을 KOS 에 쓰는 클라이언트 함수는 0개다.** 읽기 두 경로만 있다(`emr/kos/__init__.py:84-85`). HAR 에 쓰기 6종(create · update · reorder × zone · room)이 있고, **create 응답에 새 KOS id 가 온다.** **삭제 · 방의 구역 옮기기 경로는 HAR 에 없다.** `update-room` 본문에 `zoneId` 가 없다(§3).
4. **지금 DAY 의 KOS 쓰기는 전부 쓰기 큐(`external_outbox`) 하나로 간다**(enqueue 22곳 · 스펙 §2.2.1 원칙 ②). 요청 안에서 KOS 를 바로 부르는 곳은 읽기뿐이다. 모양은 같다. 요청이 큐 행과 `event_log` 를 커밋한다 → worker 가 보낸다 → 요청은 transaction 없이 최대 6초 기다린다 → **확인(다시 읽기)되면 그때 DAY 값을 바꾼다.** 같은 모양의 설정 화면 선례가 이번 #334 `staff_role_create` 다(KOS 에 새 행을 만들고 확인 때 `external_ref` 를 잇는다). **추천 = 이 기존 원칙(아래 B2)을 그대로 따르는 것**(§4).
5. 설정에는 **구역 · 방 관련 라우터 · 서비스 · 템플릿 · JS 가 0개다.** 설정 탭은 「직원 계정」 · 「직무 권한」 둘뿐이다(`menu.py:68-75`). 「시술실 관리」는 새 탭 · 새 경로로 들어간다(§5).
6. 원내 현황 화면(`hospital_board`)은 경로조차 없다(`menu.py:33 · 39-44`). 방 칸을 채울 재료 가운데 혼합 · 고객 칸은 시술 현황 `load_world` 가 이미 다 읽는다. **직원 칸에 필요한 `staff.job_role_id` 는 `load_staff` 가 싣지 않는다**(태그만 싣는다). 출근은 붙일 자리만 있다(§6).
7. 「room is not linked」 거부는 1곳(`reservation_care_writes.py:214`)이다. `Skipped("assign_room")` 은 4곳에 있다. **#318(12-02) 뒤로 연결 있는 병원에서 `Skipped(no_external_id)` 는 DAY 만 반영하지 않고 409 `reservation_not_linked` 로 거부된다**(`board_transactions.py:345-350`). 앞 DB §2-5 의 「이동은 DAY 에만 반영」은 지금은 맞지 않는다(§7).

---

## 1. DB 현황 · 새 칸이 부딪히는 곳

### 1-1. 지금 모양

| 표 | 칸 | 근거 |
|---|---|---|
| `zone` | `id · hospital_id · title · sort_order · is_default` + `created_at · updated_at · deleted_at` | `backend/day/models/room.py:48-57` · 공통 칸 `models/_columns.py:66-71` |
| `room` | `id · hospital_id · zone_id · title · sort_order` + 공통 시각 | `models/room.py:60-69` |
| `job_role` | `id uuid PK · hospital_id FK · name varchar NOT NULL · tags job_role_tag[] NOT NULL · is_default bool NULL · feature_list jsonb NULL` + 공통 시각 · **KOS 가 주인**(동기화 대상 · `sync_contracts.py:55-59`) | `models/staff.py:65-76` |
| `job_role_permission` | `(job_role_id, permission_key)` 복합 PK — **job_role 에 FK 를 거는 선례** | `models/staff.py:79-86` |
| `staff.job_role_id` | FK job_role NULL 허용 · 동기화가 덮는다 | `models/staff.py:56` · `sync_contracts.py:60-80` |

- 제약은 PK · FK 뿐이고 유일 인덱스는 없다(DB §1-1). 유일 규칙이 필요하면 `live_unique`(살아 있는 행끼리만 유일한 부분 인덱스 · `_columns.py:74-84`)를 쓰는 것이 이 레포의 관례다.
- enum 은 PostgreSQL native enum(`_columns.py:23-31`)이다. 내원 상태 enum 이름은 `flow_step`(`models/visit.py:54`)이다. 룸 타입 `customer_scope flow_step[]` 는 이 타입을 `ARRAY` 로 다시 쓸 수 있다. `job_role.tags`(`ARRAY(JOB_ROLE_TAG)` · `staff.py:73`)가 같은 꼴의 선례다.
- **alembic head**: 파일 40개 · 마지막 `20261202_0040_pen_chart_request_key.py`(revision `0040_pen_chart_request_key`). DB `alembic_version` 도 dev · prod 모두 `0040_pen_chart_request_key` 다. 다음 번호는 `0041`. 폴더는 `backend/migrations/versions/`.

### 1-2. 실제 값(오늘 · SELECT)

| | dev | prod |
|---|---|---|
| 살아 있는 구역 | 3(4층 · 미사용 · **테스트12** — 12-07 HAR 시험으로 생긴 빈 구역) | 1(4층) |
| 살아 있는 방 / external_ref 없는 방 | 42 / 0 | 28 / 0 |
| 방 `sort_order`(구역별) | 4층 29개 1~29(겹침 없음) · 미사용 13개 1~13 | 4층 28개 1~28 |
| 살아 있는 직무 / 직무 없는 직원 | 15 / 0 | 22 / 0 |
| `external_outbox.kind` 분포 | call 1121 · images_register 7 · images_delete 4 · catalog_purchase 2 · checkout_tickets 1 · consultation_memo 1 · visitor_personal 1 | call 456 |

→ dev 4층 `sort_order` 는 이제 1~29 다(TYPE §4-1 에서도 짚었다). KOS `reorder-rooms` 는 구역 안 번호를 준다(§3). DAY 판의 정렬(R1 · 병원 전체 한 줄)과는 단위가 다르다(DB §3-2 R1 · ⑤).

### 1-3. 결정된 새 칸을 넣을 때

| 새 칸 · 표 | 부딪히는 곳 · 주의 | 근거 |
|---|---|---|
| `room += room_type_id · capacity · grid_x/y/w/h` | **동기화 INSERT 가 이 칸을 모른다.** 동기화는 `SPECS["Room"]` 의 6칸(`id · hospital_id · zone_id · title · sort_order · deleted_at`)만 넣는다. KOS 에 새 방이 생기면 이 6칸만으로 INSERT 한다. 그래서 새 칸이 `NOT NULL` 인데 `server_default` 가 없으면 **동기화가 깨진다.** 시안도 「도면에 안 놓인 방」을 `x = null` 로 둔다(`design/rooms-data.js:2 · 47-59`). 정원도 빈 값(`cap: ""`)이 있고 타입도 `null` 이 있다. → `grid_x · grid_y · capacity · room_type_id` 는 NULL 허용, `grid_w · grid_h` 는 NULL 허용이거나 `server_default 1` | `sync_contracts.py:18-22` · `sync_persistence.py:22-35`(`pg_insert(...).values(row)` · ON CONFLICT 때는 `columns` 만 SET) |
| `zone += grid_cols · grid_rows` | 같은 이유로 NULL 허용이거나 `server_default` 가 필요하다(KOS 에 새 구역이 생기면 4칸만 INSERT · `sync_contracts.py:13-17`). dev 에 이미 KOS 로 만든 빈 구역(테스트12)이 있다 | 위 · §1-2 |
| `room_type`(새 표 · 병원 단위) | 겹치는 표 없음. `room_type.name` 유일이 필요하면 `live_unique("room_type", "hospital_id", "name")`. **sync_contracts 밖**(DAY 전용) | `_columns.py:74` |
| `room_type_job_role(room_type_id, job_role_id)` | `job_role_permission` 과 같은 복합 PK 꼴이다. **job_role 은 KOS 가 주인이다.** KOS 에서 직무가 사라지면 `job_role.deleted_at` 이 채워진다(동기화 `mark_absent`). FK 는 남고 연쇄 삭제 코드는 없다. 읽을 때 `job_role.deleted_at IS NULL` 로 걸러야 한다 | `models/staff.py:79-86` · DB §2-3 |
| `room.room_type_id` FK | DAY 전용 방이든 KOS 방이든 같은 칸. 동기화 덮는 목록 밖이라 KOS 동기화가 지우지 않는다 | §2 |
| 결정표 「룸 타입 구조 확정」 행에 `assignable` 이 남아 있음 | `_RESUME.md` §2 의 「룸 타입 구조 확정」 행은 `assignable` 을 적었다. 같은 날 「`assignable` 칸 없앰」 행이 있다. **브리프 §0 은 「없음」이다.** 이 리포트는 없는 것으로 보았다 | `_RESUME.md` §2 |

`SPECS` 는 손으로 쓴 목록이다. 생성물 `backend/day/emr/sync_tables.py` 는 `python -m scripts.devtools.sync_contracts --write` 로 다시 만들고, `tests/architecture/test_sync_contracts.py` 가 대조한다. **새 칸을 `SPECS` 에 넣지 않으면 생성물 · 시험이 그대로다**(바뀔 파일이 없다).

---

## 2. KOS 동기화 경계

### 2-1. 덮는 칸 — 전부

| 표 | INSERT 칸 | ON CONFLICT(id) 때 SET | 근거 |
|---|---|---|---|
| Zone | `id · hospital_id · title · sort_order · is_default · deleted_at` | `title · sort_order · is_default · deleted_at` + `updated_at=now()` | `sync_contracts.py:13-17` · `sync_tables.py:53-62` · `sync_persistence.py:27-33` |
| Room | `id · hospital_id · zone_id · title · sort_order · deleted_at` | `zone_id · title · sort_order · deleted_at` + `updated_at` | `sync_contracts.py:18-22` · `sync_tables.py:64-73` |

- 값은 `apply_master` 가 채운다. room 은 `deleted_at=None` 으로 쓴다. 그래서 DAY 가 지운 KOS 방은 되살아난다(`emr/sync_master.py:117-136` · DB §2-4).
- 기준 정보 회차는 KOS 를 **transaction 밖에서 먼저 읽고**, 그 뒤에 병원 잠금을 잡고 적용한다(`services/emr_sync.py:256-266`). 읽기와 적용 사이에 끝난 DAY 쓰기를 덮지 않는 가드는 **직무 · 직원에만 있다**(`staff_role_management.confirmed_since` → `job_roles=(), staff=()` · `emr_sync.py:262-263` · `services/staff_role_management.py:308-330`). **zone · room 에는 그런 가드가 없다**(§4-3 위험 ②).

### 2-2. external_ref 없는 행을 정말 안 건드리나 — 코드 줄

| 동작 | 어느 행을 건드리나 | 근거 |
|---|---|---|
| upsert(방) | **KOS 응답의 방만.** 행 id = `refs.link(ROOM, KOS id …)` 가 돌려준 DAY id. 응답에 없는 DAY 행은 values 에 오지 않는다 | `sync_master.py:117-136` |
| upsert(구역) | 같다(`zone_ids` = KOS 응답 구역의 link 결과) | `sync_master.py:85-99` |
| 사라짐(soft delete) | `_mark_absent_master` → `Refs.mark_absent`: **그 종류의 external_ref 행 중** 이번 응답에 없는 연결만 `is_present_in_source=false` 로 바꾸고, 그 DAY 행에 `deleted_at` 을 넣는다. external_ref 가 없는 DAY 행은 조회 대상이 아니다 | `sync_master.py:100-108 · 137-` · `sync_references.py:317-347 · 389-402`(DB §2-3) |
| 응답이 비었을 때 | 사라짐 처리를 하지 않는다(`absence_keep`) | `sync_references.py:377-386` |
| 구역을 모르는 KOS 방 | 건너뛴다 | `sync_master.py:110-116` |
| DAY 전용 방을 KOS 구역에 둠 | 방은 살아남는다. KOS 가 그 구역을 지워도 방에 연쇄는 없다 | DB §2-4 |

→ **external_ref 없는 방 · 구역은 동기화가 upsert 도, soft delete 도 하지 않는다.** 결정 §1(「DAY 전용 = 동기화가 안 건드림」)은 지금 코드 그대로 성립한다. 새 코드는 필요 없다.

### 2-3. 새 칸이 upsert 에 지워지나

- **지워지지 않는다.** ON CONFLICT SET 은 `SyncTable.columns`(위 목록)와 `updated_at` 만 바꾼다(`sync_persistence.py:27-33`). `room_type_id · capacity · grid_*` · `zone.grid_*` 는 SET 에 없으니 KOS 방이 매시간 upsert 돼도 그대로 남는다.
- 단 **KOS 에서 사라진 방**은 `deleted_at` 이 채워진다. 그 방의 도면 칸 · 타입 값은 행에 남지만 화면에서는 빠진다. 같은 KOS id 가 다시 오면 `deleted_at=None` 으로 되살아나고 값도 그대로다. **다른 KOS id 로 다시 만들어진 방**은 새 행이라 위치 · 타입이 비어 있다(DB §2-4 끝 행).

---

## 3. KOS 쓰기 — 있는 것 / 없는 것

### 3-1. 클라이언트 함수

- `git grep -E "create-room|update-room|reorder-rooms|create-zone|update-zone|reorder-zones" 6536b08f -- backend scripts` → **운영 코드 0건.** 있는 것은 읽기 상수 `PATH_ZONES` · `PATH_ROOMS`(`emr/kos/__init__.py:84-85` · `fetch_master` 252-259)와 데모 시드의 읽기뿐이다(`emr/kos/demo/kos_board.py:39 · 60`).
- 쓰기 경로 상수는 `emr/kos/writes.py:78-100`(방문 · 작업 · 예약 · 상담)과 `emr/kos/staff_management.py:12-15`(직무)에만 있다. `supports_write` · `write_open`(`writes.py:129`)은 `CALL` 종류의 허용 경로 목록이다. 방 · 구역 경로는 이 목록에 없다.
- 업체 공통 인터페이스(`emr/base.py` `EmrAdapter`)에도 방 · 구역 쓰기 메서드가 없다. #334 는 직무 관리 메서드 4개를 `WriteNotSupportedError` 기본값으로 더했다(`base.py` diff · `fetch_job_roles · fetch_staff_role · prepare_staff_management · staff_management_tenant`). 업체 지원 여부 판정은 `factory.supports_staff_management`(`emr/factory.py:43-44` · KOS 만 True)다.

### 3-2. HAR — `방구역생성수정순서조정.har`(데모 지점 · 2026-12-07 · 모두 내부 API · POST · 200)

| HAR # | 경로(`tenants/{t}/` 뒤) | 요청 본문 키 | 응답 | 새 KOS id 가 응답에 오나 |
|---|---|---|---|---|
| 19 | `schedule/zone/room/v1/commands/create-room` | `title · zoneId · roomCategoryIds[]` | `{"data":{id, zoneId, title, order, roomCategoryIds}}` — 새 방 `order = 0` | **온다**(`data.id`) |
| 25 | `schedule/zone/v1/commands/create-zone` | `title` | `{"data":{id, title, order, isDefault}}` — `order = 0 · isDefault = false` | **온다** |
| 29 | `schedule/zone/v1/commands/update-zone` | `id · title` | `{"data":{id, title, order, isDefault}}` | — |
| 35 | `schedule/zone/room/v1/commands/update-room` | `id · title · roomCategoryIds[]` — **`zoneId` 없음** | `{"data":{id, zoneId, title, order, roomCategoryIds}}` | — |
| 39 | `schedule/zone/room/v1/commands/reorder-rooms` | `{"rooms":[{id, order}…]}` — **그 구역 방 29개 전부 · order 1..29** | `{}`(빈 객체) | — |
| 44 | `schedule/zone/v1/commands/reorder-zones` | `{"zones":[{id, order}…]}` — 구역 3개 전부 · 1..3 | `{}` | — |
| 2 · 8 · 12 … | `schedule/zone/v1/queries/get-zones` `{}` · `schedule/zone/room/v1/queries/get-rooms` `{zoneId}` | — | 쓰기마다 KOS 웹이 바로 다시 읽는다(#21 · 27 · 31 · 37 · 41 · 46) | — |

- **reorder-rooms = 구역 하나의 방 전부를 1..N 으로.** HAR #39 의 29개는 #41 `get-rooms {zoneId: 4층}` 의 29개와 같다. 「일부만 보내면 어떻게 되나」는 **확인 안 됨**.
- **없는 것**(INDEX `2026-12-02-kos-har/INDEX.md:259-266` · `openapi.json` 의 `schedule/zone` 경로 = 위 8개뿐 · 전체 HAR 에 `delete-room` · `delete-zone` 문자열 0건):
  - 방 · 구역 **삭제**
  - **방의 구역 옮기기**(`update-room` 본문에 `zoneId` 가 없다. 다른 경로도 없다)
  - 구역 **「기본」 바꾸기**(`update-zone` 본문은 `id · title` 뿐)
- **`update-room` 은 `roomCategoryIds` 를 같이 보낸다.** DAY 는 이 칸을 받지 않는다(TYPE §4-3 · `mapper.py:142-158`). 빈 배열로 보내면 KOS 방 분류를 지울 수 있다. 「빼고 보내면 그대로 두나」는 **확인 안 됨**. 데모 지점은 226행이 전부 `[]` 이고 명동점 값은 확인 안 됨(TYPE §4-3). → 보낼 때 지금 값을 읽어 그대로 실어 보내야 안전하다. 직무 배정이 같은 꼴이다. 보내기 직전에 KOS 프로필을 읽어 `PROFILE_FIELDS` 를 그대로 싣는다(`emr/kos/staff_management.py:16 · 108-128`).
- 계정: KOS 웹은 로그인한 직원 토큰으로 부른다. KOS 쪽에서 어떤 직무가 방 · 구역을 고칠 수 있는지는 **확인 안 됨**. 직무 관리는 보내기 직전에 「누른 직원의 KOS 직무에 ADMIN 태그」를 검사한다(`staff_management.py:76-78`).

---

## 4. KOS 쓰기 방식 — 지금 DAY 의 쓰기 원칙

### 4-1. 정본 원칙(스펙)

`spec-000-data-model.md` §2.2(2026-12-01 · 「고치지 않는다」 · 262-270줄):

| # | 원칙 |
|---|---|
| ① 계정 | 쓰기 = **누른 직원 토큰**. 없으면 바로 실패(`staff_login_required`). 자동 조작만 시스템 계정 |
| ② 경로 | DAY → KOS 쓰기는 **쓰기 큐 하나**(`external_outbox`). 큐 밖 직접 호출을 없앤다 |
| ③ 판정 | 2xx = 성공 · 4xx = 실패. 2xx 면 **바로 다시 읽어 확인**(1초 간격 · 6초 상한) |
| ④ 트랜잭션 | **쓰기 한 건 = DAY + KOS. KOS 실패면 DAY 도 실패(DAY 값 반영 안 함).** 5xx · 시간 초과 = `unknown` → 동기화가 마무리 · **재전송 없음** |

- 상태 전이: `(없음) → pending` 때는 「DAY 업무 값은 아직 바꾸지 않음」, `sent → confirmed` 때 「DAY 사본을 다시 읽은 KOS 값으로 맞추고 그 쓰기의 DAY 쪽 변경을 같은 transaction 에 반영」(§2.2.3 289-310줄).
- 화면 계약: 검사 → 큐 행 + `event_log` 커밋 → kick → **transaction 없이 최대 6초** → `confirmed` 면 성공, `failed` 면 실패 응답, 6초 안에 못 끝나면 `writeStatus=pending|unknown` + SSE 마무리(§2.2.5 324-349줄).
- 연결 없는 병원과 DAY 전용 쓰기(KOS 경로가 없는 동작)는 큐 행 없이 바로 `confirmed` 다(§2.2.0 246-260줄).
- 레포에도 같은 말이 있다: `AGENTS.md` 「외부 CRM 연동」 — 「외부 쓰기는 쓰기 큐 하나 · 커밋 뒤 transaction 없이 최대 6초 · DB transaction 을 외부 동안 열지 않는다 · DAY 값은 `confirmed` 때 반영」.

### 4-2. 전수 분류(grep)

명령:
- `git grep -n -E "outbox\.enqueue\(" 6536b08f -- backend/day` → **22곳 · 16파일**
- `git grep -n -E "adapter_for|shared_adapter_for" 6536b08f -- backend/day/services backend/day/routers` → 요청 안 어댑터 6파일

| 갈래 | 어디 | 쓰는 방식 | 실패 · 재시도 | 동기화와 부딪힘 처리 |
|---|---|---|---|---|
| **(가) 판 조작 — 큐 + 「단계(stage)」 되돌림 · 확인 때 반영** | 방 이동 · 점유 유지(`board_rooms.py:358 · 385` 경유 `_finish`) · 호출 · 수락(`board_calls`) · 작업 시작 · 완료(`board_tasks`) · 빠른 시작(`board_quick_start`) · 차트(`board_charts` · `board_chart_writes`) · 자동 방 배정(`board_room_assign.py:320 · 647`) → 공통 `board_transactions.py:424` | 방문 잠금 뒤 `write_stage.begin`(savepoint · `board_transactions.py:75-86`) → DAY 값을 바꿔 본 뒤 **차이를 `event_log.payload.stage` 에 옮기고 savepoint 를 되돌린다** → 큐 행 + event 커밋 → kick → `write_results.wait`(6초) → 확인 때 `write_settle.apply_stages` 가 차이를 반영(`board_transactions.py:386-433` · `emr_sync.py:61`) | 4xx = `failed`(DAY 값 그대로) · 5xx · 시간 초과 = `unknown` → 동기화 회차가 마무리 · 재전송 없음. 6초 안 실패는 도메인 예외(`write_results.raise_failed` · 433줄 앞) | ① 같은 방문에 반영 대기 쓰기가 있으면 **409 `write_pending`**(`no_open_write` · `_finish` 402-404) ② 동기화는 반영 대기 칸을 덮지 않는다 — `pending_guards` → `Guard`(`emr/sync_tasks.py:93-109 · 138-` · `sync_references.py:439-444`), 일정 동기화 `hold_room` · `hold_step`(`sync_schedules.py:276-318`), 작업 담당자 `held_roles`(`sync_tasks.py:328 · 420-449`) ③ 잠금 순서 = 순서 키 → 방문(`sync_tasks.py:117-135`) |
| **(나) 큐 종류(kind) 쓰기 — 큐만 · 확인 때 DAY 행 만들기 / 지우기** | 공지(`reservation_notice.py:209`) · 사진 올리기 · 삭제(`image_writes.py:66 · 103`) · 메모(`memo_writes.py:62 · 91 · 123 · 182`) · 고객 개인정보(`customer_personal.py:65`) · 수납(`checkout_submission.py:269` · `consultation_checkout.py:579`) · 상품 구매(`catalog_handoff.py:154`) · **직무 생성 · 배정(`staff_role_management.py:122` · #334)** | 큐 행(`kind` · `order_key` = 방문 · 고객 · 날짜 · 병원 단위) + event 커밋 → kick → 6초. 종류별 확인 함수가 다시 읽어 맞으면 **그 안에서 DAY 행을 쓴다**(`services/write_kinds.py:24-34` `CHECKS`). 보낸 응답이 dict 면 `confirm.sent` 에 실어 확인이 그 대상(예: 공지 KOS id)을 본다(`outbox_delivery.py:487-494` · `write_kinds.SENT_RESULT` · `reservation_notice.py:280`) | 같다(4xx failed · `unknown` 마무리 · 재전송 없음). 같은 순서 키 앞 행이 failed 면 뒤 pending 은 `blocked` | 순서 키 잠금 + `has_open` 이면 거절(직무 `_prepare` · `staff_role_management.py:91-99` 「앞서 요청한 변경을 확인하고 있어요」). **기준 정보 회차가 확인보다 먼저 읽은 낡은 값으로 덮지 않게** `confirmed_since(read_started)` 이면 그 회차의 직무 · 직원을 버린다(`emr_sync.py:256-264`) |
| **(다) 예약 상세 · 예약 쓰기 — 큐 + 방문 값** | 접수 · 상담 대기 · 관리실 · 상담사(`reservation_care_writes.py:117`) · 예약 등록 · 수정 · 취소(`reservation_write_base.py:287`) · ext charty(`ext_charty.py:151`) · KOS 호출 수신 쪽(`kos_calls.py:410` — 시스템 자동) | (가)와 같은 큐 · 6초. ext 는 202 + `GET /writes/{writeId}`(§2.2.5) | 같다 | 순서 키 = 방문 · `has_open` |
| **(라) 요청 안 KOS 직접 호출** | 읽기만: 차트 저장 전 지금 값 1회(`board_charts.py:118-119`) · 예약 등록 전 같은 고객 찾기(`reservation_book.py:229-244` · 「R39 예외」) · 수납 전 시술권 읽기(`checkout_delivery.py:52-110`) · ext 읽기(`ext_sync.py`) · 결제 새로 읽기(`visit_payment_sync.py:145`) · 사진 가져오기(`visit_photo_kos.py:187`) | **쓰기 0건** — 요청 안에서 KOS 에 쓰는 경로는 없다(원칙 ②). 읽기도 DB transaction 밖에서 한다(`visit_photo_kos.py` 머리말 「KOS 를 부르는 동안 DB transaction 을 열지 않는다」) | — | — |
| (마) `Skipped(...)` | 판 조작이 외부 id 가 없어 만들지 못한 쓰기(`board_transactions.py:61-69`) | `_queue` 가 `event_log.payload.kos` 에 남긴다. **`no_external_id` 이면 연결 있는 병원에서 409 `reservation_not_linked`**(`board_transactions.py:345-350` · 원칙 ④ · 레드팀 M14). 정해 둔 건너뜀(`no_assignee_account` 등)만 그대로 남긴다 | — | §7 |

→ **분류 결과: 「요청 안 동기 KOS 쓰기」는 지금 DAY 에 없다.** 모든 쓰기가 「큐 행 커밋 → worker 발송 → 다시 읽기 확인 → 그때 DAY 반영」이고, 화면 요청은 커밋 뒤 6초를 기다린다. 갈래 (가) · (나)는 **DAY 값을 언제 쓰느냐**만 다르다. (가)는 미리 계산한 차이를 확인 때 적용하고, (나)는 확인 함수가 다시 읽은 KOS 값으로 DAY 행을 쓴다. 「DAY 를 먼저 커밋하고 KOS 는 나중에」 쓰는 곳은 없다.

### 4-3. 설정 「시술실 관리」 쓰기에 맞는 방식 — 비교

비교 대상(브리프의 A · B 를 지금 코드 기준으로 셋으로 나눴다):
- **A. 요청 안 동기 KOS 쓰기** — 요청이 KOS 를 바로 부르고, 성공하면 DAY 를 커밋한다.
- **B1. DAY 먼저 커밋 → 이벤트로 KOS 쓰기** — DAY 값을 바로 바꾸고, 큐 · 이벤트가 나중에 KOS 에 쓴다.
- **B2. 기존 원칙** — 큐 행 + `event_log` 커밋, worker 가 보냄, 6초 대기, **확인 함수가 다시 읽어 맞으면 DAY 값 반영**. (나) 갈래 · #334 직무와 같은 꼴이다.

| 기준 | A | B1 | B2 |
|---|---|---|---|
| 기존 원칙과 같은 꼴인가 | **아니다.** 원칙 ②(큐 하나)를 어긴다. 스펙이 「큐 밖 직접 호출」을 없앤 것과 반대다(§2.2.1). DB transaction 을 KOS 호출 동안 열거나, 커밋 순서를 따로 짜야 한다 | **아니다.** 원칙 ④(「KOS 실패면 DAY 도 실패 · DAY 값 반영 안 함」 · `pending` 때 「DAY 업무 값은 아직 바꾸지 않음」 §2.2.3)를 어긴다 | **같다.** 스펙 §2.2 · `AGENTS.md` · #334 `staff_role_management` 와 같은 꼴 |
| 동기화가 쓰기 전에 덮을 위험 | 쓰기와 반영이 한 요청 안이라 짧다. 그래도 기준 정보 회차가 KOS 를 먼저 읽고 나중에 적용하므로(§2-1) **읽은 뒤 끝난 쓰기를 덮을 수 있다** | **크다.** DAY 값을 바꾼 뒤 KOS 반영 전에 1시간 회차가 돌면 이름 · 순서 · 구역이 KOS 값으로 되돌아간다. 동기화가 KOS 방을 조건 없이 덮기 때문이다(§2-1). 막으려면 반영 대기 칸 보호(Guard)를 room · zone 에도 새로 만들어야 한다 | **작다.** DAY 값은 확인 때 다시 읽은 KOS 값이라 동기화와 같은 값이다. 남는 위험은 「회차가 확인 전에 읽고 확인 뒤에 적용」하는 경우 하나다. 이것은 직무처럼 `confirmed_since(read_started)` 가드를 zone · room 에도 걸면 막힌다(`emr_sync.py:262-263` 선례) |
| 실패 때 화면이 보는 상태 | KOS 실패 = 요청 실패. DAY 는 안 바뀜 | 화면은 바뀐 값을 본다. KOS 가 4xx 면 **DAY 와 KOS 가 어긋난 채 남는다**. 다음 동기화가 되돌리면 「저장했는데 되돌아감」이 된다 | 6초 안 `failed` = 실패 응답 · DAY 그대로. 6초 넘음 = `writeStatus=pending` · 「반영 중」 + SSE 마무리. **기존 설정 화면이 이미 이 표시를 한다**(`templates/partials/staff_settings_write_result.html` · `routers/staff_settings.py:335` `GET /settings/changes/{event_id}`) |
| **방 추가처럼 KOS id 를 받아 external_ref 에 적는 쓰기** | 응답 `data.id` 를 받아 같은 요청에서 `external_ref` + room INSERT. 다만 그 사이 회차가 새 KOS 방을 먼저 보면 `refs.link` 가 **새 uuid 로 다른 DAY 행을 만든다** → 순서에 따라 중복 행 | DAY 행을 먼저 만들고 나중에 KOS id 를 이어야 한다. **KOS 생성과 연결 사이에 회차가 돌면 그 KOS 방은 연결이 없어 다른 행으로 들어온다**(이름으로 잇는 코드 없음 · DB §2-4 끝 행) → 중복. 이것을 막는 코드는 없다 | **DAY 행을 확인 때 만든다.** 확인 함수가 `Refs.link(ROOM, [KOS id])` 를 부른다. 동기화가 먼저 이었으면 같은 DAY id 를 돌려받고, 아니면 새로 잇는다. 그 뒤 `sync_tables.ROOM.write` 를 부른다. **#334 `check_create` 가 정확히 이 꼴이다**(`staff_role_management.py:229-267` — `refs.link(JOB_ROLE, …)` → `sync_tables.JOBROLE.write` → `event_log.payload.role_id` 에 새 DAY id). KOS id 는 응답 `data.id`(HAR #19)를 `confirm.sent` 로 받는다(`outbox_delivery.py:487-494` — 종류 쓰기 발송 함수가 응답 dict 를 돌려줘야 한다. `KIND_SENDERS` 의 `_send_checkout` 은 돌려주고, 직무 발송은 `None` 을 돌려준다 · `emr/kos/__init__.py:147-181`). DAY 전용 칸(도면 위치 · 크기 · 타입 · 정원)은 큐 `body`/`expect` 나 `event_log.payload` 에 실어 두었다가 확인 때 그 행에 쓴다 |
| 구현량 | 새 직접 호출 길 + 원칙 예외 문서 + 아키텍처 시험 예외. 지금 쓰기 큐 기반 시험 · 표시를 못 쓴다 | DAY 쓰기는 단순하지만, 반영 대기 칸 보호(room · zone Guard) · 실패 되돌림 · 중복 방지를 새로 만들어야 한다 | 종류(kind) 추가 + 어댑터 메서드 + 확인 함수 + 마스터 가드. **틀은 #334 가 다 갖췄다**(`write_kinds` · `KIND_SENDERS` · `services/write_kinds.CHECKS` · `outbox_kick` · `write_results.wait` · 설정 결과 조각). §8 표 참고 |

**추천 = B2(기존 쓰기 원칙 · 큐 종류 쓰기 · 확인 때 반영).** 근거:
1. 스펙 §2.2 원칙 ② · ④ 는 「고치지 않는다」로 닫혀 있다. A 는 ②를, B1 은 ④를 어긴다.
2. 같은 설정 화면의 바로 앞 선례(#334 직무 생성 · 배정, 오늘 dev 머지)가 B2 다. 「KOS 에 새 행을 만들고 받은 id 를 external_ref 에 적기」까지 똑같이 풀었다(`check_create`).
3. 「동기화가 덮음」 · 「새 KOS 방 중복 행」 두 위험을 B2 는 기존 장치(`refs.link` 의 멱등 · `confirmed_since` 가드)로 막는다. A · B1 은 새 장치가 필요하다.

B2 로 갈 때의 세부 사실(결정 아님):
- **DAY 전용 값과 KOS 값이 한 저장에 섞인다.** 방 상세 [저장] 하나에 이름(KOS) · 타입 · 정원(DAY)이 같이 있다. 도면 끌기는 위치 · 크기(DAY 만)다. DAY 전용 쓰기는 큐 없이 바로 `confirmed`(§2.2.0 「DAY 전용 쓰기」)다. 한 저장에 KOS 칸이 있으면 그 건 전체를 확인 때 반영할지, DAY 칸만 먼저 반영할지 정해야 한다 → 「사용자가 정할 것」 ④.
- 순서 키: 직무는 `staff-role:{병원}:{이름}` · `staff-assignment:{병원}:{직원}` 이다. 방 · 구역은 순서 바꾸기가 구역 단위 전체 목록이라(HAR #39) **구역 단위 키**(예: `zone:{zone_id}`)가 자연스럽다. 이름은 구현 때 정한다.
- 순서 바꾸기는 응답이 `{}` 다. 확인 = `get-rooms {zoneId}` 를 다시 읽어 order 를 대조한다.
- 직원 토큰: 원칙 ①대로 누른 직원 토큰이다. KOS 가 그 직원에게 방 편집 권한을 주는지는 **확인 안 됨**(§3-2 끝).

---

## 5. 설정 화면 · API 표면

### 5-1. 지금 있는 것(grep)

| 명령 | 결과 |
|---|---|
| `git ls-tree -r --name-only 6536b08f backend/day \| grep -i setting` | 15파일 — `dtos/staff_settings.py` · `presentation/staff_settings.py` · `queries/staff_settings.py` · `routers/staff_settings.py` · `services/staff_settings.py` · `templates/staff_settings.html` · `templates/partials/staff_settings_{detail,editor,list,members,review,role_new,saved,status,write_result}.html` |
| `git grep -i -E "zone\|room" 6536b08f -- 'backend/day/*settings*' 'backend/day/templates/*settings*' 'backend/day/templates/partials/*settings*'` | **0건** |
| `routers/staff_settings.py` 경로 | `prefix="/settings"`(28줄) — `GET /staff`(153) · `GET /staff/{id}`(159) · `GET /roles`(237) · `GET·POST /roles/new`(292 · 300) · `POST /staff/{id}/role`(317) · `GET /changes/{event_id}`(335 · 쓰기 결과 다시 보기) · `GET /roles/{id}/staff`(380) · `POST /roles/review`(451) · `POST /roles/save`(464) |
| 메뉴 · 탭 | 레일 「설정」 → `/settings/staff`(`can_manage_settings` 일 때만 · `menu.py:59-65`). 헤더 탭은 `staff_settings`(직원 계정) · `role_settings`(직무 권한) 둘(`menu.py:68-75`) |
| 권한 | `can_manage_settings` = `services/sessions.py:151-` `staff_settings_access` · 라우터 가드 `routers/staff_settings.py:35` |
| 화면 라우터 등록 | `backend/day/main.py:26-41` `web_routers()` 목록(`staff_settings_router` 40줄) |
| JS | `static/day.js` 하나(`AGENTS.md` 「웹 화면」). 설정 코드 = 10875줄~(`data-day-settings-*` 위임). 방 · 구역 코드 0 |
| CSS | `styles/app.css` → 빌드 `static/day.css` · 설정 셸 `.day-main[data-day-menu="settings"]`(`app.css:10054-10059`) |
| 설정 쓰기 결과 표시 | `partials/staff_settings_write_result.html`(#334 새 파일) · 「반영 중」 다시 보기 `GET /settings/changes/{event_id}` |

### 5-2. 시안이 들어갈 자리

- 시안 `design/settings-rooms-v4.html`(705줄) · 데이터 `design/rooms-data.js`. 장면 `#S1`~`#S12c`(157-159줄): 배치 · 미사용 · 구역 추가 · 방 추가 · 옮기기 · 크기 · 겹침 막힘 · 순서 끌기 · 구역 탭 끌기 · 구역 크기 · 룸 타입 목록 · 추가 · 삭제(막힘 · 확인) · 방 상세.
- 자리: **헤더 탭 셋째 「시술실 관리」**(`menu.py:68-75` 의 `staff_settings` · `role_settings` 묶음에 키 하나 추가) + 새 경로. `/settings/rooms` 는 예시 이름이다. 화면 · 조각 · JS 는 기존 설정과 같은 파일 이름 규칙을 따른다(`AGENTS.md` 「기능 하나를 고치면 같은 파일 이름」).
- 기준판 옛 시안 `reference/2026-12-03-day-design/pages/settings/settings-rooms*.html` 은 모달 방식이다(DB §6-1). v4 가 이를 대신한다.

---

## 6. 원내 현황이 읽을 값

### 6-1. 지금 진입점

| 화면 | 진입점 | 방을 읽나 |
|---|---|---|
| 원내 현황(평면도 · `hospital_board`) | **없음.** 메뉴 키만 있고 경로가 없다(`menu.py:33` · `HREFS` 39-44) | — |
| 예약 현황 오른쪽 「원내 현황」 탭 | `services/reservations.py:85-106` → `queries/reservation_inhouse.py:115` `inhouse_rows` → `policies/reservation_inhouse.py` → `presentation/reservation_inhouse.py` · 템플릿 `partials/reservations_parts.html:211-240` | **아니다**(TYPE §1) |
| 시술 현황 | `queries/board.py:92` `load_world`(오늘 방문 · 카드 방 · 작업 · 집도의 · 호출 · 수락 · 상담사 · 직원 · 방 목록) · `load_room_view:291` · 「방별 순」 `presentation/board_room_view.py:86-132` | 읽는다(TYPE §1) |

### 6-2. 룸 타입 규칙대로 칸을 채우는 재료

| 칸 | 필요한 값 | 이미 있는 쿼리로 되나 | 근거 |
|---|---|---|---|
| **혼합**(관리실 · 시술실) — 고객 | `visit.room_id = 방 ∧ flow_step ∈ ROOM_TAKEN_STEPS` · 오늘 | **된다.** `load_world` 의 오늘 방문 + 카드 방. 「방별 순」 `room_columns` 가 방 → 방문을 이미 묶는다(점유 유지 칸 포함) | `queries/board.py:92-110` · `board_room_view.py:56-133` · TYPE §2-5 |
| 혼합 — 응대 직원 | 상담사(`consultation.counselor_id` 첫 줄 → `consultation_info_counselor_id`) · 원장(`doctor_status` = 진행 중 · 수락 → 카드 방) · 간호 · 관리(진행 중 줄의 `visit_task_staff assignee` / `event_log task.start`) | **재료는 된다.** `counselor_rows`(`board.py:65-76`) · `load_tasks`(337) · `load_calls`(386) · `policies/board_rules.py:139-166` `doctor_status`. 「방 → 직원」으로 묶는 코드는 원장만 있다 → **묶는 presentation 은 새로** | TYPE §3-2 · §5 |
| **고객**(대기실) | `flow_step` 조건(타입의 `customer_scope`) · 오늘 · 취소 · 노쇼 제외 · (넓게 볼 때) `room_id IS NULL` | **된다.** `load_world` 방문 행에 `flow_step` 이 있다. 예약 현황 원내 현황 탭의 대상 판정(`policies/reservation_inhouse.py:35-52`)도 같은 원천이다. 「타입 조건 → 방문」 거름은 새 policy | TYPE §2-5 |
| **직원**(데스크 · 의국) | 타입의 `room_type_job_role` 직무 ∋ `staff.job_role_id` ∧ 활성 ∧ 시스템 아님 ∧ 오늘 출근 | **일부만.** `load_staff`(`board.py:438-453`)는 `Staff` + `JobRole.tags` 를 읽는다. **`BoardStaffData` 에 `job_role_id` 가 없다**(`s.id, s.name, is_doctor, is_nurse, tags, is_system_account`). → `job_role_id` 를 싣거나 새 쿼리가 필요하다. 출근은 **원천이 없다**(TYPE §3-3) | `queries/board.py:438-453` |
| 출근(가짜 · 붙일 자리만) | `orchestration/work/day-staff-schedule/fake-schedule-2026-12.json` — 키 `roles`(5 직군: 원장 · 실장 · 코디 · 간호 · 관리) · `roster{직군:[{name, fullName}]}` · `days[{date, 직군:[{name}]}]`. **직원 id · KOS id 가 없고 이름만 있다** | 붙일 자리는 「직원 칸 필터」 한 곳이다. 직군 → 직무는 `staff.job_role_id` 로 잇기로 결정했다(`_RESUME.md` §2). 가짜 JSON 은 이름뿐이라 **직원 행과 잇는 열쇠가 없다**(확인 안 됨 · 정할 것 ⑥) | 위 파일 `_note` |
| 방 · 도면 | `room`(구역 · 순서 · grid · 타입 · 정원) · `zone.grid_cols/rows` · `room_type` | 새 칸이라 **새 쿼리**. `load_world` 방 목록(`board.py:262-268`)은 `id · title · sort_order` 만 읽는다 | §1-3 |

→ 원내 현황 = 새 라우터 · 서비스 · 쿼리 · presentation · 템플릿이다. 고객 · 응대 재료는 `load_world` 를 다시 쓸 수 있다(오늘 방문 · 상담사 · 작업 · 호출 · 직원을 한 번에 읽는다 · N+1 방지 쿼리). 직원 칸에는 `job_role_id` 와 출근 원천이 더 필요하다.

---

## 7. 「room is not linked」 · `Skipped("assign_room")`

### 7-1. 나는 곳 — 전부

| # | 곳 | 무엇 | 지금 결과(연결 있는 병원) |
|---|---|---|---|
| L1 | `services/reservation_care_writes.py:198-215` `_room_ext` | 예약 상세 접수 관리실 고르기 · 관리실 바꾸기 | 목록(`care_rows.rooms`) 밖이면 400 `room is not in the list`, 외부 id 가 없으면 **400 `room is not linked to the crm`**(`field=room_id`) |
| S1 | `services/board_rooms.py:146-153` 방 이동(「이동」) | 새 방 외부 id 없음 → `Skipped("assign_room")` | `_queue` 에서 **409 `reservation_not_linked`**(`board_transactions.py:345-350`) — DAY 도 반영 안 됨 |
| S2 | `services/board_rooms.py:259-266` 시술 취소 뒤 원래 방 복귀 | 원래 방 외부 id 없음 → `Skipped("assign_room")` | 같다(409) |
| S3 | `services/board_calls.py:85-91` 호출 때 카드 방으로 작업 방 맞추기 | 카드 방 외부 id 없음 → `Skipped("assign_room")` | 같다(409 — 호출이 막힌다) |
| S4 | `services/board_calls.py:80-82` 방문 외부 id 없음 | `Skipped("assign_room" …)` | 같다 |
| H1 | `services/board_rooms.py:167-180` `_room_assign_create`(점유 이동) | 옛 방 · 새 방 외부 id 를 못 구함 | 409 `invalid_request`(`BoardConflict(ErrorCode.INVALID_REQUEST)`) |
| A1 | `services/board_room_assign.py:112-125 · 428-438` 자동 방 배정 · 점유 유지 회차 | 카드 방 외부 id 없음 | 건너뜀(`no_room` · `card_ext is None`) + 1시간에 경고 한 줄 |
| (참고) | `services/board_transactions.py:61-69 · 302-353` | `Skipped` 정의 · 처리 | `no_external_id` = 409 · 그 밖 사유 = `event_log.payload.kos` 기록만 |

명령: `git grep -n -E "room is not linked|not linked to the crm|Skipped\(" 6536b08f -- backend/day` → 「room is not linked」 1곳 · `Skipped("assign_room")` 4곳(S1 ~ S4) · 그 밖 `Skipped` 13곳(다른 쓰기).

→ **앞 DB §2-5 표 정정**: 「방 이동(이동) — DAY 는 바뀌지만 KOS 쓰기는 `Skipped`」는 #318(쓰기 원칙 · 12-02) 이전 설명이다. 지금은 **DAY 전용 방으로 옮기기 자체가 409** 다.

### 7-2. 「혼합 = KOS 방만」 규칙을 넣을 때 바뀌어야 할 곳

지금은 **DAY 전용 방이 0개**라(§1-2) 아래 목록에 걸린 적이 없다. DAY 전용 방(데스크 · 대기실 · 의국)이 생기면 아래 목록이 그 방을 그대로 내놓는다. 그 방을 고르면 L1 · S1 ~ S3 처럼 400 · 409 가 난다.

| 곳 | 지금 | 바꿀 것(후보 · 결정 아님) |
|---|---|---|
| 접수 관리실 목록 `queries/reservation_treatments.py:89-146` `rooms()` | 구역의 방 전부 | 혼합 타입(= KOS 방)만. 그러면 L1 의 「not linked」는 목록 밖 400 으로 먼저 걸러진다 |
| 방 옮기기 목록 `presentation/board.py:76-86` `rooms_view` ← `queries/board.py:262-268` `world.rooms` | 병원 방 전부 | 혼합만(앱 `app/lib/ui/room_move.dart` 는 서버 목록 그대로 · DB §3-2 R4) |
| 「방별 순」 칸 `presentation/board_room_view.py:86-132` · `room_rank` `policies/board_room_rules.py:149-168` | 방 전부 | 직원 · 고객 타입 방을 칸에서 뺄지(정할 것 ②) |
| ext `GET /rooms` `services/ext_catalog.py:168-176` | 방 전부 → 연동처 | 혼합만(연동처가 DAY 전용 방 id 를 받으면 쓸 곳이 없다) |
| 자동 방 배정 `board_room_assign.py` | 카드 방 기준(외부 id 없으면 건너뜀) | DAY 전용 방은 카드 방이 될 수 없다. 일정 동기화가 `visit.room_id` 를 KOS 방으로만 채운다(`sync_schedules.py:314-316`). 바꿀 것 없음 |
| 설정 저장(새 코드) | — | 「혼합」 타입은 KOS 방만. DAY 전용 방을 혼합으로 바꾸려 하면 거부(또는 KOS create-room 으로 KOS 방을 만듦 · 정할 것 ①) · KOS 방을 직원 / 고객 타입으로 바꾸면 위 목록에서 빠짐 |
| `room_type_id IS NULL`(타입 안 정한 방) | — | 지금 KOS 방 28 · 42개는 전부 타입이 없다. NULL 을 「혼합처럼 배정 가능」으로 볼지 정해야 한다(정할 것 ②). 안 그러면 배포 직후 관리실 목록이 빈다 |

---

## 8. 구현 표면 목록

「새」 = 새 파일 · 「고침」 = 있는 파일. 파일 이름은 레포 규칙(`AGENTS.md` 「같은 파일 이름을 따라간다」)에 맞춘 **예시**다.

### 8-1. 마이그레이션 · 모델

| 무엇 | 파일 | 구분 |
|---|---|---|
| `0041` — `room_type` · `room_type_job_role` 표 · occupant_kind enum · room 칸 6(`room_type_id · capacity · grid_x · grid_y · grid_w · grid_h`) · zone 칸 2(`grid_cols · grid_rows`) | `backend/migrations/versions/2026MMDD_0041_room_type.py` | 새 |
| 모델 | `backend/day/models/room.py`(Zone · Room 칸 · RoomType · RoomTypeJobRole) · `models/__init__.py`(import) · `backend/day/identifiers.py`(`RoomTypeId`) · `backend/day/enums/room.py`(occupant_kind) | 고침 |
| 동기화 계약 | `scripts/devtools/sync_contracts.py` · `emr/sync_tables.py` — **안 바꾼다**(새 칸은 밖). 단 새 칸이 NULL 허용 · default 여야 동기화 INSERT 가 깨지지 않는다(§1-3) | (변경 없음) |

### 8-2. 백 — KOS 쓰기(B2 기준)

| 무엇 | 파일 | 구분 |
|---|---|---|
| 쓰기 종류 이름(방 생성 · 이름 · 순서 · 구역 생성 · 이름 · 순서) | `backend/day/emr/write_kinds.py` | 고침 |
| 업체 인터페이스(방 · 구역 쓰기 · 다시 읽기 · 지원 여부) | `backend/day/emr/base.py` · `emr/factory.py` | 고침 |
| KOS 경로 · 본문 · 발송(create 응답 dict 반환 · update-room 은 `roomCategoryIds` 를 읽어 그대로) | `backend/day/emr/kos/rooms_management.py`(예시) · `emr/kos/__init__.py`(`KIND_SENDERS` · 상속) | 새 · 고침 |
| 큐 적재 · 6초 · 확인 함수(`refs.link(ROOM/ZONE)` → `sync_tables.ROOM/ZONE.write` → DAY 전용 칸 쓰기) · 마스터 가드 | `backend/day/services/room_settings.py`(예시) · `services/write_kinds.py`(`CHECKS`) · `services/emr_sync.py:256-266`(zone · room `confirmed_since`) | 새 · 고침 |
| 발송 시 직원 검사(필요하면 — 직무는 ADMIN 태그 검사) | `emr/outbox_delivery.py:332-394`(직무는 `STAFF_ROLE_WRITES` 분기) | 고침(정하면) |

### 8-3. 백 — 설정 화면

| 무엇 | 파일 | 구분 |
|---|---|---|
| 라우터(조회 · 구역 추가 · 이름 · 순서 · 크기 · 방 추가 · 이름 · 순서 · 타입 · 정원 · 도면 위치 · 크기 · 삭제(DAY 전용) · 룸 타입 CRUD · 결과 다시 보기) | `backend/day/routers/room_settings.py` · `backend/day/main.py:30-41`(등록) | 새 · 고침 |
| 묶음 조회 · 표현 · DTO · 규칙(겹침 · 구역 크기 줄이기 막힘 · 타입 삭제 막힘 · 혼합 = KOS 방만) | `queries/room_settings.py` · `presentation/room_settings.py` · `dtos/room_settings.py` · `policies/room_settings.py` | 새 |
| 메뉴 탭 「시술실 관리」 | `backend/day/menu.py:68-75` | 고침 |
| 템플릿 | `templates/room_settings.html` · `templates/partials/room_settings_*.html` | 새 |
| JS · CSS | `static/day.js`(도면 끌기 · 크기 · 순서 끌기 · 구역 탭 끌기 — 하나의 JS 규칙) · `styles/app.css` → 빌드 `static/day.css` | 고침 |
| 시험 | `backend/tests/day/...`(규칙 단위 · 확인 함수 · 마이그레이션 infra) · `tests/architecture`(화면 문구 · 경계) · `scripts/frontend/tests/*.test.mjs` | 새 · 고침 |

### 8-4. 백 — 「혼합 = KOS 방만」 목록 거름(§7-2)

`queries/reservation_treatments.py:89-146` · `queries/board.py:262-268`(또는 `presentation/board.py:76-86`) · `presentation/board_room_view.py:86-132` · `services/ext_catalog.py:168-176` — 고침(정할 것 ② 결과에 따라).

### 8-5. 원내 현황

| 무엇 | 파일 | 구분 |
|---|---|---|
| 경로 · 메뉴 | `menu.py:39-44`(`hospital_board` 경로) · 새 라우터 `routers/hospital_board.py` · `main.py` 등록 | 새 · 고침 |
| 조회(도면 · 방 · 타입 + `load_world` 재료 + 직원 `job_role_id`) | `queries/hospital_board.py` · `queries/board.py:438-453`(`job_role_id` 를 실을 때) · `dtos/board.py`(`BoardStaffData`) | 새 · 고침 |
| 규칙(타입별 칸 채우기) · 표현 | `policies/hospital_board.py` · `presentation/hospital_board.py` | 새 |
| 출근(붙일 자리) | 직원 칸 필터 함수 한 곳 — 지금은 원천 없음 | (자리만) |
| 템플릿 · JS | `templates/hospital_board.html` · `partials/hospital_board_*.html` · `static/day.js` | 새 · 고침 |
| SSE · 갱신 | 시술 현황 판 신호(`board_events.board_changed`)를 같이 쓸지 | 정할 것 |

### 8-6. 앱(Flutter)

- 설정 · 원내 현황은 앱 범위 밖이다(웹만 · `AGENTS.md` 「앱 — 기능을 줄여」).
- 앱이 받는 **방 옮기기 목록**(`app/lib/ui/room_move.dart` · 서버 순서 그대로 · DB §3-2 R4)과 「방별 순」(`app/lib/model/board.dart:436`)은 서버가 거르면 같이 바뀐다. **앱 코드 변경은 없다**(서버 값만 씀). 앱 다시 빌드도 필요 없다.

---

## 확인 안 됨

| 무엇 | 사유 |
|---|---|
| `reorder-rooms` 에 구역 방 일부만 보내면 어떻게 되나 | HAR 은 전부(29/29) 보낸 한 건뿐이다 |
| `update-room` 에서 `roomCategoryIds` 를 빼면 KOS 값이 남나 | HAR 은 `[]` 를 보낸 한 건뿐이다 · 데모는 전부 빈 값 |
| KOS 의 방 · 구역 삭제 · 방 구역 옮기기 · 구역 기본 바꾸기 경로 | HAR · openapi 에 없다 |
| KOS 가 어떤 직무에게 방 · 구역 편집을 허용하나 | HAR 을 받은 계정의 직무만 안다(값 미확인) |
| 명동점 KOS 방 분류(`roomCategoryIds`) 값 | 명동점 HAR 없음(TYPE §4-3) |
| 가짜 스케줄 이름 ↔ DAY 직원 행 잇는 열쇠 | 가짜 JSON 에 id 가 없다(이름만) |
| stg DB | 범위 밖 |

---

## 사용자가 정할 것

결정하지 않는다. 선택지와 영향만 적는다. (④ 의 추천은 §4-3 근거를 따른 것이다.)

### ① DAY 전용 방을 「혼합」으로 바꾸거나, 방 추가를 「혼합」으로 할 때

| 안 | 영향 |
|---|---|
| A. 혼합 = KOS 방만 · DAY 전용 방은 혼합으로 못 바꿈 | 규칙이 단순하다. 데스크 · 대기실을 나중에 관리실로 쓰려면 지우고 새로 추가해야 한다 |
| B. DAY 전용 방을 혼합으로 바꾸면 KOS `create-room` 으로 만들고 잇는다 | 「추가」와 같은 확인 함수를 쓴다. 바꾸는 순간 KOS 에 방이 생긴다(KOS 목록에 보인다) |

### ② 직원 · 고객 타입 방과 타입 없는 방을 기존 방 목록에서 어떻게 다루나(§7-2)

| 안 | 영향 |
|---|---|
| A. 접수 관리실 · 방 옮기기 · 「방별 순」 · ext `/rooms` = 혼합만, 타입 없음(NULL) = 혼합처럼 | 지금 28 · 42개 방이 그대로 보인다(타입이 없으니). 데스크 · 대기실은 빠진다 |
| B. 타입 없음 = 숨김 | 배포 전에 모든 KOS 방에 타입을 매겨야 한다(안 그러면 관리실 목록이 빈다) |
| C. KOS 방(external_ref 있음)이면 타입과 무관하게 목록에 | 「KOS 방을 직원 타입으로」 둔 경우도 배정 대상으로 남는다 |

### ③ 방 순서 — DAY 전용 방이 KOS 방 사이에 끼면

- 사실: `sort_order` 는 동기화가 KOS 방에만 덮는다(KOS 의 구역 안 1..N). DAY 전용 방의 `sort_order` 는 DAY 가 정한다. `reorder-rooms` 에는 KOS 방만 보낸다(결정 §1).
- 그래서 한 구역 안에 섞어 둔 순서(예: KOS 3 · DAY 1 · KOS 4)를 `sort_order` 하나로는 지킬 수 없다. KOS 방이 1..N 으로 다시 번호를 받으면 DAY 방 번호와 겹치거나 밀린다.

| 안 | 영향 |
|---|---|
| A. DAY 전용 방은 늘 KOS 방 뒤(구역 안) | 칸 추가 없음. 시안의 「순서 끌기」에서 섞을 수 없다 |
| B. DAY 표시 순서 칸을 따로 둔다(예: `room.display_order` · sync 밖) | 섞을 수 있다. 판 정렬(R1 · `room_rank` · 관리실 목록)이 어느 칸을 읽을지 다시 정해야 한다(DB ② B) |
| 공통 | 지금 판 정렬은 병원 전체 한 줄이다(DB §3-2 R1). 「구역 안 순서」로 가면 R1 · R2 ~ R5 · R8 · R9 를 `zone.sort_order → room.sort_order` 로 바꿔야 한다(DB ⑤) |

### ④ 쓰기 방식(§4-3) — 추천 B2

| 안 | 영향 |
|---|---|
| **B2(추천)** 큐 종류 쓰기 · 확인 때 반영 · 6초 · 「반영 중」 | 원칙 그대로. #334 틀 재사용. 저장 뒤 최대 6초 대기 · 넘으면 「반영 중」 |
| B2 의 하위 선택 — 한 저장에 KOS 칸 + DAY 칸(이름 + 타입 · 정원)이 섞일 때 | ⓐ 건 전체를 확인 때 반영(원칙 ④ 문자 그대로 · KOS 실패면 타입 변경도 실패) ⓑ DAY 칸은 바로 · KOS 칸만 확인 때(DAY 전용 쓰기 갈래 · 둘이 따로 실패할 수 있음) ⓒ 화면에서 저장을 나눔 |
| A · B1 | §4-3 표 — 원칙 ② · ④ 예외가 된다 |

### ⑤ KOS 경로가 없는 동작

| 동작 | 선택지 |
|---|---|
| KOS 방 **삭제** | ⓐ 막음(시안 결정 「방 삭제 안 그림」 · `_RESUME.md` §2 기본값 통보) ⓑ DAY 에서만 숨김(새 칸 필요 · 동기화가 `deleted_at` 을 되살리므로 `deleted_at` 으로는 안 됨) |
| KOS 방의 **구역 옮기기** | ⓐ 막음 ⓑ DAY 만 바꿈 — 동기화가 1시간 안에 되돌린다(`zone_id` 는 덮는 칸) · 접수 관리실 목록(방문 구역의 방만)과 어긋난다(DB ② 공통 주의) |
| 구역 **기본** 바꾸기 | ⓐ 막음 ⓑ DAY 만 — 동기화가 `is_default` 를 덮는다 |
| 구역 추가 | KOS `create-zone` 으로 만들지(KOS 구역 = 예약 정원 · 점유의 단위 · DB §4-2), DAY 전용 구역(external_ref 없음)으로 둘지. 시안 「미사용」 같은 그림용 구역이면 DAY 전용도 된다 |

### ⑥ 원내 현황 직원 칸의 출근

| 안 | 영향 |
|---|---|
| A. 스케줄 기능 전까지 비움 | 거짓 정보 없음 |
| B. 가짜 JSON 을 이름으로 이어 시연 | 이름이 겹치면 틀린다 · 시연 전용 |
| C. 그 직무 활성 직원 전원 | 안 나온 사람도 보인다(TYPE ③) |

---

## 검증

| 항목 | 결과 |
|---|---|
| 질문 1 ~ 8 답 + 근거 | §1 ~ §8 · `파일:줄`(`6536b08f`) · HAR 파일 · 엔트리 번호 · DB 개수 |
| sha | CENTURION_DAY `6536b08f` · mediness `b87a2e6a` |
| 확인 못 한 것 | 「확인 안 됨」 표 |
| 비밀값 | 0 — libpq 서비스 이름만. HAR 헤더 · 토큰 · 테넌트 id 를 옮기지 않았다 |
| 개인정보 | 0 — 개수 · 방 · 구역 · 직무 이름만. 가짜 스케줄은 키 이름만 |
| DB 쓰기 | 0(`default_transaction_read_only=on` · SELECT 만) |
| CENTURION_DAY | `git fetch origin dev` 만 · 체크아웃 · 작업트리 변경 없음 |
| 이 워크트리 변경 | 이 리포트 1개 |
