# day-reservations-fix3 code 1 결과 보고 — backend

## 상태: done(코드 · 테스트 · KOS DEMO 실물 3건 O)

코드 기준 `d855df18`(branch `kknaksss/day-reservations-fix3`) · 커밋 · push 안 함. allowed_paths 밖(라우터(api 제외) · 템플릿 · static · styles · 웹 화면 테스트) 안 건드림.

## 수행 — 묶음별 바꾼 파일

### A 예약 등록 · 통역 데이터(#340)

| 파일 | 내용 |
|---|---|
| `migrations/versions/20261208_0045_interpreter_language.py`(새) | `0045_interpreter_language`(down = `0044`) — 표 `interpreter_language`(code varchar(16) PK · name · sort_order · created_at · updated_at — 지우기 칸 없음 SPEC 그대로) + 시드 en 영어 · ja 일본어 · zh 중국어 · yue 광둥어 · `customer.interpreter_language_code`(FK · NULL · 기존 행 NULL) · `visit.desired_procedure_note`(text · NULL) · downgrade |
| `models/customer.py` · `models/visit.py` · `models/__init__.py` | `InterpreterLanguage` 모델 · 두 칸. 동기화 칸 목록(`emr/sync_tables.py`)은 명시 목록이라 새 칸을 모름(변경 없음) |
| `services/interpreter_languages.py`(새) | `options()`(`[{code,name}]` sort_order 순) · `name_of()` · `known()` · `parse()`(빈 값 = None · 표 밖 = 400 field `interpreter_language`) |
| `services/reservation_book_attach.py`(새) | `discharge_at()`(그룹 그날 예약 시간 목록 안 `HH:MM` · 밖 = 400 field `discharge_at`) · `desired_procedure()`(한도 500 = OQ-D78 기본값 · 넘으면 400) · `payload()` · `attach()` — 예약 만들기 조작 기록(`event_log.payload` `desiredProcedure` · 새 고객 `interpreterLanguage` + `customerId`)을 `visit` · `customer` 사본이 생기면 붙이고 `procedureAttached` · `interpreterAttached` 표시(2일 창 · skip_locked) · failed = 사본이 안 생겨 안 붙음 |
| `services/reservation_book.py` | form `discharge_at` · `desired_procedure` · `interpreter_language` 검사 → W3 `discharge_at` · 기존 고객(RB-11 토큰 고객 포함) 통역 = 겹침 · 이중 제출 · 계획(queue_writes)까지 통과한 뒤 같은 트랜잭션에서 저장(400 · 409 = 저장 안 함) · KOS 고객 카드 `interpreter_language: None` |
| `dtos/emr_writes.py` · `emr/kos/writes.py` · `emr/outbox_rules.py` | `ReserveWriteData.discharge_at` · reserve 본문 최상위 `desiredDischargeDateTimeUtc`(`kos_time` = `예약등록.har` 꼴 `YYYY-MM-DDTHH:MM:SS.000Z`) · `write_open` reserve 만 `DISCHARGE` 허용(`update-reservation` 은 `BANNED_TOP` 그대로) · 확인 조건 `reservation.discharge` ↔ 다시 읽은 `desired_discharge_at`. writes.py = 700줄(한도 안) |
| `services/reservation_request_settle.py` | `settle()` 첫 줄에서 `book_attach.attach()`(확인 처리 세 길 공통 · 같은 트랜잭션) · 008 개정 ⑤ ② `_copy_values()` — 스레드 확정(생성 · 수정 · 취소 아님) 때 희망 시술 글 있으면 `visit.desired_procedure_note` · 코드가 표에 있으면 `customer.interpreter_language_code` · null · 빈 글 · 표 밖 = 그대로 · 메모 합치기 그대로 |
| `services/reservation_detail.py` | R1 `label` = `HH:MM` · 등록 창 `book`: `interpreter_languages` · `interpreter_language`(new = None · edit = 고객 값) · `discharge_at`(new None · edit = `HH:MM`) · `desired_procedure`(new "" · edit = 값) · 고객 카드 `interpreter_language` |
| `presentation/agency_text.py` | /agency 「지정 원장」 → 「지정원장」 |

### C 예약 상세(#342)

| 파일 | 내용 |
|---|---|
| `policies/reservation_detail.py` | D1 `consult_pick` = 접수 단계만(예약 단계 False) · D5 `Editable.customer_edit`(= `reservation.detail` edit ∧ 그 고객 개인정보 쓰기 반영 대기 아님 · 단계 · 날짜 무관) · `local_phone()` |
| `services/reservation_detail.py` | `detail.customer.interpreter_language` `{code,name}|None` · `reservation.desired_discharge_at`(KST `HH:MM`|None) · `reservation.desired_procedure_note` · `customer_pending()`(순서 키 `customer:{id}` 열린 행) · `customer_edit_view(session, current, visit_id, now, origin)` = detail 값 + `detail.customer_form{name, dial, phone, birth_date, gender, nationality, interpreter_language, dials, nationalities, interpreter_languages}` · 403 먼저 |
| `services/reservation_customer.py`(새) · `services/reservation_writes.py` | `reservation_writes.save_customer(session, current, visit_id, form, now) -> {write_status, write_id}` — 바뀐 칸만 · form 에 없는 키 = 그대로(내국인 name 안 보내도 됨) · 통역 = DAY 바로 · KOS 칸 = `visitor_personal` 한 행(`profile` name · 휴대폰 + `passport` birth_date · gender · nationality · 순서 키 `customer:{id}` · visit_id = 그 방문 → SSE 다시 그림) · 연결 없는 병원 = DAY 바로 confirmed · KOS 고객 id 없음 · 임시 고객 = `customer_profile.ProfileRejected("연결된 고객 정보를 확인할 수 없어요.", 409)` · 반영 대기 · 토큰 없음 = `require_ready`(409) · 검사 = 이름 한도 150 · `normalize_phone` · 국가번호 / 국적 목록(바꿀 때만) · 생년월일 꼴 · 성별 MALE/FEMALE → 400 |
| `services/questionnaire_reads.py` · `services/displays.py` | D6 `questionnaire.time` · 진행 줄 `openedClock` · `closedClock` = `YYYY.MM.DD HH:MM` |
| `schemas/reservation_detail.py` | 앱 JSON `customer.interpreterLanguage{code,name}|null` · `reservation.desiredDischargeAt` · `reservation.desiredProcedureNote`(둘 다 default null) · `questionnaire.time` 설명 |

### B 현황판(#341)

| 파일 | 내용 |
|---|---|
| `policies/reservations.py` | `closed_spans()`(운영 전 · 쉬는 시간 · 꺼진 요일 · 휴무 · 지난 날짜 운영 끝까지) · `past_spans()`(오늘 운영 시작 ~ `_slot_floor(now)` 에서 닫힘 뺀 칸 · 오늘 아니면 빈 목록) · `gray_spans()` = 둘 합침(에이전시 `agency_day.py` 전용 — 동작 그대로) · 열 `gray_spans` = 닫힘만 · `past_spans` 더함 |
| `dtos/reservation.py` · `presentation/reservations.py` · `schemas/reservations.py` | 웹 `columns[].past_spans[{start_min,end_min}]` · 앱 `columns[].pastSpans[{startMin,endMin}]`(default 빈 목록) · `time_gray_spans` 무변화 |

## 검증 — 명령과 수치

- `./scripts/test.sh -q`(격리 인프라 · 자체 PG/Redis) 바꾼 · 만든 테스트 10파일: **205 passed / 1 failed** → 실패 = 내 새 테스트의 인자 중복(TypeError) → 고침 → `test_reservation_fix3_flow.py` **8 passed**
- `test_reservation_fix3_detail.py`(새): **6 passed**
- 이웃 backend 테스트 12파일(문진 sync · 상세 fix10 · origin · 요청 actions · agency_day 2 · display_rules · reservation_queries · request_flow · api_contracts · writes_flow · book_unknown): **248 passed**(회귀 확인 1회)
- `tests/architecture`(pure): **394 passed / 1 failed** — 무관(frontend): `backend/tests/architecture/test_screen_copy.py` 701줄 > 700(frontend 가 고친 파일 · SIZE001). Taut check 진단도 이 하나뿐
- `ruff check` · `ruff format --check`(만진 파일) 통과 · `mypy`(프로젝트 전체) **962 files OK**

새 · 고친 테스트:
- `tests/migrations/test_interpreter_language_migration.py`(새 · infra) — up · 시드 4행 순서 · 기존 고객 NULL · FK 표 밖 거절 · down · up
- `tests/migrations/test_alembic.py` HEAD = `0045_interpreter_language` · `tests/day/test_column_snapshot.py` · `tests/day/test_models.py`(통역 표 = deleted_at 예외 — SPEC 「지우기 칸 없음」)
- `tests/day/emr/test_reservation_writes_plan.py` — W3 `desiredDischargeDateTimeUtc` · 「선택」 키 없음 · update 막힘
- `tests/day/emr/test_outbox_reservation_rules.py` — 확인 조건 discharge
- `tests/day/test_reservation_rules.py` — gray = 닫힘만 · past(11:15 · 11:40 · 쉬는 시간 겹침 · 행 없음 · 꺼짐 · 다른 날 · 지난 날) · 에이전시 합침 그대로 · 앱 `pastSpans` = 웹
- `tests/day/test_reservation_care_rules.py` — D1 · D5 플래그 · `local_phone`
- `tests/day/board/test_reservation_fix3_flow.py`(새 · infra) — 기존 고객 귀가희망시각 · 통역 저장 · 희망시술 payload · 409 = 통역 안 씀 · 사본 생기면 붙음 / 목록 밖 400 ×4 · 큐 · 통역 안 씀 / 새 고객 통역 = 사본 생길 때 / 고객 정보 수정 통역만 · 큐 한 행(profile + passport) · 반영 대기 409 / KOS 연결 없음 409 글자 · 400 · 연결 없는 병원 바로
- `tests/day/board/test_reservation_fix3_detail.py`(새 · infra) — 상세 통역 · 두 줄 · customer_edit · 문진 `2026.11.30 14:46` · 앱 JSON 같은 값 / 없음 = null / customer_edit_view 값 · 403 / 008 복사 3경우
- `tests/architecture/test_agency_screen_copy.py` — 「지정원장」

## 계약 대조

| 계약(지시서 §2 · contract-view) | 결과 |
|---|---|
| form `discharge_at` · `desired_procedure` · `interpreter_language` | 같음 |
| KOS W3 최상위 `desiredDischargeDateTimeUtc`(UTC ISO · reserve 만) | 같음 |
| DB `interpreter_language` · `customer.interpreter_language_code` · `visit.desired_procedure_note` · 시드 4 | 같음(migration 0045) |
| `book.interpreter_languages` · `interpreter_language` · `discharge_at` · `desired_procedure` · `customer.interpreter_language` · label `HH:MM` | 같음 |
| `detail.customer.interpreter_language` · `reservation.desired_discharge_at` · `desired_procedure_note` · `editable.customer_edit` | 같음 |
| `customer_edit_view(session, current, visit_id, now, origin)` · `customer_form{…}` | 같음 |
| `reservation_writes.save_customer(session, current, visit_id, form, now) -> outcome` | 같음 — outcome = `{write_status, write_id}` |
| 웹 `past_spans` · 앱 `pastSpans` · `gray_spans` 닫힘만 · `time_gray_spans` 그대로 | 같음 |
| 앱 `interpreterLanguage` · `questionnaire.time` `YYYY.MM.DD HH:MM` · `desiredDischargeAt` · `desiredProcedureNote` | 같음 |

## 실물(KOS DEMO) — 코디 허락 (A) · 2026-12-08 16:44 KST

- 스크립트 · 기록: `/private/tmp/day-fix3-be/`(`probe.py` · `verify_cancel.py` · `signin_check.py` · `log.md`). DAY 코드 그대로 — `KosWritePlanner.plan` · `write_open` · `KosAdapter.send`(writer = 내부 · 브라우저 UA) · `fetch_schedules` · `reservation_met` · `send_visitor_personal` · `customer_personal`. 새 HTTP 코드 없음(오류 키만 남기는 transport 하나).
- 확인: `check_demo_tenant` · `check_open_key_is_demo` 통과 뒤에만 씀 · 시험 고객 = fix2 be-probe 「남궁두나(시험)」(TW · id `6b0d233a`) · 새 고객 안 만듦.
- 계정: 로컬 `deploy/kos-demo.env`(DEMO 테넌트) 시스템 계정. 값은 적지 않음.

| # | 무엇 | 결과 |
|---|---|---|
| A(OQ-D85 ①) | 앞날(+2일) 11:00 · 30분 그룹 reserve + 최상위 `desiredDischargeDateTimeUtc`(14:00 KST) | **2xx** 0.08초 · `write_open` O · 일정 다시 읽기 확인 조건(시간 · 그룹 · 구역 · 담당자 · 메모 · 고객 · **discharge**) 일치 O · `desired_discharge_at` = 14:00 → 즉시 취소 2xx · 다시 읽기 `canceled` |
| A(OQ-D85 ② `BANNED_TOP` 이유) | 같은 칸을 reserve 에 실었을 때 KOS 가 받고 **저장함**(다시 읽기 일치) — 「200 주고 버림」(doctor 와 같은 이유) 아님. update-reservation 은 그대로 막음(실물 미시험) |
| B(OQ-R50) | 오늘 3시간 전 13:30(지금 16:44) reserve | **2xx** 0.15초 · 다시 읽기 일치 O → 즉시 취소 2xx · `canceled`. **KOS 는 오늘 지난 시각 예약을 받는다** |
| C(OQ-D85 ③) | `update-visitor-personal-information` 한 행 — `profile`(이름 · 연락처) + `passport`(생년월일 · 성별 · 국적) 한 번에 | **2xx** `{changed: true}` · `get-visitor` 다시 읽기 5칸 모두 일치 O → 원래 값으로 되돌림 2xx · 다시 읽기 일치 O(원래 값 복구) |

- 로그인: KOS 기기 한도(`SignInLimitExceeded` · `errorProperties [{key: user, reason: 10}]`)에 걸려 있었다 — 새 표시(`fix3-probe`)는 401. DAY 클라이언트 규칙(S-8)대로 표시 `local` 로 바꿔 「같은 표시 중 가장 오래된 하나」를 해제하고 들어갔다. **사용자 로컬 스택(표시 `local`)의 오래된 KOS 시스템 세션이 해제됐을 수 있다**(다음 호출 때 자동 재로그인). 끝에 이번 창(약 10분 · 표시 `local`) 로그인만 해제: 2 + 1 + 1건.
- DAY DB · 로컬 스택은 쓰지 않음(로컬 스택 e2e — 화면 · DB · outbox 행 증거 — 는 코디 e2e 몫).

## 사용자가 실물에서 만날 자리

- 예약 등록: 시간 목록 글자 `HH:MM` · 귀가희망시각 고르면 KOS 예약 상세에 귀가희망시각 · 통역 = 기존 고객이면 [예약 등록] 직후 바로 · 새 고객이면 KOS 고객 생성 확인 뒤 · 희망시술 = KOS 예약 확인 뒤 상세에 보임
- 상세: 외국인 「통역필요」 사라짐(통역 없으면 국적만) · 문진 「제출됨 · 2026.11.30 14:46」 · 예약 단계 바닥 상담사 · 관리실 없음 · [고객 정보 수정](반영 대기 중 잠김)
- 현황판: 오늘 지난 시간이 닫힘과 다른 면(`past_spans`) · 에이전시 시간 표 「닫힘」은 그대로
- 배포 순서: migration 0045 먼저 · 앱은 서버 먼저(새 칸 null · 빈 목록 기본값)

## 이슈 · 코디가 확인할 것

1. **frontend 라우터 몫**: `GET/PUT /reservations/visits/{visit_id}/customer[/edit]` — PUT 409(KOS 연결 없음)는 `ProfileRejected`(고객 차트 라우터처럼 잡아야 함) · 400 = `InvalidRequest` · `consult_pick` 이 예약 단계 False 가 됨(템플릿 `pick_open` 조건이 자동으로 따라감) · 알림 「지정원장 · {값}」(`routers/reservation_detail.py:112`)은 frontend 파일.
2. frontend `tests/architecture/test_screen_copy.py` 701줄 — 700 넘음(SIZE001 · 구조 테스트 1 실패).
3. 008 복사: [예약 생성] 확정 순간 방문 사본이 아직 없어 `thread.visit_id` 가 비면 희망시술 복사를 건너뜀(확정 처리 한 번뿐 — 드묾). 통역은 `customer_id` 로 복사됨.
4. 희망시술 한도 500(OQ-D78 기본값 · ext 와 같음) · 귀가희망시각 ≤ 예약 시작 검사 없음(OQ-D81) · 새 고객 통역 처음 값 = 불필요(OQ-D77).
5. 사본 붙이기(`attach`)는 조작 기록 2일 창만 다시 본다(unknown 이 2일 넘게 안 끝나면 희망시술 · 새 고객 통역이 안 붙음).
6. 원본 참고 코드(`origin/stg`) 가져온 것 없음.

## 고침 1 (코드 검수 1 — `code-fix-1-instructions.md` backend 절)

| 지적 | 고친 파일 | 내용 |
|---|---|---|
| F1 | `services/reservation_customer.py` | 비교 = 정규화한 값끼리 — 연락처 `normalize_phone` 양쪽(`+82` ↔ `82` · 앞 0) · 국적 · 성별 대문자 · 빈 값 = None · 이름 strip. 목록 검사(국가번호 · 국적 · 성별)는 **바뀐 값에만** → 지금 값이 목록 밖 · 비어 있어도 form 이 같은 값이면 패치 없음 |
| F2 보조 · W8 | `services/reservation_book.py` | 기존 고객(RB-11 포함) 통역 = form 에 `interpreter_language` 키가 있을 때만 저장(없으면 그대로) |
| W3 | `services/reservation_request_settle.py` · `services/reservation_book_attach.py` | 008 확정 순간 `visit` 사본이 없으면(스레드 visit 비어 있음) W3 쓰기 행의 방문 id 로 조작 기록에 `attachVisitId` · 희망시술 · (고객도 없으면) 통역을 담아 둠 → `attach()` 가 요청 조작 기록(`request_create` · `request_update`)도 보고 사본이 생기는 순간 붙임(통역 고객 = 그 방문 고객) |
| W6 | `tests/day/emr/test_sync_fix3_columns.py`(새) | 고객 · 방문 동기화 upsert 를 다시 돌려도 `interpreter_language_code` · `desired_procedure_note` 그대로 · 동기화 칸은 바뀜 |
| W1 | `policies/reservation_detail.py` · `services/reservation_detail.py` | `editable.customer_edit` = `reservation.detail` edit 만(반영 대기여도 True) · 잠김은 따로 **`detail.customer_pending` = `{write_id}` \| null**(`detail.pending` 과 같은 꼴 · 순서 키 `customer:{id}` 열린 행 · 같은 고객 다른 방문에도) — frontend 는 이 값이면 disabled. 저장 409 `conflict` 그대로 |
| W4 | — | 인덱스 이번엔 안 함(`event_log.payload` · `order_key` 조회 = 기존 꼴) |

시험(바꾼 · 새 것만 1회 · 격리 인프라):
- `test_reservation_fix3_flow.py`(F1 ① 화면 form 6칸 그대로 → 큐 0 · F1 ② `+82` · 국적 TH(목록 밖) · 성별/국적 null 각각 통역만 → 큐 0 · DAY 통역만 · F2/W8 키 없음 = 그대로 · W1 반영 대기 중 다른 방문 `customer_edit` True + `customer_pending`) · `test_reservation_fix3_detail.py`(W3 미룸 → 사본 생기면 붙음 · 008 복사 3경우 새 인자) · `test_sync_fix3_columns.py` · `test_reservation_care_rules.py` → **38 passed / 1 failed**(W3 시험이 스레드 고객 연결을 그대로 둬 통역 미룸 경로를 안 탐 → 시험에서 고객 연결 비움) → `test_reservation_fix3_detail.py` **7 passed**
- 이웃(요청 actions · request_flow · writes_flow · detail_fix10 · api_contracts): **204 passed**
- ruff · format 통과 · mypy 965 중 1 error = 무관(frontend 진행 중: `tests/architecture/test_agency_screen_copy.py:5` 가 `test_screen_copy.CUSTOMER_COPY` 를 import — frontend 가 `customer_copy.py` 로 나누는 중)

## 고침 2 (검수 2 — `review-code-2-report.md` N3 · N4)

| 지적 | 고친 파일 | 내용 |
|---|---|---|
| N3 | `services/reservation_detail.py` | `customer_form.dial` = 숫자만(KOS 원값 `+82` → `82` — 목록 값과 같은 꼴 · 「+82」 option 이 한 줄 더 생기지 않음). 목록 밖 국적의 이름표 글자는 frontend · 사람 확인 몫(안 건드림) |
| N4 | `services/reservation_customer.py` | 연락처 = **원값끼리 먼저**(`_same_phone` — 숫자만 · 국내 앞 0 꼴 포함 · 둘 다 비면 같음)이면 정규화 · 검사 없이 그대로 → 정규화가 안 되는 옛 번호 고객도 통역만 바꾸면 400 아님. 바뀐 번호만 `normalize_phone`(틀리면 400 그대로) |

시험(바꾼 두 파일만 1회): `test_reservation_fix3_detail.py`(N3 — `+82` 고객 수정 칸 `dial == "82"`) · `test_reservation_fix3_flow.py`(N4 — 번호 `123` 고객 통역만 → 큐 0 · DAY 통역만 · 번호를 틀린 값으로 바꾸면 400) → **22 passed**. ruff · mypy(바꾼 파일) 통과.

## 고침 3 (E1 ~ E5 · [예약 변경] 세 칸 · SNS — 계약 v2)

### 바꾼 파일 (backend/)
- `migrations/versions/20261208_0045_interpreter_language.py` — 0045 안에서 `customer.interpreter_language_code` 없앰 → **`visit.interpreter_language_code`**(FK `fk_visit_interpreter_language_code_interpreter_language` · NULL) · downgrade 짝.
- `models/visit.py`(통역 칸) · `models/customer.py`(통역 칸 뺌).
- `services/reservation_book.py` · `reservation_book_attach.py` — 등록 통역 = 조작 기록 `interpreterLanguage` → `visit` 사본이 생길 때 방문에 붙음(기존 · 새 · RB-11 같음) · 고객 통역 저장 · W4 「큐 트랜잭션 저장」 · `customerId` 키 없앰.
- `services/reservation_request_settle.py` — 008 확정 복사 = 그 방문 통역(값 있을 때만 · 방문 없으면 `deferred` → attach).
- `services/reservation_writes.py` `change_schedule` + `_three_fields` — 세 칸 키 없음 = 그대로(옮기기) · 빈 값 = 비움 · 등록과 같은 검사(400) · 통역 · 희망시술 = `commit_and_kick(visit_now=…)` 로 **같은 커밋에 바로**(되돌리는 savepoint 밖 — W4 `failed` 여도 남음 · stage 차이에 없음) · 귀가희망시각 바뀜/비움만 W4 키 · KOS 칸(일정 · 그룹 · 길이 · 지정원장 · 귀가) 하나도 안 바뀌면 **W4 큐 없음 · 바로 confirmed** · 조작 기록 `dayFields`.
- `services/reservation_write_base.py` `commit_and_kick(..., visit_now=)`.
- `dtos/emr_writes.py` `UpdateReservationWriteData.discharge_at` · `clear_discharge`.
- `emr/kos/writes.py` — W4 `desiredDischargeDateTimeUtc`(값 = `kos_time` · 비움 = `""` · 안 바꿈 = 키 없음) · `write_open` W4 = `kos_time` 꼴 또는 빈 글만(null 막음 — KOS 가 버림) · 확인 `discharge`(비움 = None). 700줄 맞추려고 W2 값 조건을 `emr/kos/visitor_guard.py`(새)로 옮김(동작 그대로).
- `emr/outbox_rules.py` — `discharge: None` = 다시 읽은 값 비어야.
- `services/reservation_customer.py` — 통역 빠짐 · **`sns_type` · `sns_id`** → `profile` `sns_type` · `sns_account_id`(KOS `snsInfo` · merge 가 계정 비면 뺌) · 계정만 + 종류 빈 = 400 `sns_type`(OQ-D87) · 목록 밖 400 · 한도 150 = 400 `sns_id` · 종류만 = SNS 없음 · 정규화 비교 그대로(바뀐 칸만).
- `policies/reservation_detail.py` — `SNS_TYPES`(결정 글자 「카카오톡 · 라인 · 인스타그램 · 왓츠앱 · 위챗 · 기타」) · `sns_text()`.
- `services/reservation_detail.py` — `detail.reservation.interpreter_language{code,name}|None`(고객 쪽 없앰) · `customer.sns` · `customer.contact` = 휴대폰만 · 동행 후보 `nationality` = `nation_name` · `customer_form`: 통역 빠짐 · `sns_type` · `sns_id` · `sns_types[{code,name}]` · edit_view 통역 처음 값 = 방문 값 · 고객 카드 `interpreter_language` 뺌(등록 처음 값 늘 빈).
- `services/questionnaire_reads.py` — `input_at(displays)`(그 방문 오늘 문진 요청 마지막이 `opened` → `opened_at` KST `YYYY.MM.DD HH:MM`) · `EMPTY`. 상세 = 열린 요청 있으면 문진 행 없어도 `questionnaire` 실음(그 밖 칸 None).
- `schemas/reservation_detail.py`(앱) — `reservation.interpreterLanguage` · `customer.sns` · `questionnaire.inputAt` · `submittedAt` · `time` · `expired` nullable · `funnel` 설명 「유입 경로」.

### 계약 v2 대조 (delivery-2-report 이름 표)
| 이름 | 구현 |
|---|---|
| `visit.interpreter_language_code` · `customer` 칸 없음 | O(0045) |
| 등록 form 세 칸 · 통역 처음 값 늘 빈 | O(`book.interpreter_language = None` · 고객 카드 키 없음) |
| 예약 변경 form 세 칸 · 키 없음 = 그대로 · 빈 = 비움 | O |
| KOS W4 최상위 `desiredDischargeDateTimeUtc` · 안 바꿈 = 키 없음 | O(실물 ①②) |
| 고객 저장 form `sns_type` · `sns_id` · 통역 없음 · 계정만 = 400 | O |
| `visitor_personal` `profile.snsInfo` · 계정 비면 뺌 | O(실물 ④) |
| 앱 `reservation.interpreterLanguage` · `customer.sns` · `customer.contact` 휴대폰만 · `questionnaire.inputAt` | O |
| 웹 보기 값 | `detail.reservation.interpreter_language` · `detail.customer.sns` · **`detail.questionnaire.input_at`**(코디 알림 이름 그대로) · `customer_form.sns_type/sns_id/sns_types` |
| `candidates[].nationality` 한글 | O(표 밖 = 코드) |

### KOS DEMO 실물(완료 조건 · DEMO 지점 · 시험 고객 6b0d233a · 만든 예약 취소 · 원래 값 복구 · local 로그인 해제 1건) — `/private/tmp/day-fix3-be/probe_fix3.py` · `log-fix3.md`
- R0 reserve(귀가 14:00) 2xx · 다시 읽기 14:00.
- **① W4 + `desiredDischargeDateTimeUtc` 15:00(시각 11:30 으로)** → 2xx · 다시 읽기 귀가 15:00 · 시작 11:30 · **일치 O**.
- **② 키 없이 일정만 12:00** → 2xx · 귀가 15:00 **유지 O**.
- **③ 비우기 꼴**: `null` → 2xx 인데 **값 그대로(KOS 가 버림 · 비움 X)** · `""` → 2xx · 다시 읽기 None **비움 O** → 구현 = 빈 글 · `write_open` 은 null 막음.
- 예약 취소 2xx(829c14e6).
- **④ `profile` `snsInfo`** kakaotalk/fix3_probe → 2xx · 다시 읽기 일치 O → 원래 값(SNS 없음)으로 복구 → 2xx · 다시 읽기 None 일치 O.

### 시험(바꾼 · 새만 1회)
- 바꾼 · 새 8파일(0045 migration · column_snapshot · sync_fix3_columns · reservation_writes_plan · outbox_reservation_rules · fix3_flow · fix3_detail · **fix3_schedule(새)**): **175 passed / 2 failed** → 실패 = 새 시험 인자 중복(TypeError · 내 시험) → 고침 → `test_reservation_fix3_schedule.py` **7 passed**.
- 이웃 회귀 14파일(writes_flow · detail_fix10 · detail_origin · request_actions · book_unknown · chain_fix10 · app_displays · companions · request_flow · care_rules · request_writes_plan · kos_board_contract · models · alembic): **134 passed**.
- `uv run --directory . mypy`(워크트리 전체 strict): **0 error(967 파일)**. ruff(backend 내 파일) 통과.
- 남은 ruff E501 3줄 = `routers/reservation_detail.py:91 · :400` · `routers/reservation_customer.py:100` — frontend 가 고친 라우터 줄(내 층 아님 · 알림).

## 고침 4 (검수 3 — F1 · W1 · W2 · W3 · N2)

- **F1** `services/reservation_writes.py _three_fields` — form `discharge_at` 이 지금 `desired_discharge_at` 의 KST `HH:MM` 과 같으면 그룹 칸 검사 없이 그대로(목록 밖 KOS 값 14:15 도) · 같은 날 = 귀가 키 없음 · 예약일 바뀜 = 새 날짜의 같은 시각으로 W4 키. 다른 값만 등록과 같은 검사(400).
- **W1** 시험 2개(`test_reservation_fix3_schedule.py`): 같은 고객 겹침 409 `reservation_overlap` = 통역 · 희망시술 안 씀 / 보내기 가짜가 W4 를 `failed`(`kos_rejected`)로 닫음 → 응답 409 `kos_rejected` · 일정 · 귀가 = 그대로 · 통역 · 희망시술 = 남음(반쪽 상태 · SPEC 보충 3 W3 케이스).
- **W2** `services/reservation_customer.py _sns_patch` — form `(종류, 계정)` 이 지금 값과 같으면 검사 없이 `{}`(KOS 목록 밖 종류 = 사본 `(None, 계정)` + 화면 「선택」 + 계정 그대로 = 같음). 바뀔 때만 OQ-D87 · 목록 · 한도 400.
- **W3** `services/reservation_detail.py` — 유효한(기간 안) 제출 행이 있으면 `input_at = None`(웹 `detail.questionnaire.input_at` · 앱 `inputAt` 같은 서버 판정 · 「제출됨」이 이김).
- **N2** `change_schedule` — DAY 칸(`visit_now`)이 있으면 커밋 뒤(W4 결과와 무관 · `finally`) `board_events.reservation_changed(hospital, day)`(예약 현황 기존 신호) + `display_changed(hospital, visit)`(열린 상세 · 앱 상세 다시 받는 기존 신호). KOS 칸이 있는 저장은 확인 신호도 그대로.
- 시험(바꾼 3파일 1회): `test_reservation_fix3_schedule.py`(F1 같은 날 · 다음 날 2 · W1 겹침 · W1 failed) · `test_reservation_fix3_flow.py`(W2 — 목록 밖 종류 고객 생년월일만 → profile 없음 · passport 만) · `test_reservation_fix3_detail.py`(W3 — 열린 요청 + 유효 제출 행 = `inputAt` null) → **39 passed**.
- `uv run --directory . mypy`(워크트리 전체 strict): **0 error(967 파일)**. ruff `backend/day` · 바꾼 시험 통과.

## 고침 5 실물 (KOS DEMO · [상담 대기] + 남은 시술권 작업)

조건: DEMO 테넌트 · 공개 키 확인 O · 시험 고객 A 「남궁하나(시험)」(fix2 be-probe-1 · 묶음 `a8cb478a` · 새 고객 · 새 수납 없음) · 오늘 예약 2건 만들어 끝에 닫음 · local 로그인 해제. 스크립트 `/private/tmp/day-fix3-be/probe_fix5.py` · `probe_fix5_cleanup.py` · 로그 `log-fix5*.md`. 쓰기 = DAY `KosWritePlanner` 본문 그대로(`AddRoomAssign` · `ProcedureTasks`(= `procedure_task_bodies` · `pick_ticket_tasks`) · `AssignRoom` · `FlowStep` · `ConsultationCounselor create`).

시작 시술권: `f4efb3ac` IN_USE · `0901ae1d` USED(둘 다 이번 전부터 · 손대지 않음) · `ce276ae8` · `4f16eeaf` · `83a4cf4c` AVAILABLE.

### 순서 A (작업 먼저 — 지금 [시술 대기] W13 꼴) · 예약 20:00 `4860840e`
| 단계 | 결과 | 상세 다시 읽기 |
|---|---|---|
| A0 recept | 2xx | 작업 없음 · 단계 reception |
| A1 「방 배정」 add-flow-tasks(ETCETERA) | 2xx | #1 etc/not_started |
| A2 시술권 작업 add-flow-tasks | 2xx | #2 procedure/not_started · 회차 3/5 · **시술권 `ce276ae8` AVAILABLE → IN_USE(추가 즉시)** |
| A3 change-tasks-room [1,2] | 2xx | — |
| A4 change-flow-step CONSULTATION_WAITING | 2xx | 시술 작업이 있어도 받음 |
| A5 create-consultation | 2xx | #1 etc/ready 방O · #2 procedure/ready 방O · 단계 consultation_waiting |
| A6 → CONSULTATION · A7 → PROCEDURE_WAITING | 2xx · 2xx | **시술 작업 그대로 1개(#2 ready · 회차 3/5) — KOS 가 중복 추가 안 함 · 그 작업이 그대로 쓰임** · 시술권 IN_USE 그대로 |

### 순서 B (단계 · 상담 먼저 → 그 뒤 작업) · 예약 20:30 `6f8ce6fe`
| 단계 | 결과 | 상세 |
|---|---|---|
| B0 recept · B1 「방 배정」 · B2 CONSULTATION_WAITING · B3 create-consultation | 전부 2xx | #1 etc/not_started · consultation_waiting |
| B4 시술권 작업(상담 대기 **뒤**) | 2xx | #2 procedure/not_started 회차 4/5 · `4f16eeaf` IN_USE |
| B5 방 지정 [2] | 2xx | #2 procedure/ready 방O |

→ **두 순서 모두 KOS 가 받는다.** 작업 상태 = 추가 직후 `not_started` · 방 지정 뒤 `ready`. 회차 = 쓴 장 수 + 1 / 장 수(D48 그대로). 시술권 = 작업 추가 즉시 IN_USE.

### 정리 (확인)
- A: 시술 작업 CANCEL 2xx → 「방 배정」 완료 2xx → COMPLETED 2xx(#1 done · #2 canceled).
- B: 시술 작업 CANCEL 2xx · 그 뒤 **`consultation_waiting` 단계에서 「방 배정」 `change-tasks-complete` = 400 `{key: complete, reason: NotAvailable}`**(방을 지정해도 같음) · COMPLETED = 400 `{key: procedures, reason: NotAvailable}`(열린 작업 남음) → 「방 배정」 CANCEL 2xx → COMPLETED 2xx(#1 canceled · #2 canceled).
- 끝 시술권 = 시작과 같음(`ce276ae8` · `4f16eeaf` 다시 AVAILABLE — 작업 CANCEL 즉시).
- 남은 것: 두 예약 COMPLETED · 상담 기록 2건(KOS 에 지우는 경로 없음 — 닫힌 예약에 매달림). 로그인 해제 2건(표시 local 만).

### backend 제안 (planner 가 SPEC 에 고르기)
- **순서 = A**(지금 [상담 대기] 체인에 끼움): W8 「방 배정」 만들기 → (확인 · 상세에서 새 seq) **W13 ① 시술권 작업들** → (상세에서 새 시술 seq) **방 지정(같은 방)** → W10 단계 `CONSULTATION_WAITING` → W7a/W7b 상담. 지금 [시술 대기] 연쇄(`ProcedureTasksWriteData.then`)를 그대로 쓰고 `then` 만 [단계 상담 대기 · 상담]으로(「방 배정」 자동 완료 없음 — 지금 [상담 대기]와 같음 · 위 정리 근거로 상담 대기 단계에선 완료 불가).
- 「오늘」 체크 없음 = 지금 그대로(작업 안 넣음).
- 중복: KOS 는 단계가 넘어가도 작업을 다시 만들지 않는다(A7). DAY [시술 대기]는 접수 단계에서만 눌리므로 상담 대기 뒤엔 안 탐 — 같은 방문 다시 누름(일부 성공 뒤)은 지금 `chain_made` 꼴로 「이미 만든 시술권 작업」을 [상담 대기] 조작 기록에도 보게 넓힘.
- 실패(일부 성공): 시술권 작업 추가 4xx = 뒤(방 · 단계 · 상담) 막힘(연쇄) · 시술권은 IN_USE 가 아님(추가가 안 됐으므로) · 작업 추가 2xx 뒤 단계 4xx = 작업 · 시술권 IN_USE 남음 → 다시 누름은 남은 op 만(위 넓힘).
- **form 이름(frontend 에 알림) = `line_ids`(여러 개 · [시술 대기]와 같음)** — `POST …/consultation-waiting` 이 `counselor_id` · `room_id` + `line_ids` 를 받음 · 없으면 지금 그대로.

## 고침 5 (구현 — SPEC ff98d7fa 007 보충 4 · 순서 = 실물 A)

### 바꾼 파일 (backend/)
- `day/services/reservation_care_writes.py`
  - `consultation_waiting(session, current, visit_text, form, line_ids, now)` — 라우터(frontend 가 이미 `line_ids` 로 넘김)와 같은 꼴(= `procedure_waiting`).
  - `line_ids` 있으면: ① 잠그지 않고 검사 + KOS 시술권 원문 읽기(`_ticket_bodies` — [시술 대기]와 같은 줄 검사 · 400 `line_ids`) → ② 잠그고 다시 검사 → `_consult_tickets`.
  - 순서(실물 A): W8 「방 배정」 → (확인 · 방) W13 ① 시술권 작업들(`ProcedureTasksWriteData` · 본문 = `procedure_task_bodies` · D48 회차) → ④ 같은 방 → `then` = W10 `CONSULTATION_WAITING` → W7a/W7b 상담. 「방 배정」 자동 완료 · 오더 메모 · `PROCEDURE_WAITING` 없음.
  - `line_ids` 없음 = 지금 그대로(시술권 안 읽음).
  - 조작 기록 `payload.lines`.
- **중복 방지 · 일부 성공**: `queries/reservation_treatments.py` `chain_made` · `room_assign_made` 판정 조작 = `CHAIN_EVENTS`([시술 대기] + [상담 대기]).
  - 시술권 작업이 확인된 뒤 다시 누름([상담 대기] 또는 [시술 대기]) = 작업 다시 안 만들고 남은 op 만(상담 대기 = 단계 · 상담만 · KOS 원문도 안 읽음).
  - 「방 배정」만 확인 = 그 「방 배정」 방 지정 → 시술권 작업(새 「방 배정」 없음 · `resume_room_assign`).
  - DAY [시술 대기]는 상담 대기 뒤 409 그대로 · KOS 는 단계가 넘어가도 작업 재추가 없음(실물 A7).
- **OQ-D88** `discharge`: 상담 대기 · 상담 진행이라도 안 끝난 시술 작업이 있으면 W12 ① 취소 = 안 끝난 작업 전부(「방 배정」 + 시술). 없으면 지금처럼 「방 배정」만.
- 700줄 맞추려고 「오늘」 ✓ 줄 검사 · W13 ① 재료 읽기를 `day/services/reservation_ticket_lines.py`(새)로 옮김(`stage` · `today_only` · `reception_ready` · `ticket_lines` · `picked_lines` · `ticket_bodies` — [시술 대기] · [상담 대기] 같이 씀 · 동작 그대로).
- 시험 고침:
  - `tests/day/board/test_first_room_move.py`: 새 인자 `[]`.
  - `test_reservation_chain_fix10.py`: 「다른 조작」 = 접수로(상담 대기는 이제 셈 — 보충 4).
- Rule 14 스냅샷 · 관리실 바꾸기(W11) = 손대지 않음(작업이 생기면 기존 스냅샷 · 이동 경로 그대로).

### form 이름
`POST /reservations/visits/{visit_id}/consultation-waiting` = `counselor_id` · `room_id` · `line_ids`(여러 개 · [시술 대기]와 같음 · 없으면 지금 그대로) — 라우터 `_form(…, many="line_ids")` 이미 frontend 반영 확인.

### 시험
- 새 `tests/day/board/test_reservation_fix3_care.py` 7건:
  - 체크 있음 → 「방 배정」 → 시술권 작업(회차 2/2 · `t-free`) → 단계 `CONSULTATION_WAITING` · 상담 연쇄.
  - 체크 없음 = 그대로 · KOS 안 읽음.
  - 고를 수 없는 줄 400 `line_ids` · 큐 없음.
  - 일부 성공(작업 확인) 뒤 다시 누름 = 작업 다시 안 만듦.
  - 「방 배정」만 확인 뒤 다시 누름 = 그 「방 배정」 다시 씀.
  - OQ-D88 시술 작업 있음/없음 2.
- 바꾼 · 이웃 시험 1회:
  - fix3_care · chain_fix10 · first_room_move · qa1_fixes **15 passed**.
  - 회귀 상세 화면 · fix2 화면 · inhouse 화면 · care_rules · writes_flow · `tests/architecture` **438 passed**.
- `uv run --directory . mypy`: **0 error(969 파일)** · ruff 통과.

## 고침 6 ([예약 변경] 유입 경로 · 예약 메모 — 브랜치 kknaksss/day-reservations-fix3-ci 위)

- form 이름(frontend 알림 완료) = 등록 창과 같은 **`funnel_id`** · **`memo`** — `PUT …/schedule`.
  - 키 없음(옮기기) = 그대로.
  - 유입 빈 값(「선택」) = 안 바꿈.
  - 메모 빈 값 = 비움.
  - 지금 값과 같으면 안 보냄.
  - 유입 목록 밖 = 400 `funnel_id`(등록과 같은 `funnel_ref`).
- `services/reservation_writes.py` `_memo_funnel` → W4(`UpdateReservationWriteData`) 에 바뀐 칸만. 메모 · 유입만 바뀌어도 W4(KOS 칸).
- `dtos/emr_writes.py` `set_memo`.
- `emr/kos/writes.py`: 메모 = `set_memo` 또는 N4 일 때 `reservationMemo`(빈 글 = 비움) · 유입 = `funnel` 있을 때 `funnel`(`_funnel_body` — category `FUNNEL` 그대로) · 확인 `memo` · `funnel`. N4(예약 요청 [예약 수정]) 동작 그대로.
- **KOS DEMO 실물**(DEMO 지점 · 시험 고객 B · 예약 만들고 취소 · local 로그인 해제 · `/private/tmp/day-fix3-be/probe_fix6.py` · `log-fix6.md`):

| 단계 | 결과 | 다시 읽기 |
|---|---|---|
| ① 메모 바꿈 | 2xx | 일치 O |
| ② 유입 A | 2xx | 일치 O · 메모 유지 O |
| ③ 유입 B | 2xx | 일치 O |
| ④ 키 없이 일정만 | 2xx | 메모 · 유입 유지 O |
| ⑤ 메모 빈 글 | 2xx | 비움 O |

  예약 = 취소 2xx(원래 값 복구 대신 만든 예약 정리).
- 시험(바꾼 2파일 1회):
  - `test_reservation_fix3_schedule.py` +5: 바뀐 칸 키 · 안 바뀐 칸/「선택」 키 없음 · 빈 메모 비움 · 메모만 W4 · 목록 밖 400.
  - `test_reservation_writes_plan.py` +1.
  - 결과 **35 passed**.
- `./scripts/check.sh --static`: 구조 · ruff · format · **mypy 0** · **taut audit/check 통과**.
  - frontend npm check 206 중 1 실패 = `scripts/frontend/tests/agency-form.test.mjs` 생년월일 콤보(/agency · 이번 변경 무관 · 8.8초 걸림) → 단독 다시 돌림 8/8 통과(부하 때 흔들림으로 보임).

## 고침 7 (be 몫 — F1 · F2 · F5 · F8 · F9 · F4 판단)

- **F8 [예약 변경] 예약 시간 빔** — 원인(file:line):
  - 창의 고른 값 = `group_id|start`(`templates/partials/reservations_book.html:121`).
  - `edit_view` 가 열 = `visit.reservation_group_id` 만 썼다(`services/reservation_detail.py` edit_view `"group_id"`). 이 칸은 방문 upsert(`emr/sync_tables.py` VISIT 칸)에 없고 KOS 키 회차(`mapper_kos_keys.py:296` `visit_extra`)만 채운다. 비면 값이 `None|HH:MM` 이 되어 어느 칸도 안 골라짐.
  - 지금 시각이 그 열 간격 목록 밖(간격 밖 시각 · 그 요일 시간표 꺼짐)이어도 골라질 칸이 없다.
  - R1(글자 = `HH:MM`)은 원인 아님 — `data-value` 는 `s.start` 그대로.
  - 고침: 열 = 방문 칸 → 없으면 첫 예약 자원 열 · 그 열 목록에 지금 시각이 없으면 그 시각 한 줄을 넣음(귀가희망시각 「목록 밖 지금 값」 꼴).
  - 시험 3(정상 · 방문 열 없음 · 11:15) = 실제 창 HTML 에서 `aria-selected="true"` + `start`.
- **F9 담당자 = [변경 저장] 누른 직원**(옮기기도 같음 · 코디 기본값):
  - `change_schedule` 이 지금 담당 ≠ 누른 직원이면 W4 최상위 `reservationAssignee {id, name}`(reserve 와 같은 꼴 · `staff_ref`) · 같으면 키 없음.
  - 누른 직원이 KOS 연결이 없으면 담당 그대로(변경 자체는 막지 않음).
  - `write_open`: `BANNED_TOP` = doctor · counselor 만 — `reservationAssignee` 는 막지 않음.
  - DAY 담당 = 확인 · 동기화가 KOS 값으로.
  - **KOS DEMO 실물**(`probe_fix7_f9.py` · `log-fix7-f9.md` · 예약 만들고 취소 · local 해제):
    - ① 담당 바꿈 + 시각 2xx · 다시 읽기 일치 O
    - ② 키 없이 일정만 2xx · 담당 유지 O
    - ③ 원래 담당으로 복구 2xx · 일치 O
  - form 칸 없음(서버가 세션 직원).
  - 시험 2(창 · 옮기기) + 기존 schedule 시험 방문 담당 = 누르는 직원으로 맞춤.
- **F2 진행 줄 → 각 줄 값**:
  - `detail.questionnaire_request` · `detail.scan_request` = 그 종류 오늘 마지막 띄우기 요청(`displays[]` 한 줄과 같은 꼴: `requestId · kind · status · deviceName · createdAt · openedAt · closedAt · expiresAt · qrUrl · openedClock · closedClock` · 취소 = None).
  - 앱 JSON `questionnaireRequest` · `scanRequest`(DisplayProgress | null).
  - 「입력 중」 `questionnaire.input_at` · `inputAt` 그대로.
  - 시험 1.
- **F5** `customer_form.sns_type` = 계정 있을 때만(없으면 None = 「선택」) · 보기 `customer.sns` 는 원래 계정 없으면 None(「미입력」). 시험 1.
- **F1** `POST …/doctor` 입구 없어짐(frontend 라우터) → 쓰는 곳 없는 `reservation_writes.set_doctor` 서비스 지움 · 화면 시험 monkeypatch 목록에서 뺌(`test_reservation_detail_screen.py:228`).
- **F4** = frontend 쪽(열 때 `phoneApply`)으로 둠 — 서버 값은 지금 `customer_form.phone`(숫자 · 국내 앞 0) 그대로.
- 시험(바꾼 4파일 1회): fix3_schedule · fix3_detail · writes_plan · detail_screen → **60 passed**.
- 검사:
  - mypy **0**(974) · ruff `backend/day` 통과 · **taut audit/check 0 진단**.
  - `check.sh --static` 은 ruff 에서 멈춤 — frontend 작업 중 시험 3줄:
    - `tests/day/web/test_reservation_book_screen.py:19` F401
    - `test_reservation_detail_screen.py:374` E501
    - `test_reservation_fix3_screen.py:195` E501
