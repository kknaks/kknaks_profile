# day-room-memo-fix1 be-3 결과 보고 — B: 예약 상세 직원 메모 맥락 · 특이사항 원천 (Delivery #362)

## 상태: done (HEAD `34da6cb4` 위 · 커밋 안 함 · 템플릿/static/styles/routers(api 제외) 안 건드림)

## 수행
**1. `staff_memo`(계약 그대로)**
- `services/customers.py` — `memo_values(session, hospital, customer)` 추가(`customer` · `memo_token` · `memos` · `staff_names`). `memo_context` 는 권한·고객 확인 뒤 이것을 부름(고객 차트 값 동일).
- `services/reservation_detail.py` `detail_view` 반환에 **최상위 키 `staff_memo`**(`detail` 옆) = `memo_values(..., customer)`. 웹 라우트는 `**values` 로 넘기므로 템플릿 변수 `staff_memo`. 앱 JSON(`ReservationDetailResponse.from_internal`)은 `detail` 만 읽어 응답 모양 불변.
- 쿼리 +2(메모 목록 1 · 직원 이름 1 — 고객 차트와 같은 함수) · 행 수와 무관(N+1 없음). 고객은 이미 읽은 행 재사용.

**2. 특이사항 원천 (A + A2 + B)**
- A: `emr/kos/mapper_kos_keys.py` `customer_row` 에 `extra.put("customer_notes", "memo", text)`(빈 값 → None · 목록에 키 없으면 안 건드림 · 단건 full 은 비움 — 기존 규칙).
- A2: `services/emr_kos_keys.py` — `run_hospital` 의 고객 단계를 `apply_today_customers` 로 묶음: ① 지금 목록 장(`apply_customer_pages` · 상한 그대로 · 받은 고객 id 를 `seen` 에 모음) → ② `today_schedule_customers`(오늘 병원 현지 0~24시 · 지운 방문 뺌 · 예약 포함 방문의 고객 외부 id) 중 `seen` 에 없는 고객만 `adapter.fetch_ext_customer`(`get-visitor` 단건) → 같은 `apply_kos_keys`. 고객별 실패(`EmrError` · `TimeoutError`)는 셈만 · 다음 고객. 새 고정 한도 없음. 결과 `customers.details = {read, failed}`. 내일 이후 · 지난 날 범위 밖.
- B: 일정 동기화가 `customer_notes` 를 안 씀 — `scripts/devtools/sync_contracts.py` CUSTOMER 칸에서 빼고 `--write` 로 `dtos/sync_rows.py` · `emr/sync_tables.py` 재생성 · `sync_schedule_customers._customer_values` 에서 뺌 · `NormalizedCustomerData.customer_notes` 필드와 `emr/kos/mapper.py` 의 `memo` 읽기 제거(일정 응답이 주는 칸만이라는 docstring 과 맞춤). → **처음 만들 때도** 일정 사본을 안 씀(NULL 로 생성 · 1시간 회차/단건이 채움).
- 확인: 파트너 가드(`sync_partner_guards`) — `customer_notes` 는 DAY 고객 수정 칸이 아니라 무관(가드는 `apply_kos_keys.update_rows` 에서 그대로 적용). 백필: `--stage kos_keys` 는 같은 `apply_customer_pages` → memo 반영(SPEC 의 「배포 뒤 수동 백필」 경로) · `--stage schedules` 는 더는 안 씀. **ext 단건(`ext_sync._save_customer`)**: insert/upsert 칸에 notes 없음 · 뒤의 `apply_kos_keys(found.extra)` 가 이제 `get-visitor.memo` → `customer_notes` 를 씀(같은 원천 · W2 확인 결과 = 「쓴다」).
- `get-visitors` 목록 `memo`: 레포 고정본엔 없음. 사용자 레포 밖 HAR `kknaks_profile/reference/2026-12-02-kos-har/고객상세.har` 에서 `visitor/v2/queries/get-visitors` 항목 = `memo`(str) · `migratedMemo` 둘 다 있음 확인. **실물(dev) 미확인** — 코디 확인 필요.

**3. 시험**
- 새 `tests/day/board/test_reservation_detail_staff_memo.py`(infra 1) — 앱 상세 경로(템플릿 안 그림)로 `staff_memo` 키 4개 · 고객 id · 중요 먼저 정렬 · `memo_values` 와 같은 값.
- 새 `tests/day/emr/test_customer_notes_source.py`(9) — A 매퍼 3 · 일정 매퍼가 notes 안 실음 · B 처음 생성 시 사본 안 씀 · **fix-1 꼴**(고객 상세 값 · 일정 사본 "") → 들어오고 다음 일정 회차가 안 덮음 · A2 목록 장에 없는 오늘 일정 고객만 상세 읽음(중복 없음) · 한 명 실패해도 나머지 반영 · 오늘 밖 고객 안 읽음.
- 고친 시험: `test_kos_mapper.py`(일정 고객에 notes 없음) · `test_sync_same_value_writes.py`(같은 값 시험의 칸을 `name` 으로) · `test_outbox_reservation_rules.py` · `test_kos_calls_races.py`(위치 인자 하나 줄임).

**4. 정형 검증(2b 절차 재실행)** — `mapper_kos_keys.py` 가 storage AST 에 묶여 드리프트. AST 차이 = `customer_row` 에 문장 하나(고객 칸 · 시술/차트 행 아님) → 「의미에 영향 없음」. repo `digest` 로 storage hash 갱신 → proof(accepted) · formal(accepted · DB bridge) → sync 후보 검토 후 반영: `source_commit` 7d00fdd5 → **34da6cb4** · overlay = `mapper_kos_keys.py` 하나. 증거 `.local/verification/fix1-3b/`.

## 검증
- 바꾼/새 시험 7파일 → **76 passed**
- `./scripts/test.sh -q backend/tests/day/emr` → **690 passed**
- `backend/tests/devtools` → **245 passed** · `backend/tests/architecture`(pure) → **395 passed**
- ruff check · format(16파일) 통과 · mypy strict 1031 파일 0 issue

## 계약 대조
- 007 고침 24 ①: `staff_memo` = `memo_context` 와 같은 값·꼴 — 같음 · ③ 특이사항 줄 템플릿 그대로 · 원천만 — 같음.
- 000 ㉓(+고침 1): 원천 = 고객 상세 `memo` · 1시간 회차 = 오늘 방문(장) + 오늘 일정 고객 상세 · 일정 동기화 안 씀 · 화면 열 때 재조회 없음 — 같음. ext 단건 = 씀(구현 확인).

## 코디가 볼 것
- **frontend 와 키 이름**: 템플릿 변수 `staff_memo.customer` · `.memo_token` · `.memos` · `.staff_names`(최상위 · `detail` 안 아님).
- 배포 뒤 지난 고객 = 수동 백필 `--stage kos_keys` 한 번(SPEC). 일정 동기화가 더는 notes 를 안 쓰므로, 기존에 일정 사본으로 채워진 4명 값은 그대로 남고 다음 회차/백필에서 고객 상세 값으로 맞춰진다.
- dev 실물: `get-visitors` 목록 `memo` 실림 · 1시간 회차 `details.read` 수치.
- 정형 검증 overlay 가 미커밋 `mapper_kos_keys.py` 를 가리킴 — 커밋 전 이 파일 다시 고치면 재실행.
- 작업트리에 frontend 의 routers/templates/static 변경이 같이 있음(내 것 아님).
