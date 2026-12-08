# day-db-lock-survey backend 1차 결과 보고 — DB 부담 줄이기 A~D (CENTURION_DAY #333)

## 상태: done (커밋·push·PR 없음 — 워크트리 `kknaksss/day-db-lock-fix` 에 변경만)

## 0. 설계 (먼저 정한 것)

- **A 잠금**: `Applier.apply` 가 대상 행 id 를 모두 찾은 **뒤 · 첫 행 쓰기 전에** `lock_row_visits`(새 · `emr/sync_tasks.py`)를 부른다. 고칠 `visit` 행 + `visit_task` · `consultation` 행의 부모 방문을 모아(표마다 SELECT 한 번) `lock_visits`(순서 키 → 방문, 각각 정렬)로 잡는다. 병원 잠금(`apply_kos_keys:689`)은 그 앞이라 순서 = 병원 → 순서 키 → 방문 → 행. `update_rows` 의 행 순서도 id 정렬. 방문 300개(advisory 600개)를 넘는 묶음(달 단위 백필)은 잠금 표(`max_locks_per_transaction`)를 지키려 잡지 않고 id 순서로만 쓴다(`ROW_VISIT_LOCK_LIMIT`).
- **B `Refs.link` 꼴**: `ON CONFLICT DO UPDATE … WHERE (external_number · external_updated_at · is_present_in_source) IS DISTINCT FROM` + **RETURNING 에서 빠진 외부 id 만 다시 SELECT**(충돌한 행은 commit 된 행이라 다음 문장에서 보인다 · 행 잠금은 이미 쥠). 「기존 id 먼저 읽기」는 동시 회차 INSERT 경쟁이 남아 택하지 않았다.
  - `synced_at` 을 **스냅숏 도장으로 읽는 종류**(구매 · 시술권 묶음 · 세트 · 시술권 · 선불카드 — `reject_older_snapshot` 가드 · `sync_holdings_keys` · `sync_purchase_keys` 가 「저장값 == 이 응답 시각」으로 비교)와 순서 가드(`reject_older*`)가 있는 호출은 **전과 같이 매번 쓴다**(`SNAPSHOT_STAMPED`). 이걸 건너뛰면 보유 내역 보충이 통째로 걸러진다. F4(synced_at 엔터티별 분리)는 범위 밖이라 그 종류는 손대지 않았다.
- **B `updated_at` 뜻**: 전수 grep(`<동기화 표 모델>.updated_at` · templates · queries · schemas). 읽는 곳은 `VisitTask.updated_at` 두 곳뿐.
  - `crm_connections.py:340` 「방 배정」 제목 고르기 정렬 — 전엔 오늘 작업이 10초마다 다 같이 밀려 사실상 무작위였고 이제 「마지막 실제 변경」 순. 뜻이 오히려 맞아짐.
  - `visit_payment_sync.py:131` `updated_at <= started` — 「스냅숏 시작 뒤 이 작업이 바뀌었으면 덮지 않는다」. 같은 값 회차가 더는 시각을 밀지 않으니 **헛거절이 줄고**, 다른 값으로 바뀐 경우는 여전히 시각이 밀려 거른다. 차이는 「일정 응답이 같은 값을 다시 본 뒤 수납 상세가 다른 값」인 경우뿐이고 그때도 다음 10초 일정 회차가 다시 덮는다(전과 같은 최종 값). 그래서 그 칸만 따로 처리하지 않았다.
- **C 순서 가드**: 「값이 다를 때만 + 관측 시각 `<=` 가드 유지 + 쓸 때만 관측 시각 갱신」. 저장 시각 = 마지막으로 **값이 바뀐** 관측. 늦게 온 옛 응답이 가드를 넘으려면 그 응답이 마지막 변경보다 새 관측이어야 하고, 값이 다르려면 KOS 값이 A→B→A 로 바뀌었다 돌아온 경우뿐 — 그때도 다음 회차가 같은 비교로 최신 값을 다시 쓴다(관측이 더 새로움). 응답 시작 시각 기준 가드는 이미 그 뜻(observed_at = 스냅숏 시작)이다. 고객마다 한 문장 → `UPDATE customer … FROM (VALUES …)` 한 문장(넣은 고객만 · 반복문 savepoint 밖). 같은 꼴로 `customer_type` 이름 upsert 도 「이름이 같고 살아 있으면 안 씀」(1행에 21만 UPDATE).
- **D 저장 위치**: `hospital.prescriptions_checked_at`(migration **0041** `0041_prescriptions_checked` · 0040 다음 · `menu_synced_at` 과 같은 자리). `crm_connection` 은 연결 지문 · 설정 갱신과 얽혀 피했다. 오늘 구매 회차(`hospital_checked=True` · `emr_sale_sync.py:433` 한 곳)만 병원 시각을 쓰고, 방문 행은 **처음 볼 때 · `prescriptions_read_ok` 가 바뀔 때만**. 판정은 `last_checked(방문 시각, 병원 시각)` = 둘 중 늦은 것 · 방문 시각 None 이면 None(본 적 없음). 오늘 회차는 오늘 방문 전부를 함께 보므로 전의 「방문마다 매 회차 시각」과 같은 값이 나온다. 순서 가드도 같은 `last_checked` 로 봐서 전과 같은 응답을 거른다. 날짜 최신화 · 백필은 전처럼 방문마다 시각을 쓴다(병원 시각은 「오늘」 것).

## 1. 수행 — 파일

| 파일 | 내용 |
|---|---|
| `backend/day/emr/sync_tasks.py` | `lock_row_visits` · `ROW_VISIT_LOCK_LIMIT` (A) |
| `backend/day/emr/sync_kos_keys.py` | 행 쓰기 전 `lock_row_visits` · `update_rows` id 순서 · 머리말 (A) |
| `backend/day/services/emr_kos_keys.py` | `apply_isolated` docstring 「deadlock 없음」 바로잡기 (F7) |
| `backend/day/emr/sync_persistence.py` | `SyncTable.write` `WHERE … IS DISTINCT FROM excluded` · 칸 없는 표는 `DO NOTHING` (B) |
| `backend/day/emr/sync_references.py` | `Refs.link` 같은 값 건너뜀 + 빠진 id 다시 SELECT · `SNAPSHOT_STAMPED` (B) |
| `backend/day/emr/sync_schedule_customers.py` | `write_customer_type` 묶음 · 다를 때만 · 고객 유형 이름 같으면 안 씀 (C) |
| `backend/day/services/ext_sync.py` | `write_customer_type` 새 꼴로 부름 (C) |
| `backend/day/emr/sync_schedule_sales.py` | `apply_prescriptions(hospital_checked=)` · `last_checked` (D) |
| `backend/day/services/emr_sale_sync.py` | 오늘 회차 `hospital_checked=True` (D) |
| `backend/day/services/customers.py` · `queries/customers.py` | 3상태 판정에 병원 시각 합침 (D) |
| `backend/day/models/hospital.py` · `backend/migrations/versions/20261207_0041_prescriptions_checked.py` | 새 칸 (D) |
| `docs/development/observability.md` | 데드락 설명 한 곳 갱신 (F7) |
| `.agents/skills/verify-day-chart/specs/source-map.json` · `SKILL.md` | 코디 허락 — storage hash 2개 · 「KOS 추가 칸 반영」 문장 |
| `backend/tests/day/emr/test_sync_same_value_writes.py`(새 · infra 7) · `tests/day/emr/test_prescription_check_time.py`(새 · pure 3) · `tests/day/test_column_snapshot.py` · `tests/migrations/test_alembic.py`(HEAD) · `tests/day/board/test_chart_kos_keys_isolation.py`(전제 바뀜) | 시험 |

## 2. 검증 — 명령과 수치

- 새 시험 `scripts/test.sh -q test_sync_same_value_writes.py + test_prescription_check_time` → **10 passed**
  - (a) 고객 upsert 같은 값 두 번 → `xmin` 그대로 · 값 바뀌면 반영
  - (b) `Refs.link` 기존 + 새 id 모두 돌려줌 · 같은 값 `xmin` 그대로 · 차트번호 바뀌면 씀 · 시술권(도장 종류)은 같은 값이어도 `synced_at` 갱신
  - (c) 고객 유형 같은 값 `xmin` 그대로 · 다르면 씀 · 옛 관측 거름 · 관측 시각 유지
  - (d) 오늘 회차: 같은 결과 → 방문 행 `xmin` 그대로 · 병원 시각만 · 옛 응답 거름 · 읽기 결과 바뀌면 방문 행 씀 / 날짜·백필 경로는 전처럼 방문 시각 · 병원 시각 안 씀 / `last_checked` 3건
  - (e) 다른 tx 가 `lock_visits` 를 쥔 동안 KOS 키 보충(방문 칸)이 **기다리고** 놓으면 끝남 · 작업 행도 부모 방문 잠금을 기다림. **대조군**: `lock_row_visits` 호출을 빼면 (e) 가 실패함을 확인(1 failed) 후 되돌림
- 기존 동기화 회귀 `scripts/test.sh -q backend/tests/day/emr + board/test_customer_chart_access.py + test_column_snapshot.py` → **641 passed** (3상태 판정 회귀 포함)
- `scripts/test.sh --pure -q`(첫 실행) → 2697 passed · 7 failed — 7건 모두 `test_verification_formal` 의 storage hash drift(sync_references · sync_kos_keys) → 허락 받아 hash 갱신
- 정형 검증 `verification_formal evaluate --run-dir .local/verification/chart-formal-333` → **`accepted: true`** · `database_bridge_executed: true`(정상 4조합 + 잠금 제거 4조합 TLC · 격리 PostgreSQL HTTP 대조)
- `uv run mypy` → Success (902 files) · `ruff check backend scripts` · `ruff format --check` 통과 · taut-check: 처음 `emr → policies` import 방향 위반 → 판정 함수를 `emr/sync_schedule_sales.py` 로 옮겨 통과
- `scripts/check.sh`(정적 + 격리 인프라 전체): 결과는 §5 (보고 직전 실행)

## 3. 계약 대조

- 화면 · API 응답 모양: **같음**(템플릿 · 스키마 손 안 댐).
- 처방전 버튼 3상태: **같음** — 오늘 방문은 매 회차 함께 보이므로 `last_checked` = 전의 방문 시각. 기존 3상태 시험 통과.
- 동기화 반영 값: **같음** — 바뀐 것만 쓴다. `updated_at` 은 「마지막 실제 변경」 뜻(읽는 두 곳 검토 §0).
- migration: 0041 추가(칸 하나 · null 허용 · 되돌림 있음). 외부 계약(task name · API · 오류)은 그대로.
- SPEC-000 §2.2 잠금 순서(병원 → 순서 키 → 방문 → 행): 보충 경로가 이제 따른다.

## 4. 정형 모델 변경이 없다고 본 근거 (코디 조건 ③)

차트 동시 저장 모델(`ChartSave.tla` · `ChartSaveStaged.tla`)의 actor 는 차트 탭 저장(`save_chart_tab` → `_lock_visit` = 순서 키 → 방문 advisory)과 쓰기 확인 반영(`_settle_in` · `_confirm_now` · `apply_stages` = `lock_visits`) 그리고 연결된 `apply_task_refs`(구매 회차 · `lock_visits`)다. KOS 키 보충(`sync_kos_keys`)은 **모델 actor 가 아니며** storage AST 로만 묶여 「차트 칸을 쓰기 시작하면 검사가 멈춘다」는 감시 대상이다. 이번 변경은 (1) 보충이 쓰는 칸을 바꾸지 않았고(차트 이력 · 본문 · 시술 상태 칸 없음 — `CHILD_TABLES` · `TARGETS` · 매퍼 그대로), (2) 보충이 새로 잡는 잠금이 모델 actor 들과 **같은 키 · 같은 순서**(`outbox:visit:` 전부 정렬 → `board:` 전부 정렬, 그 앞에 병원 `day:ext-write:`)다. 차트 저장은 병원 잠금을 잡지 않고 방문 잠금 뒤 다른 잠금을 더 잡지 않으므로 보충(병원 → 방문)과 순환이 생기지 않고, 겹치면 advisory 에서 줄을 설 뿐이다. `Refs.link` 변경은 `external_ref` 연결 꼴만 바꾸고 모델의 이력 · 기준 ID 비교와 무관하다(차트 이력 행은 `Refs` 를 쓰지 않음). 그래서 모델 · 정리는 그대로 두고 hash 만 갱신했으며, 갱신 뒤 `verification_formal evaluate` 정상 · 잠금 제거 대조와 실제 DB 대조가 `accepted` 다.

## 5. check.sh

- 1차 `scripts/check.sh`(정적 + 격리 인프라 전체): 3789 passed · 9 failed →
  - `test_alembic.py` 7건: `HEAD` 상수 0040 → `0041_prescriptions_checked` 로 갱신(예상된 것)
  - `test_charty_hardening.py::test_customer_type_uses_latest_observation…`: 묶음 VALUES 의 type_id 가 모두 NULL 이면 PostgreSQL 이 text 로 읽어 `uuid = text` → `cast(…, Uuid)` 로 고침(**실제 버그였음 · 시험이 잡음**)
  - `board/test_chart_kos_keys_isolation.py`: 「보충은 차트 방문 잠금을 잡지 않는다」를 전제로 차트 잠금을 쥔 채 보충을 기다리는 시험 → A 로 전제가 바뀜(SKILL 문장과 같이). 「차트 잠금 동안 기다리고 놓으면 본문 · 이력 보존」으로 고침
- 2차 `scripts/check.sh` → **All requested checks passed · 3798 passed**(정적 · mypy · ruff · format · taut audit/check · frontend 포함) · 증거 `.local/checks/20261207-231433-6795`
- 참고: 이 워크트리엔 `scripts/frontend/node_modules` 가 없어 `npm --prefix scripts/frontend ci --ignore-scripts` 로 설치 후 돌렸다(README 설치 절차).

## 6. 남은 위험 · 코디가 확인할 것

1. **방문 300개 초과 묶음**(달 단위 KOS 키 백필)은 방문 잠금을 잡지 않는다 — 구매 회차와 겹치면 드물게 데드락 가능(백필은 진행 위치부터 다시 돈다). 하루 일정 · 구매 회차는 해당 없음.
2. **잠금 넓힘**: 이미 일부 방문을 잠근 tx 안에서 보충이 더 많은 방문을 잠그면 순서가 어긋날 수 있다. 본 호출자(쓰기 확인 사본 · 날짜 최신화 · ext 사본)는 같은 tx 의 `apply_schedules` 가 이미 같은(또는 더 넓은) 방문을 잠근 뒤라 해당 없음, 수납 · 구매 이력 · 카탈로그 경로는 구매 대상이라 방문 없음 — 코드로 확인. 별도로, `visit_payment_sync` 처럼 방문 잠금 뒤 `apply_kos_keys` 가 `lock_hospital` 을 잡을 수 있는 꼴(데이터에 customer 행이 있을 때)은 **이번 변경 전부터** 있던 순서 역전 후보다 — 줄 단위 확인 안 함.
3. **C · D 의 「되돌아온 값」 창**: 값이 A→B→A 로 바뀌고 응답이 뒤바뀌어 도착하면 옛 값이 잠깐(다음 회차 10초까지) 보일 수 있다. 전에는 거르던 경우다.
4. **D 의 빠진 방문**: 오늘 응답에서 한 방문만 빠지는 경우(매핑 실패 등) 전에는 그 방문이 「불러오지 못했어요」로 넘어갔고, 이제는 병원 시각이 계속 밀려 마지막 읽기 결과를 유지한다. KOS 에서 사라진 방문은 일정 회차가 지움 표시하므로 화면에서 빠진다. 옛 메시지(`prescriptions_read_ok` 없음 · 배포 직후 몇 초)도 같은 꼴.
5. 배포 뒤 비교: `pg_stat_user_tables` 의 `n_tup_upd`(customer · visit · visit_occupied_resource · visit_task · external_ref) · `autoanalyze_count` 증가 속도를 조사 리포트의 12-07 10:17 UTC 값과 비교. `external_ref` 는 도장 종류(구매 · 시술권 · 카드)가 여전히 매번 쓰이므로 F4 전까지 일부 남는다.
6. `.local/verification/chart-formal-333/` 에 정형 평가 증거가 있다(커밋 안 함).
