# code-1 backend 결과 보고 — Delivery #306 ~ #309 서버(A → D → C → B)

## 상태: done — 코드 · pure 검증 끝 · **infra 테스트 · 실물 KOS = pending**(Docker 데몬 무응답 · 아래 「미결」)

- 워크트리 `kknaksss/day-reservations-fix2`(base `origin/dev` `48f224c3`) · 커밋 · push · PR · migration 없음.
- 내 층 = `backend/` 중 routers(api 제외) · templates · static · styles **밖**. 웹 화면 · 화면 테스트(`tests/day/web/`) · `app/` 은 건드리지 않음.

## 수행 — 묶음별 바꾼 파일

### A 현황판(#306) — 30분 행
- `day/policies/reservation_layout.py` — `ROW_MINUTES = 30`(Rule 15 ⓐ ⓘ ⓙ · 개정 ⑰). 배치 · `lines` · ⓖ 두 조각 규칙은 그대로.
- `day/policies/reservations.py` — 오늘 회색(열 `gray_spans` · 시간 칸 `time_gray_spans` 두 곳) = **지금 든 30분 칸 시작**(`_slot_floor` · 11:40 → 11:30).
- `day/policies/agency_day.py` · `schemas/ext_agency.py` · `dtos/reservation.py` · `presentation/reservations.py` — 「1시간」 글자만 30분으로(계약 이름 · 칸 그대로). /agency 는 같은 `row_starts` 라 자동으로 30분 줄.
- 계약: `rows[] {start_min, end_min, lines}` · `cards[]` · `time_gray_spans` · `open_min` · /agency `rows[].startMin` — 이름 그대로 · 단위만 30분.

### D 문진 /q(#309)
- `GET /api/public/questionnaire` 에 **`dialOptions[{code, label}]`**(= 예약 등록 창 `DIALS` · 글자 `+82 대한민국` 같은 꼴) — `policies/questionnaire.dial_options` · `schemas/public_questionnaire.DialOption`.
- 미리 채움 `prefill.phone.countryCode` = KOS 값 숫자만 · 목록 밖(예 `65`) · 없음 = `""`(선택 안 됨 · 추정 안 함) — `prefill_dial`.
- `POST` — `phone.countryCode` · `phoneNumber` **숫자만**(`+82` → `82`) · 번호 있는데 국가번호 빈 값 = **400 `invalid_request` `field = phone.countryCode`**(본문 검사 단계 · DAY 행 0 · KOS 제출 0) — `routers/api/public_questionnaire.py`(`missing_field`).
- 메신저 답 `subText` — 서버는 답 객체를 그대로 저장 · KOS 로 넘김(바뀐 것 없음 · 테스트로 고정).
- ⑲ KOS 문진 읽기 대상 = **DAY 에 살아 있는 문진 행이 하나도 없는 고객만**(6개월 지남도 안 읽음) — `services/emr_questionnaire_sync.due_customers` · `emr/kos/identity.read_questionnaire` 독스트링 「첫 제출」 정정. 경로 = 내부 `…/legacy` 그대로(공개 경로 0).

### C 상세 표시(#308) — 웹 dict 키 = `code-1-contract-c-web.md` 그대로
- ⑥ **한 함수** `policies/questionnaire.risk_badges` — 질문 제목(한국어 원문 전체) 8개만 · 선택지형 = 고른 선택지 글자 · 예/아니오형 「예」 = `켈로이드 체질` · `지혈 장애` · `임신/수유` · 뺄 답 「아니오」 「없음」 + 앞 제외 글자 · 값만 · 중복 없음.
  - 예약 상세 `d.health` = `list[str]`(행 없음 = `None` 그대로) · 앱 JSON `health: list[str] | null`.
  - 고객 차트 `risks` = **`list[str]`**(같은 함수 · 같은 값 — 코디 답 11-30 「그대로 가라」 · 템플릿 2곳은 frontend). 옛 평평한 키는 읽지 않음 · `RISK_LABELS` 없앰.
- ⑦ 신분확인 = 그 고객 **마지막 `identity_check` 가 `confirmed`**(그날 창 없앰) — 판정 하나 `policies/reservation_detail.identity_confirmed` · `queries/reservation_treatments.identity_confirmed(session, customer_id)` → 상세 · [상담 대기] · [시술 대기] 400 `reception_missing` · [여권 스캔] · 고객 차트 `identity_badge` 가 같은 값. [여권 스캔] 「1년 안 재진 아님」 뺌(`editable(revisit_within_year)` 인자 없앰).
- ⑨ ⑰ 이전 방문 `previous_visits[]` — `reception_at`(`HH:MM` · 없으면 None) · `procedure_doctors`(살아 있는 작업 집도의 전부 · 작업 순 · 중복 없이 · 시스템 계정 뺌 · 시스템만 = `[]`) · `consult_doctor`(시스템 계정 뺌) · `skipped`(취소된 작업 이름) · `paid`(원내 현황 「수납」 = `visit_amounts().received` · 없으면 0) · `discharge_reason` · `treatments` 그대로. 앱 JSON `previousVisits[]` `receptionAt` · `procedureDoctors` · `skipped` · `paid` · `dischargeReason`(옛 `procedureDoctor` 칸 없앰 — 앱은 두 꼴 다 읽음). 묶음 조회 그대로(N+1 없음).
  - 고객 차트 원장 칸(`queries/customers.py` 집도의)도 시스템 계정 뺌.
- ⑮ ⑯ 시술 목록 — 그 방문에 시술 작업(취소 포함 · 「방 배정」 뺌)이 있으면 **그 방문 작업 스냅샷만**(`queries/reservation_treatments.snapshot_rows` → `policies/reservation_treatments.snapshot_lines` · 머리 = `option_title` · 다른 방문 · 지금 시술권 안 봄) · 작업 없는 방문만 지금 시술권(`treatment_lines`). [시술 대기] 서버 검사는 늘 `treatment_lines`(지금 시술권).
  - 회차 **`round{used, total, current}`**(옛 `rounds` 글자 없앰): 작업 없는 방문 = `{쓴, 전체, null}` · 살아 있는 작업 = `{null, total, current}` · 취소된 작업 = `{current − 1, total, null}` · 회차 없음 = `null`. 코디 확인(11-30): 웹 템플릿이 `used ?? current` 를 그려 취소 행 = `current − 1` 이 나옴 — 서버 그대로.

### B 쓰기 흐름(#307)
- ③ ① `last_error` = `HTTP {상태} {오류 이름}` + **`errorProperties[].key:reason` 만**(예 `HTTP 400 InvalidRequestException startDateTime:NotAvailable`) — `emr/kos/client._error_of`(모든 KOS 호출 공통) · `message` · `properties` · 원문은 안 남김 · 120자 상한 · `EmrError` 규약 주석 정정.
- ③ ② **409 `reservation_overlap`** — 같은 고객 ∧ 시간 겹침(부분 포함 · 맞닿음 아님) ∧ 열린 예약(취소 · 노쇼 뺌 · 귀가 넣음) · 그룹 무관 · DAY `visit` 사본만(KOS 0 · 쓰기 큐 0). 입구 = `POST /reservations`(기존 고객 · RB-11 토큰 = 그 고객) · `PUT …/schedule`(창 · 옮기기 · 자기 방문 뺌). 스레드 · ext 는 안 막음. `ErrorCode.RESERVATION_OVERLAP` · `errors.ReservationOverlap` · `queries/reservation_detail.overlapping_visit`.
- ⑧ ① 동시 op — 오더 메모를 [시술 대기] 체인 밖 **최상위 op**(방 배정 추가 뒤 seq · 같은 보내기 회차에 바로)로 · 표시 `expect.independent`(확인 조건 아님) · 메모 실패 = 그 op 만 failed · **뒤 op 안 막음**(`send_pending` 계속 · `_retry_or_fail` `blocks_later` 없음). 방 배정 추가 실패 = 지금처럼 뒤 op 막힘.
- ⑧ ③ 체인 자동 완료 — [시술 대기] 체인 `then` = 단계 `PROCEDURE_WAITING` + 표시 `{chain: room_assign.auto_complete, roomId}` → 시술 작업 2xx 확인 뒤 연쇄(`board_rooms.follow_room_assign`)가 그 자리에서 **그 체인이 지정한 방**의 열린 「방 배정」 완료(담당자 없으면 시스템 계정 → 완료)를 op 출처 `room_assign.auto_complete`(시스템 토큰)로 **단계 쓰기 뒤 seq** 에 쌓음 — 단계 2xx 뒤에만 나가고 단계가 실패하면 같이 막힘. 사본은 반영 중 DONE(규칙 41 회차가 겹쳐 쌓지 않음 · 체인 동안 반영 대기라 규칙 41 ③ 건너뜀) — `board_room_assign.chain_complete` · `chain_marker`.
- ⑧ ④ 일부만 성공 — [다시 시도] = 이미 failed 행만 다시(지금 동작 그대로 · 확인함) · [시술 대기] 다시 누름 = 그 방 「방 배정」 + 살아 있는 시술 작업이 이미 있으면 **작업을 다시 만들지 않고** 단계 → 체인 자동 완료 → 메모만 쌓음(KOS 읽기 없음) — `reservation_care_writes._remaining` · `queries/reservation_treatments.chain_made`.
- ⑧ ② 먼저 넘김 · `보내는 중…` — 서버는 지금 `detail.pending {write_id, action}` · SSE `write_confirmed` · `kos_failed` 그대로(화면 몫).
- ⑩ 시술권 다시 읽기 — 일정 회차가 사본 반영 **전 · 뒤** 오늘 방문의 귀가 · 취소된 작업을 비교해 새로 귀가 · 새로 취소된 방문의 고객(KOS id)을 골라(DAY 쓰기 큐 확인 · KOS 화면에서 한 것 둘 다) 오늘 구매 메시지 `rereads` 로 넘김 → 그 판매 회차 고객 단계가 시술권을 다시 읽음 · 같은 고객 · 같은 회차 한 번 — `queries/sale_rereads.py`(새) · `services/emr_sync.py`(`RunResult.rereads`) · `services/emr_sale_sync.py`(`sales_message(…, rereads)` · `run_sales(rereads=)`) · `tasks/emr.py`.
- ⑪ ⑱ = 화면 몫(서버 변경 없음).

## 검증 — 명령과 수치

- pure(내가 만들거나 고친 테스트 파일만 · 1회): `uv run pytest -q tests/day/test_reservation_layout.py tests/day/test_agency_day_rules.py tests/day/test_reservation_rules.py tests/day/test_health_badges.py tests/day/test_reservation_care_rules.py tests/day/test_reservation_detail_rules.py tests/day/test_sale_rereads.py tests/day/emr/test_kos_client.py tests/day/emr/test_outbox_rules.py` → **108 passed**.
- infra(격리 스택 `scripts/test.sh -q` · 임의 포트 PostgreSQL 16 · Redis 7 · 사용자 포트 · 프로세스 안 건드림 · 1회): agency_day_summary · agency_flow · board/test_public_questionnaire · board/test_kos_questionnaire_sync · board/test_customer_chart · board/test_reservation_detail_fix10(새) · board/test_reservation_writes_flow · emr/test_sale_sync_runs · board/test_reservation_chain_fix10(새) → **pending — 실행 못 함**: 로컬 Docker 데몬이 응답하지 않음(`docker compose up --wait` 120초 시간 초과 · `down` 도 120초 시간 초과 · `docker info` 도 멈춤). 컨테이너는 만들어지지 않은 것으로 보이나 Docker 가 살아나면 `docker compose -p day_test_e65f41a47eb0 ls` 로 남은 것 확인 필요. Docker 복구 뒤 위 9개 파일 한 번 돌려야 함(새 infra 테스트 2개 포함 — 아직 한 번도 안 돈 상태)
- ruff check · ruff format --check · mypy(strict) — 내가 만진 파일 전부(소스 38) 통과(mypy 의 `opencc` stub 경고 1건은 원래 있던 것 · 내 파일 아님). 활성 Python 파일 700줄 이하(최대 `reservation_care_writes.py` 687).
- architecture(pure · `PYTHONPATH=. pytest backend/tests/architecture`) — 내 것 0 실패. 남은 2건은 **frontend 파일**: ① `tests/day/web/test_reservation_detail_screen.py` 700줄 넘음 ② `test_screen_copy` 근거 없는 글자 `보내는 중`(reservations_detail.html) · `사용 중인 메신저 (복수 선택 가능)`(day.js) — 근거 표(VISIBLE · CUSTOMER_COPY)에 SPEC 근거와 함께 넣거나 줄여야 함.

## 계약 대조

| 계약(delivery-1 · instructions §2) | 결과 |
|---|---|
| A `rows[] {start_min, end_min, lines}` · `cards[]` · `time_gray_spans` · `open_min` · /agency `rows[].startMin` | 같음 · 단위 30분 |
| B 409 `reservation_overlap`(`POST /reservations` · `PUT …/schedule`) | 같음 |
| B `last_error` = `HTTP 400 InvalidRequestException startDateTime:NotAvailable` 꼴 | 같음 |
| B op 출처 `room_assign.auto_complete` · 동시 op = 오더 메모 · 방 배정 추가 | 같음(체인 자동 완료 = 단계 2xx ∧ 방 배정 추가 2xx 뒤) |
| C `round{used, total, current}`(살아 있는 작업 `used` null) | 같음 |
| C `previousVisits[].receptionAt` · `procedureDoctors[]` · `skipped[]` · `paid` · `dischargeReason` | 같음 · 웹 dict = contract-c-web 키 |
| C `health` = 뱃지 글자(값만) · `actions.passportScan` 고객 단위 | 같음 · 고객 차트 `risks` 도 `list[str]` |
| D `dialOptions[{code, label}]` · 400 `invalid_request` `phone.countryCode` · 답 `subText` | 같음 |

## 사용자가 실물에서 만날 자리

- 예약 현황 · 앱 표 · /agency 시간 표가 30분 줄로 두 배 길어짐 · 오늘 회색이 30분 단위(11:40 → 11:30).
- 같은 고객 겹치는 예약 등록 · 변경 = 409(토스트 글자 비움 — 아래 미결 ①).
- 쓰기 큐 실패 사유에 `startDateTime:NotAvailable` 같은 KOS 사유가 붙음(시술 현황 · 문진 · 사진 쓰기도).
- 이전 방문 카드 · 시술 목록 회차 · 건강 뱃지 · 신분 「O」 가 고객 단위로.
- [시술 대기] 뒤 「방 배정」이 다음 10초 회차가 아니라 체인에서 바로 완료 · 귀가 · 작업 취소 뒤 시술권이 같은 회차에 다시 읽힘.
- KOS 문진 읽기 호출 수 줄어듦(DAY 행 있는 고객 안 읽음).

## 미결 · 코디가 확인할 것

1. **`reservation_overlap` 토스트 글자 = 비움** — `routers/board_messages.py` `UNSET_MESSAGES` 에 `"reservation_overlap"` 을 더해야 공용 처리가 「글자 없음」으로 감(그 파일 = frontend 층 · 내가 안 건드림).
2. 고객 차트 템플릿 2곳(`customer_chart.html:47` · `customer_info.html:50`)이 `risks` 를 `list[str]` 로 그려야 함(코디 답대로 frontend).
3. **실물 KOS 데모 1회 = pending** — 사유: 이 변경이 기대는 KOS 동작(3-R1 · R2 · 4-R1 · 5-R2 · 8-R1 · 8-R2 · 10-R1)은 be-probe-1 에서 실물 확인됐고 새 경로는 없음. 새 코드 경로를 실물로 거치려면 로컬 스택 + 데모 지점 동기화가 필요한데(be-probe 스크립트 `/private/tmp/day-probe-fix2/` 도 없어짐) 그건 코디의 전체 e2e 몫으로 남김. e2e 때 볼 것: 겹침 409(KOS 호출 0) · `last_error` 꼴 · [시술 대기] 메모가 방 배정 추가와 같은 회차에 나감 · 단계 2xx 뒤 방 배정 DONE · 귀가 뒤 시술권 AVAILABLE · /q `+82` → `82` · 빈 국가번호 400.
4. ⑧ ④ [시술 대기] 다시 누름 판정 = 「그 방의 열린 방 배정 ∧ 살아 있는 시술 작업이 이미 있음」 — 이때 고른 「오늘」 줄은 다시 검사하지 않음(시술권이 이미 쓰였을 수 있어서). 다른 줄을 더 고른 경우는 이번 범위 밖.
5. ⑩ 「확인 즉시」 = 그 일정 회차가 발행하는 판매 회차(같은 10초 회차 안) — 별도 즉시 KOS 호출은 두지 않음.
6. `policies/questionnaire.health_lines` 는 쓰는 곳이 없어짐(KOS 읽기 mapper 테스트만 씀) — 지우지 않고 둠.
7. ext 상세(`services/ext_detail.py` health · 이전 방문 · 신분 · 회차)는 범위 밖이라 그대로.
