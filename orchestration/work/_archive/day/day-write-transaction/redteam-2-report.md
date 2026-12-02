# 레드팀 리포트 2 (최종) — day-write-transaction / DAY ↔ KOS 전체 API (2026-12-02)

대상: `CENTURION_DAY/day-write-transaction` (base `origin/dev` `dbd930fb` + 미커밋 변경 252 항목). read-only — 레포 파일은 고치지 않았고 KOS 실서버 · DAY 서버는 부르지 않았다. 재현은 `scripts/test.sh` 의 격리 PostgreSQL · Redis 에서 `/private/tmp/day-redteam2/` 임시 테스트로 했다.

## PR 올려도 되나 — **WARN (올려도 됨 · 조건 있음)**

- **치명 0 · 높음 0 · 중간 8 · 낮음 17.** 브리프 기준(FAIL = 치명 · 높음 1개라도)으로 FAIL 이 아니다.
- redteam-1 의 높음 6건은 모두 원래 꼴로 재현되지 않는다. 중간 14건은 고쳐짐 9 · 바뀐 꼴로 남음 5.
- KOS 명세 대조: 쓰기 경로 31개 중 26개 · 읽기 경로 41개 중 38개가 명세에 있다. 명세 꼴 응답(HAR)을 실제 파서에 넣어 매핑 실패 0건. 본문 불일치는 고객 만들기 · 개인정보 고치기 · 여권 사진 등록 3곳(중간).
- **PR 전에 고치길 권하는 것 하나 — W1**: 확인 읽기가 예상 밖 예외를 내는 행 하나가 그 병원의 쓰기 큐 전체를 멈춘다(재현됨). 예외는 테스트에서 주입했고 자연 발생 경로는 찾지 못해 중간으로 뒀다. 한 번 걸리면 스스로 풀리지 않으므로, 자연 경로가 하나라도 확인되면 높음이다.
- KOS 가 불일치 본문에 실제로 어떻게 답하는지는 전부 확인하지 못했다(실서버 금지). W5 ~ W7 은 dev 서버에서 한 번씩 눌러 보면 닫힌다.

## 1. 발견 표

위치는 `backend/day/` 기준. 명세 = `reference/2026-12-02-kos-har/API.md` 줄.

### 중간

| # | 무엇 | 재현 절차 · 결과 | 근거 | 명세 · SPEC | 재현 |
|---|---|---|---|---|---|
| W1 | 확인 읽기 예외 하나가 병원 쓰기 큐 전체를 멈춤 | ① 큐 종류 쓰기 2xx → 확인 중 `EmrError` · `TimeoutError` 밖 예외 → 행 `sent` ② 다음 회차 첫머리 `settle_unknown` 이 그 행을 다시 읽다 같은 예외 → `run_outbox` 가 예외로 끝남 ③ 보내기 · 오래된 행 정리(`fail_stale`)에 닿지 못해 다른 방문의 `pending` 이 한 번도 안 나가고, 그 행은 180초 · 600초가 지나도 `sent`. 3회차(+10s · +200s · +400s) 모두 같음 | `services/emr_sync.py:407`(감싸지 않음) · `services/write_confirm.py:369-384`(두 예외만 잡음) · `:445`(H1 고침으로 `sent` 도 읽음) · `emr_sync.py:223`(`_run` 은 `EmrError` · `ValueError` · `OSError` 만 — `ValueError` 여도 회차는 매번 실패로 끝남) | SPEC-000 §2.2.3(180초 뒤 `failed`) | 재현됨(격리 DB · 예외 주입) `test_r2_h1_poison.py`. 자연 유발 경로는 못 찾음 — KOS mapper 는 이상한 꼴을 빈 값으로 받고, DAY 행 넣기는 이미 있으면 건너뛴다. 후보: 봉한 여권 칸 풀기 실패(암호 키 교체 중인 행) · 확인 중 DB 오류가 되풀이되는 경우 |
| W2 | NUL 글자 → 500 (웹 · 앱 · ext 읽기) | `POST /board/visits/{v}/chart` `body=a%00b` · `PUT /reservations/notice` `content=a%00b` · `PUT /reservations/visits/{v}/order-memo` · `POST /reservations` `memo=a%00b` · `GET /customers?q=%00` · `GET /reservations/customers?q=%00` · `PUT /api/devices/{id}/name` · ext `POST /customers/lookup` · `/customers/visits` · `/customers/reservations` 의 `name` · `email` → `DBAPIError` 500 | `routers/board.py:470` · `services/board_charts.py:64-66` · `routers/reservations.py:116` · `services/reservation_care_writes.py:606-626` · `services/reservation_book.py:209` | — (M8 고침이 ext 쓰기 3종 · 문진 · 고객 메모에만 닿음) | 재현됨 `forkC/test_c6_nul_repro.py`(5) · `test_c1_nul_sweep.py` · `test_c5_ext_sweep.py`. `origin/dev` 에서도 그랬는지는 안 봄 |
| W3 | 펜차트 P3: 같은 `Idempotency-Key` 를 동시에 보내면 두 벌 | 연결 없는 병원 — 같은 키 · 같은 본문 두 요청이 겹치면 `event_log` 2 · `signed_agreement` 2 · 서로 다른 `writeId` 로 `confirmed` 2. 연결 있는 병원은 둘째가 재생이 아니라 409 `conflict`(코드 추적). 키 없이 다시 보내면 여전히 두 벌 | `services/pen_charts.py:320-336`(`_replay` 뒤 rollback 으로 병원 잠금을 놓고 저장소에 씀) · `:376-394`(키는 `event_log.payload` 에만 · 유일 제약 없음) · `:433-436` | SPEC-009 P3 | 재현됨 `forkC/test_c2_pen_chart.py`(저장소 쓰기 0.3초로 늦춤) |
| W4 | 연결 없는 병원의 예약 쓰기가 503 | 살아 있는 연결이 없는 병원에서 접수 · 변경 · 취소 · 오더 메모 · 귀가 · 예약 등록 · 예약 요청 → 503 `kos_unavailable`. HTMX 토스트만 생겼다 | `services/reservation_write_base.py:87-91` · `vendor_of(` 호출 14곳 · `web_errors.py:232-233` | SPEC-000 §2.2.0 「DAY 만 · 바로 confirmed」 — 코드 ↔ SPEC 모순 | 코드 추적(redteam-1 M5 남음) |
| W5 | 개인정보 고치기 본문이 명세와 다르고 여권 만료일 확인은 근거 없음 | `get-visitor` 에서 있는 키만 옮겨 명세가 늘 있다는 `phoneticName` · `passportSurname` · `passportGivenNames` 가 빠질 수 있고(HAR `get-visitor` 73건 중 44건에 여권 성 · 이름 키 없음), 명세에 없는 `phoneNumber` · `email` · `snsInfo` · `passportExpiryDate` 를 싣는다. 확인은 만료일까지 같아야 `confirmed` — KOS 가 이 키를 무시하면 만료일 든 여권 스캔은 전부 180초 뒤 거짓 `failed` | `emr/kos/identity.py:133-153` · `ext_reads.py:240-258` · `services/customer_personal.py:105-116` | API.md:2455(HAR 2건 · 늘 13키) | 재현됨(순수 — 본문 diff) `forkA/test_rt2A_kos_spec.py` · `forkB/test_forkB_defects.py` B1 · B2. KOS 반응은 확인 안 됨 |
| W6 | 새 고객 만들기 본문에 늘 있는 키 9개 없음 | `create-visitor` 에 `address` · `aggrementPersonalInformation` · `agreementInformationalNotification` · `dateOfBirth` · `language` · `passportExpiryDate` · `passportGivenNames` · `passportSurname` · `phoneticName` 없음. 명세에 없는 `nationality` · `phoneNumber` · `email` · `snsInfo` 를 싣는다. KOS 가 검사하면 새 고객 예약 전부 실패 · 또는 동의 칸 미설정 고객 | `emr/kos/writes.py:327-352` | API.md:2336(HAR 1건 — 근거 약함 · 코드 주석은 앞선 실물 확인을 든다) | 재현됨(순수) `forkA` |
| W7 | 여권 스캔 사진 등록이 KOS 웹과 다름 | KOS 웹은 `fileName` · `visitorId` · `source` · `scheduleId` · `shootingDateTimeUtc` 만 보낸다. DAY 는 이미지 분류 「여권」 + 장비 코드를 찾고 없으면 422 `PhotoCodeMissing` — 그 코드가 없는 테넌트는 스캔이 전부 실패 | `services/id_photo_kos.py:25-26` · `emr/kos/photos.py:136-142` · `services/passport_scan.py:440-467` | API.md:449(`여권스캔.har`) | 코드 추적 |
| W8 | 상담 기록 메모가 명세에 없는 읽기에 선다 | 보내기 전 읽기 · 버전 검사 · 확인이 전부 `consultation/v1/queries/get-consultation`. 응답에 `data.id` · `counselors` · `consultationDoctors` 가 없으면 상담 기록 메모가 전부 `EmrError`(말없이 지우지는 않음 — M2 는 「없으면 실패」로 바뀜) | `emr/kos/memo_writes.py:41-57` · `:146-183` · `services/memo_writes.py:228-245` | 명세 · HAR 에 없음 | 코드 추적 |

### 낮음

| # | 무엇 | 근거 | 재현 |
|---|---|---|---|
| L1 | 결과 모름 호출 응답이 없는 `callId` 를 준다 — `POST /api/visits/{v}/calls` + KOS 500 → 200 `{callId, writeStatus: unknown}` · 그 id 로 재호출 404(여권 응답은 null 로 고쳤고 호출은 그대로) | `routers/api/board.py` 호출 응답 | 재현됨 `forkC/test_c4_token_callid.py` |
| L2 | 반영 대기 여권 스캔 응답의 `kos.customer` 가 `ok` (`identity` · `photo` 는 null) | `services/passport_scan.py:364-372` | 재현됨 `test_r2_h345.py` |
| L3 | 웹 409 `conflict` · `staff_login_required` 토스트 글자가 빈 값 — 다른 쓰기가 가는 중이라 거절된 차트 저장도 무반응(M6 남은 몫 · OQ-W-5) | `routers/board_messages.py:63-69` · `web_errors.py:139-141` | 재현됨 `forkC/test_c7_web_pending.py` |
| L4 | 보내기 전 · 중의 KOS 밖 예외(`KeyError` 등)가 `unknown` — KOS 에 닿지 않았는데 그 방문이 180초까지 409 | `emr/outbox_delivery.py:447-448` | 재현됨(관찰) `forkC/test_c3_kos_modes.py` |
| L5 | KOS 가 쓰기에 401 → 첫 요청 409 `staff_login_required`, 그 뒤 DAY 세션이 끝나 401 `session_expired` (의도로 보임 · SPEC-001 대조 안 함) | `emr/outbox_delivery.py:438-445` | 재현됨(관찰) |
| L6 | 결과 모르는 새 예약 묶기(M13 고침)가 틀린 일정을 묶을 수 있다 — 같은 시작 시각 일정이 하나면 묶는데 KOS 웹에서 만든 예약 · 취소된 일정을 빼지 않는다. 새 고객(`@customer:`) · 0건 · 여러 건은 여전히 180초 뒤 `failed` → 다시 누르면 KOS 에 둘 | `services/write_confirm.py:151-201` | 코드 추적 |
| L7 | 한 transaction 이 방문 잠금 묶음을 두 번 잡는 길이 남아 있다 — 일정 반영이 KOS 응답의 방문을 잠근 뒤 자동 「방 배정」 완료가 오늘 DAY 방문 후보를 또 잠근다. 후보가 응답 밖 방문이면 회차 끝 `finish_round` 의 정렬 묶음과 엇갈릴 수 있다(지는 쪽 회차만 죽고 다음 회차가 잇는다) | `emr/sync_schedules.py:167` → `services/board_room_assign.py:333` ↔ `services/write_settle.py:94` | 코드 추적 |
| L8 | `announce` · `failed_messages` 가 `event_log` 여러 행을 순서 없이 `FOR UPDATE`(기다림) — 쓰기 회차와 일정 회차가 같은 행들을 반대 순서로 잡을 수 있다 | `services/write_settle.py:132-145` · `services/board_events.py:248-256` | 코드 추적 |
| L9 | 보내지 못한 `pending` 600초 → `failed` 인데 `error_kind` 가 `unknown_timeout`(보낸 적 없음). 이 전이 · 429 → `unknown` 은 SPEC §2.2.3 표에 없다 | `emr/outbox_rules.py:36-41` · `:123-129` | 코드 추적 |
| L10 | KOS 읽기가 줄줄이 시간 초과면 `settle_unknown` 이 회차 상한(55초)을 다 써 보내기 · `fail_stale` 에 못 닿는다(W1 과 같은 자리 · KOS 가 돌아오면 풀림) | `services/emr_sync.py:208-212` · `:407` | 코드 추적 |
| L11 | `reserve` · `update-reservation` 에 명세 밖 키: `reservationGroup.doctors`(빈 배열도) · `funnel.funnelDetail` · `reservationMemo` · `counselor: {}` | `emr/kos/writes.py:277-300` · `:353-408` · API.md:1894 · 1911 | 재현됨(순수) `forkA` |
| L12 | `create-consultation` 에 `doctorIds: []`(· 메모 길은 `counselorIds: []`) — HAR 9건은 키가 없거나 1명. 키 · 시각 꼴은 맞음(M1 남은 몫) | `emr/kos/consultation_body.py:29-37` · `services/memo_writes.py:139-140` · API.md:313 | 재현됨(순수) `forkA` |
| L13 | `kos-client-uri`: 한 호출 쓰기는 끝 `/` 없는 `…/reservation/schedule` · `call-tasks-doctors` 는 명세가 `…/reservation/procedure` · 시스템 로그인은 `/auth/sign-in` 이 아님 · 읽기는 전부 한 값 | `emr/kos/__init__.py:157-160` · `staff_client.py:212` · `client.py:326-331` · `:476` | 재현됨(순수) · 코드 추적 |
| L14 | `get-ticket-bundles` 빈 응답 `{}` → 수납 등록 길에서 `EmrError("missing checkout source")`(HAR 200 응답 61건 중 19건이 `{}`) · 시술권 작업 본문 `unit: null` | `emr/kos/checkout_receipt.py:12-16` · `ticket_tasks.py:38` · `:50` | 재현됨(순수) `forkB` B3 |
| L15 | `fetch_ext_customer` 가 전화 · 분류를 못 읽는다(`phone` · `categories` ↔ 응답 `phoneNumber{}` · `visitorCategories[]`) — 지금 저장 경로는 그 칸을 안 써서 해 없음 · 고객 찾기는 1,000건 넘으면 말없이 「없음」 · 구매 상태 `PAID` 는 명세 enum 에 없음 | `emr/kos/mapper.py:306` · `:330` · `ext_reads.py:83-85` | 재현됨 `forkB/test_har_reads.py::test_customer` · 코드 추적 |
| L16 | 웹 차트 글 길이 제한 없음(2,000,000자 200) · `POST /board/visits/%00/home` 은 FastAPI 기본 422 JSON | `services/board_charts.py:64` | 재현됨(관찰) `forkC/test_c1_nul_sweep.py` |
| L17 | 실패한 P3 를 같은 `Idempotency-Key` 로 다시 보내면 처음의 `failed` 가 그대로 돌아온다(새 키가 있어야 다시 시도) · `Skipped` 의 다른 사유(`no_assignee_account` · `not_supported`)는 여전히 DAY 만 반영 | `services/pen_charts.py:376-394` · `services/board_transactions.py:344-350` | 코드 추적 |

## 2. 앞 발견(redteam-1) 재확인

| # | 결과 | 근거 · 테스트 |
|---|---|---|
| H1 | 고쳐짐(원래 꼴) · 새 꼴 W1 | `settle_unknown` 이 `sent` 도 읽는다(`write_confirm.py:445`). 옛 테스트 `test_rt1_sent_stuck.py` 는 이제 2회차에 `confirmed` 로 끝난다. 예외가 계속 나면 W1 |
| H2 | 고쳐짐 | 비교가 `same_text`(`emr/outbox_rules.py:205-216` · `services/memo_writes.py:213` · `:237` · 오더 메모 `outbox_rules.py:322`) — `test_r2_h2_pure.py` 통과. HAR 에서 KOS 는 앞뒤 공백을 그대로 둔다 |
| H3 | 고쳐짐 | 반영 대기 응답 `identity: null` · `photo: null`(`test_r2_h345.py`) · 앱은 `writeStatus` 로 `reflecting` 단계(`app/lib/ui/scan_screen.dart:280` — 코드 읽기만 · mobile 이 고치는 중). 남은 것 L2 |
| H4 | 고쳐짐 | 반영 대기 = 본문 없는 200 + `HX-Reswap: none` · `X-Day-Write-Status: pending` · `X-Day-Write-Id`(`routers/board.py:497-501` · `test_r2_h345.py`) |
| H5 | 고쳐짐 | 반영 대기 · 실패 · 확인 뒤 `external_outbox` · `event_log` 전체 JSON 에 여권번호 · 성 · 생년월일 글자 없음(`test_r2_h345.py`) — 봉해서 넣고 끝나면 지움(`services/customer_personal.py:53-61` · `emr/outbox_persistence.py:321`) |
| H6 | 고쳐짐 | 확인 반영은 이미 잠근 방문만(`write_confirm.py:313-315` · `write_settle.py:91-94` · `emr_sync.py:348-350` · `outbox_delivery.py:307-311`) — `test_r2_h6_fixed.py` 교착 없음 · 남은 stage 는 `finish_round` 가 치움. 옛 테스트 `test_rt2_deadlock.py` 가 아직 통과하는 것은 `only` 없이 직접 불러서다. 비슷한 꼴 L7 |
| M1 | 고쳐짐(키 · `…SSZ`) · 남은 몫 L12 | `emr/kos/consultation_body.py:17-37` |
| M2 | 고쳐짐(없으면 실패) · 남은 몫 W8 | `emr/kos/memo_writes.py:44-57` |
| M3 | 고쳐짐 | 빈 글 = 비우기로 받음(`schemas/ext_visit.py:393-414`) — `forkC/test_c9_fixed_pure.py` |
| M4 | 고쳐짐 | 예약 메모 · 상담 메모 모두 보내기 전 digest 검사(`emr/kos/__init__.py:359-373` · `memo_writes.py:102-108`) — 코드 추적 |
| M5 | 남음 → W4 | |
| M6 | 대부분 고쳐짐 · 남은 몫 L3 | `routers/write_status.py` · `forkC/test_c7_web_pending.py` |
| M7 | 고쳐짐 | `identity_check.event_id` 값 있음(`test_rtC_passport.py` 출력) |
| M8 | ext 쓰기 3종 · 문진 · 고객 메모 고쳐짐 · 나머지 W2 | 옛 `test_rtB_ext_infra.py` 가 통과하는 것은 스키마를 건너뛰고 서비스를 직접 불러서다 |
| M9 | 고쳐짐 | 저장소 장애 503 · 파일 없음 404(`services/pen_charts.py:575-585`) |
| M10 | 바뀐 꼴로 남음 → W3 | 선택 `Idempotency-Key` 추가 · 차례로 다시 보내면 한 벌 |
| M11 | 고쳐짐 | P5 `ext_view` 기록(`routers/api/ext_pen_chart.py:205-220`) — 코드 추적 |
| M12 | 고쳐짐 | 잠금 뒤 상태 재검사(`services/consultation_checkout.py:385-389`) — 코드 추적 |
| M13 | 바뀐 꼴로 남음 → L6 | 같은 예약 다시 누르기 409(`services/reservation_book.py:279-285`) |
| M14 | 고쳐짐(`no_external_id`) · 남은 몫 L17 | 409 `reservation_not_linked` · 큐 행 0 |

## 3. KOS 대조 표

api: I = 내부 `tenants/{t}/…` · I0 = 테넌트 밖 · O = 공개. 토큰: U = 누른 직원 · S = 시스템 · K = 공개 키.

### 3.1 쓴 명령 · 수

| 무엇 | 명령 | 수 |
|---|---|---|
| 쓰기 경로 | `grep -rnoE '"[a-zA-Z0-9/{}_-]*commands/[a-zA-Z0-9/_-]+"' --include='*.py' day \| grep -v /tests/ \| grep -v /demo/` (`backend/`) | 33줄 · 서로 다른 경로 31개 |
| 읽기 경로 | `grep -rnoE '"[a-zA-Z0-9/{}_-]*queries/[a-zA-Z0-9/_-]+"' --include='*.py' day \| grep -v "/demo/\|/tests/"` | 48줄 · 서로 다른 경로 41개 |
| 명세 | `grep -n '^## ' API.md` · `ls *.har \| wc -l` | 제목 148 · 그중 commands 59 · HAR 107 |
| 명세에 있는 것 | 경로 끝 일치(`openapi.json`) | 쓰기 26 / 31 · 읽기 38 / 41 |
| DAY 라우트 | AST 스크립트(redteam-1 과 같음) | 191개(GET 85 · POST 82 · PUT 19 · DELETE 3 · PATCH 1 · WS 1) — 190 에서 `GET /api/writes/{write_id}` 하나 늘음 |

### 3.2 쓰기

| 경로 | api · 토큰 | 코드 | 명세 | 판정 |
|---|---|---|---|---|
| `common/v1/user/commands/sign-in` | I0 | `emr/kos/client.py:53` · `:476-499` · `staff_client.py:56` · `:117-135` | API.md:109 | 본문 · 응답 읽기 일치 · `kos-client-uri` 다름(L13) |
| `common/user/v1/commands/revoke-active-sign-in` | I0 | `client.py:57` · `:259-275` | API.md:58 | 일치 |
| `schedule/reservation/v1/commands/cancel-reservation` | I · U | `emr/kos/writes.py:94` · `:409-414` | API.md:1860 | 일치 |
| `schedule/reservation/v2/commands/reserve` | I · U | `writes.py:91` · `:353-380` | API.md:1894 | 늘 있는 키 · 시각 · `{scheduleId}` 읽기 일치 · 명세 밖 키(L11) |
| `schedule/reservation/v2/commands/update-reservation` | I · U | `writes.py:92` · `:381-408` | API.md:1911 | 시간 옮기기 · 상담사 지정 일치 · 메모 · 유입 · 상담사 비우기는 근거 없음(L11) |
| `v1/visitor/commands/create-visitor` | I · U | `writes.py:90` · `:327-352` | API.md:2336 | **불일치(W6)** · `data.id` 읽기는 일치 |
| `visitor/v2/commands/update-visitor-personal-information` | I · U | `emr/kos/identity.py:32` · `:133-153` | API.md:2455 | **불일치(W5)** |
| `schedule/v1/commands/recept` · `change-order-memo` | I · U | `writes.py:96` · `:99` · `:447-460` | API.md:2047 · 2030 | 일치 |
| `consultation/v1/commands/create-consultation`(상담사 지정 · 상담 메모) | I · U | `writes.py:462-477` · `consultation_body.py:17-37` · `memo_writes.py:120-135` | API.md:313 | 키 · 시각 일치 · 빈 배열(L12) |
| `consultation/v1/commands/change-consultation-information`(첫 상담 · 상담 기록) | I · U | `memo_writes.py:103-117` · `:161-183` | API.md:296 | 본문 일치 · 상담 기록 쪽 입력 읽기는 근거 없음(W8) |
| `schedule/flow/v1/commands/change-tasks-room` · `-assignees` · `change-tasks-doctors` · `change-tasks-complete` | I · U/S | `writes.py:548-563` · `:582-626` | API.md:1707 · 1656 · 1690 · 1673 | 일치 |
| `schedule/flow/v1/commands/call-tasks-doctors` | I · U | `writes.py:564-581` | API.md:1639 | 본문 일치 · `kos-client-uri` 다름(L13) |
| `schedule/v1/commands/change-flow-step` · `cancel-flow-tasks` · `add-flow-tasks` · `change-flow-tasks-assignee-memo` · `-doctor-memo` | I · U/S | `writes.py:601-694` · `ticket_tasks.py:16-60` | API.md:1979 · 1962 · 1945 · 1996 · 2013 | 일치(`unit: null` L14) |
| `meta/notice/v1/commands/change-content` | I · U | `emr/kos/notices.py:86-89` | API.md:517 | 일치 |
| `image/v1/commands/generate-presigned-url` · `generate-signed-urls-with-param` | I · U / S | `emr/kos/photos.py:104` · `:186` | API.md:398 · 415 | 일치 |
| `image/visitor-image/v1/commands/register-visitor-images`(사진 · 펜차트) | I · U | `photos.py:155-171` | API.md:449 | 일치 |
| 같은 경로(여권 스캔) | I · U | `services/passport_scan.py:440-467` | API.md:449 | **불일치(W7)** |
| `image/visitor-image/v1/commands/delete-visitor-images` | I · U | `photos.py:127-128` | API.md:432 | 일치 |
| S3 presigned `PUT` | — | `staff_client.py:228-235` | API 경로 아님 | 이번에는 다시 안 봄(redteam-1 일치) |

### 3.3 읽기

모두 `POST` · 따로 적지 않으면 내부 + 시스템 계정. 「파서 통과」 = HAR 응답을 실제 mapper 에 넣어 실패 0.

| 경로 | 코드 | 요청 | 응답 읽기 |
|---|---|---|---|
| `schedule/v2/queries/get-schedules-grouped-by-zone` | `emr/kos/__init__.py:87` · `:285-293` | 일치 | 파서 통과(25행) |
| `schedule/v1/queries/get-schedule-detail` | `__init__.py:88` · `ext_reads.py:25` · `memo_writes.py:27` | 일치 | 파서 통과(25건) |
| `schedule/v1/queries/get-schedule-summaries` | `ext_reads.py:23` · `:109-111` | 일치 | 파서 통과(105건 · 모두 `partial`) |
| `visitor/v2/queries/get-visitor` | `ext_reads.py:20` · `identity.py:121` | 일치 | 파서 통과(73건) · 전화 · 분류 못 읽음(L15) |
| `visitor/v2/queries/get-visitors` | `ext_reads.py:19` · `sale_reads.py:68` | 일치 | 파서 통과(131행) · 1,000건 넘으면 빈 목록(L15) |
| `visitor/v1/queries/find-duplicated-visitor` | `__init__.py:89` · `:377` | 대조 안 함(부르는 쪽이 지음) | 일치 |
| `consultation/v1/queries/get-consultations-by-visitor-id` | `memo_writes.py:26` · `:86` | 일치 | 파서 통과(40행) |
| `image/visitor-image/v1/queries/get-visitor-images` | `photos.py:89-92` · `agreements.py:73-79` | 일치(`scheduleId` 있음 · 없음 둘 다) | 파서 통과(26행) · 올린 파일 이름이 그대로 돌아옴 |
| `image/agreement-template/v1/queries/get-agreement-templates` · `-categories` | `agreements.py:19-20` | 일치 | 일치 |
| `meta/codes/v1/queries/get-codes` · `meta/notice/v1/queries/get-notices` | `__init__.py:86` · `photos.py:27` · `notices.py:24` | 일치 | 일치(`FUNNEL_CATEGORY` 행 꼴은 0행이라 미관찰) |
| `visitor/questionnaire/v1/queries/get-questionnaire-submit/legacy` | `identity.py:36` · `:200` | 일치 | 일치(400 = 없음) |
| `ticket/v1/queries/get-ticket-bundles` | `sale_reads.py:63` · `checkout_tickets.py` | 일치 | `sale_reads` 는 `{}` = 0건 · 수납 길은 `EmrError`(L14) |
| `purchase/v1/queries/get-purchase-summaries` · 선불카드 3종 · 시술 메뉴 6종 | `sale_reads.py:53-66` | 일치 | 요청 키만 대조(파서 안 돌림) |
| 구역 · 방 · 예약 그룹 · 직무 · 계정 | `__init__.py:81-85` | 일치 | 파서 통과(27 / 1,204 / 194 / 2,060 / 4,996행) |
| `get-hospital` · 운영 시간표 · 예약 규칙 2 · 휴무 2 | `hospital_reads.py:26-33` | 일치 | 파서 안 돌림 · 휴무 행 꼴은 `data: []` 만 관찰 |
| `get-user-tenants` · `get-user-account` · `get-active-sign-ins` | `hospital_reads.py:25` · `client.py:54-56` | 일치 | 일치 |

## 4. 근거 없음 (명세에 없는 경로)

- 쓰기 5: `open/authorization/commands/exchange-token` · `meta/notice/v1/commands/create-notice` · `delete-notice` · `consultation/v1/commands/change-consultation-counselors`(명세에는 `change-consultation-doctors` 만) · `visitor/open/v1/commands/submit-visitor-questionnaire`.
- 읽기 3: `consultation/v1/queries/get-consultation`(W8) · 공개 `visitor/open/v1/queries/get-visitor-questionnaire` · `get-questionnaire-agreements`. 명세에는 공개 경로가 하나도 없다.
- 값 꼴: `get-visitor.passportExpiryDate`(HAR 값이 늘 빈 글자) · 휴무 2종 행 · `FUNNEL_CATEGORY` 행.

## 5. 상태 · 동시성 · migration

- 잠금 순서(병원 → 순서 키 → 방문 → 행): 확인 반영 · 종류별 확인 · 수납 · 고객 메모 · 펜차트 · ext 쓰기 · 일정 반영을 읽은 범위에서 순서가 같다. 엇갈릴 수 있는 길은 L7 · L8.
- 확인 반영 transaction: 종류별 확인의 DAY 반영과 `confirmed` 전이가 한 transaction 이고, KOS 읽는 동안에는 잠금을 쥐지 않는다(`write_confirm.py:321-343`).
- 저장소 파일: 실패한 올리기의 파일은 회차 끝 커밋 뒤에 지우고 다 지운 행만 표시한다(`services/outbox_files.py:60-112`).
- migration 0037 ~ 0039: 빈 스키마에서 upgrade → downgrade(0036) → upgrade 왕복 통과 · 모델 == migration 검사 통과(`test_r2_migration_roundtrip.py` + `backend/tests/migrations/test_alembic.py` 14 passed). 새 migration 은 없다. 데이터가 든 DB 의 downgrade(redteam-1 의 낮음 지적)는 그대로다.

## 6. 막힘 확인 (가설 → 방어 있음)

- KOS 응답 꼴(앱 호출): 400 · 403 · 404 · 409 · 422 → 409 `kos_rejected` · `failed` · DAY 변경 없음 / 429 · 500 · 503 · 시간 초과 · 2xx 빈 본문 · 2xx 이상한 본문 → `unknown` · 다시 보내지 않음(보낸 수 1) · 그 방문 다음 쓰기 409.
- 직원 KOS 토큰 없음 → 409 `staff_login_required` · 보낸 수 0.
- 같은 요청 동시 두 번(호출 · 차트) → 하나만 큐에 들어가고 하나는 409.
- 다른 병원 · 없는 id → 404(방문 · 작업 · 쓰기 id · ext 예약 · 고객 · 서명본 · 양식).
- ext 검사 순서 401 → 400(직원 헤더) → 400 `staff_not_found` → 404 → 400 본문. 빠진 칸 · null · 타입 · 깨진 JSON · 깨진 UTF-8 · 덤 칸 · 5,001자 = 400.
- 권한: CSRF 없음 · 틀림 → 거절 / `/api` 쿠키 + CSRF 없음 403 / 보기 권한 직원의 호출 · 차트 · 사진 · 여권 403 / 만료 토큰 401.
- `GET /api/writes/{id}`: 다른 병원 · 없는 id 404 · 상태만 돌려준다.

## 7. 확인 안 됨

- KOS 가 실제로 어떻게 답하는지 전부(실서버 금지) — W5 ~ W8 · L11 ~ L13 의 불일치 본문, `passportExpiryDate` 를 받는지, 빈 배열 · `unit: null`, 명세에 없는 8경로.
- 인증 헤더 모양(HAR 에 없음) · `User-Agent` · S3 `PUT` 헤더.
- W1 의 자연 유발 경로 · L7 · L8 의 실제 빈도 — 코드 추적만.
- 메뉴 · 구매 · 선불카드 · 병원 설정 · 예약 규칙 파서는 HAR 에 돌리지 않았다. 한 호출 확인(`expect_met`)의 칸별 값 비교가 명세 꼴 응답에서 늘 맞는지도 보지 않았다(상세 25건이 매핑되는 것만).
- `get-schedule-detail` 이 취소 · 삭제된 일정에 주는 응답.
- 공개 문진 제출 HTTP · 채팅 · 알림 · 통역 소켓 · 에이전시 토큰 만료 · ext 한도 429 · 수납 적대 입력 · P3 실제 multipart(연결 있는 병원) · 413.
- 실제 6초 기다림(테스트는 `WRITE_WAIT_SECONDS=0`) · Flutter 앱 실행(Dart 는 읽기만 · mobile 이 고치는 중) · 애플리케이션 로그의 개인정보.
- 웹 새 고객 예약의 이름 NUL(테스트 환경에서 중복 검사 전에 KOS 설정 오류로 끊김) · W2 가 `origin/dev` 에도 있었는지.

## 8. 재현 자료

`/private/tmp/day-redteam2/` — 실행: `scripts/test.sh -c pyproject.toml --rootdir . <파일> -q -s -p no:cacheprovider`.

| 파일 | 무엇 | 결과 |
|---|---|---|
| `test_r2_h1_poison.py` | W1 | 1 passed(통과 = 재현) |
| `test_r2_h345.py` | H3 · H4 · H5 관찰 | 3 passed |
| `test_r2_h6_fixed.py` · `test_r2_h2_pure.py` | H6 · H2 고침 | 2 passed(통과 = 고쳐짐) |
| `test_r2_migration_roundtrip.py` | 0037 ~ 0039 왕복 | 1 passed |
| `test_rt*.py`(redteam-1 원본) | 지금 코드에서 8 failed · 4 passed — 통과 4는 옛 호출 꼴을 직접 불러서다(H6 · M8 · 공백 오더 메모) | — |
| `forkA/test_rt2A_kos_spec.py` | KOS 쓰기 본문 ↔ 명세 | 6 passed(통과 = 불일치) |
| `forkB/test_har_reads.py` · `test_forkB_defects.py` | HAR → 실제 파서 · 읽기 결함 | 6 + 3 passed |
| `forkC/test_c1` ~ `c9` | 적대 입력 · M 재확인 | 24 passed |
