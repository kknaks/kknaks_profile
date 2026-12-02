# research-1 — DAY ↔ KOS 호출 전수조사 (새 원칙 5줄 대조)

- 조사: day `researcher` · 2026-12-01 · 읽기 전용
- 코드 기준: `CENTURION_DAY` `origin/dev` = `8f13d7ba` — 아래 `파일:줄` 은 전부 이 ref 의 `backend/day/` 밑(다른 뿌리는 따로 적음)
- 스펙 기준: `mediness-mediness` `origin/main` = `ae8effbc` — `products/day/20-spec/…`
- 펜차트 원본: `reference/2026-12-01-pen-chart/`(HAR 4종 · catalog 2벌). 서명 값 · 토큰 · 고객 이름은 옮기지 않았다(경로 · 칸 이름 · 모양만)
- KOS 실서버 · DAY 서버 · DB 접속 없음. 로그인 없음.

## 요약

1. **가장 큰 어긋남 = 원칙 3 · 4.** 지금 쓰기는 전부 「DAY 먼저 커밋 → 응답 → 나중에 KOS」다(현황판 · 예약 상세 · ext 3종 · 사진 · 삭제). KOS 4xx 여도 DAY 값은 이미 바뀌어 있고, **되돌리는 코드는 한 곳도 없다**(실패 = `failed` + 토스트 + 사람의 [다시 시도] · 그 뒤 10초 동기화가 KOS 값으로 덮음). 「KOS 실패면 우리도 실패」를 지키는 것은 공지 저장 · 여권 고객 수정 둘뿐이다.
2. **가장 큰 작업 = 현황판 쓰기 확인.** 현황판 쓰기(`emr/kos/writes.py` 동작 표 26행 중 20행)는 2xx 뒤 다시 읽지 않고 **10초 일정 조회**(`outbox.confirm`)만 확인한다. 즉시 확인은 예약 상세 쓰기(D53 · 1초×6초)와 「방 배정」 만들기 연쇄(0.5초×3)뿐이다. 다시 읽을 API(`get-schedule-detail`)와 사본 반영 함수(`apply_visit_tasks`)는 이미 있으나 **방문 칸(단계 `flow_step`)을 그 경로로 확인하는 함수는 없다**.
3. **큐가 방문에 묶여 있다.** `external_outbox.visit_id` NOT NULL · `(visit_id, seq)` 유일 · advisory lock 키 = 방문 · 발송 · 확인 · 막힘(`_block_later`) 전부 방문 단위. 공지(병원 · 날짜) · ext 언어(고객) · 펜차트/사진(파일)을 받으려면 순서 키 · 본문 모양 · 확인 방식을 넓혀야 한다.
4. **계정 섞임.** 직원 토큰으로 하는 **읽기**가 6종(사진 목록 · 코드 · 서명 주소 · 공지 다시 읽기 · 여권 `get-visitor` · 사진 가져오기) — 원칙 1 로 시스템 계정이 된다. 시스템 계정으로 하는 **쓰기**가 ext 4종(언어 · 오더 메모 · 상담 메모 · 예약+새 고객) + 공개 키 쓰기 3종(예약 취소 · 상담 메모 · 문진 제출).
5. **ext 직원.** `X-Ext-Staff-Id` 는 지금 「감사용 자유 글자」(`[A-Za-z0-9_.-]{1,64}`)다 — DAY 직원 id 로 검사하지 않고 `event_log.payload` 에만 남는다. 필수는 2곳(상담 시작 · 수납 요청)뿐이고 KOS 로 가는 ext 쓰기 3종은 선택이다. ext 직원 목록의 `staffId` 는 DAY `staff.id` 라 `sender_staff_id` 로 바로 쓸 수 있으나, **그 직원이 DAY 에 로그인해 있지 않으면 토큰이 없다**(토큰 = DAY 세션 1 : 1).
6. **막히는 것 ①** 직원 토큰 없음 처리 — 지금 큐는 30분 기다린다(`OUTBOX_TOKEN_WAIT_SECONDS`). 원칙 1 「직원 로그인 필요 실패」와 다르다. **②** `docs/development/backend-reliability.md:28` 「API 요청에서 외부 쓰기 완료를 기다리지 않는다」 · `AGENTS.md:110` 과 원칙 3 · 4 의 관계(요청 안에서 기다리나 · 워커가 하고 SSE 로 알리나)는 정해지지 않았다.
7. **막히는 것 ③** 공개 API 쓰기(예약 취소 `cancel-reservation`)는 직원 토큰을 쓸 수 없다(공개 키). 내부 경로가 있는지 HAR 근거 없음 — 확인 안 됨.
8. **펜차트는 기존 사진 경로를 거의 그대로 쓴다.** 다른 점 4개: `source = "AGREEMENT"` · `equipment` / `category` 칸 없음 · `memo` 빈 글자 · 응답 `{}`(id 없음 → 목록 다시 읽기). 삭제 HAR 은 없다(확인 안 됨).
9. ext `POST /reservations` 제거로 지워지는 것 = `partner_outbox` 의 `reservation` 종류 · `PartnerBooking` · 임시 고객(`is_provisional`) 흐름 · 일정 동기화의 `pending_bookings` 맞추기. 스펙 근거는 DAY-SPEC-008 범위 표 한 줄(「바로 예약 그대로 — RQ6」)뿐이다.
10. 마이그레이션에 **환경별로 다른 데이터를 넣은 선례는 없다**(33개 중 데이터 넣기 = `job_role_permission` 4건 · 전 환경 공통). 파일(이미지)을 넣은 선례도 없다.

---

## 0. 쓴 grep 명령과 결과 수

전부 `cd /Users/kknaks/git/CENTURION_DAY && R=8f13d7ba` 뒤 `git grep … $R -- <경로>`(체크아웃 안 건드림).

| # | 명령(정규식) | 범위 | 결과 |
|---|---|---|---|
| G1 | `-nE '"[a-z0-9/_-]+/(queries\|commands)/[a-z0-9-]+"'` | `backend/day backend/common scripts` | **12 파일 · 96 줄** — `emr/kos/__init__.py` 9 · `agreements.py` 2 · `client.py` 5 · `demo/kos_board.py` 16 · `ext_reads.py` 10 · `hospital_reads.py` 7 · `identity.py` 4 · `notices.py` 4 · `photos.py` 6 · `sale_reads.py` 12 · `staff_client.py` 3 · `writes.py` 18. **`emr/kos/` 밖 0건** · `scripts/` · `backend/common` 0건 |
| G1' | (정규식이 놓친 1건 — 파일 통독으로 찾음) | `emr/kos/identity.py:36` | `visitor/questionnaire/v1/queries/get-questionnaire-submit/legacy`(끝이 `/legacy`) |
| G2 | `-nE '\.internal\(\|\.open\(\|\.outside_tenant\(\|client\.call\('` | `backend/day`(`emr/kos/demo` 제외) | KOS 호출 **37 줄 · 7 파일** — `__init__.py` 5 · `agreements.py` 3 · `ext_reads.py` 14 · `hospital_reads.py` 7 · `identity.py` 5 · `notices.py` 1 · `sale_reads.py` 2. (그 밖 6줄은 KOS 아님 — `chat.py` · `speaker.py` · `day.js` · `htmx`) |
| G3 | `-nE 'writer\.call\(\|_photo_call\(\|\.put_bytes\(\|\.get_bytes\(\|writer\(\)\.call\('` | 같음 | 직원 토큰 호출 **17 줄 · 4 파일** — `__init__.py:279` · `identity.py:117 · 133` · `notices.py:76 · 82 · 91 · 96` · `photos.py:58 ~ 127`(10줄) |
| G4 | `-nE '\.send\('` | 같음 | KOS = `emr/outbox_delivery.py:122 · 131` 2줄(나머지는 Soniox · 푸시) |
| G5 | `-nE 'system_write_token\|internal_token\(\|open_token\('` | 같음 | 시스템 토큰을 **쓰기에** 쓰는 곳 = `emr/outbox_delivery.py:103 · 126` · `emr/kos/ext_reads.py:320` |
| G6 | `-nE 'outbox\.enqueue\(\|[^_]enqueue\(\|_enqueue\(\|queue_writes'` | `backend/day`(`emr/kos` 제외) | 큐 적재 **8 곳** — `services/board_transactions.py:288` · `board_rooms.py:334 · 358` · `board_room_assign.py:418 · 541` · `kos_calls.py:400` · `reservation_care_writes.py:116` · `reservation_write_base.py:282`(← `queue_writes` 부르는 5곳: `reservation_book.py:281` · `reservation_request_actions.py:421` · `reservation_writes.py:210 · 256 · 280`) |
| G7 | `-nE 'adapter\.(fetch_\|find_\|send_\|read_\|check_\|create_\|prepare_\|update_customer\|questionnaire\|submit_\|photo_codes\|visit_photos\|upload_photo\|register_photos\|delete_photos\|download_photos\|staff_notices\|create_notice\|change_notice\|delete_notice\|release_own)'` | 같음 | 어댑터 호출 **87 줄 · 23 파일**(§1 표의 「부르는 DAY 코드」 칸) |
| G8 | `-nE 'KosStaffAuthenticator\|\.sign_in\(\|\.user_tenants\(\|\.user_account\(\|\.active_sign_ins\(\|\.revoke_sign_in\('` | 같음 | 직원 로그인 = `services/auth.py:275 · 363 · 412 · 472 · 521` |
| G9 | `-lE 'kos-solution\|KosClient\|KosAdapter\|build_adapter\|adapter_for\|kos_internal_api_base'` | `scripts app/lib backend/runtime backend/common` | **0 건** — 앱(Flutter) · 스크립트 · runtime 은 KOS 를 직접 부르지 않는다 |
| G10 | `-nE 'reflecting\|pending_write\|pending_version\|OutboxStatus\.(PENDING\|SENT)\|…'` | `backend/day/*.py`(`emr/outbox_*` 제외) | §4 표 |
| G11 | `-cE 'PartnerOutbox\|partner_outbox\|run_partner_outbox\|sync_partner_guards\|partner_guards\|send_partner_field\|read_partner_field\|PartnerField'` | `backend scripts docs` | **29 파일**(§7) |
| G12 | `-cE 'ExtReservationRequest\|ExtReservationResponse\|PartnerBooking\|send_partner_booking\|…\|is_provisional\|booking_sent\|customer_sent'` | `backend scripts docs app` | **21 파일**(§7) |

`emr/kos/demo/`(16 줄)는 데모 테넌트 시드 전용이다(`demo/kos_board.py:132 ~ 371` — 시스템 계정 · 공개 키로 KOS 데모 지점에 예약 · 접수 · 구매를 **직접** 만든다 · 키가 데모인지 `check_open_key_is_demo` 로 가드 · 입구 = `scripts/seed_demo_board.py`). 운영 경로가 아니라 §1 표에서 한 행(R-99)으로만 둔다.

---

## §1. 호출 전수표

칸 뜻 — **계정**: 시스템(= 병원 연결의 sign-in 계정 `KosClient.internal` · Redis 공유 토큰) / 직원(= 그 DAY 세션의 `external_session.access_token` · `KosStaffWriter.call`) / 공개(= `open_api_key` → `exchange-token`) / 없음. **경로**: `EO` = `external_outbox` · `PO` = `partner_outbox` · 직접 = 큐 없음. **저장 순서**: DAY 먼저 = DAY 값 커밋 뒤 KOS.

### 1-A. 로그인 · 토큰 (읽기/쓰기 구분 밖)

| # | KOS 경로 | 부르는 코드 | 입구 | 계정 | 비고 |
|---|---|---|---|---|---|
| A-1 | `open/authorization/commands/exchange-token` | `emr/kos/client.py:349 ~ 359` | 공개 호출 첫 회 · 401 뒤 | 공개 키 | 만료 시각 없음 → 401 이면 다시 |
| A-2 | `common/v1/user/commands/sign-in` | `emr/kos/client.py:453 ~ 478`(시스템) · `emr/kos/staff_client.py:116 ~ 132`(직원 · `services/auth.py:363`) | 동기화 워커 · API(공유 토큰 없을 때) / 웹 · 앱 로그인 | 시스템 / 직원 이메일 · 비밀번호 | 시스템 = 만료 10분 전 새로(`REFRESH_BEFORE` `client.py:59`) |
| A-3 | `v1/account/queries/get-user-account` | `client.py:540 ~ 550` · `staff_client.py:150 ~ 171`(`auth.py:521`) | sign-in 직후 | 시스템 / 직원 | 시스템 계정 id = `data.id` |
| A-4 | `common/v1/tenant/queries/get-user-tenants` | `staff_client.py:134 ~ 148`(`auth.py:275`) · `hospital_reads.py:73` | 로그인 병원 고르기 / 1시간 KOS 키 회차 | 직원 / 시스템 | |
| A-5 | `common/user/v1/queries/get-active-sign-ins` | `client.py:215 ~ 235`(`:493 · 525` · `auth.py:412`) | 시스템 sign-in 이 5기기로 막힘 / 직원 기기 선택 화면 | 이메일 · 비밀번호(토큰 없음) | |
| A-6 | `common/user/v1/commands/revoke-active-sign-in` | `client.py:238 ~ 256`(`:501 · 534` · `auth.py:472`) | 같음 · 백필 끝 | 이메일 · 비밀번호 | 시스템 = 같은 UA 중 가장 오래된 1개만(`client.py:480 ~ 515`) |

### 1-B. 읽기

| # | KOS 경로 | 부르는 코드 | 입구 | 계정 | 주기 · 방식 |
|---|---|---|---|---|---|
| R-1 | `schedule/zone/v1/queries/get-zones` · `…/zone/room/v1/queries/get-rooms` · `schedule/group/v1/queries/get-reservation-groups` · `role/v2/queries/get-roles` · `account/v2/queries/get-accounts` · `meta/codes/v1/queries/get-codes`(`VISITOR_CATEGORY` · `FUNNEL_CATEGORY` · `FUNNEL`) | `emr/kos/__init__.py:129 ~ 198`(`fetch_master`) ← `services/emr_sync.py:239` | 주기 `day.emr.sync_master`(3600초 `common/config.py:125`) | 시스템 | 워커 |
| R-2 | `schedule/v2/queries/get-schedules-grouped-by-zone`(+ 처음에 `get-zones`) | `__init__.py:200 ~ 246` ← `emr_sync.py:271` · `emr_date_sync.py:182` · `ext_sync.py:97` · `emr_backfill.py:281 · 296` | 주기 `day.emr.sync_schedules`(10초 `config.py:124`) · 다른 날짜 최신화 · ext 날짜 새로고침 · 백필 | 시스템 | 워커 |
| R-3 | `schedule/v1/queries/get-schedule-detail`(작업만) | `__init__.py:248 ~ 256`(`fetch_visit_tasks`) ← `emr_sync.py:493 · 537`(연쇄) · `services/board_charts.py:114`(차트 저장 전 「KOS 지금 값」) | 쓰기 큐 회차 · 차트 저장 요청(API) | 시스템 | 워커 / 요청 안(transaction 밖) |
| R-4 | `schedule/v1/queries/get-schedule-detail`(방문 전체) | `emr/kos/ext_reads.py:121 ~ 128`(`fetch_ext_visit`) ← `services/reservation_confirm.py:145` · `ext_sync.py:277` · `ext_delivery.py:330` | D53 즉시 확인 · ext 상세 새로고침 · ext 예약 확인 | 시스템 | 워커 |
| R-5 | `visitor/v2/queries/get-visitor` | `ext_reads.py:96 ~ 99`(`fetch_ext_customer`) ← `reservation_confirm.py:138` · `reservation_book.py:222 · 237` · `ext_sync.py:356` · `ext_delivery.py:262` ; `ext_reads.py:112 · 261 · 291` ; `identity.py:153`(문진 미리 채움) | D53 · 예약 등록(요청 안) · ext · 고객 문진 웹(공개 요청) | 시스템 | 요청 안 / 워커 |
| R-5s | `visitor/v2/queries/get-visitor` — **직원 토큰** | `emr/kos/identity.py:113 ~ 121`(`_staff_visitor`) ← `:126 · 134` | 앱 여권 스캔(`routers/api/displays.py:173`) | **직원** | 요청 안 · 쓰기 앞뒤 2회 |
| R-6 | `visitor/v2/queries/get-visitors` | `ext_reads.py:63 ~ 94`(`find_ext_customers`) · `sale_reads.py:347`(`fetch_customer_page`) | ext 고객 찾기 · ext 예약 대조 · 1시간 KOS 키 회차 · 백필 | 시스템 | 워커 |
| R-7 | `schedule/open/v1/queries/get-schedules-by-visitor` | `ext_reads.py:101 ~ 119` ← `ext_sync.py:244` · `ext_delivery.py:308` | ext 고객 이력 · ext 예약 대조 | **공개 키** | 워커 |
| R-8 | `visitor/v1/queries/find-duplicated-visitor` | `__init__.py:281 ~ 285` ← `reservation_book.py:231` · `reservation_request_actions.py:239` ; `ext_reads.py:304 ~ 308` ← `ext_delivery.py:256` | 예약 등록 · 예약 요청 [예약 생성](요청 안) · ext 예약(워커) | 시스템 | |
| R-9 | 메뉴 · 구매 · 시술권 · 선불카드 — `procedure-menu/categories/queries/get-categories` · `…/products/queries/get-products` · `procedure-menu/v2/queries/get-procedures` · `schedule/etcetera-tasks/v1/queries/get-etcetera-tasks` · `procedure-menu/prepaid-card-product/v1/queries/get-prepaid-card-product` · `procedure-menu/etcetera-products/v1/queries/get-etcetera-products` · `purchase/v1/queries/get-purchase-summaries` · `ticket/v1/queries/get-ticket-bundles` · `purchase/prepaid-card/v1/queries/get-prepaid-card-summaries` · `…/get-prepaid-card-charging-events` · `…/get-prepaid-card-visitors` | `emr/kos/sale_reads.py:52 ~ 67 · 128 ~ 347` ← `emr_sale_sync.py:273 ~ 413` · `emr_date_sync.py:151 ~ 189` · `ext_sync.py:382 · 383` · `reservation_care_writes.py:468 ~ 470`(`procedure_task_bodies` · [시술 대기] 요청 안) · 백필 | 기준 정보 뒤 · 일정 회차 뒤 별도 태스크 · ext · 화면 요청 | 시스템(`__init__.py:18` 「내부만」 — 개별 호출의 `api` 인자를 줄마다 대조하진 않음) | 워커 / 요청 안 |
| R-10 | 병원 설정 — `v1/hospital/queries/get-hospital` · `schedule/default-operation-time/v1/queries/get-default-operation-timetable` · `…/get-default-days-off` · `schedule/group/v1/queries/get-reservation-group-days-offs` · `schedule/reservation-rule/v1/queries/get-reservation-rule-summaries` · `…/get-reservation-rule` | `emr/kos/hospital_reads.py:57 ~ 140` ← `emr_kos_keys.py:236` · 백필 | 1시간(기준 정보 뒤) | 시스템 | 워커 |
| R-11 | `meta/notice/v1/queries/get-notices` | `emr/kos/notices.py:68 ~ 71` ← `emr/sync_notices.py:74` | 10초 일정 회차 · 날짜 최신화 | 시스템 | 워커 |
| R-11s | `meta/notice/v1/queries/get-notices` — **직원 토큰** | `notices.py:73 ~ 77`(`staff_notices`) ← `services/reservation_notice.py:222 · 247` | 웹 공지 저장(`routers/reservations.py:131`) | **직원** | 요청 안 · 쓰기 앞뒤 |
| R-12s | `meta/codes/v1/queries/get-codes`(`IMAGE_CATEGORY` · `IMAGE_EQUIPMENT`) — **직원 토큰** | `emr/kos/photos.py:61 ~ 66` ← `visit_photo_kos.py:289 · 290` · `id_photo_kos.py:97 · 105` | 사진 올리기 · 여권 사진 | **직원** | 요청 안 |
| R-13s | `image/visitor-image/v1/queries/get-visitor-images` — **직원 토큰** | `photos.py:68 ~ 81` ← `visit_photo_kos.py:244 · 330` · `visit_photo_import.py:304` · `id_photo_kos.py:130` | 사진 올린 뒤 id 찾기 · 사진 가져오기 작업 · 여권 사진 | **직원** | 요청 안 / 워커(`day.import_visit_photos`) |
| R-13 | `image/visitor-image/v1/queries/get-visitor-images` — 시스템 | `emr/kos/agreements.py:67 ~ 106` ← `services/ext_agreements.py:131` | ext `GET /reservations/{id}/signed-agreements` → 워커 `day.emr.refresh_ext` | 시스템 | 워커(요청이 10초까지 기다림 `ext_refresh.py:26 · 91 ~ 118`) |
| R-14 | `image/agreement-template/v1/queries/get-agreement-templates` · `…/get-agreement-template-categories` | `agreements.py:35 ~ 64` ← `ext_agreements.py:96` | ext `GET /agreement-templates` | 시스템 | 같음 |
| R-15s | `image/v1/commands/generate-signed-urls-with-param` + 서명 주소 `GET` — **직원 토큰** | `photos.py:113 ~ 131` ← `visit_photo_import.py:315` | 사진 탭 열기 → 가져오기 작업 | **직원**(GET 은 인증 없음) | 워커 |
| R-16 | `visitor/open/v1/queries/get-visitor-questionnaire` · `…/get-questionnaire-agreements` | `identity.py:137 ~ 148` ← `questionnaire_public.py:230` | 고객 문진 웹(공개 요청) | **공개 키** | 요청 안 |
| R-17 | `visitor/questionnaire/v1/queries/get-questionnaire-submit/legacy` | `identity.py:176 ~ 188` ← `emr_questionnaire_sync.py:99` | 일정 회차 뒤 별도 태스크 | 시스템 | 워커 |
| R-99 | (데모 시드 16경로) | `emr/kos/demo/kos_board.py:132 ~ 371` | `scripts/seed_demo_board.py` | 시스템 · 공개(데모 키 가드) | 수동 |

### 1-C. 쓰기 — `external_outbox`(EO)

공통: 적재 = 조작 transaction 안(`outbox_persistence.py:174 ~ 219`) · 커밋 뒤 `outbox_kick.send_now`(바로 발송 태스크 발행 · 실패해도 10초 주기 `services/outbox_kick.py:31 ~ 58`) · 발송 = 워커 `emr_sync.run_outbox`(`emr_sync.py:376 ~ 462`) → `send_pending` → `_send_one`(`outbox_delivery.py:224 ~ 328`) · 계정 = `sender_staff_id` 직원 토큰(`outbox_delivery.py:48 ~ 83`), 출처가 `SYSTEM_ORIGIN_EVENTS` 면 시스템(`:86 ~ 96 · 257`), `api == open` 이면 공개 키(`emr/kos/__init__.py:274 ~ 276`). **저장 순서 = 전부 DAY 먼저.**

| # | 동작 | KOS 경로(`emr/kos/writes.py`) | 적재 코드 | 입구 | 계정 | 확인 방식 | 실패 시 DAY 상태 |
|---|---|---|---|---|---|---|---|
| W-1 | 방 배정 · 방 이동 · 복귀 | `schedule/flow/v1/commands/change-tasks-room`(`:75`) | `board_rooms.py:334 · 358` · `board_transactions.py:288` · `board_room_assign.py:418`(자동) · `follow_room_assign`(연쇄) | 현황판 웹 · 앱 · 예약 상세 [방] · 동기화 | 직원 / 시스템(자동) | **10초 일정 조회**(`emr_sync.py:307` `outbox.confirm`). 연쇄 안이면 0.5초×3 상세 조회(`emr_sync.py:533 ~ 554`) | DAY 값 그대로 · `failed` + `outbox.failed` event · 뒤 `pending` 전부 `failed(BLOCKED)`(`outbox_persistence.py:289 ~ 330`) · 토스트 `kos_failed` · 다음 일정 조회가 KOS 값으로 덮음 |
| W-2 | 담당자(호출 2 · 바로 시작) | `…/change-tasks-assignees`(`:76`) | `board_transactions.py:288` | 현황판 | 직원 | 10초 | 같음 |
| W-3 | 원장 호출 · 다시 호출 | `…/call-tasks-doctors`(`:77`) | 같음 | 현황판 웹 · 앱 | 직원 | 10초 | 같음 |
| W-4 | 수락 · 담당 원장 바꾸기 | `…/change-tasks-doctors`(`:78`) | 같음 | 현황판 웹 · 앱 | 직원(대리 수락 = 누른 간호사) | 10초 | 같음 |
| W-5 | 단계 — 첫 [시작] · 시작 취소 · [귀가 대기] 2 | `schedule/v1/commands/change-flow-step`(`:79`) | 같음 · `kos_calls.py:400`(KOS 수락 = 바로 시작) | 현황판 · 동기화 | 직원 / 시스템(`task.auto_start`) | 10초 | 같음 |
| W-5r | 단계 — 예약 상세([상담 대기] · [시술 대기] · [귀가] 등) | 같은 경로 · `expect = {"reservation": {"flow_step"}}`(`reservation_care_writes.py:111 ~ 113`) | `reservation_care_writes.py:116` | 예약 상세 웹 | 직원 | **보낸 즉시 1초 간격 다시 읽기**(D53 · 상한 6초 `config.py:161 · 162`) | 같음(+ 버튼 잠금 D52) |
| W-6 | [종료] · 완료 취소 · 「방 배정」 완료 | `schedule/flow/v1/commands/change-tasks-complete`(`:80`) | `board_transactions.py:288` · `board_room_assign.py:418 · 541`(자동 완료) | 현황판 · 동기화 | 직원 / 시스템(`room_assign.auto_complete`) | 10초 | 같음 |
| W-7 | 작업 취소(상담 중 귀가) · 「방 배정」 삭제 | `schedule/v1/commands/cancel-flow-tasks`(`:81`) | `board_rooms.py` · `reservation_care_writes.py:116` | 현황판 [복귀하기] · 예약 상세 | 직원 | 10초 | 같음 |
| W-8 | 「방 배정」 만들기 · 시술권 작업 만들기 | `schedule/v1/commands/add-flow-tasks`(`:82`) | `board_rooms.py` · `reservation_care_writes.py`([시술 대기] W13) | 현황판 점유 이동 · 예약 상세 | 직원 | **2xx 직후 상세 조회 0.5초×3**(`_chain_room_assign` `emr_sync.py:465 ~ 554`) · 못 찾으면 10초 | 같음 |
| W-9 | 간호관리차트 · 의사차트 글 | `…/change-flow-tasks-assignee-memo`(`:83`) · `…/change-flow-tasks-doctor-memo`(`:84`) | `board_charts.py:273` → `_queue` | 차트 탭 웹 · 앱 | 직원 | 10초(KOS 값이 보낸 글도 앞 글도 아니면 KOS 가 이김 `outbox_rules.py:158`) | 같음 |
| W-10 | 새 고객 | `v1/visitor/commands/create-visitor`(`:88`) | `reservation_write_base.py:282` | 예약 등록 웹 · 예약 요청 [예약 생성] | 직원 | 2xx 응답 `data.id` 를 `external_ref` 에 묶음(`outbox_delivery.py:383 ~ 440`) → D53 `get-visitor` | 다시 보내지 않고 바로 `failed`(`outbox_rules.py:62 ~ 67` — 둘이 되는 것 방지) |
| W-11 | 예약 만들기 | `schedule/reservation/v2/commands/reserve`(`:89`) | 같음 | 같음 | 직원 | 응답 `scheduleId` 묶음 → D53 | 같음. **DAY `visit` 행은 KOS 확인 뒤에야 생긴다**(`outbox_persistence.py:304` 주석) — 이 행만 원칙 4 에 가깝다 |
| W-12 | 예약 변경 · 메모 · 유입 · 상담사 | `schedule/reservation/v2/commands/update-reservation`(`:90`) | `reservation_writes.py:210 · 256 · 280` · `reservation_request_actions.py:421` | 예약 상세 웹 · 예약 요청 [예약 수정] | 직원 | D53 | DAY 값 그대로 · `failed` · [다시 시도](`reservation_writes.py:360 ~ 412`) |
| W-13 | 예약 취소 | **공개** `schedule/open/v1/commands/cancel-reservation`(`:91`) | 같음 | 예약 상세 웹 · 예약 요청 [예약 취소] | **공개 키**(`__init__.py:274 ~ 276` — 직원 토큰을 안 쓴다) | D53 | 같음 |
| W-14 | 접수 | `schedule/v1/commands/recept`(`:93`) | `reservation_care_writes.py:116` | 예약 상세 웹 | 직원 | D53 | 같음 |
| W-15 | 상담 만들기 · 상담사 바꾸기 | `consultation/v1/commands/create-consultation`(`:94`) · `…/change-consultation-counselors`(`:95`) | 같음 | 예약 상세 웹 | 직원 | D53 | 같음 |
| W-16 | 오더 메모 | `schedule/v1/commands/change-order-memo`(`:96`) | 같음(`independent` — 실패해도 뒤 쓰기 안 막음 `outbox_rules.py:72`) | 예약 상세 웹 | 직원 | D53 | 같음 |

현황판 행(W-1 ~ W-9)의 적재는 전부 `board_transactions._queue`(`:255 ~ 303` — 안에서 `outbox.enqueue` `:288`) 또는 `_queue_simple`(`:319 ~ 333`)을 거친다. 부르는 곳 = `board_calls.py:161 · 224 · 292 · 311`(호출 · 수락 · 원장 바꾸기) · `board_tasks.py:127 · 160 · 199 · 229 · 283 · 360`(시작 · 종료 · 취소 · 귀가 대기) · `board_quick_start.py:181`(바로 시작) · `board_rooms.py:158 · 269`(방 옮기기 · 복귀) · `board_charts.py:273`(차트 글). 표의 「적재 코드」 칸 `board_transactions.py:288` 은 이 묶음을 뜻한다.

### 1-D. 쓰기 — `partner_outbox`(PO)

공통: 적재 = ext 요청 transaction 안(`services/ext_writes.py:63 ~ 100`) · ext 응답 202 · 발송 = **`external_outbox` 회차 끝에 얹혀 한 회차에 1건**(`emr_sync.py:452` → `ext_delivery.py:51 ~ 88` · `limit(1)` · 6초 상한) · **전용 kick 없음**(ext 쓰기만 있으면 다음 10초 주기) · 계정 = 시스템(`ext_reads.py:249` 「system identity」).

| # | 동작 | KOS 경로 | 코드 | 입구 | 계정 | 저장 순서 | 확인 | 실패 시 |
|---|---|---|---|---|---|---|---|---|
| P-1 | 고객 언어 | (읽기 `get-visitor`) → `visitor/v2/commands/update-visitor-personal-information`(개인정보 키 전부 + `language`) | `ext_reads.py:259 ~ 271` ← `ext_delivery.py:169 ~ 195` · 적재 `ext_writes.py:102 ~ 125` | ext `PUT /customers/{id}/language`(`routers/api/ext.py:640`) | **시스템** | DAY 먼저(`customer.language` `ext_writes.py:123`) | **회차 안** — 보내기 전 읽고 · 보낸 뒤 다시 읽어 같으면 `confirmed`(`ext_delivery.py:188 ~ 195`) | 4xx(400 · 404 · 409 · 422) 또는 3회 → `failed`(`:131 ~ 149`). **DAY 값 안 되돌림** · ext 에 알릴 길 없음(202 이미 나감) |
| P-2 | 오더 메모 | `schedule/v1/commands/change-order-memo` | `ext_reads.py:272 ~ 279` · 적재 `ext_writes.py:127 ~ 138` | ext `PUT /reservations/{id}/order-memo`(`ext.py:655`) | **시스템** | DAY 먼저(`visit.procedure_order_note`) | 회차 안(`get-schedule-detail` `orderMemo`) | 같음 |
| P-3 | 상담 메모 | **공개** `schedule/open/v1/commands/update-schedule-consultation-info` | `ext_reads.py:280 ~ 287` | ext `PUT /reservations/{id}/consultation-memo`(`ext.py:672`) | **공개 키** | DAY 먼저(`visit.consultation_info_note`) | 회차 안(`get-schedule-detail` `consultation.consultationMemo`) | 같음 |
| P-4 | ext 예약(+ 새 고객) | `find-duplicated-visitor` → `v1/visitor/commands/create-visitor` → `schedule/reservation/v2/commands/reserve` | `ext_reads.py:304 ~ 356` ← `ext_delivery.py:236 ~ 335` · 적재 `ext_writes.py:155 ~ 252` | ext `POST /reservations`(`ext.py:621`) | **시스템**(예약 담당자 = 시스템 계정 id `ext_reads.py:325 ~ 331`) | DAY 먼저 — `visit` · 임시 `customer`(`is_provisional`) · `visit_occupied_resource` 를 먼저 만든다 | 회차 안(`get-visitor` · `get-schedule-detail`) · 중간 단계 표시 = `last_error` 칸(`customer_sent` · `booking_sent`) | 실패면 그 `visit` 을 `canceled` 로(`ext_delivery.py:110 ~ 118`) |

`partner_outbox` 의 사본 보호: 반영 대기 · 방금 확인된 행의 칸(`language` · `consultation_info_note`)을 동기화가 덮지 않게 가린다(`emr/sync_partner_guards.py:24 ~ 85` · `sync_schedules.py:212 · 371`).

### 1-E. 쓰기 — 큐 없는 직접 호출

| # | 동작 | KOS 경로 | 코드 | 입구 | 계정 | 저장 순서 | 확인 | 실패 시 |
|---|---|---|---|---|---|---|---|---|
| D-1 | 공지 만들기 · 고치기 · 지우기 | `meta/notice/v1/commands/create-notice` · `…/change-content` · `…/delete-notice` | `emr/kos/notices.py:79 ~ 96` ← `services/reservation_notice.py:175 ~ 190 · 193 ~ 282` | 웹 `PUT /reservations/notice`(`routers/reservations.py:131`) | 직원(세션 토큰 `:149 ~ 160`) | **KOS 먼저** — 성공 뒤 사본 | **보낸 즉시 다시 읽기**(`:247` · 직원 토큰) → `apply_notices` | 4xx = 409 `kos_rejected` · 5xx/무응답 = 503 `kos_unavailable` · 401 = 세션 끝 + 401(`:228 ~ 245`). DAY 안 바뀜 |
| D-2 | 여권 스캔 고객 수정 | `visitor/v2/commands/update-visitor-personal-information` | `emr/kos/identity.py:123 ~ 135` ← `services/passport_scan.py:317 ~ 334` | 앱 `/api` 여권 스캔(`routers/api/displays.py:173`) | 직원(요청 세션 — 태블릿이면 그 기기의 코디 계정 `passport_scan.py:9 ~ 10`) | **KOS 먼저** — 「실패면 아무것도 저장하지 않는다」(`:9 ~ 11`) | 보낸 즉시 `get-visitor` 다시 읽기(직원 토큰) → `customer` 사본 | 503 · 401(세션 끝) |
| D-3 | 여권 사진 올리기 · 다시 올리기 | `get-codes` ×2 → `image/v1/commands/generate-presigned-url` → S3 `PUT` → `image/visitor-image/v1/commands/register-visitor-images` → `get-visitor-images` | `services/id_photo_kos.py:83 ~ 139` ← `passport_scan.py` `_upload` · `kos_retry`(`:447`) | 앱 여권 스캔 · [사진 다시 올리기](`routers/api/displays.py:202`) | 직원 | **DAY 먼저**(`id_photo` 행 커밋 뒤) | 보낸 즉시 목록에서 uuid 자리로 id 찾기 | DAY 행 남김 · `kosSynced = false` · 사람이 다시 |
| D-4 | 시술전후사진 올리기 · 다시 시도 | 같은 5단계(여러 장을 `register` 1회로) | `services/visit_photo_kos.py:269 ~ 342` ← `visit_photos.py:195 ~ 230 · 362 · 501` | 웹 `routers/board_photos.py:146 · 191` · 앱 `routers/api/board_photos.py:98 · 145` | 직원 | **DAY 먼저**(저장소 + `visit_photo` 행 커밋 → KOS) | 보낸 즉시 목록 다시 읽기 | DAY 행 남김 · 「KOS 미반영」(살아 있는 `external_ref` 없음) · 200 + 토스트 · 401 = 세션 끝 |
| D-5 | 시술전후사진 삭제 | `image/visitor-image/v1/commands/delete-visitor-images` | `photos.py:110 ~ 111` ← `visit_photos.py:430 ~ 459`(화면) · `visit_photo_import.py:464`(가져오기 작업의 「다시 지우기」) | 웹 · 앱 삭제 · 사진 탭 열기 | 직원 | **DAY 먼저**(소프트 삭제 커밋 → KOS) | **없음**(2xx 면 `external_ref` 소프트 삭제) | DAY 는 지워진 채 · 「KOS 삭제 안 됨」 → 다음 탭 열기 때 다시 |
| D-6 | 문진 제출 · [다시 보내기] | **공개** `visitor/open/v1/commands/submit-visitor-questionnaire` | `identity.py:168 ~ 174` ← `services/questionnaire_kos.py:111` | 고객 문진 웹(공개 `routers/api/public_questionnaire.py:136` · 응답 뒤 background) · 직원 [다시 보내기](`routers/reservation_displays.py:165`) | **공개 키** | **DAY 먼저**(`questionnaire_history` `crm_status = sending`) | 없음(응답 `questionnaireId` 를 `external_ref` 에) | `failed` + `crm_error` · 사람 [다시 보내기] |

---

## §2. 원칙 대조 — 어긋나는 곳 · 바꿀 지점 · 사용자가 보는 변화

「어긋남」 칸의 숫자 = 원칙 번호. 「보는 변화」는 **이 원칙이면 이렇게 바뀐다**까지만(설계 아님).

| 행 | 어긋남 | 바꿀 지점(파일 · 함수) | 사용자가 보는 변화 |
|---|---|---|---|
| W-1 ~ W-9(현황판) | **3**(10초 동기화가 확인) · **4**(DAY 먼저 · 되돌림 없음) | 확인: `emr_sync.run_outbox`(`:383 ~ 460`) · `reservation_confirm.confirm_sent`(`:55 ~ 114` — 지금 `is_reservation_write` 인 것만) · `outbox_confirmation.sent_reservation_writes`(`:126 ~ 141`) / 판정: `outbox_rules.decide_after_send`(`:50 ~ 69`) · `decide_on_poll`(`:102 ~ 130`) / DAY 반영 시점: `services/board_*.py` 조작 함수들이 `_flow` · 작업 행을 바꾸고 `_finish` 가 커밋(`board_transactions.py:336 ~ 374`) | [복귀하기] · 시작 취소 · 「방 배정」 자동 완료가 **10초 뒤 → 1초 안팎**. KOS 가 4xx 면 카드 값이 **바뀌지 않거나 되돌아가고**(지금은 바뀐 채 실패 토스트 + 10초 뒤 KOS 값으로 조용히 돌아감) · 「반영 중」 표시 시간이 짧아짐 |
| W-5 · W-6 · W-1(시스템 출처) | 원칙 1 과 **맞음**(자동 조작만 시스템) | — | 변화 없음. 목록은 §6 |
| W-5r · W-10 ~ W-16(예약 상세) | **4**(DAY 먼저 · 단 W-11 새 예약은 KOS 확인 뒤 `visit` 생김) · 3 은 대체로 맞음(1초 다시 읽기) — 다만 「4xx = 그 자리 실패」가 아니라 **3번 다시 보냄**(`MAX_ATTEMPTS = 3` `outbox_persistence.py:24`) | `outbox_rules._retry_or_fail`(`:36 ~ 47`) · `decide_after_send` · `reservation_writes.*` · `reservation_care_writes.*` 의 DAY 칸 반영 | 실패가 더 빨리 뜬다(지금 4xx 도 최대 3회차 ≈ 20 ~ 30초 뒤 `failed`). [다시 시도] 버튼의 뜻이 「같은 쓰기 다시」에서 「처음부터 다시 누르기」로 바뀔 수 있음(정할 것 ⑥) |
| W-13 예약 취소 | **1**(공개 키 — 직원 아님) | `emr/kos/writes.py:91 · 131 ~ 137 · 407 ~ 412` · `emr/kos/__init__.py:274 ~ 276` | 내부 경로가 없으면 못 바꿈(확인 안 됨 — 정할 것 ③). KOS 기록의 「취소한 사람」이 달라질 수 있음 |
| P-1 언어 | **1**(시스템) · **2**(PO) · **4**(DAY 먼저) | `routers/api/ext.py:640 ~ 653` · `ext_writes.Writer.language`(`:102 ~ 125`) · `ext_delivery._field`(`:169 ~ 195`) · `ext_reads.send_partner_field`(`:253 ~ 271`) · `sync_partner_guards.protect`(`:65 ~ 85`) | ext 응답이 「202 = DAY 저장 완료」(OpenAPI 설명 `ext.py:275`)에서 **결과를 아는 응답**(성공/KOS 거절/직원 로그인 필요)으로 바뀜. `X-Ext-Staff-Id` 없으면 400 · 그 직원이 DAY 미로그인이면 실패 |
| P-2 오더 메모 | **1** · **2** · **4** | `ext.py:655 ~ 670` · `Writer.memo`(`:127 ~ 138`) · EO 쪽 같은 경로 = W-16(`writes.py:446 ~ 455` — **빈 글은 안 보냄** `:191 · 447 ~ 449`, ext 는 빈 글도 보냄 `ext_reads.py:272 ~ 279`) | 같음. 빈 오더 메모 처리가 갈림(정할 것 ⑨) |
| P-3 상담 메모 | **1**(공개 키) · **2** · **4** | `ext.py:672 ~ 689` · `ext_reads.py:280 ~ 287`. EO `writes.py` 표에 이 경로가 **없다**(`write_open` 이 막음 `:131 ~ 137`) | 같음 + 표에 새 행 필요. 공개 경로라 직원 토큰 못 씀(정할 것 ③) |
| P-4 ext 예약 | **5**(제거) | §7 | ext 가 예약을 바로 못 만든다 — 예약 요청 스레드로만 |
| D-1 공지 | **2**(큐 밖) · 1 일부(다시 읽기를 직원 토큰으로 — R-11s) · 3 · 4 는 **이미 맞음** | `services/reservation_notice.py:193 ~ 282` · `emr/kos/notices.py:73 ~ 96` · 큐: `models/task.py` `ExternalOutbox.visit_id`(NOT NULL) | 큐로 옮기면 **「409 `kos_rejected` 즉시」가 큐 상태로** 바뀔 수 있음 — 요청이 결과를 기다리면 지금과 같은 글자, 안 기다리면 「저장 중 → 실패 토스트」(정할 것 ①). 지난 날짜 409 · 길이 400 은 KOS 전 검사라 그대로 |
| D-2 여권 고객 수정 | **2** · 1 일부(R-5s 읽기) · 3 · 4 **이미 맞음** | `passport_scan.py:286 ~ 340` · `identity.py:113 ~ 135` | 큐로 옮겨도 앱 화면 동작은 같아야 함(실패면 저장 안 함). 고객 단위 쓰기라 큐의 방문 키와 안 맞음 — 여권 스캔은 방문(`visit_id`)이 있어 방문 키로 넣을 수는 있음 |
| D-3 여권 사진 | **2** · **4**(DAY 먼저 · KOS 실패해도 남김) · 1 일부(R-12s · R-13s) | `id_photo_kos.py:83 ~ 139` · `passport_scan.py` `_upload` · `kos_retry` | 지금 = 사진은 DAY 에 남고 `kosSynced = false` + [사진 다시 올리기]. 원칙 4 면 「KOS 실패 = 사진도 실패」 — **[사진 다시 올리기] 버튼이 사라지거나 뜻이 바뀜** |
| D-4 시술전후사진 올리기 | **2** · **4** · 1 일부(R-12s · R-13s) | `visit_photos.py:195 ~ 230 · 313 ~ 420 · 501 ~ 590` · `visit_photo_kos.py:269 ~ 342` | 지금 = DAY 에 저장되고 「KOS 미반영」 배지 + [다시 시도]. 원칙 4 면 **「KOS 미반영」 상태 · [다시 시도] 가 없어짐**(실패 = 그 장 안 올라감). 여러 장 중 일부만 실패하는 경우(`Registered.failed` 장 단위)가 「한 건 = DAY + KOS」와 어떻게 맞는지는 정할 것 ⑦ |
| D-5 사진 삭제 | **2** · **3**(다시 읽기 없음) · **4**(DAY 먼저) | `visit_photos.py:430 ~ 489` · `visit_photo_import._redelete`(`:422 ~ 471`) | 「KOS 삭제 안 됨」 상태가 없어짐. 가져오기 작업의 「다시 지우기」(`C25`)도 같이 없어지거나 큐 재전송으로 |
| R-13s · R-15s 사진 가져오기 | **1**(직원 토큰으로 읽기 → 시스템) | `visit_photo_import.py:242 ~ 253`(`staff_token`) · `photos.py:68 ~ 131`(`token` 인자) · `staff_client.get_bytes`(`:236 ~ 252`) | 「탭을 연 직원의 토큰이 없으면 건너뜀」(`visit_photo_import.py:14 ~ 16`)이 없어진다 — 토큰 끊긴 직원도 가져오기가 된다. 401 때 「그 작업만 멈춤」 분기도 시스템 재-sign-in 으로 |
| R-5s · R-11s · R-12s | **1**(직원 토큰 읽기) | `identity._staff_visitor` · `notices.staff_notices` · `photos.photo_codes` | 화면 변화 없음. 시스템 계정에 그 읽기 권한이 있는지는 **확인 안 됨**(지금 같은 경로를 시스템으로 읽는 곳 = `get-notices` R-11 · `get-visitor` R-5 · `get-visitor-images` R-13 · `get-codes` R-1 — 넷 다 있음) |
| D-6 문진 제출 | **1**(공개 키 · 고객 제출엔 직원이 없음) · **2** · **4**(DAY 먼저) | `questionnaire_kos.py` · `identity.py:168 ~ 174` | 고객이 누른 쓰기라 「그 직원」이 없다 — 원칙의 어느 칸인지 정할 것 ④ |
| A-* 로그인 | 해당 없음 | — | — |
| R-99 데모 시드 | 해당 없음(운영 경로 아님) — 다만 시스템 · 공개로 쓰기 | `emr/kos/demo/` | 범위에 넣을지 정할 것 ⑩ |

**원칙 1 「직원 토큰 없으면 실패」와 지금 큐의 차이**: 지금은 토큰이 없으면 `pending` 그대로 두고(`attempts` 안 올림) 그 직원이 다시 로그인하면 보낸다. 상한 `OUTBOX_TOKEN_WAIT_SECONDS` 기본 1800초(`config.py:163`) 뒤에야 `failed(NO_TOKEN)`(`outbox_rules.py:91 ~ 99` · `outbox_delivery.py:260 ~ 271`). 스펙 근거 = DAY-SPEC-001 `spec-001-login-session.md:248` 「…그 직원이 다시 로그인할 때까지 『반영 중』으로 남는다」. 직원 토큰이 401 이면 그 세션을 끝내고 쓰기는 `pending` 으로 되돌려 기다린다(`outbox_delivery.py:288 ~ 306`).

---

## §3. 쓰기별 「2xx 뒤 다시 부를 API」

「응답 모양」은 **코드가 읽는 칸 · HAR 로 본 것만**. 코드가 응답을 버리는 행은 「코드가 안 읽음 — 모양 확인 안 됨」.

| 쓰기 | 2xx 응답 본문 | 다시 부를 읽기(몸통 · 맞춰 볼 것) | 그 읽기가 DAY 에 있나 | 사본 맞추는 함수가 있나 |
|---|---|---|---|---|
| W-1 방 · W-2 담당자 · W-3 호출 · W-4 원장 · W-6 완료 · W-7 취소/삭제 · W-9 차트 글 | 코드가 안 읽음(`KosStaffWriter.send` 가 버림 `staff_client.py:201 ~ 202`) — 확인 안 됨 | `schedule/v1/queries/get-schedule-detail {scheduleId}` — 그 `sequence` 작업의 방 · 담당자 · 집도의 · 상태 · 메모 · 없음(`expect.tasks` `outbox_rules.tasks_met` `:214`) | **있음** `KosAdapter.fetch_visit_tasks`(`emr/kos/__init__.py:248 ~ 256`) | **있음** `emr.sync.apply_visit_tasks`(← `emr_sync._apply_detail` `:557 ~ 579`) + 확인 `outbox_confirmation.confirm_visit_tasks`(`:88 ~ 118` — `expect` 가 `tasks` 하나뿐인 쓰기만) |
| W-5 단계(현황판) | 코드가 안 읽음 — 확인 안 됨. 본문은 `{id, step}`(`scheduleId` 아님 `writes.py:597 ~ 599`) | `get-schedule-detail` — `flowStep` | 읽기 있음 `fetch_ext_visit`(`ext_reads.py:121 ~ 128` — 방문 전체) | 사본 반영 **있음** `ext_sync.save_visit_snapshot`(`reservation_confirm.py:147`). 확인은 `expect = {"flow_step"}`(방문 칸) — `confirm_visit_tasks` 는 안 봄 · `confirm_reservation_writes` 는 `reservation` 키가 있어야 봄(`outbox_confirmation.py:121 ~ 123 · 169`) → **현황판 단계 쓰기를 상세로 확인하는 함수는 없다**(`expect_met` 자체는 방문 칸을 볼 수 있음 `outbox_rules.py:308`) |
| W-5r 단계(예약 상세) | 같음 | 같음 | 있음 | **있음**(D53 그대로 — `reservation_confirm._schedule_of` 가 `body.id` 도 읽음 `:117 ~ 121`) |
| W-8 만들기 | 코드가 안 읽음(새 `sequence` 를 응답에서 안 받고 **상세 조회로 찾는다** — 「보내기 전에 없던 · 그 종류 id」 `outbox_rules.added_room_assign` `:182`) | `get-schedule-detail` — 새 작업 `sequence` | 있음 | 있음(`_chain_room_assign`) |
| W-10 새 고객 | `{data: {id}}` — 코드 `created_id`(`outbox_delivery.py:383 ~ 392`) · 근거 주석 「be-probe-1 §2」 | `visitor/v2/queries/get-visitor {id}` — 이름 · 생일 · 국적(`outbox_rules.visitor_fields_met` `:292`) | 있음 `fetch_ext_customer` | 있음 `ext_sync.save_customer_snapshot`(`reservation_confirm.py:140`) |
| W-11 예약 만들기 | `{scheduleId}` 또는 `{data: {scheduleId}}`(`outbox_delivery.py:391`) | `get-schedule-detail {scheduleId}` — 시간 · 그룹 · 구역 · 의사 · 메모 · 담당자 · 유입(`writes.py:368 ~ 380`). 직후 잠깐 404 가 난다(`reservation_confirm.py:87 ~ 91`) · 담당자 · 유입은 ≈1초 늦게 보임(`writes.py:367`) | 있음 | 있음 |
| W-12 변경 · W-14 접수 · W-15 상담 · W-16 오더 메모 | 코드가 안 읽음 — 확인 안 됨 | `get-schedule-detail` | 있음 | 있음(D53) |
| W-13 예약 취소 | 코드가 안 읽음(`client.open` 응답 버림) — 확인 안 됨 | `get-schedule-detail` — `status = canceled`(≈3초 늦음 `config.py:160` 주석) | 있음 | 있음 |
| P-1 언어 | 코드가 안 읽음 | `get-visitor {id}` — `language` | 있음 `read_partner_field`(`ext_reads.py:289 ~ 302`) · `fetch_ext_customer` | 값 비교만 있음(`ext_delivery.py:192 ~ 194`). 사본 반영은 `save_customer_snapshot` 을 쓰면 됨(지금 P-1 은 안 부름 — DAY 가 먼저 바꿔 둠) |
| P-2 오더 메모 | 코드가 안 읽음 | `get-schedule-detail` — `orderMemo` | 있음 | D53 경로(`expect.reservation.order_memo` `writes.py:454`) 그대로 |
| P-3 상담 메모 | 코드가 안 읽음 | `get-schedule-detail` — `consultation.consultationMemo`(`ext_reads.py:302`) | 읽기 있음 | `reservation_met`(`outbox_rules.py:238`)이 이 칸을 보는지 **확인 안 됨**(`expect` 문서 `writes.py:47 ~ 49` 의 칸 목록에 상담 메모 없음) |
| D-1 공지 | create = `{data: Notice}`(새 id — `mapper_notice.created_id`) · change/delete = `{}`(`notices.py:5 ~ 7` 주석 · 조사 research-notice-1) | `meta/notice/v1/queries/get-notices {startDateTimeUtc, endDateTimeUtc, deleted: false}` — 그 날짜 공지 id · 글 | **있음** — 시스템 `fetch_notices`(`notices.py:68`) · 직원 `staff_notices`(`:73`) | **있음** `emr/sync_notices.apply_notices`(`reservation_notice.py:256`) |
| D-2 여권 고객 수정 | 코드가 안 읽음 | `get-visitor {id}` — 여권 칸 7 | 있음(직원 `_staff_visitor` · 시스템 `fetch_ext_customer`) | 있음 `passport_scan._apply`(다시 읽은 KOS 값 → `customer` `:331 ~ 334`) |
| D-3 · D-4 사진 등록 · 펜차트 서명본 | `generate-presigned-url` = `{data: {url}}` · S3 `PUT` = 200 본문 없음 · `register-visitor-images` = **`{}`(id 없음)** — HAR `펜차트 저장(업로드).har` #259 ~ #270 | `image/visitor-image/v1/queries/get-visitor-images {visitorId, scheduleId, deleted: false}` — `fileName` 의 uuid 자리로 그 행 id(`policies/photos.py:51 ~ 54`) | **있음** `KosPhotos.visit_photos`(`photos.py:68 ~ 81` — 직원 토큰 인자) · 시스템 쪽은 `agreements.visit_agreements`(`:67`)가 같은 경로를 부름 | **있음** `visit_photo_kos.link`(→ `external_ref`) · `find_external`(`:240 ~ 248`) |
| D-5 사진 삭제 | 코드가 안 읽음 · **HAR 근거 없음**(펜차트 HAR 4종에 `delete-visitor-images` 호출 없음) | `get-visitor-images` — 그 id 가 없거나 `deleted = true` | 읽기 있음 | 「사라진 것」 반영 있음 `visit_photo_import._remove_gone`(`:365 ~ 418`) |
| D-6 문진 제출 | `{questionnaireId}` 또는 `{data: {questionnaireId}}`(`identity.py:171 ~ 174`) | `visitor/questionnaire/v1/queries/get-questionnaire-submit/legacy {visitorId}` — **그 고객 첫 제출만 준다**(`identity.py:179 ~ 181`) → 방금 제출이 맞는지 가릴 수 없는 경우가 있다 | 있음 `read_questionnaire` | 있음 `emr_questionnaire_sync` |

---

## §4. 즉시 확인으로 풀리는 지연 — 「반영 대기 쓰기가 있으면」 막히는 것 전수

원천 = `external_outbox.status ∈ {pending, sent}`. 풀리는 때 = `confirmed` 또는 `failed`.

| # | 무엇이 막히나 | 코드 | 입구 | 지금 풀리는 경로 |
|---|---|---|---|---|
| L-1 | **[복귀하기]** — 그 방문에 반영 대기 쓰기가 하나라도 있으면 `conflict` | `policies/board_room_rules.py:111 ~ 123` · 원천 `queries/board.py:201 ~ 223`(`world.reflecting`) | 현황판 웹 · 앱 | 방 이동(`change-tasks-room`)은 **10초 일정 조회**. 점유 이동(만들기 연쇄)이면 0.5초×3 안에 풀릴 수 있음 |
| L-2 | **시작 취소** — 그 시술의 [시작] 쓰기가 반영 중이면 `task_start_reflecting` | `policies/board_rules.py:309 ~ 318` · `queries/board.py:220 ~ 221`(`world.starting`) · 앱 `app/lib/model/board.dart:90 · 129`(`canUndoStart`) · `app/lib/ui/room_screen.dart:594` | 웹 · 앱 | 10초 일정 조회(단계 `change-flow-step` + 담당자) |
| L-3 | **방 옮기기 · 점유 이동** — 「방 배정」 만들기 쓰기가 반영 중이면 `room_held` | `policies/board_room_rules.py:95 ~ 101`(`room_assign_creating`) | 웹 · 앱 | 연쇄 0.5초×3 · 못 찾으면 10초 |
| L-4 | **「방 배정」 자동 완료** — 반영 대기 쓰기가 있는 방문은 이번 회차 건너뜀 | `services/board_room_assign.py:190 ~ 200 · 337 ~ 338` | 동기화(일정 회차 안) | 10초 — 건너뛰면 **다음 10초 회차**(사실상 20초) |
| L-5 | **KOS 수락 = 바로 시작** — DAY 호출 쓰기가 아직 KOS 에 안 닿았으면 판정 안 함 | `policies/kos_calls.py:76 ~ 78` · `services/kos_calls.py:319` | 동기화 | 10초 |
| L-6 | **KOS 호출 메아리 판정** — 반영 대기 호출 쓰기가 있으면 KOS 의 새 호출 시각을 DAY 것으로 봄 | `policies/kos_calls.py:57 ~ 73` | 동기화 | 10초(확인 뒤에도 허용 오차 창) |
| L-7 | **예약 상세 버튼 잠금(D52)** — 그 방문에 결과 전 화면 쓰기가 있으면 모든 쓰기 409 | `services/reservation_write_base.py:326 ~ 336`(`writable_visit`) · `services/reservation_detail.py:85 ~ 103 · 150`(`pending_write`) · 템플릿 `partials/reservations_detail.html` · `static/day.js:2517 · 2894 ~ 2909`(`write_confirmed` 때 풂) | 예약 상세 웹 | **1초 간격 · 상한 6초**(D53) → 넘으면 10초 발송 회차마다 한 번씩 → 끝내 180초 뒤 `failed`(`fail_stale`) |
| L-8 | **예약 현황 카드의 「처리 중」 표시** | `queries/reservations.py:241 ~ 262`(`pending_actions`) | 예약 현황 웹 | L-7 과 같음 |
| L-9 | **예약 요청 스레드 확인 대기** — `pending_version_id` 가 있으면 버튼 잠금 · 쓰기가 다 `confirmed` 여야 반영 | `services/reservation_request_settle.py:84 ~ 124` · `reservation_request_actions.py:445 ~ 483` · `reservation_request_reads.py:358 ~ 369` | 예약 요청 창 웹 | L-7 과 같음(같은 큐 · D53) |
| L-10 | **동기화의 칸 보호** — 반영 대기 쓰기가 바꾼 칸(단계 · 방 · 작업 칸)은 일정 조회가 덮지 않음 | `emr/sync_tasks.py:129 ~ 144`(`pending_guards`) · `emr/sync_schedules.py:210 · 253 ~ 283` | 동기화 | 쓰기가 확인될 때까지(현황판 = 10초) — 그동안 KOS 에서 사람이 바꾼 값이 안 보인다 |
| L-11 | **ext 칸 보호** — 반영 대기 · 방금 확인된 `partner_outbox` 칸 | `emr/sync_partner_guards.py:24 ~ 85` | 동기화 | PO 는 한 회차에 1건(`ext_delivery.py:65`) — 쌓이면 10초씩 밀림 |
| L-12 | 판 스냅샷 `reflecting` 값(웹은 안 그림 · 앱 계약 칸) | `presentation/board.py:280` · `schemas/board_responses.py:260 · 286` · `dtos/board_views.py:147` | 앱 | 10초 |
| L-13 | 사진 「KOS 미반영」 · 「KOS 삭제 안 됨」 | `visit_photos.py`(살아 있는 `external_ref` 유무) | 사진 탭 | 큐가 아님 — 사람의 [다시 시도] / 다음 탭 열기 |

지금 숫자: 일정 조회 10초(`config.py:124`) · 큐 발송 주기 10초(`:126`) + 조작 직후 kick · 연쇄 상세 0.5초×3(`emr_sync.py:116 · 119`) · D53 1초 × 6초(`config.py:161 · 162`) · `sent` 방치 상한 180초(`:152`) · 토큰 대기 1800초(`:163`).

---

## §5. 트랜잭션 모양

**지금 DAY 값이 바뀌는 시점**

- 현황판: 조작 함수가 방문 잠금(`board_transactions._lock_visit` `:70 ~ 73`) → DAY 행 변경(`_flow` · 작업 행) + `event_log` + `outbox.enqueue` → `_finish` 가 **한 번에 커밋**(`:336 ~ 343`) → SSE `board_changed` → kick. KOS 는 그 뒤 워커. 스펙 근거: DAY-SPEC-002 규칙 21 「조작 1번 = `event_log` 1행 + `external_outbox` 0 ~ 3행, 같은 transaction. 외부를 기다리지 않는다」(`spec-002-procedure-board.md:1335`).
- 예약 상세: `writable_visit`(행 잠금 `FOR UPDATE`) → DAY 칸 변경 + `queue_writes` → `commit_and_kick`(`reservation_write_base.py:321 ~ 323`). 예외: 새 예약은 `visit` 행 없이 쓰기만 넣고 KOS 확인 뒤 사본이 생긴다.
- ext 3종: `lock_hospital` → DAY 칸 변경 + `PartnerOutbox` → 커밋(`ext_writes.py:102 ~ 138`).

**실패 시 되돌리는 코드** — **없다.** `failed` 전이는 ① 그 행 `failed` ② 같은 방문 뒤 `pending` 을 전부 `failed(BLOCKED)` ③ `event_log` `outbox.failed` ④ 토스트 `kos_failed`(`outbox_persistence._block_later` `:289 ~ 330` · `board_events.failed_messages`)뿐이다. DAY 값이 원래대로 돌아오는 것은 「쓰기가 `failed` 가 되어 칸 보호(L-10)가 풀리고 다음 일정 조회가 KOS 값으로 덮어서」다(코드로 되돌리는 것이 아니다). KOS 일정 조회에 없는 DAY 전용 값은 그대로 남는다 — 어느 칸이 그런지 전수는 **확인 안 됨**.

**`OutboxStatus` 전체**(`enums/task.py:38 ~ 42`) = `pending` · `sent` · `confirmed` · `failed` — **`unknown` 없음.**

| 전이 | 조건 | 코드 |
|---|---|---|
| (없음) → `pending` | 적재 | `outbox_persistence.enqueue:174` |
| `pending` → `sent` | 보내기 **전에** 잡기(옮긴 쪽만 보냄) | `outbox_delivery.py:272 ~ 277` |
| `sent` → `confirmed` | 10초 조회에서 `expect` 맞음 / 뒤 쓰기가 같은 칸을 덮음 / 차트 글을 KOS 가 이김 · D53 · 연쇄 | `outbox_rules.decide_on_poll:102` · `outbox_confirmation.py:75 ~ 180` |
| `sent` → `pending`(attempts+1) | 보내기 오류(종류 무관) · 조회 2번 안 맞음(`MISS_LIMIT = 2`) | `outbox_rules.py:36 ~ 47 · 128 ~ 129` |
| `sent` → `pending`(attempts 그대로) | 직원 토큰 401 → 세션 끝 · 기다림 | `outbox_delivery.py:300 ~ 306` |
| → `failed` | 3번째 시도(`MAX_ATTEMPTS = 3`) · 지원 안 함 · 만들기(W-10 · W-11) 오류는 1번에 · `sent` 180초 방치(`STALE`) · 토큰 1800초 없음(`NO_TOKEN`) · 앞 쓰기 실패(`BLOCKED`) · 새 고객 id 못 찾음(`UNRESOLVED` · `NO_CREATED_ID`) | `outbox_rules.py:50 ~ 99` · `outbox_delivery.py:237 ~ 249 · 309 ~ 323` |
| `failed` → `pending` | 사람 [다시 시도](attempts 0 · 보내는 직원 = 다시 누른 사람) | `reservation_writes.py:376 ~ 392` |
| `pending`(보냈다 거절) → `confirmed` | 값이 이미 맞음(KOS 는 같은 단계 요청을 400 으로 거절) | `outbox_rules.py:116 ~ 123` |

**`unknown` 에 해당하는 지금 처리** — 4xx · 5xx · 시간 초과 · 연결 오류를 **가르지 않는다.** `_send_one` 의 `except Exception` 하나(`outbox_delivery.py:307 ~ 308`)로 전부 `_send_failed` → `decide_after_send(error=…)` → attempts+1 · `pending`(다시 보냄) 또는 3번째 `failed`. 상태 코드는 `KosError.status`(`client.py:156 ~ 169`)에 있으나 판정에 안 쓴다(오류 글자만 `last_error` 에). 시간 초과는 `post_kos` 가 `KosError("network …")`(상태 없음 `client.py:206 ~ 210`)로 올린다 — 즉 **보낸 뒤 응답을 못 받은 경우도 「다시 보냄」** 이다(만들기 2종만 예외로 바로 `failed`). 한 회차 전체가 잠금 TTL − 여유(60 − 5 = 55초)를 넘으면 취소되고(`emr_sync.py:196 ~ 210`), 그때 `sent` 로 잡아 둔 행은 `sent` 인 채 남아 10초 조회가 확인하거나 180초 뒤 `STALE`.

HTTP 요청 한 건의 시간 제한 = `EMR_HTTP_TIMEOUT_SECONDS` 15초(`config.py:212`).

**방문 순번과 병원 단위 쓰기**

- `external_outbox.visit_id` = `uuid NOT NULL`(FK 없음) · `(visit_id, seq)` 살아 있는 행 유일(`models/task.py` `ExternalOutbox.__table_args__`) · `seq` = `max(seq) + 1` 을 `pg_advisory_xact_lock(hashtextextended('outbox:<visit_id>'))` 안에서(`outbox_persistence.py:196 ~ 206`).
- 발송은 `ORDER BY visit_id, seq` 로 읽어 방문별 묶음을 순서대로 · 한 건이 못 가면 그 방문의 뒤는 멈춤(`outbox_delivery.py:194 ~ 221`). 실패는 같은 방문의 뒤 `pending` 을 막는다.
- 확인(`confirm`)은 `visit_id IN (이번 조회의 방문)`(`outbox_confirmation.py:54 ~ 61`) — 방문이 아닌 키면 **영원히 확인 안 됨 → 180초 뒤 `STALE`**.
- `expect` 가 비면 적재 거절(`outbox_persistence.py:194 ~ 195`) — 공지 · 사진처럼 「방문 칸 · 작업 칸」이 아닌 확인 조건은 새 모양이 필요.
- `body` = JSON 한 덩이 · 한 행 = KOS 호출 **1번**. 사진 · 펜차트는 presigned → S3 `PUT`(바이트) → register → 목록의 **여러 호출 + 파일**이고, 공지는 「먼저 읽어 대상을 고른 뒤 create/change/delete 중 하나」(`reservation_notice.plan` `:141 ~ 146`)라 보낼 때 정해지는 값이 있다.
- 지금 병원 단위 잠금은 따로 있다: `partner_outbox` = `day:ext-write:<hospital>` advisory lock(`sync_partner_guards.py:18 ~ 21`) · 발송 회차 = Redis `day:lock:emr:outbox:<hospital>`(`emr_sync.py:133 ~ 134`).
- 선례 하나: 새 예약(W-11)의 `visit_id` 는 **아직 `visit` 행이 없는 미리 정한 uuid** 다(`outbox_persistence.py:304 ~ 305`) — FK 가 없어서 가능. 병원 단위 쓰기에 「병원 id 를 순서 키로」 넣는 것도 스키마로는 막히지 않는다(칸 이름과 뜻이 어긋날 뿐 — 추정 아님 · 스키마 사실).

**DB transaction 을 KOS 동안 열지 않기(규칙 39 ⑧)** — 지금 지키는 꼴: 워커는 세션을 건마다 짧게 연다(`_send_one` 의 `async with session_factory()` 5번). 요청 안 직접 호출은 `await session.rollback()` 뒤 KOS(`passport_scan.py:312` · `questionnaire_kos.py:109` · `board_charts.py:109` · `ext_refresh.py:99`). 공지 저장은 **rollback 없이** 같은 세션을 쥔 채 KOS 를 부른다(`reservation_notice.py:210 ~ 247` — `syncable_connection` · `_staff_token` · `_kos_id` 조회 뒤 KOS · 쓰기 잠금은 없음).

---

## §6. 계정

**직원 KOS 토큰 수명** — 설정값이 아니라 **KOS 응답**이 정한다. sign-in 응답 `tokenExpiredDateTimeUtc` → `token_expires_at`(`emr/kos/mapper.py:621 ~ 632`). 값이 없으면 로그인을 실패시킨다(`services/auth.py:370 ~ 372` — 503 `KosUnavailable` 「sign-in: no token expiry」 · 지어내지 않는다). **실제 길이(몇 시간인지)는 코드 · 스펙에서 확인 안 됨**(시스템 토큰 Redis 상한 `SHARED_TOKEN_MAX_SECONDS = 6h` 는 「만료를 모를 때」 값 `client.py:63`).

**DAY 세션 수명 = KOS 토큰 만료** — `LoginSession.expires_at = signed.token_expires_at`(`auth.py:585` 주석 「DAY 세션 만료 = KOS 토큰 만료」) · `ExternalSession`(세션 1 : 토큰 1 · 암호화 칸 `models/staff.py:107 ~ 116`). **직원 토큰은 갱신하지 않는다**(비밀번호를 안 가짐 `staff_client.py:9`).

**토큰이 없어지는 경로**

| 경로 | 코드 | 결과 |
|---|---|---|
| 만료 | `external_session.token_expires_at <= now` · `login_session.expires_at <= now`(`outbox_delivery.py:66 ~ 82`) | 큐 = 토큰 없음(기다림) · 화면 = `session_expired` |
| 로그아웃 | `sessions.logout` → `revoked_at`(`services/sessions.py:80 ~ 92`) — KOS 에는 알리지 않음 | 그 세션의 토큰을 큐가 안 고름(`LoginSession.revoked_at IS NULL` 조건) |
| KOS 가 401 | `end_session_on_kos_401` → `expires_at = now`(`sessions.py:95 ~ 114`) — 부르는 곳: 큐 `outbox_delivery._end_session:134` · 공지 `reservation_notice.py:229` · 사진 `visit_photos._token_rejected:264` · 여권 `passport_scan._token_rejected` | 다음 요청 `session_expired` |
| 5기기 밀림 | KOS 가 그 계정의 다른 로그인을 끊으면 → 위 「KOS 401」로 드러남. DAY 가 직접 끊는 경우 = 직원이 기기 선택 화면에서 고른 로그인 해제(`auth.py:472`) · 시스템 계정은 같은 UA 중 가장 오래된 1개(`client.py:480 ~ 515`) | 끊긴 쪽 토큰은 401 |
| 사진 가져오기만 예외 | KOS 401 이어도 세션을 안 끝냄(`visit_photo_import.py:15 ~ 16 · 327`) | 그 작업만 멈춤 |

같은 직원이 세션 여럿이면 큐는 **만료가 가장 늦은 토큰** 하나를 고른다(`outbox_delivery.py:79`).

**ext `X-Ext-Staff-Id` — 지금 쓰이는 곳**(`git grep 'X-Ext-Staff-Id'` = `routers/api/ext.py` 9줄)

| 경로 | 필수 | 검사 | 저장 칸 |
|---|---|---|---|
| `POST /reservations/{id}/consultation-start`(`ext.py:367`) | **필수** | 글자 꼴 `[A-Za-z0-9_.-]{1,64}`(`_staff_id` `:253 ~ 264`) | `partner_consultation_start.actor` varchar(128)(`models/ext.py:56`) |
| `POST /reservations/{id}/payment-requests`(`:386`) | **필수** | 같음 | `partner_payment_request.actor` |
| `GET /reservations/{id}/signed-agreements`(`:335`) · `GET /reservations/{id}`(`:572`) | 선택 | 같음(틀리면 400) | `event_log` `ext_view` `payload.partner_staff_id`(`services/ext_audit.py:19 ~ 31`) |
| `POST /customers/lookup`(`:523`) | 선택 | 틀려도 통과(`strict=False` → null) | 같음 |
| `PUT /customers/{id}/language` · `PUT …/order-memo` · `PUT …/consultation-memo`(`:640 ~ 689`) | **선택** | 글자 꼴 | `event_log` `ext_<kind>` `payload.partner_staff_id`(`ext_writes.py:87 ~ 99`) — **`partner_outbox` 행에는 없다** |
| `POST /reservations`(`:621`) | **헤더 자체가 없음** | — | — |
| 예약 요청 E1 ~ E8(`routers/api/ext_reservation_requests.py`) | 이 헤더를 **안 받는다**(`Header(` 는 `:26` 한 곳 — `Idempotency-Key`) | — | 스펙은 「조회 감사에 그대로」(`spec-008-reservation-request.md:515`) |

즉 지금은 **DAY 직원 id 인지 검사하지 않는 자유 글자**이고, KOS 토큰 고르기에 쓰이는 곳은 0이다.

**ext 직원 목록의 id → `sender_staff_id`** — `GET /clinics/{clinicId}/staff`(`ext.py:429 ~ 437`)가 주는 `staffId` = **DAY `staff.id`**(`services/ext_catalog.py:126 ~ 158` · 스키마 설명 「DAY 직원 사본 id」 `schemas/ext_directory.py:122 ~ 127`). KOS 직원과 연결된(`external_ref` `staff`) 살아 있는 직원만 · 시스템 계정 제외 · 비활성 포함(`active` 칸). 타입이 같아 `external_outbox.sender_staff_id`(FK → `staff.id`)에 **그대로 들어간다.** 걸리는 것:
- 스키마상 `staffId` 는 `StaffId | None`(null 가능 표기)이나 이 조회는 `Staff` 를 inner 로 읽어 null 이 나올 길이 코드에 없다(스키마 설명과 코드가 다름).
- 큐가 토큰을 찾는 조건 = 그 `staff_id` 의 **살아 있는 DAY 로그인 세션 + 만료 안 된 `external_session`**(`outbox_delivery.py:66 ~ 82`). 차티 · 링키 쪽 직원이 DAY 에 로그인해 있지 않으면 토큰이 없다 → 원칙 1 대로면 「직원 로그인 필요」 실패.
- 다른 병원 직원 id 를 보내는 경우의 검사가 지금 없다(자유 글자라서) — 병원 대조가 새로 필요.
- 헤더 값 꼴이 지금 최대 64자 자유 글자 → uuid 로 좁히면 **기존 연동처가 보내던 값과 계약이 바뀐다**(지금 무엇을 보내는지는 코드로 알 수 없음 — 확인 안 됨).

**시스템 계정 쓰기 목록(`SYSTEM_ORIGIN_EVENTS`)** — `dtos/emr_writes.py:26 ~ 35`:

| `event_log.type` | 무엇 | 만드는 곳 | KOS 쓰기 |
|---|---|---|---|
| `room_assign.auto_complete` | 시술 대기 이후 방문의 안 끝난 「방 배정」 자동 완료 | `board_room_assign.py:406 · 529` | `change-tasks-complete`(+ 방 `change-tasks-room`) |
| `task.auto_room` | 자동 완료 없이 방 없는 시술에 카드 방 넣기 | `board_room_assign.py:406` | `change-tasks-room` |
| `task.auto_start` | KOS 에서 의사가 수락 → 동기화가 시작(2026-12-01 · 개정 ㉞) | `kos_calls.py:378 ~ 409` | 첫 시작의 단계 `change-flow-step` 만 |

판정은 **출처(`event_log.type`)만** 본다 — `sender_staff_id` 칸(시스템 계정 직원)은 기록용(`outbox_delivery.py:86 ~ 96`). 시스템 계정으로 DAY 에 로그인해 누른 조작은 그 세션 토큰으로 나간다. 이 밖에 시스템 계정으로 나가는 쓰기 = `partner_outbox` 4종(P-1 · P-2 · P-4, P-3 은 공개 키) · 데모 시드.

**알아 둘 것**: `call-tasks-doctors` 의 KOS 담당자 칸(W-2)은 「누른 직원의 KOS id · 연결 안 됐으면 시스템 계정」(`board_transactions._assignee_for` `:246 ~ 252`) — 이것은 **토큰**이 아니라 본문 값이다(원칙 1 의 대상이 아님 · 헷갈리기 쉬워 적음).

---

## §7. ext 예약 쓰기 제거 영향

**`POST /reservations`(ext) 관련 코드** — G12(21 파일) 중 ext 예약에 속하는 것:

| 층 | 파일 · 줄 | 무엇 |
|---|---|---|
| 라우터 | `routers/api/ext.py:621 ~ 638` | `book` · `Idempotency-Key` 필수 · 202 |
| 스키마 | `schemas/ext.py` `ExtReservationRequest` · `ExtReservationResponse`(2곳) | 요청 · 응답 |
| 서비스(접수) | `services/ext_writes.py:30 ~ 47`(`SlotFull` · `BookingUnavailable` · `RequestKeyConflict`) · `:140 ~ 252`(`replay` · `book`) | 날짜 새로고침 → 정원 → 임시 고객 · `visit` · `visit_occupied_resource` → `queue("reservation")` |
| 서비스(전달) | `services/ext_delivery.py:81 ~ 82 · 110 ~ 118 · 236 ~ 335`(`_customer` · `_booking` · `_bind` · `release`) | 새 고객 → 예약 → 묶기 → 확인 |
| 어댑터 | `emr/kos/ext_reads.py:304 ~ 356`(`check_partner_customer` · `create_partner_customer` · `prepare_partner_booking` · `send_partner_booking`) · `emr/base.py`(같은 이름 추상 5곳) · `emr/ext_commands.py:17 ~ 25`(`PartnerBooking`) | KOS 3경로 |
| 모델 | `models/ext.py:22 ~ 46`(`PartnerOutbox.request_key` · `request_digest` · `visit_id`) · `models/customer.py`(`is_provisional` 2곳) | 재시도 키 · 임시 고객 |
| 동기화 | `emr/sync_schedules.py:157 ~ 172`(`pending_bookings` · `reservations_by_resource` — 반영 대기 ext 예약을 KOS 일정과 자원 id 로 맞춤) · `services/ext_reservations.py:259` · `services/ext_sync.py`(4곳) · `services/ext_refresh.py`(6곳 — `refresh_date` · `refresh_search` 는 다른 ext 읽기도 씀) | 사본 맞추기 |
| 화면 | `services/reservation_detail.py:430`(`Customer.is_provisional.is_(False)` — 조회 조건에서 임시 고객을 뺌) · `routers/reservation_detail.py`(G12 1건은 웹 예약 등록 `reservation_writes.book` 호출 `:275` — ext 와 무관) | |
| 마이그레이션 | `migrations/versions/20261123_0017_ext_catalog.py`(`partner_outbox` 만듦 · `is_provisional`) · `20261126_0031_reservation_request.py`(`partner` null · 유일키) | |
| 테스트 | `tests/day/test_ext_writes.py`(14) · `test_ext_contract.py`(2) · `test_ext_reads.py`(1) · `test_charty_additions.py`(2) · `test_column_snapshot.py`(1) · `tests/day/board/test_reservation_writes_flow.py`(7) · `tests/day/emr/test_room_move_chain.py`(2) | |
| 문서 · OpenAPI | OpenAPI 는 코드에서 생성(`ext.py:303 ~ 310`) — 경로를 지우면 같이 빠짐. 앱 설명 글 「쓰기 202는 DAY 저장 완료… 예약·메모·언어 변경은 워커가 KOS에 반영합니다」(`ext.py:270 ~ 279`)를 고쳐야 함. `docs/` 에서 ext 를 말하는 파일 = `docs/development/deployment.md` 1개(`partner_outbox` 1줄) | |
| 앱 | `app/` 0건 | |

**`partner_outbox` 를 없애면 지워지는 것** — G11(29 파일): 테이블 · 모델 · `PartnerOutboxId`(`identifiers.py`) · `services/ext_delivery.py` 전체 · `emr/sync_partner_guards.py` 전체(단 `lock_hospital` 은 `ext_agreements.py:30 · 49 · 98 · 133` · `ext_charty.py` 도 쓴다 — 잠금 함수만 남길 곳 필요) · `emr_sync.py:452 ~ 459`(회차 끝 호출) · `emr/sync_schedules.py`(13곳 — 칸 보호 · `pending_bookings`) · `emr/sync_kos_keys.py`(3곳) · `services/ext_detail.py`(3곳) · `ext_reservations.py`(7곳) · `reservation_request_ext.py`(1곳) · 어댑터 `send_partner_field` · `read_partner_field` · `PartnerField` · 테스트 8 파일(`test_constraints.py` 5 · `test_models.py` · `tests/migrations/test_alembic.py` 포함) · 새 마이그레이션(테이블 드롭).

**ext 3종을 `external_outbox` 로 옮길 때 걸리는 것**

1. **순서 키** — 오더 메모 · 상담 메모는 방문이 있어 `visit_id` 로 들어간다. **언어는 고객 단위**(`PartnerOutbox.visit_id` null · `customer_id` 만 `ext_writes.py:124`) → 방문 키가 없다.
2. **`writes.py` 표** — 오더 메모는 행이 있다(W-16 · 단 빈 글 금지). **상담 메모(공개 `update-schedule-consultation-info`) · 언어(`update-visitor-personal-information`)는 표에 없다** — `write_open` 이 막는다(`writes.py:126 ~ 222`). 언어는 「보내기 직전 `get-visitor` 로 개인정보 키 전부를 읽어 통째로 보냄」(`ext_reads.py:260 ~ 271`)이라 본문이 적재 때 정해지지 않는다(`body` JSON 고정과 안 맞음 · 여권 수정 D-2 와 같은 꼴).
3. **`event_id` · `sender_staff_id`** — 큐는 `event_log` 출처로 시스템/직원을 가른다. ext 쓰기의 `event_log` 는 `actor_staff_id` 가 없다(`ext_writes.py:87 ~ 99`).
4. **멱등 · 「같은 값이면 안 보냄」** — 언어는 값이 같고 마지막 행이 `failed` 가 아니면 큐에 안 넣는다(`ext_writes.py:108 ~ 124`). `partner_outbox` 의 `request_key` · `request_digest` 는 예약(P-4)만 쓴다 → 예약을 지우면 불필요.
5. **동기화 칸 보호** — `sync_partner_guards.protect` 가 `language` · `consultation_info_note` 를 지킨다. `external_outbox` 의 보호(`guard_of`)는 `expect` 의 방문 칸 · 작업 칸 이름으로 한다 — 이 두 칸이 `guard` 가 아는 이름인지 **확인 안 됨**.
6. **ext 응답 계약** — 지금 202 + `{ok: true}`. 원칙 3 · 4 로 결과(성공/거절/직원 로그인 필요)를 돌려주려면 상태 코드 · 오류 코드가 새로 생긴다(계약 변경).
7. **감사 값** — `event_log` `ext_<kind>` 의 `partner` · `partner_staff_id` · `length` 는 그대로 남길 수 있다(큐와 무관).

**스펙에 근거로 적힌 절**

- DAY 의 ext API 는 **스펙 문서가 없다** — 「지금까지 mediness 스펙 문서가 없다(코드만)… 기존 ext 경로의 동작은 인용만」(`spec-008-reservation-request.md:34`).
- ext 예약 쓰기를 두기로 한 줄 = DAY-SPEC-008 범위 표 「기존 ext 경로 동작 변경(`POST /api/ext/reservations` 바로 예약 그대로 — RQ6)」(`:94` — 「안 하는 것」 칸). **원칙 5 는 RQ6 을 뒤집는다.**
- `partner_outbox` 칸 = `spec-000-data-model.md:738`(「기존 `partner_outbox` 와 같은 방식」) · `spec-008…:756 · 1075`(RQ7 — `partner` null · 유일키).
- `X-Ext-Staff-Id` = `spec-008…:515` 한 줄(「기존 · 연동처 직원 감사 식별자 · 조회 감사에 그대로」).
- ext 경로 19개 목록 = `spec-008…:685`.

**호출하는 연동처가 있는지(코드 · 문서에서 보이는 만큼)**

- ext 키 = env `ext_partner_grants`(비밀 · JSON 목록 · 병원당 1줄 — 중복이면 503 `ext.py:74 ~ 83`). 값은 저장소에 없다.
- **`ext_audit` 테이블은 없다.** 감사는 `event_log` 행이다 — 조회 = `type = "ext_view"`(`services/ext_audit.py`) · 쓰기 = `type = "ext_<kind>"`(`ext_reservation` · `ext_language` · `ext_order_memo` · `ext_consultation_memo`) · `payload = {partner, partner_staff_id, customer_id, length}`. 그 밖에 로그 줄 `ext_call partner=… operation=… status=…`(`ext.py:234 ~ 241`).
- 스펙이 말하는 연동처 = 링키(예약 요청 · 「지금 링키는 카톡으로… 손으로 KOS 에」 `spec-008…:84`) · 차티(`/agreement-templates` · `signed-agreements` · `consultation-start` · `payment-requests` `:754`) · 에이전시(E1 ~ E8).
- `POST /reservations` 를 **실제로 부르는 곳이 있는지는 코드 · 문서로 알 수 없다 — 확인 안 됨**(운영 `event_log` 의 `ext_reservation` 행 수를 보면 알 수 있으나 운영 DB 는 보지 않았다).

---

## §8. 펜차트

**HAR 로 본 저장 흐름**(`펜차트 저장(업로드).har` — 데모 지점 · 3장 저장)

1. 작성 화면 = KOS 웹 `/{tenant}/image-manage/agreements/create/?scheduleId=…&visitorId=…&visitorName=…&visitorChartNumber=…&selectedAgreementFileNames=…`(#0). `selectedAgreementFileNames` = 템플릿 `fileName` 들의 **JSON 배열 글자**(`["…","…"]` — 템플릿 `fileName` 에 쉼표가 들어 있어 쉼표로 나눈 목록이 아니다).
2. 템플릿 이미지 = `image/v1/commands/generate-signed-urls-with-param {fileNames: [템플릿 fileName…]}` → `{data: [서명 주소…]}`(#193 · 주소 쿼리 `Expires` · `Signature` · `Key-Pair-Id`). 썸네일은 본문에 `query` 키를 더해 `w` · `h` 가 붙는다(`펜차트 실작성2.har` #58 · #79).
3. 서명본마다 `image/v1/commands/generate-presigned-url {fileName}` → `{data: {url}}`(#259 ~ #261).
4. 그 주소로 S3 `PUT`(#262 ~ #267 · `Content-Type: image/jpeg` · 인증 헤더 없음 · 200).
5. `image/visitor-image/v1/commands/register-visitor-images {registerVisitorImageConfigurations: [{fileName, visitorId, source: "AGREEMENT", scheduleId, shootingDateTimeUtc, memo: ""}…]}` → **`{}`**(#270 · 3장을 1회로).
6. 목록 = `image/visitor-image/v1/queries/get-visitor-images {visitorId, scheduleId, deleted: false}` → 행 칸 `id · visitorId · scheduleId · source · equipment · fileName · shootingDateTimeUtc · deleted · memo`(`펜차트 실작성2.har` #52 · #73 — `source` 전부 `AGREEMENT`).

**`emr/kos/photos.py` 경로를 `source = "AGREEMENT"` 로 그대로 쓸 수 있나** — presigned · `PUT` · 목록 · 서명 주소 4개 함수는 **그대로 쓸 수 있다**(경로 · 본문 · 응답 모양 같음). `register_photos` 만 다르다:

| 칸 | 지금 코드(`photos.py:92 ~ 108` · `SOURCE = "HOSPITAL"` `:31`) | 펜차트 HAR | 차이 |
|---|---|---|---|
| `source` | `"HOSPITAL"` 상수 | `"AGREEMENT"` | 인자로 열어야 함 |
| `equipment` | 늘 보냄(`get-codes IMAGE_EQUIPMENT` 에서 이름 「태블릿」) | **키 없음** | 빼야 함. (목록 응답에는 `equipment` 객체가 온다 — 키 `category · closed · id · name · order` · KOS 가 채운 값. 무엇으로 채우는지는 확인 안 됨) |
| `category` | 늘 보냄(`IMAGE_CATEGORY` 「시술 전」 · 「시술 후」) | **키 없음** — 목록 응답에도 `category` 키 없음 | 빼야 함 → `get-codes` 2회가 필요 없다. `mapper_photo.visit_photo` 의 `category_name` 은 None 이 됨(`mapper_photo.py:20 ~ 30` — 필수 아님) |
| `memo` | 「{고객 이름} 고객 시술 전」(`policies/photos.py:57 ~ 59`) | **빈 글자 `""`** | |
| `fileName` | `{고객 이름}_{YYYYMMDD}_{DAY 행 id 32 hex}.{ext}`(`policies/photos.py:45 ~ 47`) | `{고객 이름}_{YYYYMMDD}_{uuid 하이픈 36자}.jpg` | 앞 두 마디는 같은 꼴 · uuid 표기만 다름. DAY 의 id 찾기 정규식은 `_([0-9a-f]{32})\.`(`policies/photos.py:24`) — **KOS 웹이 만든 서명본(하이픈 uuid)은 이 식에 안 걸린다**(가져오기 때 「DAY 가 올린 것」으로 오인하지 않는다는 뜻이기도 함). DAY 가 32 hex 로 올려도 KOS 가 받는지는 시술전후사진 선례가 있다(같은 register 경로) — `AGREEMENT` 로는 확인 안 됨 |
| `shootingDateTimeUtc` · `visitorId` · `scheduleId` | 같음 | 같음 | 없음 |
| 확장자 · 형식 | JPEG · PNG | 서명본 3장 전부 `.jpg` · `image/jpeg` | 템플릿은 `.jpg` 48 · `.JPG` 16(명동) · `.jpg` 6 · `.png` 1(데모) |
| 계정 | 직원 토큰(`token` 인자) | KOS 웹 = 로그인한 사람 | 원칙 1: 올리기 = 직원 · 목록/서명 주소 = 시스템 |
| 삭제 | `delete-visitor-images {ids}` | **HAR 에 없음** | `AGREEMENT` 행을 같은 경로로 지울 수 있는지 **확인 안 됨** |

**지금 동의서 코드가 하는 일(읽기 전용 · ext 차티용)**

- `emr/kos/agreements.py:35 ~ 64` — 템플릿 · 분류 목록을 시스템 계정으로 읽어 DTO 로(`AgreementTemplateData` 칸 `id · title · fileName · categoryId · categoryTitle · order` · `AgreementCategoryData` `id · title · order` — `created/updatedDateTimeUtc` 는 버림 `dtos/partner_agreements.py`).
- `agreements.py:67 ~ 106` — `get-visitor-images` 를 **`scheduleId` 없이 그 고객 전체**로 읽어 `source == "AGREEMENT" ∧ scheduleId == 그 방문` 만 고름 → `{id, fileName, source, signedAt}`.
- `services/ext_agreements.py` — 위 둘을 워커(`day.emr.refresh_ext`)에서 읽어 **KOS 응답 JSON 통째**를 암호화해 한 행에 넣는다: `partner_agreement_catalog`(PK = `hospital_id` · `payload` · `connection_fingerprint` · `synced_at`) · `partner_visit_agreements`(PK = `visit_id`)(`models/ext.py:78 ~ 96`). 요청마다 새로 읽고(캐시 아님 — 실패면 502 `ext.py:327 ~ 365`) 읽은 행을 그대로 내보낸다.
- **이미지(템플릿 그림 · 서명본)는 DAY 에 없다** — 파일 이름만. 템플릿 id · 분류 id 는 KOS id 그대로이고 `external_ref` 를 쓰지 않는다.

**새 테이블(카테고리 · 템플릿 · 서명본)로 갈 때 바뀌는 곳**

- `PartnerAgreementCatalog` · `PartnerVisitAgreements`(payload 캐시)의 쓰임이 새 테이블과 겹친다 → `services/ext_agreements.py`(`catalog` · `signed` · `refresh_*`) · `schemas/ext_agreements.py` · `routers/api/ext.py:327 ~ 365` · `services/ext_refresh.py:37 ~ 38 · 167 ~ 174` · `tasks/ext_refresh.py` · 테스트(`test_charty_additions.py` 등)가 「KOS 를 그때 읽음」에서 「DAY 테이블을 읽음」으로 바뀔 수 있다. ext 응답 칸(`fileName` · KOS id)이 유지되는지에 따라 차티 계약이 걸린다.
- 서명본은 `visit_photo` 와 꼴이 같다(방문 · 고객 · 파일 키 · sha256 · KOS id = `external_ref`). `visit_photo.category` 는 enum `photo_category`(`before` · `after`)라 그대로는 못 담는다(`models/photo.py`).
- 동기화: 템플릿 · 분류를 KOS 에서 계속 읽어 맞출지(지금 ext 는 요청 때마다 읽음) · 시드로 한 번 넣고 끝낼지에 따라 `emr/sync_*` 에 새 단계가 생기거나 안 생긴다.

**블롭 저장 규칙(지금)** — 키 = `{용도}/{병원 uuid}/{32 hex}.{확장자}`. 용도 3개만 허용: `chat`(jpg · mp4) · `beforeAfter`(jpg · png) · `identity`(jpg) — 정규식으로 닫혀 있다(`adapters/storage/contracts.py:13 ~ 31 · 54`). 펜차트(템플릿 그림 · 서명본)는 **새 용도 폴더 + 정규식 추가**가 필요하다. 한 장 한도 = 5MB(`policies/photos.py:8`) — 레퍼런스 최대 = 데모 919,634B · 명동 375,014B · HAR 서명본 ≈ 27 ~ 32만 B. 템플릿 원본 파일 이름(한글 · 쉼표 · 대문자 `.JPG`)은 키에 못 쓴다(32 hex 규칙) → 원본 `fileName` 은 칸으로 따로.

**레퍼런스 데이터 사실**

| | 데모 | 명동점 |
|---|---|---|
| 분류 · 템플릿 | 5 · 7 | 5 · 64 |
| 이미지 | 7개 · 2,109,447B | 64개 · 13,146,533B |
| 분류별 템플릿 수 | 1 · 2 · 4(분류 2개는 0건) | 9 · 13 · 14 · 14 · 14 |
| `order` | 분류 안에서도 겹침(README 「order 2 가 둘」) | 분류 안에서는 안 겹침(분류끼리는 0부터 다시) |
| `fileName` 에 쉼표 | 3건 | 22건 |
| `fileName` 유니코드 | 7건 중 6건 NFC | **64건 전부 NFC 가 아님**(NFC 로 바꿔야 `images/` 파일 이름과 맞음 — 맞추면 빠진 이미지 0) |
| 중복 `fileName` | 0 | 0 |

**마이그레이션에 시드를 넣은 선례** — `backend/migrations/versions/` 33개 중 데이터를 넣거나 고치는 것 10개:
- 넣기(`INSERT`) = `job_role_permission` 4건(`0018` · `0021` · `0023` · `0027` — 새 권한 키를 기존 직무에 · **환경 구분 없이 같은 SQL**).
- 고치기(`UPDATE`) = `0014` · `0015` · `0019` · `0030`(칸 뒤채움) · enum 값 더하기 = `0013` · `0014` · `0019` · `0031`.
- **환경(dev / prod)별로 다른 데이터를 넣은 리비전: 없음.** 리비전 안에 `APP_ENV` · 스키마 이름 분기가 0건이다(`grep -nE 'APP_ENV|app_env|is_prod|day_prod|day_dev' versions/*.py` → 주석 8줄뿐 「스키마는 적지 않는다 — search_path 가 env `DB_SCHEMA`」). dev · prod 는 **같은 DB 의 다른 스키마**(`migrations/env.py:3 ~ 7`)이고 같은 리비전 체인을 탄다.
- **파일을 저장소에 넣는 리비전: 없음.** 병원 id(uuid)에 묶인 데이터를 넣은 리비전도 없다(권한 시드는 `job_role` 전체 대상).
- 병원에 묶인 데이터를 넣는 선례는 **스크립트**다: `scripts/seed_demo_connection.py` · `seed_demo_board.py` · `seed_agency_account.py` · `set_room_assign_etc_task.py`(`day.public` 만 씀 `AGENTS.md:101`).
- prod 마이그레이션은 별도 워크플로(`.github/workflows/migrate-prod` — `AGENTS.md:84`).

---

## §9. 정할 것

원칙 1 ~ 5 는 그대로 두고, 그 안에서 조사 중 드러난 판단 거리만.

| # | 정할 것 | 근거 · 추천 |
|---|---|---|
| ① | **요청이 KOS 결과를 기다리나.** 원칙 3 「그 자리에서 판정」 · 4 「KOS 실패면 우리도 실패」를 ⓐ HTTP 요청 안에서 기다려 결과를 응답으로 주나 ⓑ 지금처럼 바로 응답하고 워커가 한 뒤 SSE 로 알리나. | `AGENTS.md:110` · `docs/development/backend-reliability.md:28`(「API 요청에서 외부 쓰기 완료를 기다리지 않는다」) · DAY-SPEC-002 규칙 21 이 ⓑ 를 적고 있다. 공지 · 여권은 이미 ⓐ. 화면 변화(§2)가 이 답에 전부 걸려 있다. 추천 없음 — 사용자 결정. |
| ② | **직원 토큰이 없을 때.** 지금 30분 기다림(`OUTBOX_TOKEN_WAIT_SECONDS`) vs 원칙 1 「직원 로그인 필요 실패」 — 바로 실패인가. 직원 토큰 401 때 「세션 끝 + 쓰기는 기다림」(`outbox_delivery.py:300 ~ 306`)도 같이. | DAY-SPEC-001 `spec-001-login-session.md:248` 이 「다시 로그인할 때까지 반영 중」을 적고 있어 스펙 개정 대상. 추천: 원칙 문장 그대로 바로 실패(원칙 4 「pending 짧게」와 맞음). |
| ③ | **공개 API 쓰기 2개**(예약 취소 `schedule/open/v1/commands/cancel-reservation` · ext 상담 메모 `schedule/open/v1/commands/update-schedule-consultation-info`)는 공개 키라 직원 토큰을 못 쓴다. 내부 경로를 HAR 로 받아 바꾸나 · 이 둘은 예외로 두나. | 내부 경로 HAR 근거 없음(확인 안 됨). 메모리 규칙 「DAY 는 KOS 내부 API 만 · 근거 없으면 OQ」와도 닿는다. 추천: KOS 웹에서 예약 취소 · 상담 메모 저장 HAR 를 받은 뒤 정한다. |
| ④ | **고객이 누른 쓰기**(문진 제출 — 공개 키 · 직원 없음)는 원칙 1 의 어느 칸인가(「자동 조작」 = 시스템 / 예외로 공개 키 유지). 직원 [다시 보내기]는 직원 토큰인가. | `questionnaire_kos.py` 머리말이 「DAY-SPEC-001 원칙의 예외」로 적어 둠. |
| ⑤ | **`unknown` 의 표현.** `OutboxStatus` 에 값이 없다. 새 enum 값인가 · `sent` 를 「응답 못 받음」으로 쓰나. 그리고 지금 「5xx · 시간 초과 = 다시 보냄(3회)」을 그만두고 동기화 확인만 기다리나(다시 보내면 중복 실행될 수 있는 쓰기 — 만들기 · 등록). | `decide_after_send` 가 상태 코드를 안 가른다(§5). 추천: 4xx = 바로 `failed` · 그 밖 = `unknown` 으로 두고 재전송 없이 다시 읽기/동기화로만 닫는다(원칙 4 문장 그대로). |
| ⑥ | **[다시 시도]의 뜻.** KOS 실패 = DAY 도 실패면 `failed` 행을 다시 `pending` 으로 돌리는 [다시 시도](`reservation_writes.retry`)와 사진 [다시 시도] · [사진 다시 올리기] · 문진 [다시 보내기]가 남는가. | 원칙 4 면 DAY 값이 안 바뀌었으므로 「다시 누르기」와 같아진다. 화면 버튼 · 계약(`write_id` · `kos_failed`)이 줄어든다. |
| ⑦ | **여러 장 올리기의 단위.** 시술전후사진 · 펜차트는 여러 장을 `register` 1회로 보내고 장마다 성패가 갈린다(`Registered.failed`). 「한 건」 = 한 장인가 한 묶음인가(한 장 `PUT` 실패 시 나머지도 실패로 하나). | HAR: 펜차트 3장 = presigned 3 · `PUT` 3 · register 1. |
| ⑧ | **큐의 순서 키.** 방문 없는 쓰기(공지 = 병원 · 날짜 / 언어 = 고객)의 순서 · 막힘 단위를 무엇으로 하나 — `visit_id` 칸에 다른 id 를 넣나 · 새 칸(`scope` 같은)을 두나. | `visit_id` NOT NULL · FK 없음 · 유일키 `(visit_id, seq)` · 발송 · 확인 · 막힘 전부 방문 단위(§5). 새 예약이 「아직 없는 방문 uuid」를 넣는 선례는 있다. 추천: 칸 뜻이 어긋나지 않게 새 키 칸 — 다만 스키마 · 발송 정렬 · `_block_later` 를 같이 고쳐야 함. |
| ⑨ | **보낼 때 정해지는 본문.** 공지(먼저 읽어 create/change/delete 고름) · 언어 · 여권(먼저 `get-visitor` 로 개인정보 키 전부 읽어 통째로) · 파일 올리기(presigned → `PUT` → register)는 「행 1개 = 경로 1개 + 고정 본문」이 아니다. 큐 행 하나가 여러 KOS 호출을 하나 · 행을 여러 개로 쪼개나 · 파일 바이트는 어디서 읽나(DAY 저장소 키). 빈 오더 메모(화면 = 안 보냄 · ext = 보냄)도 하나로. | `writes.py:191 · 447` · `ext_reads.py:260 ~ 279` · `reservation_notice.plan`. |
| ⑩ | **범위.** 데모 시드(`emr/kos/demo/` — 시스템 · 공개로 KOS 직접 쓰기) · 백필 · 로그인 경로는 이번 원칙의 밖으로 두나. | 운영 경로가 아님. 추천: 밖(그대로). |
| ⑪ | **ext `X-Ext-Staff-Id` 계약 변경 알리기.** 자유 글자 64자 → DAY 직원 uuid 필수 · 그 병원 직원 · DAY 로그인 중이어야 성공. 조회 경로(선택 · 감사용)도 uuid 로 좁히나. 그 직원이 DAY 에 로그인해 있지 않은 연동처(차티 태블릿 등)는 어떻게 쓰기를 하나. | §6. 지금 연동처가 무슨 값을 보내는지 코드로 알 수 없음. 메모리의 「비밀 · 형식 바뀌는 배포 순서」(새 값 전달 → 확인 → 배포)와 같은 순서가 필요. |
| ⑫ | **ext 쓰기 응답.** 202 `{ok: true}` 를 그대로 두고 결과는 조회로 알게 하나 · 결과(성공 / `kos_rejected` / 직원 로그인 필요 / `unknown`)를 응답에 싣나. | ①의 답을 따른다. OpenAPI 설명 글(`ext.py:270 ~ 279`) 고침 대상. |
| ⑬ | **ext `POST /reservations` 제거 순서.** 운영에서 부르는 곳이 있는지 `event_log` `type = 'ext_reservation'` 행 수로 먼저 확인하나(조사에서는 운영 DB 를 보지 않음). 반영 대기 중인 `partner_outbox` 행 · 임시 고객(`is_provisional`)이 남아 있으면 드롭 전에 어떻게 닫나. | DAY-SPEC-008 RQ6(`spec-008…:94`)을 뒤집는 것이라 스펙 개정 필요. 추천: 제거 전 행 수 확인 1회. |
| ⑭ | **현황판 단계 쓰기의 즉시 확인 함수.** `expect = {"flow_step"}`(방문 칸)을 상세 다시 읽기로 확인하는 함수가 없다(§3). 예약 상세처럼 `{"reservation": {"flow_step"}}` 로 통일하나 · `confirm_visit_tasks` 를 방문 칸까지 넓히나. 그리고 2xx 직후 상세가 옛 값인 경우(「데모 실물 2026-11-11: 쓰기 직후 상세가 옛 값」 `emr_sync.py:114 ~ 115`)의 다시 읽기 횟수 · 간격을 하나로 정하나(지금 0.5초×3 과 1초×6초 두 가지). | 원칙 3 「바로 다시 불러 확인」이 한 번에 안 맞을 수 있다는 실물 근거. |
| ⑮ | **펜차트 삭제.** `AGREEMENT` 행을 `delete-visitor-images` 로 지울 수 있는지 HAR 근거가 없다. 삭제를 이번 범위에 넣나 · HAR 를 받나. | HAR 4종에 삭제 호출 0건. |
| ⑯ | **펜차트 파일 이름.** DAY 가 올릴 서명본 이름의 uuid 자리를 32 hex(지금 사진 규칙 · id 찾기 정규식과 맞음)로 하나 · KOS 웹과 같은 하이픈 36자로 하나. KOS 웹에서 만든 서명본(하이픈)을 DAY 로 가져오나. | `policies/photos.py:24 · 45 ~ 54`. 추천: 32 hex(기존 `photo_id_of` 재사용 · KOS 웹 것과 구분됨). |
| ⑰ | **펜차트 시드를 어디에 넣나.** 마이그레이션에 환경별 데이터 · 파일을 넣은 선례가 없다(§8). ⓐ 마이그레이션(표만) + 스크립트(병원 id · 이미지 올리기) ⓑ KOS 에서 동기화로 채움(템플릿 목록 · 이미지 서명 주소가 있음 — 시스템 계정 읽기) ⓒ 마이그레이션에 다 넣음. | dev · prod 는 같은 리비전 체인(스키마만 다름) · 병원 uuid 는 환경마다 다름 · 이미지 15MB. 추천: ⓐ 또는 ⓑ — ⓒ 는 리비전에 병원 id · 15MB 파일이 들어가 선례와 어긋남. 명동 `fileName` 은 NFC 로 맞춘 뒤 넣어야 이미지와 맞는다. |
| ⑱ | **ext 동의서 캐시 테이블.** 새 테이블이 생기면 `partner_agreement_catalog` · `partner_visit_agreements`(payload 캐시)를 없애고 ext 읽기를 새 테이블로 돌리나 · 그대로 두나. 차티가 받는 칸(`fileName` · KOS id)이 바뀌나. | `services/ext_agreements.py` · `schemas/ext_agreements.py`. |
| ⑲ | **블롭 용도 폴더.** 펜차트 템플릿 그림 · 서명본의 저장소 용도 이름(지금 `chat` · `beforeAfter` · `identity` 만 정규식으로 허용) · 확장자(`jpg` · `png`) · 한도(5MB 그대로인가). | `adapters/storage/contracts.py:13 ~ 31`. |
| ⑳ | **시스템 계정 읽기 권한.** 직원 토큰 읽기 6종을 시스템으로 바꿀 때, 시스템 계정이 `generate-signed-urls-with-param` · `IMAGE_*` `get-codes` 를 읽을 수 있는지 실물 확인이 필요하다(같은 계열 경로 4종은 이미 시스템으로 읽음 — §2). | 확인 안 됨. 조회만이라 데모 지점에서 확인 가능(researcher 도구 범위). |

## 확인 안 됨(모음)

- 직원 KOS 토큰의 실제 수명(시간) — KOS 응답 값이라 코드에 없음.
- 쓰기 2xx 응답 본문 모양 — 코드가 읽는 4종(`create-visitor` · `reserve` · `create-notice` · `submit-visitor-questionnaire`)과 HAR 로 본 2종(`generate-presigned-url` · `register-visitor-images`) 밖 전부.
- 예약 취소 · 상담 메모의 내부 경로 유무.
- `delete-visitor-images` 의 HAR · `AGREEMENT` 행 삭제 가능 여부.
- `AGREEMENT` 로 32 hex 파일 이름을 KOS 가 받는지 · 목록 응답 `equipment` 를 KOS 가 무엇으로 채우는지.
- 시스템 계정의 이미지 서명 주소 · 이미지 코드 읽기 권한.
- `sale_reads.py` 개별 호출의 `api` 인자(머리말 「내부만」으로만 확인).
- `external_outbox` 칸 보호(`guard_of`)가 `language` · `consultation_info_note` 를 아는지 · `reservation_met` 이 상담 메모 칸을 보는지.
- KOS 일정 조회에 없는 DAY 전용 값 가운데 쓰기 실패 뒤 그대로 남는 칸의 전수.
- ext `POST /reservations` 를 실제로 부르는 연동처 유무 · `X-Ext-Staff-Id` 로 지금 오는 값.
