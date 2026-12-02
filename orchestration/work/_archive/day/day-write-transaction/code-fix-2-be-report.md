# code 고침 2 — backend 리포트 (코드 검수 1 FAIL F1 ~ F7 · WARN W1 ~ W17)

근거 `review-code-1-report.md` 「고칠 방향」 + 코디 결정. 같은 워크트리 · 커밋 · push · PR 없음. 경로 =
`backend/` 기준.

## 요약

FAIL 7 · WARN 15(W1 ~ W12 · W14 · W15 · W17) 고침 · W16 코드로 맞춤 · W13 범위 밖(A6 과 같게). 고치는 중
실결함 1(여권 신분 확인 stage 가 반영 안 되던 것 — 아래 W6 항)을 찾아 같이 고쳤다. verify-day-chart 가 묶은
함수 3개가 바뀌어 고침 1 과 같은 절차로 다시 돌렸다(updated · 약화 없음).

## FAIL

| # | 고친 곳 | 내용 | 테스트 |
|---|---|---|---|
| F1 | `day/services/board_events.py:207`(`failed_messages`) · `:248` `_handed_off` · `day/services/write_settle.py`(죽은 `handed_off` 제거 · 머리 주석) | `kos_failed` = 요청이 6초 기다리다 넘긴(`payload.handoff`) 조작만 — 같은 행 잠금(`FOR UPDATE`)으로 요청의 handoff 커밋 뒤에 읽음 · 막힌 직원 조작도 같은 조건 | `tests/day/board/test_board_sse.py` `test_6초_안에_끝난_실패는_응답만_SSE_kos_failed_없음`(+ 넘긴 실패는 한 번 그대로) · `emr/test_outbox_system_token.py`(handoff 표시) |
| F2 | `day/services/ext_writes.py:327` | 상태 조회가 받는 종류 = `ext_*`(조회 감사 `ext_view` 제외) + `charty.consultation_start` | `tests/day/test_ext_reads.py` 상담 시작 → `GET /writes/{writeId}` pending → confirmed |
| F3 | `day/services/consultation_checkout.py:132` `_current` · `_effective`(큐 행 없는 등록 중 = 데스크로) · `save_checkout` · `queue_registration` | 저장 상태가 등록 중이면 큐 행 결과로 판정 · 끝났으면(failed · 시간 초과) 저장도 고침(반영 대기 `needs_review` 는 저장 안 함) · 0038 이 옮긴 큐 행 없는 `queued/registering` = 데스크 대기 | `tests/day/test_consultation_checkout.py` `..._can_be_pressed_again_after_failure` · `..._stuck_registering_without_queue_row_goes_back_to_desk` |
| F4 | `day/services/passport_scan.py:404` | 보낼 것이 없으면(손 입력 · 바뀐 칸 없음 · 사진 없음) stage 를 만들지 않고 같은 transaction 에 신분 확인 행 바로(`_apply_now` 제거) | `tests/day/board/test_reservation_app_displays.py` `test_W6_손_입력_바뀐_칸_없음_사진_없음은_...` |
| F5 | `day/services/reservation_request_actions.py:348`(`_visit`) | [수정] · [취소] = 순서 키 잠금 + `has_open` → 409 `conflict` | `tests/day/board/test_reservation_request_actions_flow.py` `test_예약_요청_수정은_같은_예약_반영_대기면_409_conflict` |
| F6 | `day/emr/kos/client.py:238` `get_signed_bytes`(+ `KosClient.get_bytes`) · `day/emr/kos/photos.py:191` · `day/emr/kos/staff_client.py`(같은 함수) · `day/services/pen_chart_backfill.py:57` | 서명 주소 GET(인증 없음)은 writer 없이 시스템 클라이언트 HTTP(백필 = 1초 1회)로 · 백필 = KOS 읽기 → DB 읽기(닫음) → 저장소 올리기 → DB 쓰기 한 transaction(낮은 WARN 「백필 transaction」 같이) | `tests/day/emr/test_kos_photo_mapper.py` `test_쓰기_수단_없는_어댑터도_원본을_받는다_백필` · `tests/day/emr/test_backfill.py` `test_펜차트_템플릿_백필은_writer_없이_받고_다시_돌려도_같다`(한 장 실패 건너뜀 · 멱등) |
| F7 | `day/services/ext_sync.py:239` `_supplement_history`(상한 `HISTORY_DETAIL_MAX = 10`) | DAY 에 없는 지난 방문만 `get-schedule-detail` 로 보충 · 상한 밖 · 상세 실패 = 이번엔 만들지 않음(요약에서 지어낸 False · 빈 칸 사본 없음 · 다음 요청이 이어서) · DAY 에 있는 방문 = `partial` 그대로 · KOS 읽기 동안 DB 놓음. **OQ-Q42(보충 상한) = WORK 결정 10/요청** | `tests/day/test_ext_reads.py` `test_history_fills_only_new_visits_from_detail_and_never_guesses[True/False]` |

## WARN

| # | 고친 곳 | 내용 | 테스트 |
|---|---|---|---|
| W1 | `day/services/reservation_detail.py` · `day/queries/reservations.py` · `day/services/board_room_assign.py:200`(`_reflecting`) | 반영 대기 = `OPEN_STATUSES`(pending · sent · unknown) | `test_reservation_writes_flow.py` `test_W1_결과_모름_unknown_도_예약_상세_잠금과_보내는_중` |
| W2 | `day/services/board_transactions.py:74` `_lock_visit`(잠금 직후 `has_open` 기록) · `:88` `no_open_write` · KOS 쓰기 판 조작 13개(start · finish · undo_start · undo_finish · home · change_doctor · call · recall · accept · room_move · room_return · undo_home · quick_start) + 차트 저장 | 규칙 판정보다 먼저 409 `conflict`(DAY 전용 마취 · 호출 취소는 안 막음) | 지운 단언 되살림 — `test_board_api_transitions.py:227` `code == "conflict"` · `test_board_accept_autostart.py` · `test_board_room_api.py`(3곳) · `test_board_room_chain.py` · `notifications/test_kos_calls_autostart.py` |
| W3 · W6 | `day/emr/sync_tasks.py:117` `lock_visits`(순서 키 전부 → 방문 전부) · `_lock_visit` · `day/services/reservation_write_base.py:359`(`writable_visit` = 순서 키 → 방문 → `Visit` 행) · `day/services/write_confirm.py`(`_settle_in` 잠금 먼저) · `day/services/write_settle.py:63`(`apply_stages` = 방문 잠금 뒤 조작 행 잠금) · `day/emr/outbox_delivery.py:282` `_confirm_now` | **잠금 순서 하나**: 순서 키(`outbox:visit:`) → 방문(`board:`) → 큐 행 · DAY 행. 사진 · 여권 · 메모 · 수납 · ext = 순서 키(→ 필요하면 방문), 현황판 = `_lock_visit`(둘), 동기화 · 자동 조작 · 확인 반영 = `lock_visits`(둘) → 「방문을 쥔 채 순서 키를 기다림」 · 「큐 행을 쥔 채 방문을 기다림」 길이 없다(교착 근거) | `emr/test_outbox.py` `test_W6_잠금_순서는_순서_키_다음_방문_...`(실제 PostgreSQL advisory lock) · 판 · 예약 상세 · 연쇄 테스트 전체 |
| W4 | `day/services/pen_charts.py:393`(`_commit`) | 저장소에 쓴 뒤 순서 키 잠금 + `has_open` 재검사 → 409 `conflict` + 파일 지움 | (P3 경로 — 전체 스위트 · 재검사는 사진과 같은 꼴) |
| W5 | `day/services/pen_charts.py:346` · `day/services/visit_photos.py:283` | 파일 지우기 except = 커밋 전까지 · 큐 행 뒤(보내기 · 기다리기)엔 지우지 않음(실패한 쓰기 파일은 고침 1 의 worker 마무리가 지움) | `test_board_photos.py`(4xx 409 · 파일 없음 · 6초 뒤 실패 파일 지움) |
| W7 | `day/services/write_confirm.py:167` `_NoCommit` · `_shared_factory` · `:243` `_check_kind_and_settle` | 종류별 확인(사진 · 고객 · 메모 · 수납 · 공지)의 DAY 반영 + confirmed 전이 = 한 transaction(확인 안의 commit = flush · 잠금은 KOS 읽기 뒤 처음 열 때) | 사진 · 여권 · 메모 · 수납 · 공지 테스트 전체 |
| W8 | `day/emr/outbox_delivery.py:282` `_confirm_now` · `on_confirmed` 훅 · `day/services/emr_sync.py`(등록 · `report.settled` 커밋 뒤 알림 · 집계 `confirmed_now`) | 4xx 뒤 다시 읽기 confirmed · 상담 이미 넘어감 confirmed · 오래된 행 확인 = 그 transaction 에서 `apply_stages`(emr → services import 없이 훅) | 연쇄 · 상담 시작 · 시스템 토큰 테스트 |
| W9 | `day/emr/outbox_delivery.py:437` | 새 고객 · 새 예약 2xx 인데 새 id 없음 = `unknown`(마무리 · 180초 뒤 unknown_timeout) | `test_reservation_writes_flow.py` `test_W9_새_예약_2xx_인데_새_id_없으면_unknown` |
| W10 | `day/emr/outbox_rules.py:93` `decide_no_system_token` · `outbox_delivery.py` | 시스템 토큰 실패 = 다음 회차(pending · attempts 그대로) · 180초 넘으면 failed(`unknown_timeout`) — 새 error_kind 를 짓지 않고 계약의 「결과 없이 상한」 이름 사용(코디 확인 바람) | `emr/test_outbox_system_token.py` `test_시스템_토큰을_못_받으면_다음_회차_상한_뒤_unknown_timeout` |
| W11 | `day/services/reservation_care_writes.py:413` `_reception_ready` · `procedure_waiting` | [시술만 진행] = 잠그지 않고 검사 · 시술권 원문 KOS 읽기 → 그 뒤 `writable_visit`(잠금) · 다시 검사 · 쓰기 계획 | 예약 상세 · 시술 대기 테스트 |
| W12 | `day/services/emr_sync.py:493` `_run_outbox_passes` | 병원 잠금으로 건너뛴 kick = Redis 「다시 돌 것」 표시(60초) + 한 번 더 잡기 · 쥔 회차는 끝난 뒤 표시를 보고 이어서(최대 3회) | `emr/test_emr_sync_service.py` `test_W12_바쁜_회차면_다시_돌_표시_...` |
| W14 | `day/services/ext_writes.py:223`(`language`) | 연결 있는 병원 = ⑥ 연결 → ⑦ 반영 대기(409) → 같은 값 지름길 → ⑧ 토큰 순서 | `test_ext_writes.py` 반영 대기 중 같은 값 409 |
| W15 | `day/routers/api/ext_write_contract.py:69` `mark_writer_headers` · `:141` `install_openapi_patches` · `WRITE_RESPONSES`(`model=ExtErrorResponse`) · `write_responses()` · `day/routers/api/ext_pen_chart.py:37` `SIGNED_UPLOAD_DOC` · `day/routers/api/ext.py`(상담 시작 409 설명 · `payment-requests` 헤더 설명 되돌림 「연동처 직원 감사 식별자」) · `day/schemas/ext_checkout.py:142` | **생성 OpenAPI 를 직접 열어 확인**(`create_ext_app().openapi()`): 쓰기 6경로(언어 · 오더 메모 · 상담 메모 · 상담 시작 · P3 · P6) `X-Ext-Staff-Id` `required: true` · `format: uuid` · 400 · 404 · 409 = `ExtErrorResponse` 본문 · P3 `requestBody` `multipart/form-data`(`files[]` binary · `templateIds[]` uuid) · P3 400 `photo_type` · 404 `template_not_found` · 413 · P6 404 `signed_agreement_not_found` · 상담 시작 409 `visit_not_today` · `visit_stage_changed` · P1 · P4 502 없음 · checkout `status` 설명(외부 글에 KOS 라는 말 대신 「병원 시스템」 — SPEC 「외부는 KOS 를 모름」) · `scripts.devtools.contracts --write` 재생성 | 아키텍처 계약 테스트 · `test_ext_contract.py` |
| W16 | `day/services/ext_writes.py:138` `precheck` · `day/routers/api/ext_write_contract.py:114` `read_body` · `json_body_doc` · `ext.py` 3경로 · `ext_pen_chart.py` P3 | 라우터가 ② ~ ④(헤더 · 그 병원 직원 · 대상) 먼저 → 본문(⑤)을 직접 읽어 검증(틀리면 같은 400 `invalid_request` 처리기) · P3 파일(413)도 ② ~ ④ 뒤 · 문서 `requestBody` 는 같은 스키마 | ext 쓰기 · 계약 테스트 |
| W17 | `migrations/versions/20261201_0038_drop_partner_outbox.py:34` `_stop_on_pending_partner_writes` | upgrade 첫머리 — 반영 대기 ext 쓰기(`pending` · `sent`) · 등록 중 수납(`queued` · `registering`)이 있으면 멈춤 · offline 은 건너뜀 | `tests/migrations/test_alembic.py` `test_0038_은_반영_대기_partner_outbox_가_있으면_멈춘다`(+ 0031 테스트는 0037 까지만 왕복) |

### W13 — 범위 밖(코디 결정)

연결 없는 병원의 데스크 수납(`consultation_checkout._register` 「CRM 연결을 확인해 주세요」)은 지금 그대로.
**DAY 단독 운영 데스크 수납은 별도 SPEC**(A6 과 같음 — 연결 없는 병원 예약 상세도 미구현).

## 고치는 중 찾은 결함

- W6 로 `apply_stages` 가 stage 의 `visitId` 로 대상을 고르게 바꾸자, `visitId` 없는 stage(여권 스캔의
  `identity_check` 넣기만 — `write_stage.put_rows`)가 반영되지 않았다(테스트가 잡음) → 대상 =
  `coalesce(stage.visitId, event.visit_id)` · 둘 다 없는 조작도 반영(`day/services/write_settle.py:63`).

## verify-day-chart (결과 분류)

- 바뀐 묶인 함수: `board_transactions._lock_visit`(순서 키 잠금 · 반영 대기 기록) · `board_charts.save_chart_tab`
  (반영 대기 검사 = `no_open_write`) · `sync_tasks.lock_visits`(순서 키 먼저). 검토: 잠금은 더 강해졌고
  (같은 방문 키 + 앞에 순서 키) 반영 대기 검사는 여전히 잠금 안 · 이력 읽기 전 — 두 모델의 단계(Acquire →
  OpenFree/Busy → Read)와 같음 · 모델 변경 없음.
- **ChartSave.tla(TLA+ · 실제 PostgreSQL) = updated**: hash 갱신(`source-map.json` · 추상화 `Acquire` ·
  `OpenWrite` 글) → `verification_formal evaluate` accepted · DB bridge 실행 — 정상 8조합 TLC 통과 + 실제
  HTTP 1×200 · 나머지 409 · 잠금 제거 대조군 `NoStaleCommit` 위반 + 200 여러 개 · 상태도 재생성.
- **ChartGuard.lean = in sync**: 커널 확인 · 정상 propext 만 · 뒤집은 비교 3정리 실패.
- **ChartSaveStaged.tla = in sync**(모델 · 대조군 그대로 · 정상 4조합 다시 통과).
- 갱신 전 `source-map.before-fix2.json` · 로그 `formal-fix2.log` · `proof-fix2.log` · `statechart-fix2.log`.

## 검증

- 전체 한 번(`scripts/test.sh backend/tests` · 격리 PostgreSQL · Redis): **3544 통과 · 0 실패**(10분 34초).
  (앞 전체에서 1건 — `queries/reservations.py` 가 `emr` 을 import(조회 경계 규칙) → 반영 대기 상태 묶음을
  `enums.task.OPEN_OUTBOX_STATUSES` 로 옮겨 고친 뒤 다시 전체 = 위 수치.)
- 바꾼 · 새 테스트 파일별(각 1회): sse 11 · ext_reads 23 · ext_writes · consultation_checkout 6 ·
  reservation_app_displays 14 · reservation_request_actions_flow 8 · kos_photo_mapper 6 · backfill 5 ·
  reservation_writes_flow 30(room_assign_auto 포함) · outbox · emr_sync_service 23 · outbox_system_token ·
  migrations 80(함께) · board · notifications 608 · architecture 411 — 모두 통과.
- verify-day-chart: binding 테스트 15 통과 · formal · proof · 상태도 accepted.

- ruff check · ruff format --check 통과(814) · mypy `day` 내 변경 0(바탕 opencc stub 1건).
- 생성 OpenAPI 손으로 대조(위 W15) · contracts 재생성.

## 계약 준수

상태 · 오류 코드 이름 그대로(새 error_kind 없음 — W10 은 `unknown_timeout`) · 공개 KOS 쓰기 없음 · 새 화면
글자 없음 · OpenAPI 글 = SPEC 008 · 009 표(외부 글에 KOS 라는 말 없음) · 웹 라우터 · 템플릿 변경 없음.

## 미결 · 주의점

1. W10 시스템 토큰 상한 뒤 오류 종류 = `unknown_timeout`(새 이름 짓지 않음) — 코디 확인 바람.
2. OQ-Q42 이력 보충 상한 = 10/요청(WORK 결정 · 넘는 방문은 다음 요청에 이어서).
3. W13 · A6 = 별도 SPEC(DAY 단독 운영).
4. 검수 「그 밖 WARN(낮음) · NOTE」 중 공지 반영 중 편집 상태(fe) · 앱 여권 스캔(app) · P5 감사 기록 ·
   덮개 소실 테스트 · NOTE 항목은 이번 범위(F · W 표) 밖 — 백필 transaction 만 F6 와 같이 고침.
5. KOS 데모 OQ-W-11 · 자동 조작 실물 = 고침 1 대로 pending(시스템 기기 대기).
