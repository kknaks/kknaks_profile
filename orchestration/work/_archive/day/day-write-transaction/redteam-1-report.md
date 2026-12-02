# 레드팀 리포트 — day-write-transaction / DAY ↔ KOS 전체 API 점검 (2026-12-02)

대상: `CENTURION_DAY/day-write-transaction` (base `origin/dev` `dbd930fb` + 미커밋 변경 196 파일). read-only — 레포 파일은 고치지 않았고 KOS 실서버 · DAY 서버는 부르지 않았다. 재현은 `scripts/test.sh` 의 격리 PostgreSQL · Redis 에서 `/private/tmp/day-redteam/` 임시 테스트로 했다.

## 요약 (10줄)

1. **판정: FAIL** — 치명 0 · 높음 6 · 중간 14 · 낮음 12. 높음 6건은 모두 격리 DB · 순수 테스트로 재현했다(H6 은 함수 수준).
2. **H1 (재현됨)** 2xx 로 보낸 뒤 확인이 깨지거나 회차가 끊기면 행이 `sent` 로 남는데, 마무리(`settle_unknown`)는 `unknown` 만 다시 읽는다. KOS 에 값이 들어가 있어도 180초 뒤 `failed(unknown_timeout)` 이 된다 — 사진 · 펜차트 · 공지 · 메모 · 내일 이후 예약 쓰기가 해당.
3. **H2 (재현됨)** ext 상담 메모에 앞뒤 공백 · 끝 줄바꿈이 있으면 확인이 영영 안 맞는다. KOS 는 바뀌었는데 `failed` 로 끝나고 그 예약은 180초 동안 409 다.
4. **H3 (재현됨)** 여권 스캔이 반영 대기인데 응답은 `identity.status=confirmed` + `photo.id` 이고 앱은 「저장됨」을 그린다. 뒤에 실패하면 아무것도 남지 않는다.
5. **H4 (재현됨)** 웹 차트 저장이 반영 대기인데 200 으로 보낸 글을 저장된 것처럼 그린다. 뒤에 실패하면 글이 사라진다.
6. **H5 (재현됨)** 여권번호 · 생년월일 · 성명이 `external_outbox.body` · `confirm` 에 평문 JSONB 로 남는다(`customer.passport_number` 는 암호화 칸).
7. **H6 (재현됨 · 함수 수준)** 확인 반영이 자기 방문 잠금을 쥔 채 `apply_stages` 에서 다른 방문 잠금을 더 잡아, 일정 동기화와 PostgreSQL 교착이 난다.
8. KOS 본문 ↔ HAR: HAR 은 9개(`2026-12-01-pen-chart/`)뿐이라 쓰기 10종만 대조됐다. 예약 취소 · 접수 · 첫 상담 고치기 · 펜차트 올리기 3호출 · 삭제는 일치, `create-consultation` 은 불일치(M1), 나머지 쓰기는 전부 「근거 없음」.
9. 모순: 빈 상담 메모(SPEC 「비우기로 보냄」 ↔ ext 400), 연결 없는 병원의 예약 쓰기(SPEC 「바로 confirmed」 ↔ 503), 고객 차트 메모 버전 검사(SPEC 「보내기 전 검사」 ↔ 없어짐).
10. 막힘 확인: 다른 병원 id 404 · 같은 대상 더블 클릭 409 · 같은 행 두 번 보내기 방지 · 종류별 확인이 KOS 읽는 동안 DB 잠금을 쥐지 않음 · migration 0037 ~ 0039 upgrade 는 읽은 범위에서 문제 없음.

## 1. API 전수 표

### 1.1 쓴 명령 · 수

| 무엇 | 명령 | 수 |
|---|---|---|
| DAY 라우트(1차 grep) | `grep -rnE '^\s*@\w+\.(get\|post\|put\|patch\|delete\|websocket\|api_route)\(' --include='*.py' day runtime common` (`backend/`) | 190줄 |
| DAY 라우트(경로 풀기) | AST 스크립트(`router` · `app` 데코레이터 + `APIRouter(prefix=)` + ext 마운트 `/api/ext`) | 190개 — GET 84 · POST 82 · PUT 19 · DELETE 3 · PATCH 1 · WEBSOCKET 1 |
| 구분 | 위 표를 경로 · 파일로 분류 | 웹 71 · 앱 `/api` 65 · ext `/api/ext` 42 · 공개 문진 2 · 공개 화면 4 · health 2 · dev kit 4 |
| KOS 쓰기를 만드는 DAY 라우트 | 핸들러 파일 · 경로로 표시(아래 표 마지막 칸 · 휴리스틱) | 53개 |
| KOS 경로 글자 | `grep -rnE '"[a-z0-9-]+(/[a-zA-Z0-9{}_-]+)*/(commands\|queries)/[a-zA-Z0-9/_-]+"' --include='*.py' day runtime ../scripts \| grep -v /tests/` | 97줄(운영 81 · 데모 시드 16) |
| 운영 코드의 서로 다른 KOS 경로 | 위에서 `/demo/` 빼고 `sort -u` | 72개(commands 31 · queries 41) + S3 presigned `PUT` + 서명 주소 `GET` |
| HAR 파일 | `find reference -name '*.har'` | 9개 — 전부 `2026-12-01-pen-chart/` |
| HAR 안 KOS 호출 | python 으로 `log.entries[]` (OPTIONS 뺌) | 243 조합 · API 경로 48종 |

`reference/` 의 다른 날짜 폴더에는 `.har` 이 없다. 코드 주석이 근거로 드는 `시술현황_방배정.har` · `의사호출*.har` · `집도의변경.har` · `시술완료*.har` · `방배정.har` · `시술삭제.har` · `방이동.har` · `고객예약접수시술.har` · `차트작성*.har` · `사진등록다수.har` · `고객정보 수정.har` · 로그인 HAR 은 받은 자료에 없다.

### 1.2 KOS 호출 — 쓰기

api: I = 내부 `tenants/{t}/…` · I0 = 내부 테넌트 밖 · O = 공개. 토큰: S = 시스템 · U = 누른 직원 · K = 공개 키. 위치는 `backend/day/` 기준.

| 경로 | api · 토큰 | 코드 위치 | HAR 근거 | 판정 |
|---|---|---|---|---|
| `schedule/reservation/v1/commands/cancel-reservation` | I · U | `emr/kos/writes.py:93` · `:416-421` | `예약취소.har` #39 · #44 | 일치(응답 `{eventId}`) |
| `schedule/v1/commands/recept` | I · U | `writes.py:95` · `:451-454` | `상담저장.har` #5 | 일치 |
| `consultation/v1/commands/create-consultation`(상담사 지정) | I · U | `writes.py:469-481` | `상담저장.har` #16 · `상담수정새로추가.har` #7 | **불일치(M1)** |
| 같은 경로(상담 메모 · 첫 상담 없음) | I · U | `emr/kos/memo_writes.py:93-107` · `services/memo_writes.py:121-128` | 같음 | **불일치(M1)** |
| `consultation/v1/commands/change-consultation-information`(첫 상담) | I · U | `emr/kos/memo_writes.py:82-92` | `상담수정새로추가.har` #0 | 일치(키 5개 · `result` 없음) |
| 같은 경로(상담 기록 메모) | I · U | `emr/kos/memo_writes.py:134-156` | 같음 | 본문 모양 일치 · 입력 읽기는 근거 없음(M2) |
| `image/v1/commands/generate-presigned-url` | I · U | `emr/kos/photos.py:104` | `펜차트 저장(업로드).har` #259 ~ #261 | 일치 |
| S3 presigned `PUT` | 인증 없음 | `emr/kos/staff_client.py:228-235` | 같은 HAR #262 · #263 · #267 | 일치 |
| `image/visitor-image/v1/commands/register-visitor-images`(펜차트) | I · U | `photos.py:155-171` · `services/pen_charts.py:400-422` | 같은 HAR #270 | 일치(키 6개 · `AGREEMENT` · `.000Z` · `memo: ""`) |
| 같은 경로(시술전후 · 여권 사진 — `category` · `equipment`) | I · U | `photos.py:165-167` · `services/visit_photos.py:335-359` · `passport_scan.py:438-463` | 없음 | 근거 없음 |
| `image/visitor-image/v1/commands/delete-visitor-images` | I · U | `photos.py:127-128` | `펜차트삭제.har` #23 | 일치 |
| `image/v1/commands/generate-signed-urls-with-param` | I · S | `photos.py:186` | `펜차트 다운로드 .har` #6 · `펜차트 실작성2.har` #58 | 일치 |
| `schedule/reservation/v2/commands/reserve` · `update-reservation` | I · U | `writes.py:353-415` | 없음 | 근거 없음 |
| `v1/visitor/commands/create-visitor` | I · U | `writes.py:327-352` | 없음 | 근거 없음 |
| `visitor/v2/commands/update-visitor-personal-information` | I · U | `emr/kos/identity.py:133-153` | 없음 | 근거 없음(L2) |
| `consultation/v1/commands/change-consultation-counselors` | I · U | `writes.py:482-490` | 없음 | 근거 없음 |
| `schedule/flow/v1/commands/change-tasks-room` · `-assignees` · `call-tasks-doctors` · `change-tasks-doctors` · `change-tasks-complete` | I · U/S | `writes.py:552-629` | 없음 | 근거 없음 |
| `schedule/v1/commands/change-flow-step` · `cancel-flow-tasks` · `add-flow-tasks` · `change-flow-tasks-assignee-memo` · `-doctor-memo` · `change-order-memo` | I · U/S | `writes.py:604-698` · `emr/kos/checkout_tickets.py:249-251` | 없음 | 근거 없음 |
| `meta/notice/v1/commands/create-notice` · `change-content` · `delete-notice` | I · U | `emr/kos/notices.py:75-92` | 없음 | 근거 없음 |
| `visitor/open/v1/commands/submit-visitor-questionnaire` | O · K | `identity.py:190` | 없음 | 근거 없음 |
| `common/v1/user/commands/sign-in` · `common/user/v1/commands/revoke-active-sign-in` · `open/authorization/commands/exchange-token` | I0 / O | `emr/kos/client.py:52-57` · `staff_client.py:56` | 없음 | 근거 없음 |

### 1.3 KOS 호출 — 읽기

| 경로 | 코드 위치 | HAR 근거 | 판정 |
|---|---|---|---|
| `schedule/v1/queries/get-schedule-detail` | `emr/kos/__init__.py:319` · `ext_reads.py:129` · `memo_writes.py:113` · `checkout_tickets.py:169` | `펜차트 실작성2.har` #26 | 일치 |
| `schedule/v1/queries/get-schedule-summaries` | `ext_reads.py:109` | `상담저장.har` #4 | 일치 |
| `consultation/v1/queries/get-consultations-by-visitor-id` | `memo_writes.py:68` | `상담저장.har` #18 · `상담수정새로추가.har` #8 | 일치 |
| `consultation/v1/queries/get-consultation` | `memo_writes.py:121` | 없음 | 근거 없음(M2) |
| `image/visitor-image/v1/queries/get-visitor-images`(`scheduleId` 있음) | `photos.py:89-92` | `펜차트 실작성2.har` #46 · #73 | 일치 |
| 같은 경로(`scheduleId` 없음) | `agreements.py:73-79` | 없음 | 근거 없음 |
| `image/agreement-template/v1/queries/get-agreement-templates` · `-categories` | `agreements.py:36-37` | `펜차트 다운로드 .har` #2 · #3 | 일치 |
| `meta/codes/v1/queries/get-codes` | `__init__.py:234` · `photos.py:81` | `상담저장.har` #8 | 본문 일치 · `IMAGE_*` 값은 HAR 에 없음 |
| `meta/notice/v1/queries/get-notices` | `notices.py:73` | `펜차트 실작성2.har` #18 | 일치 |
| `visitor/v2/queries/get-visitor` | `ext_reads.py:100` · `identity.py:121` | `상담저장.har` #3 | 일치 |
| `visitor/questionnaire/v1/queries/get-questionnaire-submit/legacy` | `identity.py:201` | `펜차트 실작성2.har` #28 | 일치 |
| `ticket/v1/queries/get-ticket-bundles` | `sale_reads.py:283` · `checkout_tickets.py:155` · `:233` | `펜차트 실작성2.har` #34 | 본문 일치 · 빈 응답 `{}`(L3) |
| `purchase/prepaid-card/v1/queries/get-prepaid-card-summaries` | `sale_reads.py:313` | `펜차트 실작성2.har` #31 | 일치 |
| 구역 · 예약 그룹 · 직무 · 계정 · 휴무 · 운영 시간표 · 사용자 테넌트 · 사용자 계정 9종 | `__init__.py:211-230` · `hospital_reads.py:73-124` · `client.py:560` | `펜차트 실작성2.har` #0 ~ #14 | 일치 |
| `get-schedules-grouped-by-zone` · `get-rooms` · `find-duplicated-visitor` · `get-visitors` · `get-hospital` · 예약 규칙 2 · 시술 메뉴 5 · `get-etcetera-tasks` · `get-purchase-summaries` · 카드 이벤트 · `get-active-sign-ins` · 문진 공개 읽기 2 | `__init__.py:73-81` · `hospital_reads.py` · `sale_reads.py:53-68` · `client.py:56` · `identity.py:33-34` | 없음 | 근거 없음 |

헤더:
- `User-Agent` — 코드는 `…Chrome/150.0.0.0 Safari/537.36 (<KOS_CLIENT_TAG>)`(`client.py:65-76`), 실물은 `…Chrome/156 Whale/… Safari/537.36` 이고 끝 표시가 없다.
- `kos-client-uri` — 실물은 전부 `…/reservation/schedule/?…`(동의서 올리기만 `…/image-manage/agreements/create/?…`). 코드는 취소에 `…/reservation`, 접수 · 상담 만들기에 `…/reservation/procedure` 를 싣는다(L4).
- `Authorization` — HAR 에 헤더가 없어 대조하지 못했다.
- `Content-Type` — `application/json` · S3 `PUT` `image/jpeg` 일치.

### 1.4 DAY 엔드포인트 190개

마지막 칸 「큐」 = 연결 있는 병원에서 `external_outbox` 행을 만들 수 있는 라우트(핸들러 파일 · 경로로 표시한 것이라 조건에 따라 큐 행이 없을 수 있다).

| # | 구분 | 메서드 | 경로 | 위치(`backend/day/routers/`) | 핸들러 | KOS 쓰기 |
|---|---|---|---|---|---|---|
| 1 | 웹 | GET | `/board` | `board.py:254` | `board_page` |  |
| 2 | 웹 | GET | `/board/search` | `board.py:275` | `search` |  |
| 3 | 웹 | GET | `/board/visits/{visit_id}/chart` | `board.py:297` | `chart` |  |
| 4 | 웹 | GET | `/board/stream` | `board.py:337` | `board_stream` |  |
| 5 | 웹 | POST | `/board/visits/{visit_id}/anesthesia/{action}` | `board.py:361` | `anesthesia` |  |
| 6 | 웹 | POST | `/board/visits/{visit_id}/calls` | `board.py:379` | `call` | 큐 |
| 7 | 웹 | POST | `/board/calls/{call_id}/recall` | `board.py:394` | `recall` | 큐 |
| 8 | 웹 | POST | `/board/calls/{call_id}/accept` | `board.py:408` | `accept` | 큐 |
| 9 | 웹 | POST | `/board/tasks/{task_id}/doctor` | `board.py:423` | `change_doctor` | 큐 |
| 10 | 웹 | POST | `/board/visits/{visit_id}/chart` | `board.py:466` | `save_chart_tab` | 큐 |
| 11 | 웹 | POST | `/board/visits/{visit_id}/room-move` | `board.py:526` | `room_move` | 큐 |
| 12 | 웹 | POST | `/board/visits/{visit_id}/room-return` | `board.py:544` | `room_return` | 큐 |
| 13 | 웹 | POST | `/board/tasks/{task_id}/{action}` | `board.py:567` | `task_action` | 큐 |
| 14 | 웹 | POST | `/board/visits/{visit_id}/home` | `board.py:583` | `home` | 큐 |
| 15 | 웹 | PUT | `/board/order` | `board.py:596` | `order` |  |
| 16 | 웹 | POST | `/board/visits/{visit_id}/quick-start` | `board.py:620` | `quick_start` | 큐 |
| 17 | 웹 | POST | `/board/visits/{visit_id}/undo-home` | `board.py:643` | `undo_home` | 큐 |
| 18 | 웹 | GET | `/board/visits/{visit_id}/photos` | `board_photos.py:102` | `photos` |  |
| 19 | 웹 | POST | `/board/visits/{visit_id}/photos` | `board_photos.py:126` | `upload` | 큐 |
| 20 | 웹 | POST | `/board/visits/{visit_id}/photos/{photo_id}/delete` | `board_photos.py:152` | `delete` | 큐 |
| 21 | 웹 | GET | `/board/visits/{visit_id}/photos/{photo_id}/file` | `board_photos.py:170` | `file` |  |
| 22 | 웹 | GET | `/customers` | `customers.py:34` | `customer_page` |  |
| 23 | 웹 | GET | `/customers/{customer_id}/chart` | `customers.py:78` | `customer_chart` |  |
| 24 | 웹 | GET | `/board/visits/{visit_id}/customer-chart` | `customers.py:91` | `board_customer_chart` |  |
| 25 | 웹 | GET | `/customers/{customer_id}/chart/history` | `customers.py:103` | `customer_history` |  |
| 26 | 웹 | GET | `/customers/{customer_id}/chart/payments` | `customers.py:132` | `customer_payments` |  |
| 27 | 웹 | GET | `/customers/{customer_id}/chart/visits/{visit_id}/memo/{kind}` | `customers.py:201` | `visit_memo` |  |
| 28 | 웹 | POST | `/customers/{customer_id}/chart/visits/{visit_id}/memo/{kind}` | `customers.py:241` | `save_visit_memo` | 큐 |
| 29 | 웹 | GET | `/customers/{customer_id}/chart/memos` | `customers.py:296` | `reload_memos` |  |
| 30 | 웹 | POST | `/customers/{customer_id}/chart/memos/{operation}` | `customers.py:304` | `write_memo` | 큐 |
| 31 | 웹 | GET | `/login` | `login.py:157` | `login_page` |  |
| 32 | 웹 | POST | `/login` | `login.py:169` | `login_submit` |  |
| 33 | 웹 | POST | `/login/hospital` | `login.py:185` | `login_hospital` |  |
| 34 | 웹 | POST | `/login/device` | `login.py:210` | `login_device` |  |
| 35 | 웹 | POST | `/logout` | `login.py:235` | `logout` |  |
| 36 | 웹 | GET | `/` | `login.py:248` | `home` |  |
| 37 | 웹 | GET | `/reservations/visits/{visit_id}` | `reservation_detail.py:203` | `detail` |  |
| 38 | 웹 | GET | `/reservations/book` | `reservation_detail.py:218` | `book_window` |  |
| 39 | 웹 | GET | `/reservations/visits/{visit_id}/edit` | `reservation_detail.py:239` | `edit_window` |  |
| 40 | 웹 | GET | `/reservations/visits/{visit_id}/companions` | `reservation_detail.py:253` | `companion_menu` |  |
| 41 | 웹 | GET | `/reservations/customers` | `reservation_detail.py:272` | `customers` |  |
| 42 | 웹 | POST | `/reservations/visits/{visit_id}/checkout` | `reservation_detail.py:288` | `register_checkout` | 큐 |
| 43 | 웹 | POST | `/reservations` | `reservation_detail.py:323` | `create` | 큐 |
| 44 | 웹 | PUT | `/reservations/visits/{visit_id}/schedule` | `reservation_detail.py:350` | `schedule` | 큐 |
| 45 | 웹 | POST | `/reservations/visits/{visit_id}/cancel` | `reservation_detail.py:367` | `cancel` | 큐 |
| 46 | 웹 | PUT | `/reservations/visits/{visit_id}/doctor` | `reservation_detail.py:382` | `doctor` | 큐 |
| 47 | 웹 | PUT | `/reservations/companions/group` | `reservation_detail.py:401` | `companions` | 큐 |
| 48 | 웹 | POST | `/reservations/visits/{visit_id}/reception` | `reservation_detail.py:429` | `reception` | 큐 |
| 49 | 웹 | PUT | `/reservations/visits/{visit_id}/identity` | `reservation_detail.py:444` | `identity` | 큐 |
| 50 | 웹 | POST | `/reservations/visits/{visit_id}/consultation-waiting` | `reservation_detail.py:475` | `consultation_waiting` | 큐 |
| 51 | 웹 | PUT | `/reservations/visits/{visit_id}/counselor` | `reservation_detail.py:494` | `counselor` | 큐 |
| 52 | 웹 | PUT | `/reservations/visits/{visit_id}/room` | `reservation_detail.py:513` | `room` | 큐 |
| 53 | 웹 | POST | `/reservations/visits/{visit_id}/procedure-waiting` | `reservation_detail.py:530` | `procedure_waiting` | 큐 |
| 54 | 웹 | PUT | `/reservations/visits/{visit_id}/order-memo` | `reservation_detail.py:551` | `order_memo` | 큐 |
| 55 | 웹 | POST | `/reservations/visits/{visit_id}/discharge` | `reservation_detail.py:570` | `discharge` | 큐 |
| 56 | 웹 | GET | `/reservations/visits/{visit_id}/display-targets` | `reservation_displays.py:68` | `targets` |  |
| 57 | 웹 | POST | `/reservations/visits/{visit_id}/display-requests` | `reservation_displays.py:96` | `create` |  |
| 58 | 웹 | POST | `/reservations/display-requests/{request_id}/close` | `reservation_displays.py:123` | `close` |  |
| 59 | 웹 | POST | `/reservations/visits/{visit_id}/questionnaire/resend` | `reservation_displays.py:143` | `resend` |  |
| 60 | 웹 | POST | `/reservations/requests/{request_id}/create` | `reservation_request_actions.py:110` | `create` | 큐 |
| 61 | 웹 | POST | `/reservations/requests/{request_id}/update` | `reservation_request_actions.py:121` | `update` | 큐 |
| 62 | 웹 | POST | `/reservations/requests/{request_id}/cancel` | `reservation_request_actions.py:132` | `cancel` | 큐 |
| 63 | 웹 | POST | `/reservations/requests/{request_id}/dismiss-failure` | `reservation_request_actions.py:143` | `dismiss_failure` |  |
| 64 | 웹 | POST | `/reservations/requests/{request_id}/comments` | `reservation_request_actions.py:158` | `comments` |  |
| 65 | 웹 | POST | `/reservations/requests/{request_id}/comments/{comment_id}/withdraw` | `reservation_request_actions.py:182` | `withdraw` |  |
| 66 | 웹 | GET | `/reservations/requests` | `reservation_requests.py:137` | `request_list` |  |
| 67 | 웹 | GET | `/reservations/requests/{request_id}` | `reservation_requests.py:153` | `request_window` |  |
| 68 | 웹 | GET | `/reservations/requests/{request_id}/day` | `reservation_requests.py:167` | `request_day` |  |
| 69 | 웹 | GET | `/reservations` | `reservations.py:51` | `reservations_page` |  |
| 70 | 웹 | PUT | `/reservations/notice` | `reservations.py:116` | `save_notice` | 큐 |
| 71 | 웹 | GET | `/reservations/stream` | `reservations_streams.py:153` | `reservation_stream` |  |
| 72 | 앱 | POST | `/api/auth/login` | `api/auth.py:103` | `login` |  |
| 73 | 앱 | POST | `/api/auth/device` | `api/auth.py:141` | `device` |  |
| 74 | 앱 | POST | `/api/auth/hospital` | `api/auth.py:167` | `hospital` |  |
| 75 | 앱 | GET | `/api/auth/me` | `api/auth.py:183` | `me` |  |
| 76 | 앱 | POST | `/api/auth/logout` | `api/auth.py:192` | `logout` |  |
| 77 | 앱 | GET | `/api/board` | `api/board.py:103` | `snapshot` |  |
| 78 | 앱 | GET | `/api/board/stream` | `api/board.py:121` | `stream` |  |
| 79 | 앱 | GET | `/api/board/search` | `api/board.py:152` | `search` |  |
| 80 | 앱 | GET | `/api/visits/{visit_id}/chart` | `api/board.py:170` | `chart` |  |
| 81 | 앱 | POST | `/api/visits/{visit_id}/chart` | `api/board.py:200` | `save_chart_tab` | 큐 |
| 82 | 앱 | POST | `/api/visits/{visit_id}/anesthesia/{action}` | `api/board.py:232` | `anesthesia` |  |
| 83 | 앱 | POST | `/api/visits/{visit_id}/calls` | `api/board.py:252` | `call` | 큐 |
| 84 | 앱 | POST | `/api/calls/{call_id}/recall` | `api/board.py:271` | `recall` | 큐 |
| 85 | 앱 | POST | `/api/calls/{call_id}/accept` | `api/board.py:292` | `accept` | 큐 |
| 86 | 앱 | POST | `/api/tasks/{task_id}/doctor` | `api/board.py:311` | `change_doctor` | 큐 |
| 87 | 앱 | POST | `/api/visits/{visit_id}/quick-start` | `api/board.py:330` | `quick_start` | 큐 |
| 88 | 앱 | POST | `/api/visits/{visit_id}/room-move` | `api/board.py:348` | `room_move` | 큐 |
| 89 | 앱 | POST | `/api/visits/{visit_id}/room-return` | `api/board.py:367` | `room_return` | 큐 |
| 90 | 앱 | POST | `/api/tasks/{task_id}/{action}` | `api/board.py:387` | `task_action` | 큐 |
| 91 | 앱 | POST | `/api/visits/{visit_id}/home` | `api/board.py:407` | `home` | 큐 |
| 92 | 앱 | PUT | `/api/board/order` | `api/board.py:424` | `order` |  |
| 93 | 앱 | GET | `/api/visits/{visit_id}/photos` | `api/board_photos.py:64` | `photos` |  |
| 94 | 앱 | POST | `/api/visits/{visit_id}/photos` | `api/board_photos.py:87` | `upload` | 큐 |
| 95 | 앱 | POST | `/api/visits/{visit_id}/photos/{photo_id}/delete` | `api/board_photos.py:120` | `delete` | 큐 |
| 96 | 앱 | GET | `/api/visits/{visit_id}/photos/{photo_id}/file` | `api/board_photos.py:138` | `file` |  |
| 97 | 앱 | GET | `/api/chat/people` | `api/chat.py:134` | `people` |  |
| 98 | 앱 | GET | `/api/chat/rooms` | `api/chat.py:147` | `rooms` |  |
| 99 | 앱 | POST | `/api/chat/rooms/direct` | `api/chat.py:160` | `open_direct` |  |
| 100 | 앱 | POST | `/api/chat/rooms` | `api/chat.py:176` | `create_group` |  |
| 101 | 앱 | POST | `/api/chat/rooms/{room_id}/members` | `api/chat.py:194` | `add_members` |  |
| 102 | 앱 | POST | `/api/chat/rooms/{room_id}/leave` | `api/chat.py:214` | `leave` |  |
| 103 | 앱 | POST | `/api/chat/rooms/{room_id}/hide` | `api/chat.py:231` | `hide` |  |
| 104 | 앱 | PUT | `/api/chat/rooms/{room_id}/mute` | `api/chat.py:248` | `mute` |  |
| 105 | 앱 | PUT | `/api/chat/rooms/{room_id}/title` | `api/chat.py:266` | `rename` |  |
| 106 | 앱 | GET | `/api/chat/rooms/{room_id}/messages` | `api/chat.py:287` | `messages` |  |
| 107 | 앱 | GET | `/api/chat/rooms/{room_id}/attachments` | `api/chat.py:317` | `attachments` |  |
| 108 | 앱 | POST | `/api/chat/rooms/{room_id}/messages` | `api/chat.py:340` | `post_message` |  |
| 109 | 앱 | PATCH | `/api/chat/messages/{message_id}` | `api/chat.py:368` | `edit_message` |  |
| 110 | 앱 | DELETE | `/api/chat/messages/{message_id}` | `api/chat.py:386` | `delete_message` |  |
| 111 | 앱 | POST | `/api/chat/messages/{message_id}/forward` | `api/chat.py:403` | `forward_message` |  |
| 112 | 앱 | POST | `/api/chat/rooms/{room_id}/read` | `api/chat.py:422` | `read` |  |
| 113 | 앱 | POST | `/api/chat/photos` | `api/chat.py:500` | `upload_photo` |  |
| 114 | 앱 | POST | `/api/chat/videos` | `api/chat.py:524` | `upload_video` |  |
| 115 | 앱 | GET | `/api/chat/stream` | `api/chat.py:570` | `stream` |  |
| 116 | 앱 | GET | `/api/chat/photos/{photo_id}` | `api/chat_attachments.py:89` | `open_photo` |  |
| 117 | 앱 | GET | `/api/chat/videos/{video_id}` | `api/chat_attachments.py:113` | `open_video` |  |
| 118 | 앱 | GET | `/api/chat/videos/{video_id}/thumbnail` | `api/chat_attachments.py:137` | `open_video_thumb` |  |
| 119 | 앱 | PUT | `/api/devices/{install_id}` | `api/devices.py:38` | `register` |  |
| 120 | 앱 | PUT | `/api/devices/{install_id}/name` | `api/devices.py:73` | `rename` |  |
| 121 | 앱 | DELETE | `/api/devices/{install_id}` | `api/devices.py:101` | `unregister` |  |
| 122 | 앱 | GET | `/api/display-targets` | `api/displays.py:71` | `targets` |  |
| 123 | 앱 | POST | `/api/visits/{visit_id}/display-requests` | `api/displays.py:86` | `create` |  |
| 124 | 앱 | POST | `/api/display-requests/{request_id}/close` | `api/displays.py:107` | `close` |  |
| 125 | 앱 | GET | `/api/display-requests/pending` | `api/displays.py:126` | `pending` |  |
| 126 | 앱 | POST | `/api/visits/{visit_id}/passport-scan` | `api/displays.py:150` | `passport_scan_save` | 큐 |
| 127 | 앱 | WEBSOCKET | `/api/interpret` | `api/interpret.py:59` | `interpret_ws` |  |
| 128 | 앱 | GET | `/api/notifications` | `api/notifications.py:48` | `listing` |  |
| 129 | 앱 | POST | `/api/notifications/read` | `api/notifications.py:61` | `read` |  |
| 130 | 앱 | GET | `/api/me/notification-settings` | `api/notifications.py:89` | `settings` |  |
| 131 | 앱 | PUT | `/api/me/notification-settings` | `api/notifications.py:104` | `put_setting` |  |
| 132 | 앱 | GET | `/api/notifications/stream` | `api/notifications.py:147` | `stream` |  |
| 133 | 앱 | GET | `/api/reservations` | `api/reservations.py:41` | `listing` |  |
| 134 | 앱 | GET | `/api/reservations/stream` | `api/reservations.py:64` | `stream` |  |
| 135 | 앱 | GET | `/api/reservations/visits/{visit_id}` | `api/reservations.py:91` | `detail` |  |
| 136 | 앱 | GET | `/api/reservations/visits/{visit_id}/passport` | `api/reservations.py:111` | `passport` |  |
| 137 | ext | GET | `/api/ext/docs` | `api/ext.py:310` | `docs` |  |
| 138 | ext | GET | `/api/ext/openapi.json` | `api/ext.py:316` | `openapi` |  |
| 139 | ext | GET | `/api/ext/menu` | `api/ext.py:325` | `menu` |  |
| 140 | ext | GET | `/api/ext/prepaid-card-products` | `api/ext.py:333` | `prepaid_card_products` |  |
| 141 | ext | POST | `/api/ext/reservations/{reservationId}/consultation-start` | `api/ext.py:342` | `consultation_start` | 큐 |
| 142 | ext | POST | `/api/ext/reservations/{reservationId}/payment-requests` | `api/ext.py:365` | `payment_request` |  |
| 143 | ext | GET | `/api/ext/clinic` | `api/ext.py:400` | `clinic` |  |
| 144 | ext | GET | `/api/ext/clinics/{clinicId}/staff` | `api/ext.py:408` | `staff` |  |
| 145 | ext | GET | `/api/ext/rooms` | `api/ext.py:418` | `rooms` |  |
| 146 | ext | GET | `/api/ext/reservations/board` | `api/ext.py:423` | `today_board` |  |
| 147 | ext | GET | `/api/ext/availability` | `api/ext.py:434` | `availability` |  |
| 148 | ext | POST | `/api/ext/customers/visits` | `api/ext.py:468` | `visits` |  |
| 149 | ext | POST | `/api/ext/customers/reservations` | `api/ext.py:485` | `reservations` |  |
| 150 | ext | POST | `/api/ext/customers/lookup` | `api/ext.py:502` | `lookup` |  |
| 151 | ext | GET | `/api/ext/reservations/{reservationId}` | `api/ext.py:551` | `reservation_detail` |  |
| 152 | ext | PUT | `/api/ext/customers/{customerId}/language` | `api/ext.py:600` | `update_language` | 큐 |
| 153 | ext | PUT | `/api/ext/reservations/{reservationId}/order-memo` | `api/ext.py:622` | `update_order_memo` | 큐 |
| 154 | ext | PUT | `/api/ext/reservations/{reservationId}/consultation-memo` | `api/ext.py:646` | `update_consultation_memo` | 큐 |
| 155 | ext | GET | `/api/ext/writes/{writeId}` | `api/ext.py:670` | `write_state` |  |
| 156 | ext | POST | `/api/ext/agency/token` | `api/ext_agency.py:115` | `agency_login` |  |
| 157 | ext | POST | `/api/ext/agency/logout` | `api/ext_agency.py:139` | `agency_logout` |  |
| 158 | ext | POST | `/api/ext/agency/customer-match` | `api/ext_agency.py:154` | `agency_match` |  |
| 159 | ext | GET | `/api/ext/agency/day-summary` | `api/ext_agency.py:168` | `agency_day` |  |
| 160 | ext | GET | `/api/ext/agency/reservations` | `api/ext_agency.py:184` | `agency_reservations_list` |  |
| 161 | ext | GET | `/api/ext/agency/reservations.xlsx` | `api/ext_agency.py:205` | `agency_reservations_xlsx` |  |
| 162 | ext | GET | `/api/ext/agency/staff` | `api/ext_agency.py:232` | `agency_staff` |  |
| 163 | ext | GET | `/api/ext/reservations/{reservationId}/checkout` | `api/ext_checkout.py:31` | `checkout` |  |
| 164 | ext | PUT | `/api/ext/reservations/{reservationId}/checkout` | `api/ext_checkout.py:37` | `save` |  |
| 165 | ext | GET | `/api/ext/agreement-templates` | `api/ext_pen_chart.py:68` | `agreement_templates` |  |
| 166 | ext | GET | `/api/ext/agreement-templates/{templateId}/image` | `api/ext_pen_chart.py:75` | `agreement_template_image` |  |
| 167 | ext | GET | `/api/ext/reservations/{reservationId}/signed-agreements` | `api/ext_pen_chart.py:94` | `signed_agreements` |  |
| 168 | ext | POST | `/api/ext/reservations/{reservationId}/signed-agreements` | `api/ext_pen_chart.py:122` | `save_signed_agreements` | 큐 |
| 169 | ext | GET | `/api/ext/reservations/{reservationId}/signed-agreements/{signedAgreementId}/image` | `api/ext_pen_chart.py:164` | `signed_agreement_image` |  |
| 170 | ext | DELETE | `/api/ext/reservations/{reservationId}/signed-agreements/{signedAgreementId}` | `api/ext_pen_chart.py:189` | `delete_signed_agreement` | 큐 |
| 171 | ext | POST | `/api/ext/reservation-requests` | `api/ext_reservation_requests.py:46` | `create_request` |  |
| 172 | ext | POST | `/api/ext/reservation-requests/{requestId}/versions` | `api/ext_reservation_requests.py:63` | `add_version` |  |
| 173 | ext | POST | `/api/ext/reservation-requests/{requestId}/withdraw` | `api/ext_reservation_requests.py:84` | `withdraw` |  |
| 174 | ext | GET | `/api/ext/reservation-requests` | `api/ext_reservation_requests.py:99` | `list_requests` |  |
| 175 | ext | GET | `/api/ext/reservation-requests/{requestId}` | `api/ext_reservation_requests.py:117` | `request_detail` |  |
| 176 | ext | POST | `/api/ext/reservation-requests/{requestId}/comments` | `api/ext_reservation_requests.py:132` | `add_comment` |  |
| 177 | ext | GET | `/api/ext/reservation-groups` | `api/ext_reservation_requests.py:150` | `reservation_groups` |  |
| 178 | ext | GET | `/api/ext/funnels` | `api/ext_reservation_requests.py:163` | `funnels` |  |
| 179 | 공개 | GET | `/api/public/questionnaire` | `api/public_questionnaire.py:90` | `load` |  |
| 180 | 공개 | POST | `/api/public/questionnaire` | `api/public_questionnaire.py:108` | `submit` | 공개 직접(큐 밖) |
| 181 | 공개 화면 | GET | `/agency` | `agency.py:63` | `agency` |  |
| 182 | 공개 화면 | GET | `/privacy` | `public_pages.py:86` | `privacy` |  |
| 183 | 공개 화면 | GET | `/support` | `public_pages.py:92` | `support` |  |
| 184 | 공개 화면 | GET | `/q` | `public_pages.py:98` | `questionnaire` |  |
| 185 | health | GET | `/health/live` | `runtime/health.py:57` | `liveness` |  |
| 186 | health | GET | `/health/ready` | `runtime/health.py:63` | `readiness` |  |
| 187 | dev kit | GET | `/dev/kit` | `kit.py:190` | `kit_page` |  |
| 188 | dev kit | GET | `/dev/kit/modal/{kind}` | `kit.py:198` | `kit_modal` |  |
| 189 | dev kit | POST | `/dev/kit/echo` | `kit.py:219` | `kit_echo` |  |
| 190 | dev kit | GET | `/dev/kit/board` | `kit_board.py:347` | `kit_board` |  |

## 2. 발견 표

경로는 `backend/` 기준, 앱은 `app/`. 재현 = 재현됨(격리 DB) / 재현됨(순수 — DB 없는 테스트 · 스니펫) / 코드 추적. 재현 파일은 `/private/tmp/day-redteam/`.

### 높음

| # | 무엇 | 재현 절차 | 근거 | 재현 |
|---|---|---|---|---|
| H1 | `sent` 로 남은 행은 다시 읽히지 않고 180초 뒤 거짓 실패 | ① 큐 종류 쓰기를 2xx 로 보냄 ② 확인 중 `EmrError` · `TimeoutError` 밖 예외(또는 회차 55초 상한 · worker 종료로 취소) → 행 `sent` ③ 다음 회차: KOS 에 값이 있어도 읽기 0번 ④ 180초 뒤 `failed(unknown_timeout)` + 실패 토스트. 사용자는 다시 올려 KOS 에 두 벌 | `services/emr_sync.py:460-462`(주석 「마무리가 다시 읽는다」) ↔ `services/write_confirm.py:384`(`unknown` 만) · `emr/outbox_delivery.py:181`(`sent` 도 stale) · `emr_sync.py:210`(회차 상한 = 잠금 60 − 5초) · SPEC-000 §2.2.3 「응답 못 받음 → `unknown` → 같은 읽기로 마무리」. 오늘 방문의 한 호출(`call`) 행은 10초 일정 조회(`outbox_confirmation.confirm`)가 구해 준다 — 큐 종류(사진 · 펜차트 · 공지 · 메모 · 개인정보 · 수납) · 오늘 밖 예약 쓰기는 구할 길이 없다 | 재현됨(격리 DB) `test_rt1_sent_stuck.py` — 1회차 `sent` · 2회차 새 읽기 0 · 3회차 `failed unknown_timeout` · 보낸 수 1 |
| H2 | ext 상담 메모: 공백 · 끝 줄바꿈이 있으면 확인이 영영 안 맞음 | `PUT /api/ext/reservations/{id}/consultation-memo {"consultationMemo":"상담 내용\n"}` → 202 → KOS 2xx → `unknown` → 180초 뒤 `failed`. 그동안 그 예약의 모든 KOS 쓰기 409. `GET /writes/{id}` 설명대로 다시 보내도 같다 | `schemas/ext_visit.py:391-397`(다듬지 않음) → `services/memo_writes.py:129`(확인 조건 = 받은 글) → `emr/kos/memo_writes.py:117`(`mapper.text` 가 앞뒤 공백 제거) → `services/memo_writes.py:179`(글자 그대로 비교). 웹은 `customer_visit_memos.py:114` 에서 `strip()` 해 안 걸린다. 공백뿐인 ext 오더 메모도 같다(`emr/kos/writes.py:455-464` · `emr/outbox_rules.py:295`) | 재현됨(순수) `test_rtB_ext_pure.py` B1 · B1b |
| H3 | 여권 스캔: 반영 대기인데 응답 · 앱이 「저장됨」 | `POST /api/visits/{v}/passport-scan`, KOS 가 6초를 넘김 → 200 `{"identity":{"status":"confirmed"},"photo":{"id":…},"writeStatus":"pending"}`. 앱은 ✓ 「저장됨」으로 넘어가고 원본 사진을 버린다. 뒤에 `failed` 면 `id_photo` · `identity_check` · 여권 칸 · 파일이 없다 | `services/passport_scan.py:367-372`(상태와 무관하게 `CONFIRMED` · `photo.id`) · `schemas/displays.py:141-146`(설명은 「반영 중이면 아직 없음」) · `app/lib/ui/scan_screen.dart:252-270` · `:528-541`(2xx 면 `ScanStage.saved` — `writeStatus` 안 읽음) · SPEC-000 §2.2.5 · §2.2.8 여권 행 | 재현됨(격리 DB) `test_rtC_passport.py::test_반영_대기인데_응답은_신분확인_confirmed_와_사진_id` (앱 쪽은 코드 추적) |
| H4 | 웹 차트 저장: 반영 대기인데 저장된 것처럼 그림 | `POST /board/visits/{v}/chart`, KOS 가 6초를 넘김 → 200 + 보낸 글 · 새 「최근 저장」 시각. DB 이력 0. 뒤에 `failed` 면 토스트 한 장뿐이고 새로 고치면 옛 글 | `services/board_charts.py:284-286`(savepoint 안에서 읽은 값을 돌려줌) · `routers/board.py:492-524`(`write_status` 안 봄). 앱은 같은 경우 값을 안 덮는다(`app/lib/state/chart_controller.dart:167-170`). 기존 테스트 `tests/day/board/test_board_chart_conflicts.py:309-317` 은 200 과 이력 0 만 봄(조용히 통과) | 재현됨(격리 DB) `test_rtC_chart_pending.py` |
| H5 | 여권번호 · 생년월일 · 성명이 쓰기 큐에 평문으로 남음 | 스캔 저장(바뀐 칸 있음) → `external_outbox` `kind=visitor_personal` 행 `body.passport` · `confirm.visitor_personal.passport` 에 값. 확인 · 실패 뒤에도 남는다 | `services/customer_personal.py:53-60` · `models/task.py:326-328`(JSONB) ↔ `models/customer.py:66`(`EncryptedText`). 비우는 코드 없음. dev 는 큐 밖 직접 호출이라 DB 에 남지 않았다 | 재현됨(격리 DB) `test_rtC_passport.py::test_여권번호가_쓰기_큐에_평문으로_남는다` |
| H6 | 확인 반영 ↔ 일정 동기화 교착 | 방문 Y 에 결과가 난(실패 등) stage 가 남아 있을 때, 방문 X 확인 반영이 X 잠금을 쥔 채 `apply_stages` 에서 Y 잠금을 잡음. 동시에 일정 동기화가 `lock_visits(오늘 방문 전부)` 로 Y → X 순서로 잡으면 PostgreSQL `deadlock detected`. 동기화가 지면 `_run` 이 잡지 않는 `DBAPIError` 로 그 회차가 죽고, 확인 쪽이 지면 H1 로 이어진다 | `services/write_confirm.py:239` → `:257` · `emr/outbox_delivery.py:291-295` → `services/write_settle.py:78`(병원 전체의 준비된 방문을 더 잠금) ↔ `emr/sync_schedules.py:167` · `services/emr_sync.py:221`(`EmrError` · `ValueError` · `OSError` 만 잡음). 보내기 길의 실패(`_apply`)와 연쇄 확인(`emr_sync.py:575-578`)은 stage 를 치우지 않고 커밋해 「준비된 stage」를 남긴다 | 재현됨(격리 DB · 함수 수준) `test_rt2_deadlock.py` — `sync: DBAPIError: deadlock detected` |

### 중간

| # | 무엇 | 재현 절차 · 영향 | 근거 | 재현 |
|---|---|---|---|---|
| M1 | `create-consultation` 본문이 HAR 과 다르고 코드 두 곳이 서로 다름 | 상담사 지정: `doctorIds` 키 없음 · 시각 `…SS.000Z`. 상담 메모(첫 상담 없음): `counselorIds: []` · `doctorIds: []` · `.000Z`. HAR: 키 7개 · 둘 다 1명 · `…SSZ`. KOS 가 거절하면 상담사 지정 · 상담 없는 예약의 상담 메모가 전부 실패 | `emr/kos/writes.py:469-481` · `emr/kos/memo_writes.py:93-107` · `services/memo_writes.py:127` ↔ `상담저장.har` #16 | 재현됨(순수 — 본문 생성 diff) · KOS 응답은 확인 안 됨 |
| M2 | 상담 기록 메모가 상담사 · 의사를 지울 수 있음 | `get-consultation` 응답에 `counselors` · `consultationDoctors` 가 없거나 이름이 다르면 `row.get(source) or []` 로 빈 배열을 보낸다. 확인은 글만 봐서 `confirmed` | `emr/kos/memo_writes.py:41-48` · `:144-155` · `services/memo_writes.py:202-203` · 읽기 HAR 없음 | 코드 추적 |
| M3 | 빈 상담 메모: SPEC ↔ 코드 | `{"consultationMemo": ""}` → 400 `consultation_memo_blank`. SPEC-000 §2.2.6 · SPEC-008 :791 은 「빈 글 = 메모 비우기로 보냄(OQ-W-9)」, 라우터 설명(`routers/api/ext.py:662`) · 어댑터 주석(`emr/kos/memo_writes.py:11`)도 「비우기」. 웹은 빈 글을 보낸다(`customer_visit_memos.py:117-118`) — ext 스키마 설명(「KOS 는 200 인데 그대로 남긴다」)이 맞다면 웹 쪽은 `unknown` 으로 끝난다 | `schemas/ext_visit.py:376-397` | 재현됨(순수 — 스키마) |
| M4 | 고객 차트 예약 메모 · 상담 메모: KOS 쪽 변경을 말없이 덮음 | KOS 에서 A→B 로 고친 직후(동기화 전) DAY 에서 C 저장 → B 사라짐. dev 는 세 종류 모두 `request_digest` 로 견줬고 SPEC §2.2.9 N-4 는 「버전 충돌 = 보내기 전 검사」 | `services/customer_visit_memos.py:126-127` · `emr/kos/writes.py:398-404` · `emr/kos/memo_writes.py:75-93`(`expectedDigest` 는 상담 기록 메모 `:137-143` 에만) | 코드 추적 |
| M5 | 연결 없는 병원의 예약 쓰기가 503 | 살아 있는 `crm_connection` 이 없는 병원에서 접수 · 변경 · 취소 · 오더 메모 · 귀가 · 예약 등록 · 예약 요청 → 503 `kos_unavailable` JSON(HTMX 인데 토스트 조각 없음). SPEC §2.2.0 은 「DAY 만 · 바로 confirmed」. 현황판 · 사진 · 공지 · 여권 · 메모는 구현돼 있다 | `services/reservation_write_base.py:87-91` · `web_errors.py:206-232`(`KosUnavailable` 없음) · `routers/reservation_detail.py:140-141` 주석과도 다름 | 코드 추적 |
| M6 | 웹: 6초 넘긴 쓰기가 「무반응」 · 빈 토스트 | 현황판 `_after` 가 `write_status` 를 안 쓴다 · 다시 누르면 409 인데 토스트 글자가 빈 값 · 6초 안 `staff_login_required` · `blocked` 도 빈 토스트. 사진: 표시 없음 → 다시 올리면 뒤에 두 벌. 공지: 200 + 옛 글로 다시 그려 쓴 글이 사라짐 | `routers/board.py:206-240` · `routers/board_messages.py:63-69` · `routers/board_photos.py:89-99` · `services/reservation_notice.py:236-251` · SPEC §2.2.5 「화면은 둘 다 반영 중」 | 코드 추적 |
| M7 | `identity_check.event_id` 가 늘 NULL | 스캔 저장 후 `identity_check` 행의 `event_id` = None. flush 전에 `event.id` 를 dict 에 담는다(dev 는 flush 뒤) | `services/passport_scan.py:309-333` | 재현됨(격리 DB) `test_rtC_passport.py` — `[None]` |
| M8 | NUL 글자 · 길이 제한 없음 → 500 | ext 언어 · 오더 메모 · 상담 메모에 `"a\u0000b"` → PostgreSQL 거절 → 500 `internal_error`(400 이어야 함). 2,000,000자 메모 · 5,000자 언어도 스키마 통과. 공개 문진 `answers` 도 같은 길 | `schemas/ext_visit.py:365-397` · `services/ext_writes.py:260-262` · `routers/api/ext.py:259-263` | 재현됨(격리 DB) `test_rtB_ext_infra.py`(연결 있음 · 없음 둘 다 `DBAPIError`) · 문진은 코드 추적 |
| M9 | 펜차트 이미지: 저장소 장애 · 파일 없음 → 500 | P2 · P5 에서 `StorageUnavailable` 이 `ServiceError` 가 아니라 ext 처리기에 안 걸림. 사진 경로는 503 · 404 | `services/pen_charts.py:527-528` ↔ `services/visit_photos.py:433-463` | 재현됨(순수) B5 |
| M10 | 펜차트 저장(P3)에 멱등 키 없음 | 커밋 뒤 응답을 잃고 다시 보내면 `confirmed` 뒤에는 새 id 로 한 벌 더(KOS · DAY). H1 · `unknown_timeout` 과 겹치면 KOS 에만 두 벌 | `services/pen_charts.py:423` · `routers/api/ext_pen_chart.py:122` | 코드 추적 |
| M11 | P5 서명본 이미지 조회 감사 누락 | SPEC-009 §4 규칙 7 「조회(P4 · P5)는 `ext_view`」. P4 는 남기고 P5 는 `actor` 를 받기만 함 | `routers/api/ext_pen_chart.py:108-120` ↔ `:173-187` | 코드 추적 |
| M12 | 데스크 수납 등록 겹침 | A 가 확인까지 끝난 뒤 B 의 KOS 읽기(최대 12초)가 끝나면 `has_open` False → 같은 `add-flow-tasks` 를 다시 넣고 `registered` 를 `registering` 으로 덮음. 잠금 뒤 버전만 견주고 상태는 다시 안 봄 | `services/consultation_checkout.py:346-421`(`:381-384` · `:418`) | 코드 추적 |
| M13 | 새 예약 · 새 고객: 결과 모름 → 실패 → 다시 누르면 KOS 에 둘 | `reserve` · `create-visitor` 가 5xx · 시간 초과면 `unknown` 인데 새 KOS id 가 없어 다시 읽을 대상이 없다(`schedule_of` = None) → 180초 뒤 `failed`. KOS 에는 생겼을 수 있다. `POST /reservations` 는 순서 키가 요청마다 새 uuid 라 서버 쪽 이중 제출 방어도 없다 | `services/write_confirm.py:86-88` · `:117-122` · `services/reservation_book.py:272-282` · SPEC §2.2.8 「만들기는 OQ-W-7」(열린 채) | 코드 추적 |
| M14 | 외부 id 가 없어 `Skipped` 면 DAY 만 반영 + `confirmed` | 연결 있는 병원에서 방 · 직원 · 방문의 KOS id 가 없으면 그 쓰기를 빼고 나머지만 보냄. 전부 빠지면 큐 행 없이 DAY 값 반영. 원칙 ④(KOS 실패면 DAY 도 실패)와 어긋남 — ext 는 같은 경우 409 `reservation_not_linked` | `services/board_transactions.py:296-338` · `:382-385` | 코드 추적 |

### 낮음

| # | 무엇 | 근거 | 재현 |
|---|---|---|---|
| L1 | `pending` 행에 나이 제한이 없다 — worker · broker 가 오래 멈췄다 돌아오면 묵은 조작([시작] 등)이 그때 KOS 로 나간다(`fail_stale` 은 `sent` · `unknown` 만) | `emr/outbox_delivery.py:181` · `emr/outbox_rules.py:116-122` | 코드 추적 |
| L2 | 개인정보 쓰기는 `get-visitor` 응답 중 17개 키만 다시 보낸다. KOS 가 통째로 덮으면 `memo` · `funnel` · 동의 칸 등이 지워진다 | `emr/kos/ext_reads.py:240-258` · `identity.py:149-152` · 쓰기 HAR 없음 | 근거 없음 |
| L3 | `get-ticket-bundles` 는 시술권이 없으면 `{}` — 수납은 이것을 `EmrError("missing checkout source")` 로 처리(이번 변경 파일 아님) | `emr/kos/checkout_receipt.py:12-16` · `checkout_tickets.py:154-156` · `펜차트 실작성2.har` #34 | 코드 추적 + HAR |
| L4 | `kos-client-uri` · `User-Agent` 가 실물과 다르다 | `emr/kos/__init__.py:83` · `:149-150` · `staff_client.py:205-213` · `client.py:65-76` | 코드 추적 + HAR |
| L5 | 첫 상담 고르기가 `createdDateTimeUtc` 를 글자로 정렬 — KOS 는 0 인 자릿수를 떼고 준다(`…T08:12Z` · `….99Z`). 같은 초에 상담 둘이면 엉뚱한 상담을 고친다 | `emr/kos/memo_writes.py:51-55` · `상담수정새로추가.har` #8 | 코드 추적 |
| L6 | KOS 4xx 를 모두 「거절」로 본다 — 429 · 408 같은 일시 오류도 `failed(kos_rejected)` | `emr/outbox_rules.py:36-41` | 코드 추적 |
| L7 | 실패 묶음 접기가 `unknown` 행을 「가는 중」으로 안 본다(`pending` · `sent` 만) | `services/reservation_request_actions.py:477` | 코드 추적 |
| L8 | 다른 병원 방문 id 에 404 보다 409 `conflict` 가 먼저 나갈 수 있고 남의 방문 잠금을 잡는다 | `services/board_transactions.py:72-83` · `board_calls.py:127-129` 외 | 코드 추적 |
| L9 | `write_stage.add_changes` 가 payload 를 통째로 UPDATE — `handoff` 커밋과 엇갈리면 `write_settled` 가 안 나간다 | `services/write_stage.py:330-349` · `write_results.py:93-99` | 코드 추적 |
| L10 | 앱 응답이 `writeStatus=pending` 인데 본문은 새 값(차트 `tasks` · `acceptedTaskIds` · 아직 없는 `callId`). 앱은 `write_settled` 를 받지 않는다 | `routers/api/board.py:220-229` · `schemas/board_charts.py:44-50` · `app/lib/state/board_controller.dart:172` | 코드 추적 |
| L11 | 조작 하나가 `event_log` 여러 행의 큐 행을 만들면 stage 는 첫 조작의 행만 보고 반영된다 — 딸린 자동 완료가 뒤에 4xx 여도 DAY 변경은 이미 반영(다음 동기화가 덮음) | `services/write_settle.py:63-73` · `board_transactions.py:399-404` | 코드 추적 |
| L12 | 설명 · 주석이 코드와 다름: P3 404 `template_not_found`(실제 400) · 없앤 `POST /api/ext/reservations` 를 가리키는 설명 · `emr/kos/__init__.py:327-328` 「Charty 상담 시작 = 시스템 토큰」 · 상담 시작 「이미 시작했으면 그 쓰기를 돌려준다」(반영 대기 중엔 409) · 고객 차트 「메모를 저장했어요」(반영 대기) | `routers/api/ext_pen_chart.py:129` · `schemas/ext.py:298-299` · `services/ext_charty.py:85-89` · `routers/customers.py:285-287` | 코드 추적 |

### migration 0037 ~ 0039

- upgrade: 읽은 범위에서 문제 없음. 0038 은 반영 대기 `partner_outbox` 행이 있으면 멈춘다(`_stop_on_pending_partner_writes`).
- downgrade(낮음 · 코드 추적): 0037 은 `visit_id IS NULL` 행만 지운다. 방문이 있는 큐 종류 행(사진 · 펜차트 · 여권 · 메모 · 수납 — `kind ≠ call`)은 남아, 옛 worker 가 `api · path · body` 를 그대로 보내려 한다. 0038 은 상담 계획 행을 모두 `status = pending` · `request_digest = NULL` 로 되돌린다.

## 3. 막힘 확인 (가설 → 방어 있음)

- 다른 병원의 `writeId` · 예약 · 고객 · 양식 · 서명본 id → 병원 조건으로 404.
- 같은 대상 더블 클릭 · 동시 요청 → 순서 키 advisory 잠금 + `has_open` 으로 둘째는 409(현황판 · 예약 상세 · 사진 · 여권 · 메모 · 공지 · 예약 요청 · ext).
- 같은 행 두 번 보내기 → `pending → sent` 조건부 UPDATE 로 옮긴 쪽만 보낸다.
- 종류별 확인(사진 · 메모 · 수납 · 공지 · 개인정보)은 KOS 읽기를 끝낸 뒤에 세션을 연다 — 읽는 동안 병원 · 방문 잠금을 쥐지 않는다.
- `reserve` · `create-visitor` 가 2xx 인데 새 id 가 없으면 `failed` 가 아니라 `unknown`(`emr/outbox_delivery.py:431-452`).
- 공개 경로 쓰기는 문진 제출 하나뿐 · 큐는 내부 경로만 받는다(`emr/kos/writes.py:133`) · `SYSTEM_ORIGIN_EVENTS` 에서 차티 상담 시작이 빠져 있다 — SPEC §2.2.2 와 같다.
- `change-consultation-information` 본문에 `result` 가 없는 것 → HAR `상담수정새로추가.har` #0 도 키 5개(`result` 없음)라 일치.
- P3 파일 0장 · 개수 다름 · 형식 · 5MB · 깨진 multipart → 400 / 413 · 실패한 올리기의 파일은 회차 끝에 지움.
- 수납 같은 키 다른 본문 409 · 금액 음수 · 할인 초과 400 · 공개 문진 토큰 · IP 한도 · 겹친 제출 409.
- stage 반영의 유일 제약 충돌 → `visit_task_staff` · `doctor_call_task` 는 복합 PK 라 upsert 로 흡수된다.
- 수납 `_lock_visit` → 순서 키 재잠금은 같은 순서(병원 → 순서 키 → 방문)다.

## 4. 확인 안 됨

- KOS 가 실제로 어떻게 답하는지 전부(실서버 금지) — `create-consultation` 의 빠진 `doctorIds` · 빈 `counselorIds` · `.000Z`, 메모의 앞뒤 공백 · `\r\n`, 빈 `content.text`, 이미 지운 이미지 id 의 `delete-visitor-images`, `get-consultation` 응답 모양.
- `Authorization` 헤더 모양 · 토큰 종류(HAR 에 없음).
- 「근거 없음」 쓰기 전부의 본문 · 응답(현황판 쓰기 · 예약 만들기 · 변경 · 새 고객 · 공지 · 개인정보 · 문진 · 로그인).
- DAY 가 올린 `fileName`(32 hex)이 `get-visitor-images` 에 그대로 돌아오는지 · PNG 서명본 · 고객 이름의 `/` · 특수문자가 presigned 에 미치는 영향.
- H6 교착의 실제 빈도 — 함수 수준 재현만 했다(실제 회차 둘을 겹쳐 돌리지는 않음).
- H3 · L10 의 앱 화면 — Dart 코드는 읽기만 했다(앱 실행 안 함).
- M4 · M5 · M6 · M10 ~ M14 · L 전부 — 코드 추적만.
- migration downgrade 를 데이터가 든 DB 에서 돌려 보지 않았다.
- 채팅 · 알림 · 기기 · 통역 `/api`, `reservation_displays`, 에이전시 · 예약 요청 ext 경로는 이번 변경에 닿지 않아 깊이 읽지 않았다. 권한 · CSRF · 세션 만료는 라우터의 호출 유무만 봤다(빠진 곳은 못 찾음).
- SSE `write_settled` 가 HTTP 응답보다 먼저 브라우저에 닿는 경우 · `change_schedule` 확인 뒤 동행 정리 예외.

## 5. 재현 자료

`/private/tmp/day-redteam/` — `conftest.py`(레포 fixture 가져오기) · `test_rt1_sent_stuck.py`(H1) · `test_rt2_deadlock.py`(H6) · `test_rtB_ext_pure.py`(H2 · M8 · M9) · `test_rtB_ext_infra.py`(M8) · `test_rtC_chart_pending.py`(H4) · `test_rtC_passport.py`(H3 · H5 · M7).

실행: 레포 루트에서 `scripts/test.sh -c pyproject.toml --rootdir . /private/tmp/day-redteam/<파일> -q -s -p no:cacheprovider`(순수 파일은 `PYTHONPATH=backend uv run --frozen pytest -c /dev/null <파일>`). 모든 테스트는 **통과하면 결함이 재현된 것**이다 — 결과: 격리 DB 8개 통과 · 순수 4개 통과.
