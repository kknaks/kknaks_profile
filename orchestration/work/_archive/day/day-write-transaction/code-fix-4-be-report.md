# code 고침 4 — backend 리포트 (레드팀 1 높음 6 · 중간 · 낮음 · Taut 16 · 앱 쓰기 결과 조회)

근거 `redteam-1-report.md` · 코디 결정(앱 `GET /api/writes/{writeId}` · write_status.py 한 칸 · verify (2)).
같은 워크트리 · 커밋 · push · PR 없음. 경로 = `backend/` 기준.

## 높음 (전부)

| # | 고친 곳 | 내용 | 회귀 테스트(레드팀 재현 옮김) |
|---|---|---|---|
| H1 | `day/services/write_confirm.py:445`(`settle_unknown`) | 마무리가 `unknown` 과 함께 확인이 끊긴 `sent` 도 다시 읽는다. 회차는 병원 잠금으로 하나씩이라 보내기 뒤 확인과 겹치지 않는다 | `tests/day/emr/test_outbox_sent_settle.py`(rt1 → 2회차 읽기 · confirmed · 재전송 0) |
| H2 | `day/emr/outbox_rules.py:205` `norm_text` · `same_text` → 확인 비교 전부: 상담 메모 · 기록 메모(`services/memo_writes.py`) · 오더 · 예약 메모(`reservation_met`) · 차트 글(`MEMO_KEYS` · `memo_overtaken`) · 공지(`reservation_notice.notice_written`) | 줄바꿈 `\r\n` · `\r` → `\n` · 앞뒤 공백 · 끝 줄바꿈을 지우고, 빈 글은 None 으로 본다. 보낸 글 · 읽은 글 둘 다 같은 규칙으로 맞춘다 | `tests/day/emr/test_confirm_text_normalize.py`(rtB B1 · B1b · 3꼴) |
| H3 | `day/services/passport_scan.py:364` · `day/schemas/displays.py` | 반영 대기면 `identity` · `photo` = null(확정 값은 confirmed 때만) · `writeStatus` 그대로 · `writeId` 추가. 앱 화면은 mobile 몫 | `tests/day/board/test_passport_scan_pending.py::test_반영_대기면_신분_확인_사진_id_를_주지_않고_writeId` |
| H4 | `day/services/board_charts.py:296` · `day/dtos/board_actions.py` | 반영 대기 · unknown 이면 서비스 결과 `status = "pending"` · `chart_read` = 저장 전(확정된) 차트 · `write_status` · `event_id`. 「저장된 글」로 돌려주지 않는다. 웹 라우터(frontend)는 이미 본문 없는 200 | `tests/day/board/test_chart_save_pending.py[confirmed/failed]`(rtC chart) |
| H5 | `day/services/customer_personal.py:81` `seal_passport` · `opened_passport` · `open_body` · `day/emr/outbox_delivery.py:288` `on_body`(보내기 직전 풀기 훅) · `day/emr/outbox_persistence.py:295` `_drop_sealed`(confirmed · failed 전이 때 지움) · `day/emr/normalized_identity.py` `PASSPORT_SEALED` | 여권 칸(성명 · 번호 · 생년월일 …)을 `customer` 의 `EncryptedText` 와 같은 키(`encrypt_value`)로 봉해 `body` · `confirm` 에 둔다. 보낼 때 · 확인할 때만 풀고 끝나면 지운다. emr 은 암호를 모르므로 서비스가 훅을 등록한다. **전수 grep**: 큐에 실리는 그 밖 개인정보 = 새 고객 `create-visitor` 본문의 이름 · 전화 · 이메일 · 생년월일. `customer` 표에서도 평문 칸(암호화 칸 = 주민 · 외국인 · 여권번호만)이라 봉하지 않았다. 코디 판단 필요 시 같은 훅으로 넓힐 수 있다 | `test_passport_scan_pending.py::test_여권_칸은_큐에_봉한_글로_두고_보낼_때만_풀고_끝나면_지운다` · `::test_확인된_스캔의_신분_확인_행은_조작_id_를_가진다`(confirmed 뒤 봉한 칸 없음) |
| H6 | `day/services/write_settle.py:67`(`apply_stages(only=)`) · `day/services/write_confirm.py:315`(`_settle_in` = 잠근 방문만) · `day/emr/outbox_delivery.py`(`_confirm_now` 훅에 잠근 방문) · `day/services/emr_sync.py:350`(일정 회차 = 그 회차가 잠근 방문만) | 확인 반영은 이미 잠근 방문의 stage 만 반영하고 다른 방문 잠금을 더 잡지 않는다. 나머지는 회차 끝 `finish_round` 가 아무 잠금 없이 정렬 묶음으로 반영 | `tests/day/emr/test_settle_lock_scope.py`(rt2 꼴 → 교착 없음 · y 는 회차 끝에 반영) |

잠금 순서 표(고침 3)에 더함: **확인 반영 `_settle_in` · `_confirm_now` = 그 조작의 방문(K → V)만 · 다른 방문
없음** · **일정 회차의 stage 반영 = 그 회차 `lock_visits` 묶음만** · `finish_round` = 정렬 묶음 하나(앞 잠금
없음).

## 앱 쓰기 결과 조회(코디 추가)

- 경로: **`GET /api/writes/{writeId}`**(`day/routers/api/writes.py:21` · `day/public.py` 등록). 직원 세션
  (`current_session`), 그 병원 조작만. 다른 병원 · 모르는 id · uuid 아님은 404 `write_not_found`.
- 응답 = ext `GET /api/ext/writes/{writeId}` 와 같은 꼴 · 같은 서비스(`ext_writes.write_state(app=True)` ·
  `ExtWriteState.from_internal`):

```json
{"writeId": "<uuid>", "status": "pending | unknown | confirmed | failed",
 "error": null | {"code": "kos_rejected | staff_login_required | blocked | unsupported | unknown_timeout", "message": "<code>"}}
```

- 앱 쓰기 응답의 `writeId`(조작 id · 바꾼 것 없으면 칸 없음):
  - 여권 스캔 `POST /api/visits/{v}/passport-scan`(`writeId` 늘 · 반영 중이면 `identity` · `photo` null)
  - 사진 올리기 · 삭제(`PhotoUploadResponse` · `PhotoActionResponse`)
  - 차트 저장 `POST /api/visits/{v}/chart`(`ChartTabSaveResponse`)
  - 판 조작 전부(`OkResponse` · `CallResponse` · `AcceptResponse` · `TaskActionResponse` · `QuickStartResponse`)
- 테스트: `tests/day/board/test_app_write_state.py`(pending → confirmed · failed + error · 다른 병원 · 모르는 id 404) · 기존 앱 응답 테스트(`write_body` 로 `writeId` 확인).

## 중간

| # | 고친 곳 | 내용 · 회귀 테스트 · 데모 |
|---|---|---|
| M1 | `day/emr/kos/consultation_body.py`(새 · `create_consultation_body`) ← `writes.plan_care`(상담사 지정) · `memo_writes.send_consultation_memo`(첫 상담 없음) | HAR `상담저장.har` #16 과 같다: 키 7개 · `doctorIds` · 시각 `…SSZ`. 상담사 · 의사 = 예약 지정(`services/memo_writes._visit_staff` · `reservation_care_writes` 의 `requested_doctor_id`). 테스트 `tests/day/emr/test_consultation_body.py`. **데모 실물 = 못 함**: 테스트 고객의 예약이 하나뿐이고 이미 상담이 있다(「상담 없는 예약」 없음). 새 예약을 만들어 시험하는 것은 범위 밖이라 하지 않았다 |
| M2 | `day/emr/kos/memo_writes.py:43` `_ids` | 읽은 상담에 `counselors` · `consultationDoctors` 칸이 없으면 보내지 않고 실패(빈 배열로 지우지 않음) · `test_consultation_body.py::test_읽은_상담에_상담사_의사_칸이_없으면_보내지_않는다` |
| M3 | `day/schemas/ext_visit.py`(빈 글 400 없앰 · 설명) · `memo_writes.send_consultation_memo`(상담 없음 + 빈 글 = 할 것 없음) | **데모(직원 테스트 계정 · 테스트 고객)**: `change-consultation-information` 에 빈 글 → 2xx · **KOS 가 비움** → SPEC OQ-W-9 대로 보낸다. 원래 글로 되돌림. 웹 고객 차트의 빈 글 막기(화면 글자)는 그대로 · `tests/day/test_redteam_fix4_pure.py::test_M3_…` |
| M4 | `day/dtos/visit_memos.py` `MEMO_DIGEST_KEY` · `services/memo_writes.py`(예약 메모 · 상담 메모에 `before` digest) · `customer_visit_memos.py`(읽어 둔 DAY 글) · `day/emr/kos/__init__.py:364` `_check_reservation_memo`(보내기 전 KOS 지금 예약 메모 · 키는 빼고 보냄) · `emr/kos/memo_writes.py`(상담 메모 첫 상담 글) | KOS 글이 읽어 둔 글과 다르면 `PartnerMemoConflict`(409) — 말없이 덮지 않음 · `tests/day/emr/test_memo_version_check.py` · `test_customer_visit_memos.py`(본문에 digest) |
| M5 | `day/web_errors.py:233` | `KosUnavailable` → 공용 토스트 조각(HTMX) · A6 범위 밖은 그대로 · `test_redteam_fix4_pure.py::test_M5_…` |
| M7 | `day/services/passport_scan.py:319` | 조작 id 를 먼저 정해 `identity_check.event_id` 가 그 id · `test_passport_scan_pending.py::test_확인된_스캔의_…` |
| M8 | `day/schemas/ext_visit.py:370` `_plain_text`(NUL 400) · 길이 상한(메모 5,000 · 언어 64) · `schemas/public_questionnaire.py` `_has_nul` | `test_redteam_fix4_pure.py::test_M8_…`(ext 3칸 · 공개 문진) |
| M9 | `day/services/pen_charts.py:575` `file_bytes` | 저장소 장애 = 503 `photo_disabled` · 파일 없음 = 그 경로 404(`template_not_found` · `signed_agreement_not_found`) · `test_redteam_fix4_pure.py::test_M9_…` |
| M10 | `day/services/pen_charts.py:375` `_replay` · `routers/api/ext_pen_chart.py`(`Idempotency-Key` 선택 헤더) | 같은 키 · 같은 본문 = 처음 결과(두 벌 없음) · 다른 본문 = 409 `idempotency_conflict` · 기록 payload `requestKey` · `digest` · `signedIds` |
| M11 | `routers/api/ext_pen_chart.py:215` · `pen_charts.signed_file` | P5 도 `ext_view` 조회 감사(P4 와 같게) |
| M12 | `day/services/consultation_checkout.py:387` | KOS 읽기 뒤 잠금 안에서 상태 다시 봄 — 다른 [등록]이 먼저 넣었거나 끝냈으면 다시 넣지 않고 덮지 않음 |
| M13 | `day/services/reservation_book.py:315` `_booking_open`(같은 클릭 서명 `bookKey` · 반영 대기면 409 `conflict`) · `write_confirm.py:151` `_find_created`(unknown 새 예약 → 그 고객 `get-schedule-summaries` 에서 보낸 시작 시각 일정이 하나면 `outbox.bind_created_id` 로 묶음 · 없거나 여럿 = 묶지 않음 → 상한 뒤 failed) | `tests/day/board/test_reservation_book_unknown.py`(이중 제출 409 · 하나 · 없음 · 둘) |
| M14 | `day/services/board_transactions.py:347` | 외부 id 없어(`no_external_id`) KOS 쓰기를 못 만들면 409 `reservation_not_linked` · DAY 만 반영 안 함. 시스템 조작의 정한 건너뜀(담당자 계정 없음 · 규칙 41 L3)은 그대로 · `test_board_api_calls.py` · `test_board_api_snapshot.py`(기대 바뀜 — 409) |

## 낮음

| # | 고친 곳 | 내용 |
|---|---|---|
| L1 | `emr/outbox_rules.py:41` `PENDING_LIMIT_SECONDS = 600` · `decide_stale` · `outbox_delivery.fail_stale` | 보내지 못한 pending 600초 → 보내지 않고 failed(`unknown_timeout`) · `test_outbox_rules.py` |
| L2 | — | **데모**: 개인정보 쓰기(언어) 앞뒤 `get-visitor` 전체 비교 → **다른 칸 바뀜 · 지워짐 없음**(되돌림 확인). 보내는 키를 넓히지 않음 |
| L3 | — | 이번 변경 밖(수납 `get-ticket-bundles` 빈 `{}`) — report 만 |
| L4 | `emr/kos/__init__.py:157` `_page` | `kos-client-uri` = 예약 화면 `reservation/schedule`(HAR 9개). UA 끝 표시는 이 클라이언트 로그인 해제(`KOS_CLIENT_TAG`)에 쓰여 그대로 |
| L5 | `emr/kos/memo_writes.py:67` `_created` | 첫 상담 = 만든 시각을 시각으로 비교 · `test_consultation_body.py` |
| L6 | `emr/outbox_rules.py:38` `TRANSIENT_STATUSES` | 408 · 429 = `unknown` · `test_outbox_rules.py::test_408_429_…` |
| L7 | `services/reservation_request_actions.py:477` | 접기 = `unknown` 도 가는 중 |
| L8 | `services/board_transactions.py:147`(`_world`) | 판에 없는 방문(다른 병원 포함) = 반영 대기 409 를 먼저 주지 않음(뒤 404) · 잠금은 잠깐 잡힘(남김) |
| L9 | `services/write_stage.py:363` | `add_changes` = `jsonb_set` 으로 `stage` 칸만 |
| L10 | — | mobile 몫 |
| L11 | `services/write_stage.py:337` `with_related` · `board_transactions._finish` · `write_stage.move_out` · `write_settle._open_or_failed` | stage 에 같은 조작의 다른 기록 id · 그 큐 행도 다 확인돼야 반영 · 하나라도 실패면 버림 |
| L12 | `schemas/ext.py`(없앤 경로 설명) · `emr/kos/__init__.py`(시스템 토큰 주석) · `routers/api/ext.py`(상담 시작 설명) · `routers/api/ext_pen_chart.py`(P3 400 · 404 설명) | 고객 차트 「메모를 저장했어요」(웹 `routers/customers.py`)는 frontend 몫 |

## Taut enforced 16 → 0

- EXC001: `WritePending` · `WriteFailed` · `StaffHeaderInvalid` 클래스를 없애고 기존 예외를 쓴다 — `day/errors.py:404`
  `write_pending()` = `BoardConflict(conflict, detail=…)` · `:410` `write_failed()` = `KosRejected(detail, code=…)`
  (`KosRejected.__init__` 에 `code` 칸) · `InvalidRequest`. 웹 처리기는 `BoardConflict` → `write_error_handler`
  (공지 · 사진 · 공용 그대로)로 응답 코드 · 글자가 같다. `ExtWriteError` 는 예외가 아니라 응답 모델이었다
  (이름 끝 Error) → `ExtWriteFailure` 로 이름만(본문 같음 · OpenAPI 구성 요소 이름만 바뀜 · contracts 재생성).
- SCHEMA003: 앱 응답 8곳 = `from_internal` 이 칸마다 옮김(`writeStatus` · `writeId` 는 값에 있을 때만) ·
  `ext_agreements` 두 응답 `from_internal` · `OrderResponse` → `schemas/responses.py`(700줄 상한).
- LOG001: `taut.toml` wrappers 에 `day.emr.kos.client.get_signed_bytes`(이번만 허락) + 그 함수가 오류 종류 ·
  바이트 수만 로그.
- **frontend 파일 · 코디 허락**: `day/routers/write_status.py:30` `visit_id: object` → `VisitId | None`(그 칸만 ·
  동작 변경 없음).

## verify-day-chart (결과 분류)

- 바뀐 묶인 함수: `board_charts.save_chart_tab`(H4 — 반영 대기면 확정 차트 · status pending) ·
  `board_transactions._world`(L8 플래그) · `_finish`(L11 관련 기록) · `routers/board.save_chart_tab`(frontend —
  반영 대기 본문 없는 200) · staged: `no_open_write`(`write_pending`) · `_settle_in` · `apply_stages` · `_confirm_now`
  (H6 범위). 검토: 잠금 · 기준 비교 · 커밋 순서는 그대로 — 모델 변경 없음. hash · 추상화 글(`OpenWrite`) 갱신.
- **ChartSave.tla 실제 DB 대조 = blocked**(코디 결정 (2)): 검증 시나리오 병원이 「연결 있음 + 방문 외부 id
  없음」이라 M14 로 차트 저장이 기준 비교 전에 409 `reservation_not_linked`(전엔 KOS 쓰기를 건너뛰고 DAY 만
  저장해 통과). 연결을 빼면 로그인이 syncable 연결을 요구해 403. 그래서 표기 = **TLC 모델 + Lean + staged TLC +
  PG 회귀**.
- Lean(ChartGuard) = in sync(커널 · 정상 propext 만 · 뒤집은 3정리 실패 · `proof-fix4.log`).
- ChartSaveStaged(staged 실행기) = in sync — accepted(정상 4 · 대조군 10 · `NoStaleCommit` 정확히).
- PG 회귀 `test_board_chart_conflicts.py`(반영 대기 409 · 확인 때 이력 · 확인 반영 잠금 대기) + 새 H4 테스트 통과.
- 상태도는 DB 대조 증거에서 만들므로 이번엔 만들지 않음.

## 검증

- **`scripts/check.sh` 전체(--pure 아님) 통과**: ruff · format · mypy(843 파일 strict · 0) · contracts · Taut
  audit · check(enforced 0) · frontend · 테스트 **3607 통과 · 0 실패**(9분 11초 · 증거
  `.local/checks/20261202-015050-62700`).
- 앞 전체 실행에서 고친 것: 구조 검사(id 칸 타입 · `kos/writes.py` 700줄 → `kos/consultation_body.py` 로
  나눔) · mypy(새 테스트 6) · 기존 `test_kos_memo_writes` 기대(M3 — 상담 없음 + 빈 글 = 만들지 않음 · 새 테스트
  하나 더) · `test_board_chart_api` A4 순서 흔들림(같은 transaction 에 다시 넣은 기록 · `created_at` 같음 →
  순서 대신 집합 비교 · 단언은 줄마다 한 행 그대로).
- 레드팀 재현 테스트 옮긴 것 전부 통과(위 표의 회귀 테스트).
- 데모: M3 · L2 실물(직원 테스트 계정 local · 테스트 고객 · 원래 값 되돌림 · 끝에 이 표시 로그인 해제 1) · M1 은
  상담 없는 테스트 예약이 없어 못 함.

## 계약 준수

응답 코드 · 오류 코드 이름 그대로. 새 이름 = 앱 `writeId` · `GET /api/writes/{writeId}`(코디 요청 · ext 와 같은
꼴) · P3 선택 헤더 `Idempotency-Key`(같은 이름 · 같은 뜻). 바뀐 동작은 레드팀 지적대로다: M3 빈 상담 메모 =
비우기 · M14 = 409 · H3 · H4 반영 대기 응답. 공개 KOS 쓰기 없음 · 새 화면 글자 없음 · 웹 라우터 · 템플릿은
`write_status.py` 한 칸(허락)뿐.

## 미결 · 주의점

1. **다음 고침: 하니스 (1)** — 검증 시나리오에 외부 id + 가짜 worker · DB 대조를 ChartSaveStaged 기준으로
   (코디 결정 · 고침 5 · tests/verification · scripts/devtools/verification_*.py 허락은 그때).
2. M1 데모 실물 못 함(상담 없는 테스트 예약 없음) — 본문은 HAR 대조 단위 테스트로만.
3. M14 로 다른 웹 검증 시나리오(verify-day-web · 연결 있음 + 외부 id 없음)의 KOS 쓰기 조작도 409 가 된다 —
   하니스 (1) 에서 같이 맞춘다.
4. H5 — 새 고객 큐 본문의 이름 · 전화 · 이메일은 봉하지 않음(고객 표도 평문) · 넓힐지 코디 판단.
5. L8 — 다른 병원 방문의 순서 키 · 방문 잠금은 404 전에 잠깐 잡힌다(정보 노출은 막음).
6. 레드팀 재현 테스트는 전부 레포로 옮겼다(rt1 H1 · rt2 H6 · rtB H2 · M8 · M9 · rtC H3 · H4 · H5 · M7). 기대는 「고친 뒤」로 뒤집었다.
