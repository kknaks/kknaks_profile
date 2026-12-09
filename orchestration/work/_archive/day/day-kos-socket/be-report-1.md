# day-kos-socket backend — 동기화 upsert 「값이 같으면 UPDATE 하지 않음」 결과 보고

## 상태: done (커밋 · push · PR 없음 — 워크트리에 변경만)

base `ec663a8b` (origin/dev) · 워크트리 `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-kos-socket`

## 수행 — 변경 파일

| 파일 | 변경 |
|---|---|
| `backend/day/emr/sync_persistence.py` | `SyncTable.write` 의 `ON CONFLICT DO UPDATE` 에 `WHERE false OR col1 IS DISTINCT FROM excluded.col1 OR …` (`columns` = 가진 칸 · `updated_at` 은 비교 안 함). 가진 칸이 없으면(보호 칸을 다 뺀 경우) 아무것도 쓰지 않음. 반환값은 그대로 `len(rows)` |
| `backend/day/services/ext_sync.py` | ext 고객 새로읽기 upsert 에 같은 WHERE (보호 칸 뺀 `owned` 칸 기준) |
| `backend/day/emr/sync_kos_keys.py` | 복합 PK 되살림 upsert(`set_={"deleted_at": None}`)에 `WHERE deleted_at IS NOT NULL` — 살아 있는 행은 안 건드림 |
| `backend/tests/day/emr/test_sync_table_unchanged.py` (새) | infra 테스트 2개 — `ctid`(행 버전)로 재작성 여부 확인 |

## 테이블별 적용 / 제외

| 테이블 · 쓰기 | 판단 | 이유 |
|---|---|---|
| `SyncTable` 전부 — visit · visit_task · visit_task_staff · visit_occupied_resource(+_doctor) · visit_requested_procedure · customer(apply_customers) · consultation · customer_category(+_link) · zone · room · staff · job_role · reservation_group(+capacity · timetable) · funnel(+category) | **적용** | 순서 가드가 `updated_at` 에 기대지 않음(아래 「updated_at 읽는 곳」). `ON CONFLICT … WHERE` 가 거짓이어도 PostgreSQL 은 충돌 행을 잠그므로 행 잠금 직렬화도 전과 같음 |
| `external_ref` — `Refs.link` (sync_references.py:258) — **29.7M 의 주범** | **제외 (손대지 않음)** | ① `synced_at` 은 「이번 회차에 봤다」 칸이자 `reject_older_snapshot` 가드(`excluded.synced_at >= synced_at`)의 기준 — 값이 같다고 안 올리면, 그 뒤 늦게 끝난 옛 스냅샷(조회 시작 시각이 예전 synced_at 와 최신 회차 사이)이 가드를 통과해 덮을 수 있다. `sync_holdings_keys.py:47` 도 `synced_at` 같음 비교로 받아들임을 정한다. ② 이 문은 `RETURNING entity_id` 로 외부 id → DAY id 를 돌려준다 — WHERE 로 건너뛴 행은 돌아오지 않아 호출자 id 맵이 빈다. 바꾸려면 구조 변경(별도 「마지막으로 봄」 설계)이 필요 → 범위 밖 |
| `customer_type` — `apply_customer_types` (name_observed_at 가드) | **제외** | `name_observed_at <= observed_at` 가드. 값이 같을 때 observed_at 을 안 올리면 그 뒤 온 옛 관측(다른 이름)이 가드를 통과해 덮을 수 있다. 또 `RETURNING id` 를 `written` 으로 셈 |
| `customer.customer_type_id` — `write_customer_type` (30만 회) | **제외** | 같은 이유 — `customer_type_observed_at` 순서 가드 |
| `visit.prescriptions_observed_at` (sync_schedule_sales.py:109) | **제외** | observed_at 칸 자체가 갱신 대상(관측 기록) |
| `sync_sale_writes.upsert` · `sync_kos_keys.update_rows` / `external_updated` / `link_existing` · `sync_kos_keys_hospital` timetable / tenant_info · `sync_schedule_sales` task refs · `sync_tickets` / `sync_purchases` 연결 UPDATE | **이미 적용돼 있음** | 이미 `IS DISTINCT FROM` · 사전 비교 · `IS NULL` 조건으로 바뀐 것만 씀 |
| `sync_kos_keys._insert` 복합 PK 되살림 | **적용** | `deleted_at IS NOT NULL` 일 때만 |
| `ext_sync` 고객 upsert | **적용** | `updated_at` 을 원래 안 건드림 · 가드 없음 |
| `external_ref` `mark_absent` · 소프트 딜리트들 | 해당 없음 | 이미 `is_present_in_source IS TRUE` / `deleted_at IS NULL` 조건 |

## updated_at 읽는 곳 (동기화 대상 테이블만) — 의미 변화

`git grep '\.updated_at' -- backend/day` 전수 중 SyncTable 테이블을 읽는 곳은 둘:

1. `services/visit_payment_sync.py:131` `_sync_payment_flags` — `VisitTask.updated_at <= started` 인 작업에만 결제 필요 표시를 씀. 전에는 10초 동기화가 값이 같아도 `updated_at` 을 밀어 이 표시가 **헛되이 건너뛰어질 수 있었다**. 이제 실제로 바뀐 작업만 건너뜀 → 가드 본래 뜻(「읽은 뒤 바뀐 행은 덮지 않음」)에 더 맞음. **코디 확인 권장.**
2. `services/crm_connections.py:340` — 방 배정 작업 제목 후보를 `VisitTask.updated_at desc` 로 고름. 의미가 「최근 동기화로 다시 쓴」→「최근 실제로 바뀐」으로 바뀜. 화면 기본값 후보일 뿐.

그 밖 `updated_at` 읽기는 outbox · chat · reservation_request · questionnaire 등 동기화 대상 아님.

또 `SyncTable.write` 는 동기화 외에 `room_settings_writes.py` · `staff_role_management.py`(직원 화면 저장)도 씀 — 같은 값 저장이면 `updated_at` 이 안 바뀜. 두 곳 모두 `updated_at` 을 읽지 않음.

## 반환값 판단

`SyncTable.write` → **그대로 `len(rows)`(넘긴 행 수)**. `counts.upserted`(VISIT · TASK 등) → 동기화 결과 집계 · 로그 · `emr_backfill.written` · 기존 테스트가 이 값을 씀. 「실제로 쓴 행 수」를 쓰는 곳이 없어 따로 만들지 않았다(RETURNING 을 붙이면 비용만 늘어남). docstring 에 「시도한 행 수」라 적음.

## 검증

- 새 테스트 `./scripts/test.sh backend/tests/day/emr/test_sync_table_unchanged.py` → **2 passed**. 원래 `sync_persistence.py` 로 되돌리면 **2 failed** (실패 증명).
  - 같은 값 두 번 → 두 행 `ctid` 그대로 (NULL 칸 포함) · 칸 하나 바뀜 → 그 행만 새 버전 · NULL → 값 도 바뀜 · 가진 칸 없음 → 안 건드림
- 동기화 묶음 `./scripts/test.sh backend/tests/day/emr backend/tests/day/test_ext_reads.py test_ext_writes.py test_ext_history_budget.py test_charty_hardening.py test_room_settings_db.py backend/tests/architecture/test_sync_contracts.py` → **607 passed, 1 failed**
  - 실패 `test_ext_reads.py::test_lookup_returns_historic_ticket_even_if_only_cards_time_out[False]` (503) — **무관 · 타이밍 의존**: 단독 실행 시 내 변경 있음/없음 모두 통과, 파일 전체(23) 재실행도 통과. 부하 중 읽기 예산 시간 초과로 보임.
- `ruff check` · `ruff format --check` · `mypy` (만진 4파일) → 통과
- 테스트 DB 는 `scripts/test.sh` 의 일회용 격리 인프라 — 공유 DB · 사용자 프로세스 안 건드림
- `scripts/check.sh` 전체 · `test.sh` 전체는 **pending**(브리프 범위 밖 — 코디 몫)

## 계약 대조

- DB 에 남는 값: 같음 (바뀐 행만 쓰는 것 외 동일 — `updated_at` 만 「값이 같으면 안 밀림」)
- 기존 가드: 손대지 않음 (가드 있는 문은 이번 변경에서 모두 제외 또는 이미 적용됨)
- 스키마 · 마이그레이션 · 주기 · 잠금 · 태스크 구조 · KOS 호출: 변경 없음

## 이슈 · 코디가 확인할 것

1. **external_ref(29.7M)는 그대로다.** 줄이려면 `synced_at`(「마지막으로 봄」)과 순서 가드 · RETURNING id 맵 구조를 다시 설계해야 한다 — 예: 값(external_number · external_updated_at · is_present_in_source)이 같고 synced_at 만 다를 땐 쓰지 않되 가드 기준을 다른 것으로 옮기기. 별도 작업 필요.
2. customer_type · write_customer_type 도 observed_at 가드 때문에 그대로.
3. 효과 측정 대상(배포 뒤 `pg_stat_user_tables.n_tup_upd`): visit · visit_task · visit_task_staff · visit_occupied_resource · customer(apply_customers 분).
4. `visit_payment_sync` 의 `updated_at <= started` 가드 의미 변화(위) 확인.
