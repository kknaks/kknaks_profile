# 리뷰 리포트 — day-db-lock-survey / code (2026-12-07)

- 대상: `CENTURION_DAY/day-db-lock-survey` 브랜치 `kknaksss/day-db-lock-fix` 미커밋 변경(base `origin/dev` `6536b08f`) — 수정 18파일 + 새 3파일. 읽기만 했고 고치지 않았다.
- 기준: be-brief §2 A~D · research-1 Q1/Q3 · be-1-report §0/§6 · 레포 `AGENTS.md`.

## 판정: WARN

고쳐야 할 FAIL은 없다. 사용자 결정 「처방 3상태 판정은 지금과 같다」가 **한 가지 경우(W-1)에서만** 달라진다. 그 경우를 받아들일지 코디가 정해야 한다.

## 직접 돌린 검증

| 명령 | 결과 |
|---|---|
| `scripts/test.sh -q tests/day/emr/test_sync_same_value_writes.py tests/day/emr/test_prescription_check_time.py tests/day/board/test_chart_kos_keys_isolation.py tests/migrations/test_alembic.py` (격리 인프라) | **24 passed** |
| `scripts/test.sh -q backend/tests/day/emr -k "prescription or customer_type or sale or kos_keys or refs or link"` | **144 passed** |
| `scripts/test.sh --pure -q backend/tests/devtools/test_verification_formal.py` (source-map hash) | **20 passed** |
| `uv run mypy` (레포 루트) | **Success · 901 files** (be 보고는 902 · 차이는 확인 안 함 · 오류 0) |

`check.sh` 전체와 정형 평가(`verification_formal evaluate`)는 다시 돌리지 않았다. be-1 §2 · §5의 수치를 인용한다.

## FAIL

없음.

## WARN

### W-1 (D) 오늘 회차에서 빠진 방문은 이제 「불러오지 못했어요」로 넘어가지 않는다 — 판정이 달라지는 유일한 경우

- 위치: `backend/day/emr/sync_schedule_sales.py:154~165` (병원 시각은 accepted 중 하나라도 `read_ok`가 있으면 오른다) · `backend/day/services/customers.py:432~445` (`last_checked(방문, 병원)`)
- 재현(코드 추적):
  1. 오늘 방문 V가 회차 T1에서 `read_ok=True`로 보인다. 방문 시각 = 병원 시각 = T1.
  2. 그 뒤 회차부터 V의 일정 행만 `mapper_purchase.schedule_sale` 에서 예외가 난다. 예를 들면 `visitor.id` 가 없는 행이다. `emr/kos/__init__.py:337~341` 은 예외를 `sales_skipped` 로 세고 넘어가므로 V는 `sales` 에서 빠진다. 다른 방문은 계속 보이니 병원 시각은 T2, T3 … 로 오른다.
  3. V가 T1 뒤에 끝나고 처방이 없다고 하자. 옛 판에서는 V의 시각이 T1에 머문다. `max_age` 가 지나면 known 이 거짓이 되어 **unavailable**(불러오지 못했어요)로 나온다. 새 판에서는 `last_checked` 가 병원 시각(신선함)이다. `checked >= completed_at` 이 되어 **empty**(처방 없음)로 나온다. 확인한 적 없는 방문에 「처방 없음」을 단정한다.
- be-1 §6-4가 이 위험을 적었다. 다만 「마지막 읽기 결과를 유지」라고만 했다. 실제로는 `empty` 를 새로 단정하는 경우도 생긴다.
- 정상 경로에서는 같다. `read_ok=False`(KOS가 처방 id를 못 줌)는 `known` 이 `read_ok is True` 를 요구하므로 전과 같이 unavailable 이다. 처음 보는 방문(`visit_at=None`)도 None으로 같다. 일정 회차가 지움 표시한 방문은 `row.absent` 로 빠진다. **빠짐은 일정 행 매핑 실패 하나에서만 생긴다.**
- 고치는 방법(제안 · 택1):
  - (a) `fetch_schedules` 가 매핑에 실패한 판매 행의 방문 id 를 넘긴다. `apply_prescriptions(hospital_checked=True)` 가 그 방문의 `prescriptions_read_ok` 를 NULL 로 바꾼다(바뀔 때만 쓰니 드묾). 그러면 unavailable 로 돌아간다.
  - (b) 드문 경우로 보고 받아들인다. 사용자 결정 문구와 다르므로 받아들이면 결정 기록을 남긴다.

### W-2 (A) 방문 300개 넘는 묶음은 잠금을 생략한다 — 데드락이 그대로 남는다

- 위치: `backend/day/emr/sync_tasks.py:138~160` (`ROW_VISIT_LOCK_LIMIT=300`)
- 해당 경로는 `emr_kos_keys_backfill._apply` (달 단위)뿐이다. 하루 일정(약 30~60방문) · 날짜 최신화 · ext 사본은 해당 없다.
- 데드락 상대는 오늘 구매 회차(`apply_prescriptions` · 오늘 방문 잠금 + 한 문장 UPDATE)다. 백필 달에 **오늘이 들어 있고** 그 행이 바뀌는 경우에만 둘이 만난다. 행은 id 순서로 고치므로 순환이 생기려면 구매 쪽 물리 순서가 반대여야 한다. 실패해도 백필은 진행 위치부터 다시 돈다.
- 위험 판정: **낮음 · 받아들일 만함.** 다만 반환값 `False` 를 아무도 보지 않는다(`sync_kos_keys.py:649`). 그래서 잠금을 생략했다는 흔적이 로그에도 셈에도 없다. 셈 한 칸(`counts.missing["visit_lock_skipped"]` 같은 것)을 두기를 권한다.

### W-3 (C) 「되돌아온 값」 창 — 가드의 뜻이 「마지막 관측」에서 「마지막 변경」으로 바뀌었다

- 위치: `backend/day/emr/sync_schedule_customers.py:115~149` (`write_customer_type`) · `:98~108` (`apply_customer_types` 이름 가드도 같은 꼴)
- 값이 A→B→A 로 바뀌고 응답이 뒤바뀌어 도착하면 옛 값이 다음 회차(10초)까지 보일 수 있다. 전에는 거르던 경우다. be-1 §6-3과 같은 판단이다. 다음 회차가 같은 비교로 바로 바로잡으므로 위험은 낮다.
- 같은 꼴 부수효과: `apply_customer_types` 의 `written`(=`counts.upserted[customer_type]`)이 이제 「바뀐 행 수」다. 같은 함수의 `VISIT.write` 는 여전히 `len(rows)` 를 센다. 셈의 뜻이 표마다 다르다(로그만 · 동작 무관).

## 판정 기준별 확인 (브리프 §2)

1. **값 같으면 안 씀이 바뀐 칸을 놓치나** — 놓치지 않는다.
   - `SyncTable.write`(`sync_persistence.py:31~46`): `WHERE` 의 `IS DISTINCT FROM` 칸과 `SET` 칸을 **같은 `self.columns` 에서 만든다.** 빠지는 칸이 구조상 생길 수 없다. `updated_at` 만 SET에 더 있다. `INSERT` 에만 있고 SET에 없는 칸은 전에도 덮지 않았다. JSONB · ARRAY 칸(`JobRole.tags` 등)도 `IS DISTINCT FROM` 이 된다. `json`(비 B) 칸은 동기화 표에 없다.
   - `Refs.link`(`sync_references.py:307~333`): SET은 `external_number · external_updated_at · synced_at · is_present_in_source · updated_at` 이다. 가드는 앞의 둘과 `is_present_in_source` 를 본다. `synced_at` 은 일부러 뺐고, 그 칸을 읽는 종류(`SNAPSHOT_STAMPED` + 순서 가드 호출)는 매번 쓴다. `external_updated_at` 비교는 `keep_updated_at` 의 coalesce 식과 같은 식이다.
   - 고객 유형 이름(`:98~108`): SET은 `name · name_observed_at · deleted_at · updated_at` 이다. 가드는 `name` 과 `deleted_at` 을 본다. 빠진 칸이 없다.
   - 칸이 없는 표(`VISITTASKSTAFF` 류 아님 · `columns=()` 인 `VISITFLOWLOG` · `VISITTASKCHARTLOG` · `EXTERNALREF` — 모두 `conflict=()`)는 `elif` 갈래(`DO NOTHING`)를 타지 않는다. 이 갈래를 타는 표는 지금 없다.
2. **`updated_at` · `synced_at` 독자 전수**(`git grep` 직접)
   - `synced_at` 독자: `sync_holdings_keys.py:47`(시술권 묶음 · 세트 · 시술권 · 선불카드 — `ENTITIES` `:16`) · `sync_purchase_keys.py:45`(구매) · `Refs.link` 의 `reject_older_snapshot` 가드. 다섯 종류가 `SNAPSHOT_STAMPED`(`sync_references.py:176~184`)와 정확히 같다. `mark_absent` 는 `synced_at` 을 보지 않는다. `scripts/` 에서는 `devtools/sync_contracts.py:348`(칸 목록 계약 · 값 안 읽음)뿐이다. **뜻이 깨지는 곳 없음.**
   - 동기화 표의 `updated_at` 독자: `VisitTask.updated_at` 두 곳(`crm_connections.py:340` 정렬 · `visit_payment_sync.py:131` `<= started`)뿐이다. 다른 `.updated_at` 독자(`ExternalOutbox` · `ChatMessage` · `ReservationRequest` · `QuestionnaireHistory`)는 `SyncTable` 표가 아니다. be-1 §0의 판단(정렬은 오히려 맞아짐 · `<= started` 는 헛거절만 줄어듦)에 동의한다.
   - 순서 가드: `reject_older*` 가 있으면 `stamped=True` 라 전과 같이 매번 쓰고 같은 가드를 쓴다. 뜻이 유지된다.
3. **`Refs.link` id 매핑과 동시성** — 안전하다.
   - 같은 키를 동시에 삽입하면 INSERT가 상대 tx 끝까지 기다린다. 상대가 commit하면 충돌로 `DO UPDATE … WHERE false` 가 되지만 **행은 잠근다**(PG 문서: ON CONFLICT DO UPDATE 는 WHERE 와 상관없이 충돌 행을 잠금). 격리 수준이 기본 READ COMMITTED 이므로(레포에 `isolation_level` 설정 0) 다음 SELECT 문장이 commit된 행을 본다. 상대가 rollback하면 우리 INSERT가 들어가 RETURNING에 잡힌다.
   - 삭제 표시: 충돌 행을 잠갔으므로 다른 tx가 그 사이에 `deleted_at` 을 쓸 수 없다. SELECT의 `_scope`(`:200~206`)가 `deleted_at IS NULL` 이고 충돌 인덱스도 같은 부분 인덱스다. 같은 행을 돌려준다.
   - 같은 tx 안에서 지운 경우도 없다(link 와 SELECT 사이에 문장 없음).
4. **A 잠금**
   - 순서: `apply_kos_keys` → `lock_hospital`(방문 · 고객 행이 있을 때 · `sync_kos_keys.py:690~691`) → `current_purchase_keys`/`current_holdings_keys`(구매 · 보유 `external_ref` FOR UPDATE) → `Applier.apply` → `lock_row_visits` → 행을 id 순서로 UPDATE. 병원 → 순서 키 → 방문 → 행 순서를 지킨다.
   - 조회를 앞으로 당긴 것(`:645~648`)은 동작이 같다. `update_rows` · `external_updated` 는 연결을 만들지 않고, 새 행은 `after_rows` 에서만 만든다.
   - `apply_kos_keys` 를 부르는 12곳을 대조했다.
     - 구매 · 수납 · 카탈로그 · 구매 이력 · 보유 경로(`visit_payment_sync.py:117` · `catalog_handoff.py:282` · `emr_purchase_history.py:70` · `ext_sync.py:496/520`): 보충 데이터가 구매 종류뿐이다(`mapper_kos_keys_sale.purchase_kos_keys` — `PURCHASE` · `PURCHASE_ITEM` · `PURCHASE_TRANSACTION`). 그래서 방문 잠금도 병원 잠금도 새로 잡지 않는다. 특히 `visit_payment_sync`(방문 잠금 → `apply_kos_keys`)에서 「방문 → 병원」 역전이 새로 생기지 않는다.
     - 일정 경로(`ext_sync.py:116/403` · `emr_date_sync.py:302`): 같은 tx의 `apply_schedules` 가 같은 응답의 방문을 이미 잠갔다. 보충의 방문 · 작업 · 상담은 그 응답의 부분집합이라 다시 잡아도 바로 통과한다(advisory 재진입).
     - `apply_isolated`(`emr_kos_keys.py:155`): 따로 도는 tx다. 병원 → 방문 순서이고, 구매 회차 `apply_prescriptions`(방문만 · 병원 안 잡음 · 혼자 commit)와 advisory에서 줄을 선다. 12/7 교착 꼴이 사라진다.
     - 고객 경로(`ext_sync.py:217` · `emr_kos_keys.py:210`): 고객 행뿐이라 방문 잠금이 없다.
   - **새 교착을 찾지 못했다.** 잠금 넓힘(이미 일부 방문을 쥔 tx가 더 많이 잡음)은 위 대조에서 해당 경로가 없다.
   - 시간 상한: `SCHEDULES_APPLY_TIMEOUT_SECONDS=8.0`(`emr_kos_keys.py:61 · :152`)는 `asyncio.timeout` 이 advisory 대기까지 감싼다. 상대 tx(구매 처방 반영 · 차트 저장)는 짧다. 넘으면 로그만 남기고 다음 회차가 채운다. 들어간다고 본다.
5. **D 마이그레이션 0041** — 문제없음.
   - `down_revision="0040_pen_chart_request_key"` 이고 파일 목록의 마지막이다. `test_alembic` HEAD도 갱신했다.
   - `add_column` 은 null 허용 · 기본값 없음이라 PG에서 메타데이터만 바꾸는 즉시 변경이다(행 다시 쓰기 · 긴 잠금 없음). downgrade는 `drop_column` 이다.
   - 스키마: `env.py` 가 `search_path=DB_SCHEMA` 로 걸고 다른 리비전도 스키마 없이 `add_column` 한다. dev 배포는 `day_dev` 만, prod는 `migrate-prod` 수동 실행 후다. 옛 이미지로 롤백해도 새 칸은 옛 코드가 모르는 null 칸이라 안전하다.
   - 판정 `max(방문, 병원)`: 정상 경로에서는 옛 판과 같다. 매 회차가 오늘 방문을 전부 보고, 방문 행이 바뀌지 않았으면 그 회차 시각이 병원 시각이다. 순서 가드도 같은 `last_checked` 로 봐서 옛 응답을 똑같이 거른다. 회차가 일부 방문만 본 경우가 W-1이다. 날짜 최신화 · 백필은 `hospital_checked=False` 라 전과 같다.
6. **정형 검증 파일** — 코드와 맞다.
   - `source-map.json` hash 2개는 `test_verification_formal` 20 passed로 확인했다.
   - `SKILL.md` 새 문장(「병원 잠금(방문·고객 행이 있을 때) 뒤 `lock_row_visits` … 300개 넘는 묶음은 잡지 않음」)은 `sync_kos_keys.py:690` · `sync_tasks.py:138~160` 과 같다. be-1 §4의 「보충은 모델 actor가 아니고 같은 키 · 같은 순서」 판단에도 동의한다.
7. **시험이 성질을 잡나**
   - 잡는 것: (a) 같은 값 → `xmin` 그대로 · 바뀌면 반영(고객 notes). (b) `Refs.link` 기존 + 새 id · 도장 종류 `synced_at` 갱신. (c) 고객 유형 다를 때만 · 옛 관측 거름. (d) 병원 시각 · 방문 행 바뀔 때만 · 날짜 경로 그대로. (e) 키 보충과 작업 행이 방문 잠금을 기다림 — be가 대조군을 실패시켜 확인했다. `last_checked` 순수 시험 3개는 레포 규칙(규칙은 DB 없이)에 맞다.
   - 빠진 시험(권고 · 막지 않음):
     - **W-1 경우**: 회차에서 빠진 방문의 3상태. 지금은 시험이 없어 바뀐 판정이 초록으로 통과한다.
     - `Refs.link` 동시 삽입(두 세션이 같은 새 키) — id 가 하나로 모이는지.
     - `lock_row_visits` 300 초과 → `False` · 잠금 없음.
     - `SyncTable.write` 칸 누락 회귀는 구조상 불가능하므로(같은 목록에서 만듦) 칸별 시험은 필요 없다.

## 레포 규칙 대조

- 계층: router · 화면 · schema 변경 없음. `services/customers.py` 가 `day.emr.sync_schedule_sales.last_checked` 를 import한다. 판정 함수가 `emr` 안에 있어 서비스가 emr 규칙 함수를 쓰는 꼴이다. taut-check는 통과했다(be-1 §2). 순수 규칙이라 원래 자리는 `policies/` 다. be가 `emr → policies` 방향 위반을 피하려 옮겼다고 적었다 — 참고만.
- 외부 CRM: 업무 테이블에 업체 칸 추가 없음(`hospital.prescriptions_checked_at` 은 업체 중립). 외부 쓰기 경로는 손대지 않았다.
- 비밀값 · 하드코딩 주소 없음. allowed_paths 안이다. `.agents/skills/verify-day-chart/` 는 brief allowed_paths 밖이지만 be-1에 「코디 허락」이라고 적혀 있다 — 코디가 확인할 것.

## 직원이 실물에서 만날 자리

- 고객 상세 처방전 버튼: 정상 운영에서는 바뀌지 않는다. KOS 일정 한 행이 깨진 날(W-1)에는 그 방문의 버튼이 「불러오지 못했어요」 대신 「처방 없음」으로 보일 수 있다.
- 「방 배정」 제목 고르기 정렬(`crm_connections.py:340`)이 「마지막 실제 변경」 순으로 안정된다. 화면 문구는 같고 고르는 작업이 달라질 수 있다.
- 고객 가격 유형이 A→B→A 로 빨리 바뀌면 옛 값이 10초 정도 보일 수 있다(W-3).

## 참고(기존 부채 · 사소)

- 고객 회차의 `refs.link` 는 지금도 고객 하나씩 savepoint 안에서 돈다(`sync_schedule_customers.py:176~`). 이번 변경으로 같은 값일 때 **문장이 1개(UPDATE)에서 2개(가드로 0행 INSERT … ON CONFLICT + 빠진 id SELECT)** 가 된다. 쓰기와 WAL은 줄지만 `pg_stat_statements` calls는 고객 수만큼 늘어난다. 배포 뒤 비교할 때 calls가 늘었다고 오해하지 않게 적어 둔다. 묶음 link는 범위 밖이다.
- `write_customer_type` 이 savepoint 밖 한 문장이 됐다. 예전에는 FK 오류가 나면 그 고객만 건너뛰었다. 이제는 회차 전체가 실패한다. `type_id` 는 같은 tx에서 upsert한 유형이라 실제로는 날 길이 없다고 본다.
- `observability.md` 새 문단에 「12/7 … 1건 · 이긴 쪽」 같은 사건 기록이 늘었다. `AGENTS.md` 「문서 관리」(일회성 진단 결과를 쌓지 않음) 기준으로는 원칙 문장(「병원 → `lock_visits` 뒤 행」 · 「값 같으면 안 씀 · `n_tup_upd` 로 확인」)만 남기는 편이 맞다. 원래 문단에도 12/7 언급이 있었다.
- be-1 §6-2의 「`visit_payment_sync` 방문 잠금 뒤 `lock_hospital`」 후보: 구매 보충 데이터에는 방문 · 고객 행이 없어 `lock_hospital` 갈래를 타지 않는다(`sync_kos_keys.py:690` 조건). **기존 역전 후보도 실제로는 없다.**
