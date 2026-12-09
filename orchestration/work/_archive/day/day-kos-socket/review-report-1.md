# 리뷰 리포트 — day-kos-socket 1단계 / code (2026-12-08)

대상: 워크트리 `day-kos-socket` · base `ec663a8b`(origin/dev) · `git diff` 3파일 + 새 테스트 1개
(`emr/sync_persistence.py` · `emr/sync_kos_keys.py` · `services/ext_sync.py` · `tests/day/emr/test_sync_table_unchanged.py`)

## 판정: WARN (차단 없음 — 머지 가능, 아래 WARN 2건은 인지·후속용)

| # | 항목 | 판정 |
|---|---|---|
| 1 | 동작 동일성 · 비교 칸 = 쓰는 칸 | PASS |
| 2 | `updated_at` 의미 변화 · 읽는 곳 전수 | PASS (WARN-1 참고) |
| 3 | 제외 판단 · 「이미 적용」 주장 | PASS |
| 4 | sync_kos_keys 되살림 `WHERE deleted_at IS NOT NULL` | PASS |
| 5 | 반환값 `len(rows)` 유지 | PASS |
| 6 | 비동기화 경로(room_settings_writes · staff_role_management) | PASS |
| 7 | 새 테스트가 회귀를 잡는가 | PASS (WARN-2 참고) |
| 8 | 범위 이탈 | PASS |

## 항목별 근거

### 1. 동작 동일성 — PASS
- `sync_persistence.py:33-46` — `set_` 와 `where` 가 **같은 `self.columns` 한 곳**에서 만들어진다. 쓰는 칸 ⊆ 비교 칸이 구조로 보장돼 「쓰는 칸인데 비교에서 빠짐」이 생길 수 없다. `updated_at` 만 set_ 에 있고 비교에 없음(의도대로).
- `sync_tables.py` 20개 표 전수 대조: conflict 가 있는 17개 표는 모두 위 공통 경로. `VISITFLOWLOG` · `VISITTASKCHARTLOG` · `EXTERNALREF` 는 `conflict=()` 라 `if self.conflict:` 를 타지 않는 plain INSERT — 변화 없음.
- 보호 칸 경로: `sync_schedule_customers.py:168-173` `replace(table, columns=…)` 도 같은 `self.columns` 로 set_/where 를 만든다. 가진 칸이 0개면 `or_(false())` → 아무것도 안 씀. 전에는 `updated_at` 만 밀었으므로 **DB 업무 값은 동일**.
- 비교 가능한 타입인지: 비교 칸 중 비스칼라는 `JobRole.tags`(enum ARRAY) · `VisitTask.medicines`(ARRAY(String)) 둘 — 둘 다 등호 연산자 있음. `json`(비-jsonb) 칸 없음 → `IS DISTINCT FROM` 실패 위험 없음.
- `ext_sync.py:219-229` — `owned` 리스트 하나로 set_ 와 where 를 같이 만든다. 일치. 이 문은 원래 `updated_at` 을 set_ 에 넣지 않았으므로 업무 값·시각 모두 동일.
- 잠금: PostgreSQL 은 `ON CONFLICT DO UPDATE … WHERE` 가 거짓이어도 충돌 행을 잠근다(docstring `sync_persistence.py:5` 주장 맞음) → 직렬화 동작 동일.

### 2. `updated_at` 의미 변화 — PASS
전수 grep(`backend/` · `scripts/`, 동기화 대상 17개 모델의 `.updated_at`) 결과 읽는 곳은 리포트의 두 곳 + 동기화 내부 1곳 + 테스트 1곳뿐:
- `services/visit_payment_sync.py:131` `VisitTask.updated_at <= started` — 리포트 판단 맞음. 가드 본뜻(「읽은 뒤 바뀐 작업은 덮지 않음」)에 오히려 가까워짐. 단 WARN-1 의 좁은 경합 있음.
- `services/crm_connections.py:340` — 방 배정 작업 제목 후보 정렬. 「최근 재기록」→「최근 실제 변경」. 화면 기본값 후보일 뿐 — 문제 없음.
- `emr/sync_schedule_sales.py:114` `updated_at=Visit.updated_at` — 원래부터 이 UPDATE 에서 `updated_at` 을 보존하려는 자리. 무관.
- `tests/day/emr/test_kos_keys_backfill.py:121` — 다시 실행 시 `Visit.updated_at` 스냅샷 비교. emr 묶음 통과로 확인.
- `sync_partner_guards.py:40` 은 `ExternalOutbox.updated_at`(동기화 대상 아님). queries/ · presentation/ · routers/ 의 `updated_at` 은 chat 뿐.
- 빠진 곳 없음.

### 3. 제외 판단 · 「이미 적용」 — PASS
제외 근거 확인:
- `external_ref` `Refs.link` (`sync_references.py:293-315`): `reject_older_snapshot` 가드가 `excluded.synced_at >= synced_at` 에 기대고(`:286-291`), `RETURNING external_id, entity_id` 로 id 맵을 만든다(`:315-317`). 값 같다고 건너뛰면 ① synced_at 이 멈춰 늦게 끝난 옛 스냅샷이 가드를 통과, ② 건너뛴 행이 RETURNING 에서 빠져 호출자 id 맵이 빔 — 둘 다 실제 위험. 제외 타당.
- `customer_type` (`sync_schedule_customers.py:92-104`) · `write_customer_type` (`:118-128`): `*_observed_at <= observed_at` 순서 가드. 같은 값일 때 observed_at 을 안 올리면 T1<T2<T3 에서 T3(같은 값, 건너뜀) 뒤 늦게 온 T2(다른 값)가 가드를 통과해 덮는다. 제외 타당. `apply_customer_types` 는 `RETURNING id` 를 `written` 으로도 셈.
- `visit.prescriptions_observed_at` (`sync_schedule_sales.py:109-116`): 관측 시각 자체가 갱신 대상. 제외 타당.

「이미 적용돼 있음」 확인:
- `sync_sale_writes.py:57-63` — `where=or_(*changed)` `IS DISTINCT FROM` 있음. 맞음.
- `sync_kos_keys.py:306-311` `update_rows` — 현재값 읽고 `diff` 있을 때만 UPDATE. 맞음.
- `sync_kos_keys.py:336-339` `external_updated` — `found[1] == at` 이면 건너뜀. 맞음.
- `sync_kos_keys.py:537-541` `link_existing` — `entity_id IS DISTINCT FROM excluded`. 맞음.
- `sync_kos_keys_hospital.py:134-135` timetable — `current == wanted` 면 continue. 맞음.
- 그 밖 `update(...)` 들(소프트 딜리트 `deleted_at IS NULL` 조건 등)은 조건부 — §4 grep 으로 빠진 무조건 upsert 없음.

### 4. sync_kos_keys 되살림 — PASS
- `sync_kos_keys.py:503-511`. 이 경로(`has_id=False`)를 타는 표는 `visit_etc_work_staff`(PK etc_work_id·staff_id) · `product_option_price`(PK option_id·customer_type_id) 둘 — 모두 `deleted_at` 칸 있음(모델에서 확인). AttributeError 위험 없음.
- 살아 있는 행과 충돌: 전 = `deleted_at=None` 으로 덮음(값 변화 없음, 다른 칸·updated_at 은 원래 set_ 에 없음) → 후 = 건드리지 않음. **DB 결과 동일.** 지운 행 충돌은 전과 같이 되살림.
- `written` 카운트(`:451`)는 `_insert` 호출 기준이라 전과 동일.

### 5. 반환값 — PASS
- `sync_persistence.py:49` 여전히 `len(rows)`. 호출자(`sync_schedules.py:334,446,538` · `sync_tasks.py:430,436,540` · `sync_master.py` · `sync_schedule_customers.py:216`)는 `counts.upserted` 집계에 쓰며 의미(넘긴 행 수) 그대로. docstring(`:28`)에 명시.

### 6. 비동기화 경로 — PASS
- `room_settings_writes.py:109,133` — KOS 에서 다시 읽은 구역/방을 사본에 반영. 같은 값이면 안 씀 = 결과 동일. 반환값·`updated_at` 안 읽음.
- `staff_role_management.py:279` — 직무 사본 반영 뒤 `default_permissions.seed` · EventLog payload 갱신. 둘 다 JobRole 행 재기록 여부에 의존하지 않음(`row["id"]` 는 입력값).

### 7. 새 테스트 — PASS
- 현재 코드: 2 passed.
- **되돌림 확인(직접 재현)**: HEAD(변경 전 코드) 임시 worktree 에 새 테스트만 복사해 실행 → **2 failed** (`ctid (0,6) != (0,5)` — 같은 값인데 행 재기록). 리포트 주장 맞음. 임시 worktree 는 삭제·prune 완료, 검수 대상 워크트리는 건드리지 않음.
- NULL 칸 포함(같은 NULL 재기록 안 함) · 한 칸만 바뀜 · NULL→값 · 가진 칸 0개 를 덮는다. `ctid` 로 같은 transaction 안 재기록을 판별하는 방법도 타당.

### 8. 범위 — PASS
- 변경은 3파일(+25/−3) + 테스트 1개, 모두 allowed_paths 안. 스키마 · 마이그레이션 · 인덱스 · 주기 · 잠금 · 태스크 구조 · KOS 호출 변경 없음.

## FAIL
없음.

## WARN
- **WARN-1 (낮음, 자가 회복)** `services/visit_payment_sync.py:131` — 전에는 10초 동기화가 값이 같아도 `updated_at` 을 밀어, 결제 새로읽기(`started`, `:78`) 도중 동기화가 한 번이라도 돌면 플래그 쓰기가 막혔다. 이제는 값이 바뀐 동기화만 막는다. 그 결과 KOS `paymentRequired` 가 `started` 뒤 Y→X 로 되돌아가고(ABA) 그 사이 동기화가 X(=DB값)를 보고 건너뛰면, 새로읽기가 옛 Y 를 쓸 수 있다. 수 초 창 · 값 뒤집힘이 필요하고, `payment_required` 는 `VISITTASK.columns` 에 있어 **다음 10초 동기화가 KOS 값으로 바로 고친다.** 반대로 전에는 헛된 bump 로 정당한 플래그가 버려지던 쪽이 고쳐졌으므로 순이익. 코디 인지만.
- **WARN-2 (테스트 공백)** `ext_sync.py` 고객 upsert WHERE 와 `sync_kos_keys.py` 되살림 WHERE 에는 「같은 값 → 재기록 없음」 회귀 테스트가 없다(새 테스트는 `SyncTable` 만). 둘 다 로직이 단순하고 기존 묶음이 통과해 차단 사유는 아님.

## 직원이 실물에서 만날 자리
- 없음(화면 값은 동일). 굳이 꼽으면 방 배정 작업 제목 기본값(`crm_connections.py:340`)이 「가장 최근 다시 쓴 작업」에서 「가장 최근 실제로 바뀐 작업」 기준으로 바뀜 — 같은 값이 반복되는 운영에선 차이가 드물다.

## 검증
- `./scripts/test.sh backend/tests/day/emr/test_sync_table_unchanged.py backend/tests/day/emr` (브리프 명령 그대로) → **2 passed** — pytest 가 겹치는 인자를 합쳐 새 파일만 모았다.
  그래서 `./scripts/test.sh backend/tests/day/emr` 를 따로 1회 → **552 passed, 0 failed** (63s).
- 되돌림 검증: 변경 전 코드 + 새 테스트 → **2 failed** (위 7).
- 모두 test.sh 일회용 격리 인프라. 공유 DB · 사용자 프로세스 미접촉.
- pending: `scripts/check.sh` 전체(정적 검사·전 테스트) — 리뷰 범위 밖, 코디 몫. backend 리포트의 ext_* · room_settings 테스트 파일 묶음은 재실행하지 않음(브리프 §8 범위 밖).

## 참고 · 다음 작업 후보 (판정에 넣지 않음)
- 효과의 가장 큰 몫인 `external_ref`(29.7M UPDATE)는 이번에 그대로다. 줄이려면 `synced_at` 을 「마지막으로 봄」과 순서 가드 기준으로 겸하는 구조, 그리고 `RETURNING` 에 기대는 id 맵을 다시 설계해야 한다(예: id 맵은 별도 SELECT, 가드 기준을 다른 칸으로).
- `customer_type` · `write_customer_type`(30만 회)도 observed_at 가드 때문에 그대로.
- 배포 뒤 측정 대상: `pg_stat_user_tables.n_tup_upd` 의 visit · visit_task · visit_task_staff · visit_occupied_resource · customer.
