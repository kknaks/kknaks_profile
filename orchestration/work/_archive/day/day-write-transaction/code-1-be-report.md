# code 1 — backend 리포트 (Delivery #315 A · #316 B · #317 C)

워크트리 `day-write-transaction` · 브랜치 `kknaksss/day-write-transaction` · 바탕 dbd930fb · migration
head 0036 → **0039**. 커밋 · push · PR 없음(코디 몫). SoT = DAY-SPEC-000 §2.2 · 001 ⑱ · 002 ㉟ ·
003 ㉕ · 006 ⑱ · 007 고침 11 · 008 개정 ② · 009 · 이슈 #315 · #316 · #317.

## 요약 (한 줄)

쓰기 큐 하나(`external_outbox` · `order_key` · `kind` · `confirm` · `error_kind` · `unknown`)로 화면 ·
앱 · ext 쓰기를 모으고 DAY 값은 `confirmed` 때만(savepoint 차이 → `event_log.payload.stage` →
확인 때 다시 씀) · ext 202 + `GET /writes/{writeId}` · 펜차트 P1~P6 · 정형 검증(verify-day-chart)
갱신 + 그 검토에서 찾은 경합 결함 고침.

## 번들별 변경 파일

### A — 쓰기 원칙 · 쓰기 큐 (#315)

- migration `20261201_0037_outbox_write_transaction`(order_key 채움 · kind · confirm(expect 이름 바꿈) ·
  error_kind · visit_id nullable · `uq_external_outbox_order_key_seq` · enum `unknown` · downgrade 포함 —
  enum 되돌리기 때 부분 인덱스를 지웠다 다시 만듦)
- 모델 · 값: `models/task.py` · `enums/task.py`(OutboxStatus.UNKNOWN · WriteStatus · WriteErrorKind) ·
  `common/error_codes.py` · `errors.py`(WriteFailed · WritePending 409 conflict) · `common/config.py`
  (`write_wait_seconds=6` · `write_wait_poll_seconds`)
- emr: `outbox_persistence.py` · `outbox_rules.py` · `outbox_delivery.py` · `outbox_confirmation.py` ·
  `outbox.py` · `base.py` · `write_kinds.py`(신규 · 업체 무관 종류 이름) · `notice_writes.py`(신규) ·
  `kos/__init__.py`(KIND_SENDERS) · `kos/notices.py` · `kos/photos.py` · `kos/identity.py` ·
  `kos/memo_writes.py`(신규) · `kos/writes.py`(취소 = 내부 경로 · 공개 쓰기 없음) · `kos/ext_reads.py` ·
  `sync_tasks.py`(반영 대기 보호 없앰 — L-10 · L-11) · `sync_schedules.py` · `sync_partner_guards.py` ·
  `ext_commands.py` 삭제
- services: `write_stage.py` · `write_results.py` · `write_settle.py` · `write_confirm.py` ·
  `write_kinds.py` · `outbox_files.py`(신규) · `emr_sync.run_outbox` · `board_transactions.py`
  (`_lock_visit` 뒤 stage · `_finish`) · `board_charts.py` · `reservation_write_base.py` ·
  `reservation_writes.py` · `reservation_care_writes.py` · `reservation_book` · `reservation_confirm.py`
  (축소) · `reservation_notice.py` · `image_writes.py` · `visit_photo_kos.py` · `visit_photos.py` ·
  `visit_photo_import.py` · `id_photo_kos.py` · `passport_scan.py` · `customer_personal.py` ·
  `memo_writes.py` · `customer_visit_memos.py` · `queries/customers.py` · `queries/board.py`
- API · 스키마: `routers/api/board.py` · `board_photos.py`(kos-retry 없앰) · `displays.py`(id-photo
  kos-retry 없앰) · `schemas/responses.py` · `board_responses.py` · `board_charts.py` · `photos.py` ·
  `displays.py`(ScanKos = customer 만) · `dtos/*`(writeStatus) · `web_errors.py`(WriteFailed ·
  WritePending · KosRejected → 공지 · 사진 · 현황판 처리 · 사진 kos_rejected = C27) ·
  `routers/reservations.py`(코디 요청 — `saved.write_status`)
- 문서: `AGENTS.md:110` · `docs/development/backend-reliability.md:28`

### B — ext (#316)

- migration `0038_drop_partner_outbox`(`consultation_checkout` 신설 · 수납 계획 옮김 · `partner_outbox`
  삭제 · downgrade 복원)
- `models/ext.py`(ConsultationCheckout) · `identifiers.py` · `services/ext_writes.py`(Writer · 검사 순서
  §2.2.5 · write_state) · `ext_charty.py`(N-1 상담 시작 = 직원 토큰 · 202) · `consultation_checkout.py` ·
  `checkout_delivery.py`(큐 `checkout_tickets`) · `ext_reservations.py` · `ext_refresh.py` ·
  `tasks/ext_refresh.py` · `ext_agreements.py` · `ext_delivery.py` 삭제
- `routers/api/ext.py`(POST /reservations 없앰 · 쓰기 202 · `GET /writes/{writeId}`) ·
  `routers/api/ext_write_contract.py`(신규 — Writer 헤더 · 202 응답 · 오류 글) · `schemas/ext.py`
  (ExtWriteAccepted · ExtWriteError · ExtWriteState)

### C — 펜차트 (#317)

- migration `0039_pen_chart`(`agreement_category` · `agreement_template` · `signed_agreement` · 옛
  동의서 캐시 표 둘 삭제 · downgrade 빈 표 복원)
- `models/agreement.py` · `services/pen_charts.py`(P1~P6) · `pen_chart_backfill.py` · `emr_backfill.py` ·
  `runtime/backfill.py`(`--stage pen_chart`) · `adapters/storage/contracts.py`(`agreement` jpg|png) ·
  `routers/api/ext_pen_chart.py`(신규 — P1~P6 라우트를 ext.py 700줄 넘김 때문에 나눔) ·
  `schemas/ext_agreements.py`

### 정형 검증 (코디 허락 ② — `.agents/skills/verify-day-chart` 만)

- `specs/source-map.json`(검토한 함수 · 저장 AST hash · 추상화 Acquire · Commit · OpenWrite ·
  StagedCommit · `staged_model` · 제외 1줄 · source_state) · `specs/ChartSaveStaged.tla`(신규)

### 테스트

신규 `test_write_transaction_rules.py` · `emr/test_kos_memo_writes.py` · 다시 씀 `emr/test_outbox.py` ·
`emr/test_outbox_rules.py` · `test_ext_writes.py` · `board/test_board_photos.py` ·
`board/test_reservation_notice.py` · `test_reservation_confirm_loop.py`(write_confirm 박자) · 고침
(옛 재전송 · 토큰 대기 · kos-retry · expect 칸 · writeStatus 칸 · 반영 대기 kos_hold) 그 밖 다수 ·
`board/conftest.py`(kos_hold · KOS_WORKER = 진짜 worker 회차 · kos_accepts) · `photo_support.py` ·
`display_support.py`.

## 계약 준수

- 쓰기 결과 `pending` · `unknown` · `confirmed` · `failed` · 오류 `kos_rejected` ·
  `staff_login_required` · `blocked` · `unknown_timeout` · `unsupported` · 409 `conflict` · 409
  `reservation_not_linked` · 400 `staff_not_found` · 404 `write_not_found` ·
  `signed_agreement_not_found` · `template_not_found` — 이름 그대로.
- ext 쓰기 202 `{writeId, status}` · P3 `signedAgreementIds` 추가 · `X-Ext-Staff-Id` = DAY 직원 UUID ·
  SSE `write_settled {visitId, writeId, action, status}` = 6초 뒤 끝난 쓰기만 · `kos_failed` 유지.
- outbox 칸 `order_key` · `kind` · `confirm` · `error_kind` + enum `unknown`.
- 공개(open) KOS 쓰기 경로 없음(취소 = 내부 `schedule/reservation/v1/commands/cancel-reservation` ·
  `write_open` 이 내부 아닌 것은 전부 거절). 문진 공개 3 경로만 남음.
- 웹 계약(code-1-contract-web.md): 서비스 outcome `write_status` · 6초 안 실패 = 도메인 예외 ·
  retry 서비스 함수 제거 · 사진 kos_synced · kos_error 안 씀 — 그대로.

## 검증 결과 (수치)

- 전체(`scripts/test.sh backend/tests` · 격리 PostgreSQL · Redis): **3520 통과 · 13 실패**(10분 28초).
  그 뒤 1건(`test_role_structure` — `reservation_care_writes.py` 701줄)을 고쳐(`settle_queued` 를
  `reservation_write_base` 로) architecture 400 · web · room view 719 통과 → **남은 실패 12 = 아래
  「방 배정 연쇄」 묶음 하나**.
- 새로 쓰거나 다시 쓴 테스트(대표): write_transaction_rules 5 · kos_memo_writes 3 · test_outbox 12 ·
  outbox_rules · outbox_system_token 12 · test_ext_writes · reservation_notice 10 · board_photos 18 ·
  board_photo_import 13 · loop2 · loop3 18 · api_chart_photos 28 · reservation_app_displays 13 ·
  reservation_writes_flow 5 · chart_conflicts 11(새 회귀 2) · chart_acknowledgement · confirm_loop 6 ·
  board_sse 10 · outbox_kick 4 — 모두 통과.

- ruff check · ruff format --check: 통과(814 파일). mypy `day`: 내 변경 0건(남은 1건 =
  `policies/interpret/chinese.py` opencc stub — 바탕에도 있음).
- migration: 0036 → 0039 upgrade · downgrade 왕복(`tests/migrations/test_alembic.py` HEAD 0039) 통과.
- architecture: 400 통과(ext.py 700줄 → `ext_pen_chart.py` · `ext_write_contract.py` 로 나눔 ·
  writeStatus 투영 · worker 경계 · 계약 재생성 `scripts.devtools.contracts --write`).

### verify-day-chart (결과 분류)

- **ChartSave.tla(TLA+ · 실제 PostgreSQL)** = **updated**. 갱신 전 실행 = binding drift 로 거부
  (`models/task.py`) — 통과 아님. 검토: `_world` AST 는 원래 그대로(stage 시작은 `_lock_visit` 안 ·
  잠금 뒤) · 연결 없는 병원 = 옛 원자 commit 그대로(하니스 경로) · `load_world` = reflecting 에
  `unknown` 더함(이력 읽기 무관) · `_finish` · `save_chart_tab` · `models/task.py` = 연결 경로 추가.
  hash 갱신 뒤 `verification_formal evaluate` accepted · DB bridge 실행 — 8조합 정상 TLC 통과 + 실제
  HTTP 200 1개 · 나머지 409 · 이력 1(초기 이력 있으면 +1) · 잠금 제거 대조군 TLC `NoStaleCommit` 위반
  + 실제 200 여러 개 · 이력 여러 행. 상태도 재생성(`.local/verification/chart-statechart/index.html`).
- **ChartGuard.lean** = **in sync**(기준 ID 비교 그대로) — 정상 커널 확인 · 의존 공리 propext 만 ·
  뒤집은 비교 대조군 3정리 모두 실패.
- **ChartSaveStaged.tla(신규 · 연결 경로)** = **updated + bug(이번 변경 안에서 고침)**. TLC 만(하니스
  `scripts/devtools/verification_formal.py` 는 허용 경로 밖이라 실제 DB 대조 없음 · 하니스와 같은
  잠근 jar · Java 이미지). 정상 4조합(UseLock TRUE) 통과(AllRequestsFinish 포함) · UseLock FALSE
  4조합 위반 · **고친 전 코드 대조군 = `NoStaleCommit` 위반 반례**(편집자 2 · 3): A 저장(큐만 commit ·
  잠금 놓음) → B 잠금 · 반영 대기 확인 없이 이력 읽기 → worker 가 잠금 없이 A 이력 반영 → B 의
  `_finish` `has_open` = 거짓(A 는 이미 confirmed) → B 확인 때 낡은 기준의 이력. 각 단계가 고친 전
  코드에서 가능 → 제품 결함(이번 A 변경이 들임 · 미커밋). 고침: `write_settle.apply_stages` 가
  `lock_visits`(같은 방문 키) 뒤 반영 · `save_chart_tab` 이 잠금 직후 이력 읽기 전 `has_open` →
  409 `conflict`. 실제 DB 회귀 2개(`test_board_chart_conflicts` 반영 대기 409 · 확인 반영이 방문
  잠금을 기다림).
- 미포함 · 한계: 연결 경로의 실제 DB 대조 없음(위) · KOS 동기화가 반영 대기 중 KOS 이력 행을 먼저
  넣는 경우(L-10 없앰 — KOS 값이 이김)는 두 모델 밖 · 업체 실패 · unknown 은 모델 밖.
  `source_commit` 은 옮기지 않음(변경 미커밋 — `source_state` 에 dbd930fb 위 미커밋 변경을 검토했다고
  적음). 증거 `.local/verification/{chart-formal,chart-statechart,chart-proof,chart-staged-tlc,
  formal-maintenance}` · 갱신 전 `source-map.before.json` · `formal-before.log` · `proof-before.log`.

## 검토 · 테스트 중 찾아 고친 실결함 (이번 변경 안)

1. worker 잡기(pending → sent)가 `attempts` 를 DB 에 안 써서 2xx 뒤 확인 이동이 늘 `conflict` —
   **진짜 worker 경로에서 확인이 안 됨**. 잡을 때 attempts=1.
2. 공지 확인이 그 날 첫 공지를 봄 → 보낸 결과(KOS 공지 id)를 `confirm.sent` 에 실어 그 대상 확인.
3. 확인 반영이 방문 잠금 없이(위 반례) → `lock_visits`.
4. 반영 대기 중 KOS 쓰기 없는 차트 저장(시술 전 의사차트)이 이력 사이에 낌 → 저장 첫머리 409.
5. staged 조작의 줄마다 기록(`task.doctor_change`)이 savepoint 되돌리기로 사라짐 → 그 방문의 새
   `event_log` 행 전부 다시 넣음.
6. 예약 옮기기의 동행 빼기가 savepoint 안에서 commit(DAY 먼저 반영 · 이어 크래시) → `confirmed`
   뒤로(6초 넘으면 일정 회차 `prune`).
7. 새 예약 · 새 고객 묶기(`_bind_created`)가 옛 칸 `expect` 에 씀 → 크래시. `confirm`.
8. 예약 상세 쓰기 응답이 commit 뒤 만료된 `visit` 을 읽음(MissingGreenlet) → commit 전에 읽음(3곳).
9. 반영 대기 올리기의 사진(KOS 에는 있음 · DAY 행은 확인 전)을 가져오기가 새 `source=kos` 행으로
   들여 확인 뒤 두 행 → 반영 대기 행 id 이름은 건너뜀.
10. 시스템 계정 토큰을 못 받으면 자동 완료 행이 끝없이 pending(뒤 쓰기 막힘) → 그 회차에 failed.

## 데모 · 데모 OQ

- **KOS 데모 e2e(쓰기 종류마다 1회) · OQ-W-11 · OQ-W-15 · P8 — 하지 않음.** 이유: 테스트 정리 ·
  정형 검증 갱신 · 위 실결함 고침에 시간을 썼고 Docker 엔진 중단으로 한동안 막힘. 공유 시스템 계정
  (5기기) 로그인 · 해제가 따르는 실물 점검이라 코드가 아직 아래 미결(연쇄 테스트)을 안고 있는 지금
  돌리지 않았다. 스크립트 자리 `/private/tmp/day-write-tx-be/`. → 다음 단계 필요(코디 판단).

## 사용자가 실제로 만나는 곳

- KOS 연결 병원의 모든 화면 쓰기: 저장 뒤 최대 6초 기다림 · 그 안에 확인되면 지금처럼 · 아니면
  「반영 중」(writeStatus pending/unknown) · 끝나면 SSE `write_settled` 로 화면이 다시 읽음.
- 같은 예약 · 고객 · 공지 날짜에 반영 대기 쓰기가 있으면 다음 쓰기 409 `conflict` — 토스트 글자는
  OQ-W-5 미정이라 비어 있음(프론트 UNSET). 예: 동시 수락의 뒤 쪽이 `call_already_accepted` 대신
  `conflict` 를 받을 수 있음 · 자동 방배정 완료가 반영 대기인 동안 [귀가 대기] 409.
- 점유 이동 「방 배정 이름 없음」 거절(BoardConflict `conflict`)의 옛 공용 토스트 「요청이 올바르지
  않습니다」가 사라짐 — 프론트가 `conflict` 를 UNSET 으로 넣은 부수 효과(`routers/board_messages.py`
  · 프론트 몫).
- 사진: 「KOS 미반영」 · [다시 시도] 없음 · 실패 = 그 건 전부 · 한 번에 올린 여러 장은 확인 때 같은
  시각이라 목록 순서가 올린 순서가 아닐 수 있음(같은 촬영 시각이면 id 순).
- KOS 직원 토큰 만료 = 쓰기가 409 `staff_login_required`(옛 401 · 로그인 화면 이동 대신).
- 여권 스캔 응답 `kos` = `{customer}` 만(사진은 같은 큐 건).

## 미결 · 주의점

1. **방 배정 연쇄 테스트 12건 실패(남김)** — `emr/test_room_move_chain.py` 5 · `board/test_board_room_chain.py`
   3 · `notifications/test_kos_calls_races.py` 2 · `board/test_board_room_api.py` 2. 원인: 연쇄가 뒤 쓰기를
   보낸 뒤 `follow_sent` 로 끝나고 그 쓰기 확인은 공통 다시 읽기(`write_confirm._read_visit` →
   `fetch_ext_visit` = 예약 상세 전체)로 바뀌었는데, 테스트 가짜는 `fetch_visit_tasks` 만 있고 옛
   기대(연쇄 안 detail 확인 · `confirmed` · DAY 먼저 방 상태 · sent 상태)를 담고 있다. 가짜에 예약 상세를
   만들면 확인이 그 값을 DB 사본에 쓰므로(save_visit_snapshot) 판 상태 전체를 맞춘 가짜가 필요 —
   이번에 다 하지 못했다. 연쇄 제품 코드는 실물 · 이 테스트들로 확인되지 않은 상태다(주의).
2. **KOS 데모 e2e · OQ-W-11 · OQ-W-15 · P8 미실행**(위 「데모」).
3. 시스템 자동 조작(방배정 자동 완료 · kos_calls auto_start · follow_room_assign)은 아직 DAY 먼저
   바꾼다(쓰기 원칙 미적용) · 반영 대기인 동안 같은 방문 직원 쓰기는 409.
4. A6 — 연결 없는 병원의 예약 상세 쓰기 DAY 전용 길 미구현.
5. 6초 뒤 실패한 사진 · 펜차트 쓰기의 저장소 파일을 지우지 않음(6초 안 실패는 지움).
6. 여권 스캔 표시 요청은 6초 안 confirmed 일 때만 done.
7. OQ-Q42 이력 상세 보충 · 새 ext 오류 글(OQ-P6) = 코드 그대로(글 비움).
8. 반영 대기 중 KOS 동기화가 KOS 이력 행을 먼저 넣으면 확인 반영 때 같은 글의 DAY 행이 하나 더(중복
   글) — L-10 없앰의 결과 · 모델 밖.
9. `conflict` 토스트 글자 = 프론트 UNSET(OQ-W-5) — 점유 이동 「방 배정 이름 없음」의 옛 공용 글자도 사라짐.
10. 정형 검증: 연결 경로(ChartSaveStaged)는 TLC 만 · 실제 DB 대조는 하니스(`scripts/devtools`) 확장이
    필요(허용 경로 밖) · `source_commit` 은 커밋 뒤 옮길 것. reviewer 별도 검수 대상.
11. 업로드 한 번의 여러 장 목록 순서(같은 시각 → id 순).
12. 진단: mypy `policies/interpret/chinese.py` opencc stub 1건은 바탕에도 있음(내 변경 아님).
