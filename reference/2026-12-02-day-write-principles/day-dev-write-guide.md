# DAY 쓰기 원칙 — 개발자 안내 (DAY → KOS 쓰기 · 2026-12-02)

- 읽는 사람: DAY 백엔드 · 웹 · 앱 개발자(사람 · 에이전트)
- 코드 기준: CENTURION_DAY PR #318 `1561f183`(base `dbd930fb` · → dev · 2026-12-02 기준 머지 안 됨)
- 정본: mediness `products/day/20-spec/spec-000-data-model.md` **§2.2 「DAY ↔ KOS 쓰기 원칙」**(SPEC PR mediness#977). 이 문서는 그 절을 코드 자리로 옮긴 안내다 — 둘이 다르면 SPEC 이 이긴다.
- 같이 볼 것: SPEC-008 「기존 ext 쓰기 — 쓰기 원칙(개정 ②)」 · SPEC-009 펜차트 · SPEC-003 개정 ㉕(앱) · SPEC-007 고침 11(예약 상세) · SPEC-002 개정 ㉟(현황판)

---

## 1. 원칙 5줄 (사용자 2026-12-01 · 고치지 않는다)

정본 = SPEC-000 §2.2.1.

| # | 원칙 | 한 줄 |
|---|---|---|
| ① 계정 | 읽기 = 병원 시스템 계정 · 쓰기 = 누른 직원 계정 · 자동 조작만 시스템 | 직원 토큰이 없으면 바로 실패(`staff_login_required`) — 시스템으로 대신 보내지 않는다 · 기다리지 않는다 |
| ② 경로 | DAY → KOS 쓰기는 쓰기 큐 하나(`external_outbox`) | 큐 밖 직접 호출 · `partner_outbox` 없앰 |
| ③ 판정 | KOS 2xx = 성공 · 4xx = 실패 | 2xx 면 바로 다시 읽어 확인(시스템 계정 · 1초 간격 · 6초 상한) |
| ④ 트랜잭션 | 쓰기 한 건 = DAY + KOS | KOS 실패면 DAY 값도 안 바뀜 · 5xx · 시간 초과만 `unknown` → 동기화가 마무리 · **재전송 없음** |
| ⑤ ext | ext `POST /reservations` 제거 | 외부 예약은 예약 요청 스레드(E1)로만 |

**왜 바꿨나.** 쓰기 길이 여러 갈래(큐 · 큐 밖 직접 호출 · `partner_outbox`)였고, 계정(시스템 · 직원)과 판정(10초 동기화를 기다려 확인 · 3회 재전송)이 경로마다 달라 화면 · ext · 동기화가 서로 다른 값을 봤다. 「DAY 값 먼저 바꾸고 KOS 는 나중」이라 KOS 가 거절해도 DAY 에 남고, 그 값을 지키려고 동기화 칸 보호를 덧댔다. 이제 **「DAY 값 준비 → KOS → 확인되면 DAY 반영 · 실패면 버림」 한 길**로 모았다. 사용자 말로는 「우리 DB 에 쓰고 그 값을 KOS 에 넣는다」 · 「지금 안 잡으면 계속 어긋날 것」.

두 갈래(SPEC-000 §2.2.0): **연결 있는 병원**(살아 있는 `crm_connection`) = 위 원칙 전부 · **연결 없는 병원** = DAY 만 · 큐 행 없음 · 처음부터 `confirmed` · 응답 모양 같음. 이번 범위에서 연결 없는 병원 갈래가 되는 쓰기 = 현황판 · 시술전후사진 · 공지 · 여권 스캔 · 메모(ext 언어 · 오더 · 상담 · 고객 차트 메모) · 펜차트. 예약 상세 쓰기 · 예약 요청 [예약 생성] = 503 `kos_unavailable`(`services/reservation_write_base.py` `vendor_of`) · 데스크 수납 [등록] = `awaiting_desk` — 다음 작업.

---

## 2. 새 KOS 쓰기를 더하는 법

### 2.1 순서(요청 쪽)

코드 순서 그대로다(ext 기준 = `services/ext_writes.py` `Writer.memo` · `pen_charts.save` · `ext_charty.start_consultation` — SPEC-000 §2.2.5 검사 순서 ⑥ → ⑦ → ⑧ 과 같다).

| 단계 | 할 일 | 코드 자리 |
|---|---|---|
| 1 | (ext) 직원 확인 — 헤더 · 그 병원 활성 직원(400) | `ext_writes.writer_staff` |
| 2 | 병원 잠금 | `emr/sync_partner_guards.py` `lock_hospital` |
| 3 | 대상 읽기(없으면 404) | `ext_detail.reservation` · `ext_customer.customer_by_id` |
| 4 | 연결 확인 — `syncable_connection(session, hospital)` 가 `None` 이면 **연결 없는 병원 갈래**(2.6)로 | `services/crm_connections.py` |
| 5 | 대상 KOS id 확인(⑥) — 방문 · 고객 `external_ref` 가 없으면 409 `reservation_not_linked` · 현황판은 `Skipped` → 같은 409 | `services/ext_catalog.py` `external_ids` · `board_transactions.Skipped` |
| 6 | 순서 키 잠금 + 반영 대기 검사(⑦) — 같은 순서 키에 `pending` · `sent` · `unknown` 행이 있으면 409 `conflict` | `ext_writes.require_ready` → `outbox.lock_order_key` · `has_open` → `day/errors.py` `write_pending()` |
| 7 | (ext) 직원 토큰 확인(⑧) — 없으면 409 `staff_login_required` · 아무것도 남기지 않음 | `require_ready` → `outbox.staff_token` |
| 8 | (파일이면) `session.rollback()` → 저장소에 올림(**transaction 밖**) → 새 transaction 에서 순서 키 잠금 + `has_open` 만 재검사(병원 잠금 · 직원 토큰은 다시 보지 않음) | 2.7 · `pen_charts._commit` |
| 9 | `event_log` 1행(= `writeId`) + **DAY 쪽 변경을 `payload.stage` 에** + 큐 행 적재 → 커밋 | 2.2 · 2.3 |
| 10 | 바로 보내기(kick) | `services/outbox_kick.py` `send_now` |
| 11 | 결과 받기 — 화면 = transaction 없이 최대 6초 기다림 · ext = 기다리지 않고 202 | `services/write_results.py` `wait` · `raise_failed` / `ext_writes.accepted`(커밋 → `send_now` → `result_of`) |

- ext 메모 · 언어 · 펜차트는 **방문(`board:`) 잠금을 잡지 않는다**(순서 키만). 방문 잠금은 현황판 · 확인 · 동기화 · ext 상담 시작(`_writable_visit` → `lock_visits`)만 잡는다.
- **현황판은 잠금이 먼저다** — `board_transactions._lock_visit`(순서 키 → 방문 잠금 · 직후 `has_open` 을 `session.info` 에 둠) → `no_open_write`(409 `conflict`) → 판정 · `_vendor` · `Skipped`.

### 2.2 큐 행 — `outbox.enqueue`

`emr/outbox_persistence.py` `enqueue(session, *, hospital_id, vendor, visit_id, api, path, body, expect, event_id, sender_staff_id, order_key, kind)` — commit 은 부르는 쪽.

| 칸 | 뜻 | 규칙 |
|---|---|---|
| `order_key` | 순서 · 막힘 · 잠금 단위 | `visit:{visit_id}`(방문 쓰기 · 여권 스캔 · 펜차트) · `customer:{customer_id}`(ext 언어) · `notice:{hospital_id}:{KST 날짜}`(공지). 함수 = `outbox.visit_key` · `customer_key` · `notice_key`. 없으면 방문 키 |
| `seq` | 그 키 안 순서 | `enqueue` 가 advisory lock 으로 매김 · 유일 (`order_key`, `seq`) |
| `kind` | 한 행이 하는 KOS 호출 순서 | 기본 `call`(`api · path · body` 한 번). 여러 호출이면 새 kind(2.5) |
| `body` | 고정 입력 | 파일 바이트 금지(저장소 키만) · 민감 칸(여권번호 등)은 봉해서 · 봉하기 = `customer_personal.seal_passport` · 마무리 뒤 비움 = `outbox_persistence._drop_sealed`(`SEALED_KEYS`) |
| `expect` → DB 칸 **`confirm`** | 2xx 뒤 다시 읽어 맞춰 볼 칸 | **비면 적재 거절**(`ValueError`). 인자 이름은 `expect`, 칸 이름은 `confirm`(migration 0037 에서 바뀜) |
| `sender_staff_id` | 누른 직원 — 그 직원 토큰으로 보냄 | 자동 조작은 2.4 |
| `event_id` | 그 조작의 `event_log.id` = `writeId` | 한 조작의 큐 행들을 묶어 결과를 낸다(`write_results.combine`) |
| `visit_id` | NULL 허용 | 방문이 있는 쓰기만 — 확인 · SSE 대상 |
| `error_kind` | 실패 종류 | `kos_rejected` · `staff_login_required` · `blocked` · `unknown_timeout` · `unsupported`(`WriteErrorKind`) |
| `attempts` · `checks` | 0/1 · 다시 읽은 횟수 | 재전송 없음 — 기록만 |

### 2.3 DAY 반영 = `confirmed` 때

| 방식 | 언제 | 코드 |
|---|---|---|
| savepoint 차이 | 조작이 DAY 행을 지금처럼 바꾸는 코드일 때 — `begin`(방문 잠금 뒤 「앞」 읽기) → 조작 → `capture`(차이) → savepoint 되돌림 · `event_log.payload.stage` 에 차이만 커밋 | `services/write_stage.py` `begin` · `capture` · `move_out` |
| 직접 차이 | 넣을 행 · 바꿀 칸을 직접 알 때 | `write_stage.rows_diff(put=…, changes=…)` · `put_rows` · `add_changes` · `with_related` |
| 반영 | 그 조작의 큐 행이 모두 `confirmed` → 같은 transaction 에서 다시 씀 · 하나라도 `failed` → 버림 · 어느 쪽이든 `stage` 지움 | `services/write_settle.py` `apply_stages` → `write_stage.apply` |
| 이미지 행 | 다시 읽은 목록에 행 id 가 다 보이면 그때 DAY 행 넣고 `external_ref` 연결 | `services/image_writes.py` `check_register` · `APPLIERS` |

DAY 사본(KOS 값)은 다시 읽은 값이 이긴다 — 동기화 **칸 보호는 없앴다**(`emr/sync_partner_guards.py` 의 `fields` · `consultation_memos` 는 빈 값을 돌려주는 자리만 남음). 모듈 자체와 `lock_hospital` 은 남아 있다.

### 2.4 잠금 순서 · 계정

- **잠금 순서 = 병원(`lock_hospital`) → 순서 키(`outbox:visit:` 등) → (방문 `board:`) → 큐 행.** **이 순서를 어기면 교착**(코드 검수 2 N1 이 그 사례 · `outbox_persistence.order_lock_name` 설명 · verify-day-chart 「반영 대기 저장」). 현황판은 `board_transactions._lock_visit` 가 순서 키 → 방문으로 잡는다.
- `lock_hospital`(`emr/sync_partner_guards.py`)을 잡는 곳: ext 서비스 · 펜차트 · `customer_visit_memos` · `consultation_checkout` · `reservation_request_ext` · `ext_sync` · `write_confirm` · 동기화.
- 계정: `sender_staff_id` = 누른 직원 · 그 직원의 만료 안 된 `external_session`(여럿이면 만료가 가장 늦은 것 — `emr/outbox_delivery.py` `staff_token`). **자동 조작만 시스템** — 출처 `event_log.type` 이 `dtos/emr_writes.py` `SYSTEM_ORIGIN_EVENTS`(「방 배정」 자동 완료 · 자동 방 · 자동 시작)일 때. 새 자동 조작이 아니면 이 목록에 넣지 않는다(`charty.consultation_start` 는 이번에 뺐다).
- 모든 다시 읽기 · 동기화 = 시스템 계정.

### 2.5 새 kind(여러 호출 · 보낼 때 고름)

| 할 일 | 자리 |
|---|---|
| kind 이름 | `emr/write_kinds.py`(`CALL` · `NOTICE` · `IMAGES_REGISTER` · `IMAGES_DELETE` · `VISITOR_PERSONAL` · `CONSULTATION_MEMO` · `RECORD_MEMO` · `CHECKOUT_TICKETS`) |
| 호출 순서(업체 어댑터) | `emr/kos/__init__.py` `KIND_SENDERS` — `send` 가 `kind != call` 이면 여기로 |
| 2xx 뒤 확인 | `services/write_kinds.py` `CHECKS` 에 등록(`write_confirm.KindCheck`) · `call` 은 `write_confirm` 이 예약 상세 · 고객 상세로 직접 확인 |
| 판정(순수 함수) | `emr/outbox_rules.py` — `decide_after_send` · `decide_on_poll` · `decide_stale` · `rejected`(4xx · 단 408 · 429 = 모름) |
| §2.2.6 표 | SPEC-000 §2.2.6 에 「쓰기 경로 · 다시 부를 읽기 · 맞춰 볼 칸」 행을 먼저 더한다(SPEC 없이 코드 먼저 금지) |

### 2.6 연결 없는 병원 갈래

`syncable_connection` 이 `None` 이면 큐 행 없이 DAY 값만 바꾸고 커밋 · 결과 = `confirmed`(같은 응답 모양 · 같은 `writeId`). `reservation_not_linked` · `conflict`(큐 기준) · `staff_login_required` 검사는 이 갈래에 없다. 예: `services/ext_writes.py` `Writer.language` · `memo` · `services/pen_charts.py` `_commit` · `services/ext_charty.py` `start_consultation`. **KOS 를 뗀 DAY 단독 운영 대비**이므로, 새 쓰기도 이 갈래를 같이 짓는다. 업체 칸을 DAY 표에 두지 않는다 — KOS id 는 `external_ref` 에만.

### 2.7 파일 쓰기

1. 형식 · 크기 검사(`policies/photos.py` `PHOTO_MAX_BYTES` 5MB · `image_type`).
2. 행 id 를 미리 정하고 저장소에 올림 — **DB 를 놓고**(`session.rollback()` 뒤) · 키 = `storage_contracts.new_key(병원, 확장자, 용도)` · 용도 예 `agreement`.
3. 새 transaction 에서 반영 대기 재검사 — 순서 키 잠금 + `has_open` 만(올리는 동안 잠금을 놓았으므로 · 병원 잠금 · 직원 토큰은 다시 보지 않음) → `image_writes.queue_register`(`images` = `key` · `fileName` · `contentType` · `shotAt` · `memo` · `rows` = 확인 때 넣을 DAY 행).
4. KOS `fileName` = `{고객 이름}_{YYYYMMDD}_{행 id 32 hex}.{jpg|png}`(`kos_file_name`) — 다시 읽기가 이 32 hex 로 KOS 이미지 id 를 찾는다.
5. worker 가 `services/outbox_files.py` `read_all` 로 저장소에서 읽어 presigned → `PUT` → `register` 1회. 커밋 전 실패면 올린 파일 지움 · 큐 행이 생긴 뒤 실패한 파일은 `drop_files` 가 정리.
6. 여러 장 = 한 행 = 한 건(하나 실패면 전부 실패).

### 2.8 하지 말 것

| 금지 | 이유 |
|---|---|
| 큐 밖에서 KOS 쓰기 직접 호출(라우터 · 서비스에서 `post_kos` 등) | 원칙 ② — 사진 · 여권 · 공지 직접 호출을 이번에 다 없앴다 |
| 공개(open) KOS 경로 새로 쓰기 | 공개 API 는 문진 3개만(`get-visitor-questionnaire` · `get-questionnaire-agreements` · `submit-visitor-questionnaire`) · 그 밖 공개 경로는 내부로 바꿨다 |
| DB transaction · 행 잠금을 쥔 채 KOS 호출 · 저장소 올리기 · 6초 기다림 | 잠금 대기 · 교착. 화면 요청은 커밋 뒤 transaction 없이 `write_results.wait` |
| 같은 쓰기 재전송 · [다시 시도] 경로 | 원칙 ④ — `failed` 면 사람이 처음부터 다시 누른다 · `unknown` 은 같은 읽기로 마무리만 |
| 확인 전에 DAY 업무 값 바꾸기 | 원칙 ④ — `payload.stage` 에 두고 `confirmed` 때 반영 |
| 직원 토큰 없을 때 시스템 계정으로 대신 · 기다리기 | 원칙 ① |
| 빈 `expect`(확인 조건) | 확인할 수 없는 쓰기는 끝내 `failed` — `enqueue` 가 거절 |

---

## 3. 화면 · 앱 쪽 계약

### 3.1 쓰기 결과 네 값

| 값 | 뜻 | 화면 | 앱 | ext |
|---|---|---|---|---|
| `pending` | 반영 대기(큐 `pending` · `sent`) | 「반영 중」 — 누른 자리 잠금 | 성공 토스트 없음 · 차트는 쓴 줄 유지 | 202 `status` · 폴링 |
| `unknown` | 5xx · 시간 초과 · 6초 안 확인 안 됨 → 동기화 마무리 | 「반영 중」 | 같음 | 같음 |
| `confirmed` | 반영됨(행 없음 = 바로 `confirmed`) | 지금 응답 그대로 | 성공 | 끝 |
| `failed` | 반영 안 됨 · DAY 값 그대로 | 실패 토스트 | 실패 토스트 | `error.code` |

종합 규칙(`services/write_results.py` `combine`): 행 없음 → `confirmed` · 하나라도 `failed` → `failed` · 하나라도 `unknown` → `unknown` · 전부 `confirmed` → `confirmed` · 그 밖 → `pending`. `sent` 는 밖으로 내보내지 않는다.

### 3.2 입구별

| 입구 | 계약 | 코드 |
|---|---|---|
| 웹(현황판 · 차트 · 사진 · 공지) | 최대 **6초** 기다림(설정 `write_wait_seconds` · `common/config.py`) · `confirmed` = 지금 응답 · 6초 안 `failed` = 도메인 예외 → `X-Day-Error` 토스트(SSE 토스트 없음) · 6초 안에 못 끝남 = 응답 머리 `X-Day-Write-Status` · `X-Day-Write-Id` · `X-Day-Write-Visit` | `routers/write_status.py` `mark` · `settling_response` |
| 웹(예약 상세) | HX-Trigger `day:res-queued{writeId, visitId, action, message, writeStatus}` · `confirmed` 면 바로 풂 · `pending` · `unknown` 이면 누른 버튼 잠금 | `static/day.js`(예약 쪽) · `routers/reservation_detail.py` |
| SSE | **6초 뒤 끝난 쓰기만** `write_settled{visitId, writeId, action, status}`(한 번 · `payload.announced`) · 6초 뒤 실패 토스트는 `kos_failed` 그대로([다시 시도] 버튼 없음) · day.js 는 전환 기간 동안 옛 이름 `write_confirmed` 도 받음 | `services/write_settle.py` `announce` · `services/board_events.py` · `routers/board_streams.py` · `reservations_streams.py` |
| 앱 | 쓰기 응답에 `writeStatus` · `writeId`(바꾼 것 없으면 칸 없음) · `pending` · `unknown` 이면 **`GET /api/writes/{writeId}` 를 1초 간격 · 180초 상한**으로 조회 · 멈춤 = 상한 · 화면 떠남 · 404 · 403 · 세션 끝 | `routers/api/writes.py` · `app/lib/data/write_watch.dart` · `app/lib/model/write_status.dart` |
| ext | 기다리지 않음 — 202 `{writeId, status}` · `GET /api/ext/writes/{writeId}` | `routers/api/ext.py` · `ext_write_contract.py` |

`GET /api/writes/{writeId}`(앱)과 ext `GET /writes/{writeId}` 는 같은 서비스(`ext_writes.write_state` · `app=True` 면 그 병원 `event_log` 중 `ext_view` 를 뺀 전부(ext · 자동 조작 기록 포함) · 아니면 `ext_*` · 차티 상담 시작만)이고 같은 꼴 `{writeId, status, error: null | {code, message}}`.

### 3.3 토스트 규칙

| 상황 | 웹 | 앱 |
|---|---|---|
| 6초 안 `failed` | 응답 오류 → 기존 `X-Day-Error` 토스트(그 화면 실패 글자 · 사진 = 기존 C27) · SSE 로 다시 알리지 않음 | 응답 실패 토스트 |
| 6초 뒤 `failed` | SSE `kos_failed` 토스트(다른 화면은 판 신호로 다시 그림) | 1초 조회로 받은 `error.code` → 그 화면 기존 실패 글자 · 비면 기존 KOS 실패 글자(`writeFailedText`) |
| 6초 뒤 `confirmed` | `write_settled` → 잠금 풀고 다시 읽음 · 새 토스트 없음 | 반영 대기 풀림 |
| 503 `kos_unavailable`(연결 없는 병원의 예약 상세 쓰기) | 기존 KOS 실패 글자(`KOS_FAILED_MESSAGE`) 재사용 | — |
| 새 오류 코드 글자(`staff_login_required` · `blocked` · `unknown_timeout` 등) | **새로 짓지 않는다** — SPEC-000 OQ-W-5 열림 · 기존 글자 재사용 | 같음 |

---

## 4. 상태 · 오류 코드 표

### 4.1 큐 행 상태(`external_outbox.status`)

| 전이 | 조건 | 코드 |
|---|---|---|
| → `pending` | 조작이 큐 행을 넣고 커밋 | `enqueue` |
| `pending` → `sent` | worker 가 보내기 직전 | `outbox_delivery.send_pending` |
| `sent` → `confirmed` | 2xx → 다시 읽기(1초 · 6초)에서 `confirm` 맞음 · DAY 반영 같은 transaction | `write_confirm.confirm_sent` |
| `sent` → `failed` | 4xx(`kos_rejected` — 단 한 번 다시 읽어 이미 맞으면 `confirmed`) · KOS 401(`staff_login_required`) | `outbox_rules.decide_after_send` · `decide_no_token` |
| `sent` → `unknown` | 5xx · 408 · 429 · 시간 초과 · 응답 못 받음 · 2xx 인데 6초 안 안 맞음 | `decide_after_send` · `decide_unconfirmed` |
| `unknown` → `confirmed` | 동기화 회차마다 같은 읽기 → 맞음 | `write_confirm.settle_unknown` |
| `sent` · `unknown` → `failed` | 180초(`outbox_sent_stale_seconds` 기본) 넘도록 안 맞음 → `unknown_timeout` | `decide_stale` · `fail_stale` |
| `pending` → `failed` | 보낼 차례에 직원 토큰 없음(claim 전) → `staff_login_required` | `outbox_delivery`(`decide_no_token`) |
| `pending` → `failed` | 앞 행 `failed` → `blocked` · 앞 새 고객 ref 를 못 풂 → `blocked` | `outbox_persistence._block_later`(`Transition.blocks_later`) · `outbox_delivery` |
| `pending` → `failed` | 어댑터가 모르는 kind → `unsupported` · 저장소 파일 없음 → `kos_rejected` | `outbox_delivery` |
| `pending` → `failed` | 자동 조작인데 시스템 토큰을 180초 못 받음 → `unknown_timeout` | `outbox_rules.decide_no_system_token` |
| `pending` → `failed` | 600초(`PENDING_LIMIT_SECONDS`) 넘게 못 보냄 → `unknown_timeout` | `outbox_rules.decide_stale` |
| ~~`failed` → `pending`~~ · ~~`sent` → `pending`~~ | **없앰**(재전송 · [다시 시도]) | — |

같은 순서 키의 뒤 행은 앞 행이 `unknown` 인 동안 기다린다(같은 조작의 행은 이어 보냄). 한 건이 여러 호출이면 중간 4xx = 그 건 `failed` · 앞 호출은 되돌리지 않음(보상 없음).

### 4.2 오류 코드(이번에 쓰는 것)

| 코드 | HTTP | 어디서 | 뜻 |
|---|---|---|---|
| `conflict` | 409 | 웹 · 앱 · ext | 같은 순서 키에 반영 대기 쓰기 — `write_pending()` = 기존 `BoardConflict` |
| `kos_rejected` | 409(화면 6초 안) · 상태 `error.code` | 웹 · 앱 · ext 상태 | KOS 4xx — `write_failed()` = 기존 `KosRejected(code=…)` |
| `staff_login_required` | 409(ext 요청 때 · 화면 6초 안) · 상태 `error.code` | 웹 · 앱 · ext · 상태 | 직원 토큰 없음 · 보낼 때 만료 · 401 |
| `blocked` | 409(화면 6초 안) · 상태 `error.code` | 웹 · 앱 · 상태 | 앞 쓰기 실패로 안 보냄 |
| `unknown_timeout` | 409(화면 6초 안) · 상태 `error.code` | 웹 · 앱 · 상태 | 마무리 상한 넘음 |
| `unsupported` | 409(화면 6초 안) · 상태 `error.code` | 웹 · 앱 · 상태 | 어댑터가 모르는 kind |

화면 6초 안 실패는 `write_failed()` 가 `code = error_kind` 로 409 를 낸다(`day/errors.py`) — 그래서 `kos_rejected` 만이 아니라 `staff_login_required` · `blocked` · `unsupported` · `unknown_timeout` 도 409 로 올 수 있다.
| `reservation_not_linked` | 409 | ext · 현황판(`Skipped`) | 대상 KOS id 없음 · 다시 해도 안 됨 |
| `staff_not_found` | 400 | ext | `X-Ext-Staff-Id` 가 그 병원 활성 직원 아님 · 시스템 계정 |
| `write_not_found` | 404 | 앱 · ext 상태 조회 | 모르는 id · 다른 병원 · uuid 아님 |
| `signed_agreement_not_found` · `template_not_found` | 404 | ext 펜차트 | 없음 · 반영 대기 id |
| `idempotency_conflict` | 409 | ext P3 | 같은 키 다른 본문 |
| `kos_unavailable` | 503 | 웹 예약 상세 · 예약 요청 [예약 생성] | 연결 없는 병원(이번 범위 밖) |
| `invalid_request` | 400 | 전부 | NUL 글자(`session.reject_nul` — 웹 · 앱 · ext · 문진 한 곳) · ext 헤더 · 본문 · 길이(메모 5,000 · 언어 64) |
| `session_expired` | 401 | 웹 · 앱 | 화면 요청은 세션 = 토큰 — 지금 그대로 |

ext 쓰기 검사 순서 정본 = SPEC-000 §2.2.5: ① 키 · 한도 → ② 400 헤더 → ③ 400 `staff_not_found` → ④ 404 → ⑤ 400 · 413 본문 → ⑥ 409 `reservation_not_linked` → ⑦ 409 `conflict` → ⑧ 409 `staff_login_required` → ⑨ 202. 라우터가 `ext_writes.precheck`(② ~ ④) 뒤에 본문(⑤)을 읽는다(`ext_write_contract.read_body`). 걸리면 아무것도 남기지 않는다.

---

## 5. 주요 파일 지도

| 파일 | 역할 |
|---|---|
| `backend/day/emr/outbox_persistence.py` | 큐 적재 `enqueue` · 순서 키 · `lock_order_key` · `has_open` · 상태 이동 |
| `backend/day/emr/outbox_delivery.py` | worker 보내기 · 토큰 고르기 · 2xx/4xx/5xx 판정 · 만들기 id 묶기 |
| `backend/day/emr/outbox_rules.py` | 판정 순수 함수 · `PENDING_LIMIT_SECONDS` · 확인 조건 비교 |
| `backend/day/emr/outbox_confirmation.py` | 동기화 · 연쇄에서의 확인 |
| `backend/day/emr/write_kinds.py` | kind 이름 |
| `backend/day/emr/kos/__init__.py` | KOS 어댑터 · `KIND_SENDERS` |
| `backend/day/services/write_stage.py` | DAY 쪽 변경을 `payload.stage` 에 두기 · 반영 |
| `backend/day/services/write_confirm.py` | 2xx 뒤 다시 읽기 · `unknown` 마무리 |
| `backend/day/services/write_settle.py` | 확인된 조작 반영 · `write_settled` 알림 |
| `backend/day/services/write_results.py` | 네 값 종합 · 6초 기다림 · `raise_failed` |
| `backend/day/services/write_kinds.py` | kind 별 확인 함수 등록 |
| `backend/day/services/image_writes.py` | 사진 · 여권 사진 · 펜차트 서명본 올리기 · 지우기 공통 |
| `backend/day/services/outbox_files.py` | 큐 파일(저장소 키) 읽기 · 실패 파일 정리 |
| `backend/day/services/customer_personal.py` | 고객 개인정보 쓰기(여권 칸 · 언어 · 봉함) |
| `backend/day/services/memo_writes.py` | 예약 · 오더 · 상담 · 상담 기록 메모 |
| `backend/day/services/reservation_notice.py` · `emr/notice_writes.py` | 공지 |
| `backend/day/services/pen_charts.py` · `pen_chart_backfill.py` | 펜차트 P1 ~ P6 · 백필 단계 |
| `backend/day/services/ext_writes.py` | ext 쓰기 공통 · 검사 순서 · `write_state` |
| `backend/day/services/ext_charty.py` | 차티 상담 시작(N-1) |
| `backend/day/services/board_transactions.py` | 현황판 조작 잠금 · `no_open_write` · `Skipped` |
| `backend/day/routers/api/ext.py` · `ext_pen_chart.py` · `ext_write_contract.py` | ext 경로 · 헤더 · OpenAPI 손질 |
| `backend/day/routers/api/writes.py` | 앱 `GET /api/writes/{writeId}` |
| `backend/day/routers/write_status.py` | 웹 응답 머리(`X-Day-Write-*`) |
| `backend/day/dtos/emr_writes.py` | `SYSTEM_ORIGIN_EVENTS` |
| `backend/day/errors.py` | `write_pending()` · `write_failed()` |
| `backend/day/static/day.js` | 웹 잠금 · `write_settled` 처리 |
| `app/lib/data/write_watch.dart` · `app/lib/model/write_status.dart` | 앱 1초 조회 · 네 값 |

---

## 6. 검증

| 항목 | 규칙 |
|---|---|
| `scripts/check.sh` | **PR 전 전체(`--pure` 아님) 필수** — ruff · format · strict mypy · contracts · Taut · 테스트 전부. 진단 baseline 추가 · 파일 제외로 통과시키지 않는다 |
| Taut | `taut.toml` strict. **EXC001 한 오류 코드 = 한 예외** — 같은 코드의 새 예외 클래스를 만들지 말고 기존 것을 쓴다(`conflict` = `BoardConflict` · `kos_rejected` = `KosRejected` · `invalid_request` = `InvalidRequest` — 실을 값이 더 있으면 기존 예외에 칸을 더함) · **SCHEMA003** 응답은 `from_internal` 등 등록 매핑으로 · **LOG001** 외부 호출 로그는 등록된 wrapper 로(`wrappers` 추가는 이번 `get_signed_bytes` 한 건만 허락됨) · 파일 700줄 이하 |
| verify-day-chart | `.agents/skills/verify-day-chart/` — `source-map.json` 에 묶인 함수(차트 저장 · `_world` · `_finish` · 큐 등)를 바꾸면 `maintain-day-chart-checks` 절차 전부(모델 검토 → hash → 정상 · 고의 오류 · 실제 DB · 상태도 재생성). 약화 금지 · 못 돌리면 blocked 로 두고 hash 를 고치지 않는다. 연결 병원 기준 모델 = `.agents/skills/verify-day-chart/specs/ChartSaveStaged.tla` · 실행기 = `.agents/skills/verify-day-chart/scripts/staged_tlc.py`(루트 `scripts/` 아님) |
| KOS HAR 명세 | 새 HAR 을 요청하기 전에 메인 로컬 `kknaks_profile/reference/2026-12-02-kos-har/` 의 `INDEX.md`(「KOS 경로 → HAR」) · `API.md` · `openapi.json` 에서 먼저 찾는다. HAR 본문은 커밋하지 않는다 |
| 실물 | 새 KOS 경로는 데모 지점에서 실물 1회(응답 · 다시 읽기 칸) — 데모 지점은 운영 호스트의 별도 테넌트 |

---

## 7. 이번 범위 밖 · 다음 작업

| 항목 | 지금 | 다음 |
|---|---|---|
| 예약 상세 쓰기 15개(접수 · 단계 · 상담사 · 상담실 · 오더 메모 · 귀가 · 일정 변경 · 담당의 · 취소 · 예약 등록 등) | KOS 가 만들고 동기화로 들어옴 · 연결 없는 병원 = 503 | **「DAY 원장 쓰기」** — DAY 가 visit · customer 행을 직접 쓰고(id · 중복 검사 · 점유 판정) → KOS → 실패면 되돌림 · 동기화가 그 행을 덮지 않게 · 별도 SPEC 부터 |
| 예약 요청 [예약 생성] | 연결 없는 병원 = 503 | 위와 같은 작업 |
| 데스크 수납 [등록](시술권 등록 N-2) | 연결 없는 병원 = `awaiting_desk` | 위와 같은 작업 |
| KOS 없는 병원(DAY 단독 운영) | 이번 범위 쓰기만 DAY 갈래 | 위 작업이 끝나야 전부 |
| 데모 시드 · 로그인 · 문진 공개 3경로 · 백필(읽기) | 원칙 밖(⑩) | 그대로 |
| 새 오류 코드 화면 글자 | 비어 있음 · 기존 글자 재사용 | SPEC-000 OQ-W-5 |

---

## 8. 바뀐 것 목록(`dbd930fb` → `1561f183`)

### 8.1 없앤 경로

| 경로 | 대신 |
|---|---|
| ext `POST /api/ext/reservations` | 예약 요청 E1 |
| 웹 `POST /reservations/visits/{visit_id}/retry` · `POST /reservations/retry` · `POST /reservations/requests/{request_id}/retry` | 없음(실패면 처음부터) |
| 웹 `POST /board/visits/{visit_id}/photos/{photo_id}/kos-retry` | 없음 |
| 앱 `/api` `POST /visits/{visit_id}/photos/{photo_id}/kos-retry` · `POST /id-photos/{photo_id}/kos-retry` | 없음 |

### 8.2 새 경로

| 경로 | 무엇 |
|---|---|
| ext `GET /api/ext/writes/{writeId}` | 쓰기 결과 |
| ext `GET /agreement-templates/{templateId}/image` · `POST …/signed-agreements` · `GET …/{signedAgreementId}/image` · `DELETE …/{signedAgreementId}` | 펜차트 P2 · P3 · P5 · P6 |

응답만 바뀐 경로(새 경로 아님): ext `GET /agreement-templates`(P1) · `GET /reservations/{reservationId}/signed-agreements`(P4).
| 앱 `GET /api/writes/{writeId}` | 앱 쓰기 결과 |

### 8.3 없앤 테이블 · 파일

| 무엇 | 자리 |
|---|---|
| `partner_outbox` | 0038 드롭 · 상담 계획은 새 표 `consultation_checkout` 로 |
| `partner_agreement_catalog` · `partner_visit_agreements`(ext 동의서 캐시) | 0039 드롭 |
| `emr/ext_commands.py` · `services/ext_agreements.py` · `services/ext_delivery.py` | 삭제 |

### 8.4 migration

| 리비전 | 내용 |
|---|---|
| `0037_outbox_write_transaction` | `external_outbox` 넓힘 — `order_key`(기존 행 = `visit:{visit_id}`) · 유일 (`order_key`, `seq`) · `kind`(기존 = `call`) · `expect` → `confirm` · `error_kind` · `visit_id` NULL 허용 · enum `outbox_status` 에 `unknown` |
| `0038_drop_partner_outbox` | 새 표 `consultation_checkout`(기존 행 옮김) · `partner_outbox` 드롭 — 남은 반영 대기 행이 있으면 migration 이 스스로 `RuntimeError` 로 멈춘다 |
| `0039_pen_chart` | `agreement_category` · `agreement_template` · `signed_agreement` 만들기(표만 · 데이터는 백필) · 캐시 표 둘 드롭 |
| `0040_pen_chart_request_key` | P3 `Idempotency-Key` 유일 부분 인덱스(`event_log` 병원 + `payload.requestKey`) — 브리프의 0037 ~ 0039 밖에 하나 더 있음 |

### 8.5 그 밖

- 문서: `AGENTS.md` 「외부 쓰기」 줄 · `docs/development/backend-reliability.md`(요청은 커밋 뒤 transaction 없이 최대 6초 기다릴 수 있음) · `taut.toml` wrappers(`get_signed_bytes`) · verify-day-chart `SKILL.md` · `ChartSaveStaged.tla` · `staged_tlc.py` · `source-map.json`.
- 백필: `runtime.backfill` 에 「펜차트 템플릿」 단계(`services/pen_chart_backfill.py`) — dev = 데모 · prod = 명동점에 같은 명령.
- 저장소 용도 `agreement` 추가(`agreement/{병원}/{32 hex}.{jpg|png}`).
- 웹 · 앱 사진 탭의 「KOS 미반영」 **표시**만 없앰 — 칸 `kos_synced` · `kosSynced` · `kosError` 는 남아 있다(`dtos/photos.py` · `schemas/photos.py` · 앱 `chart_controller.dart`).
