# 검수 — 문서 2개(외부 연동처 공지 · DAY 개발자 안내) ↔ 코드 #318

- 기준: CENTURION_DAY `1561f183`(base `dbd930fb`) · 생성 ext OpenAPI(`create_ext_app().openapi()` 재생성) · `tests/day/test_ext_contract.py` · SPEC-009 P3 절
- 문서: `reference/2026-12-02-day-write-principles/ext-partner-notice.md`(공지) · `day-dev-write-guide.md`(안내)
- read-only. 고친 파일 없음.

## 판정: **FAIL** — FAIL 3 · WARN 9 · NOTE 6

- 공지: 경로 · 메서드 · 헤더 · 응답 꼴 · 오류 코드 · HTTP 상태 · 검사 순서 대부분 코드와 같다. 다만 **P3 `Idempotency-Key` 범위**가 코드 결함과 얽혀 연동처가 500 을 맞을 수 있다(F1).
- 안내: 기호 · 파일 이름은 거의 다 맞다. 다만 「새 쓰기 더하는 법」 **단계 순서가 코드 · 자기 §4.2 와 다르고**(F2), `blocked` 를 정하는 함수가 틀렸다(F3).
- KOS · 내부 말 누출: 공지 본문에는 없다. 남은 것은 계약 값 자체(`kos_rejected` · 옛 `kos_unavailable`)뿐이다(N1).
- 비밀 · 고객 정보: 없음.

---

## FAIL

### F1 · 공지 L117 · L122 — P3 `Idempotency-Key` 범위(코드 결함 · 공지 누락)
- 코드:
  - 앞 저장 찾기 `pen_charts._replay`(`services/pen_charts.py:386-406`)는 **병원 + 예약(`visit_id`) + 키**로 찾는다.
  - 유일 인덱스 0040(`migrations/versions/20261202_0040_pen_chart_request_key.py:25-27`)은 **병원 + 키**다. SPEC-009 L155 도 「병원 + 키 유일」이다.
- 결과: 같은 병원에서 **같은 키를 다른 예약에 다시 쓰면** 이렇게 된다.
  1. `_replay` 가 앞 저장을 못 찾는다.
  2. `_commit` 의 flush 에서 `IntegrityError` 가 난다.
  3. `except IntegrityError` 에서 다시 `_replay` 를 불러도(같은 예약 조건) 못 찾고 `raise` 한다(`pen_charts.py:369-378`).
  4. **500**. 올린 파일은 지운다. 이 경우를 다루는 테스트는 없다(`tests/day/board/test_pen_chart_request_key.py` 는 같은 예약만 본다).
- 이 결과는 코드를 읽고 따라간 것이다. 실행해 재현하지는 않았다.
- 공지 L122 는 「같은 키 + 같은 본문 = 처음 결과」만 쓰고 키의 범위를 말하지 않는다. 예약마다 같은 키 꼴(예: 양식 id · 순번)을 쓰는 연동처가 그대로 맞는다.
- 맞는 값(둘 중 하나):
  - (가) 코드: `_replay` 를 병원 + 키로 찾게 맞춘다. 다른 예약의 같은 키는 409 `idempotency_conflict` 로 응답한다.
  - (나) 공지: 「키는 병원 안에서 한 번만 — 저장마다 새 키(UUID 권장)」를 적는다.
- 권장: 코드 (가) + 공지에 한 줄.

### F2 · 안내 L32-42(§2.1 순서표) — 단계 순서가 코드와 다름
- 문서 순서: 1 연결 → **2 잠금(순서 키 → 방문)** → **3 반영 대기(409 conflict)** → **4 KOS id(reservation_not_linked)** → 5 직원 토큰 → 6 파일 → 7 적재 → 8 kick → 9 결과.
- 코드 `ext_writes.Writer.memo`(`services/ext_writes.py:243-293`)의 순서:
  1. `writer_staff`
  2. `lock_hospital`
  3. 대상 읽기
  4. `syncable_connection`
  5. `external_ids` — ⑥ `reservation_not_linked`
  6. `require_ready`(`:122-128`): 순서 키 잠금 → `has_open` ⑦ → `staff_token` ⑧
  7. 적재
  8. `accepted`(commit → `send_now` → `result_of`)
- `pen_charts.save`(`:302-335`) · `ext_charty.start_consultation`(`:115-130`)도 같은 순서다. 안내 자신의 §4.2 L190(⑥ → ⑦ → ⑧)과도 어긋난다.
- ext 메모 · 언어 · 펜차트는 **방문(`board:`) 잠금을 잡지 않는다**(순서 키만). 방문 잠금은 현황판 · 확인 · 동기화 · ext 상담 시작(`_writable_visit` → `lock_visits`)만 잡는다.
- 맞는 값:
  - 순서: (병원 잠금) → 연결 → 대상 KOS id(⑥) → 순서 키 잠금 + 반영 대기(⑦) → 직원 토큰(⑧) → (파일: rollback → 올림 → 새 transaction 에서 반영 대기 재검사) → 적재 · 커밋 → kick → 결과.
  - 현황판은 잠금이 먼저다(`board_transactions._lock_visit` · `_vendor` — `:75-84, 208`).

### F3 · 안내 L166 — `pending → failed(blocked)` 를 `decide_stale` 로 씀
- 코드: `decide_stale`(`emr/outbox_rules.py:121-134`)은 600초 · 180초 시간 초과만 다룬다.
- `blocked` 는 두 곳에서 정한다.
  - `outbox_persistence._block_later`(`:392-406` · `Transition.blocks_later`)
  - `outbox_delivery.py:331-342`(앞 새 고객 ref 를 못 풂)
- 맞는 값: `blocked` = `_block_later` · 600초 = `decide_stale`.

---

## WARN

### 공지
- **W1 · L117(P3 오류 칸) · L196** — P3 저장소 오류가 빠졌다.
  - 저장소 꺼짐 → **409 `photo_disabled`**(`services/visit_photos.py:79-80` `disabled()` ← `storage()`).
  - 저장소 쓰기 실패 → **503 `photo_disabled`**(`unavailable` · `store`).
  - multipart 본문 전체 **100MiB 초과 → 413 `photo_too_large`**(`routers/photo_forms.py:35-46`).
  - 공지는 「한 장 5MB」만 말한다. §5 표의 `photo_disabled` 는 503 하나뿐이다.
- **W2 · L116 · L68(상담 시작)** — 아래 넷은 코드와 다르다(`services/ext_charty.py:83-124 · 182-198`).
  - (a) 예약이 **이미 「상담 중」**(DAY 에서 시작함)이면 ⑥ ~ ⑧ 을 보지 않고 바로 202 `confirmed`(새 `writeId`)를 준다.
  - (b) `visit_stage_changed` 의 허용 단계는 「상담 대기 **또는 상담 중**」이다. 「상담 대기가 아님」은 덜 정확하다.
  - (c) 「이미 시작」 검사는 `visit_not_today` **앞**이다. 지난날 시작한 예약은 409 가 아니라 앞 쓰기를 돌려준다.
  - (d) 돌려주는 쓰기 = 그 예약의 **가장 최근** 상담 시작 기록(`order_by occurred_at desc`)이다. 공지의 「처음 시작한 쓰기」와 다르다. 앞 시도가 `failed` 였으면 다르게 보인다.
  - 맞는 값: 「이미 상담 중이면 바로 `confirmed` · 이미 시작 기록이 있으면 그 쓰기(가장 최근)」. 검사 순서에 「이미 시작 → 그 결과」를 404 다음에 둔다.
- **W3 · L96** — `signed[].fileName` 은 「그대로」가 아니다.
  - 전: 서명 이미지 원본 파일명(`git show dbd930fb:backend/day/dtos/partner_agreements.py:40`).
  - 후: 그 **양식의** `fileName`(`pen_charts.signed` → `AgreementTemplate.file_name`).
  - 같은 이름 · 다른 뜻이므로 「뜻 바뀜」으로 적는다.
  - L80 `categoryTitle` 도 전에는 null 가능, 지금은 필수(`schemas/ext_agreements.py:33`)다.
- **W4 · L167** — 폴링 간격이 「확인 필요」로 남았다. 연동처에 보내기 전에 정해야 한다. 코드 · SPEC-008 에 연동처용 값은 없다.
- **W5 · L113** — 언어 빈 글 = 비우기(`ext_writes.py:204` `value or None` · 스키마 설명)가 빠졌다. 메모에는 적었다. 전과 같은 동작이지만 표의 「요청」 칸이라 한 줄 넣는 게 맞다.

### 안내
- **W6 · L70 ↔ L75** — 「`sync_partner_guards` 없앴다」와 「`emr/sync_partner_guards.py` `lock_hospital` 을 먼저 잡는다」가 서로 어긋난다.
  - 모듈은 남아 있다. `lock_hospital` 은 살아 있고(`:19`), `fields` · `consultation_memos` 는 빈 값을 돌려주는 자리만 남았다(`:25-40`).
  - `lock_hospital` 을 잡는 곳도 ext · 펜차트만이 아니다. `customer_visit_memos.py:110` · `consultation_checkout.py:446` · `reservation_request_ext.py` · `ext_sync.py` · `write_confirm.py:258` · sync 들도 잡는다.
- **W7 · L74 · L35** — 잠금 순서 「순서 키 → 방문 → 큐 행」 앞에 **병원(`lock_hospital`)이 맨 앞**이라는 말이 없다. 실제 ext 순서는 H → 순서 키 → (방문) → 행이다. 이 순서를 어긴 곳이 코드 검수 2 N1(교착)이므로 안내에 꼭 적는다.
- **W8 · L162 · L166** — 상태 표가 코드와 다르다.
  - 토큰 없음은 claim 전이라 `pending → failed`(`outbox_delivery.py:375-380`)다. `sent → failed` 는 401 만(`:430-437`)이다.
  - `pending → failed` 의 다른 원인이 빠졌다.
    - `unsupported`(`:357-361`)
    - 저장소 파일 없음 → `kos_rejected`(`:349-354`)
    - 시스템 토큰 180초 없음 → `unknown_timeout`(`decide_no_system_token`)
- **W9 · L176-177** — `write_failed()` 는 `code = error_kind` 로 409 를 낸다(`errors.py:410-415`). 그래서 화면 6초 안 실패는 `kos_rejected` 만이 아니라 `staff_login_required` · `blocked` · `unsupported` · `unknown_timeout` 도 409 로 올 수 있다. 「ext 요청 때만」(L177)도 틀리다.

## NOTE
- **N1** — 공지의 KOS 흔적은 계약 값뿐이다: `kos_rejected`(L155 · L198) · 옛 `kos_unavailable`(L72). 생성 OpenAPI 에는 `ExtStaff.kosAccountId`(직원 목록)도 있다. 문서가 고칠 수 없는 값이라 지금대로 두되, 뜻을 「병원 시스템」으로 푼 것은 맞다.
- **N2 · 코드 OpenAPI 글이 공지와 어긋남**(연동처가 Swagger 를 같이 본다):
  - P3 `responses` 404 설명에 `staff_not_found` 가 들어 있다(`routers/api/ext_pen_chart.py:130`). 실제로는 400 이다. 공지(400)가 맞다.
  - `WRITE_STATUS_DESC`(`schemas/ext.py:489-492`)의 `failed` = 「같은 요청을 다시 보내세요」는 공지 §4 표(`kos_rejected` 는 확인 뒤)와 다르다.
- **N3 · 공지 L49** — `staffId` 가 null 인 직원은 지금 코드에서 나오지 않는다(`ext_catalog.py:150-165` `staffId=member.id`). 틀린 말은 아니고 해도 없다.
- **N4 · 안내 L53 · L133 · L234 · L269 · L294 · L285** — 자잘한 이름 · 경로:
  - 봉한 칸 비우기는 `outbox_persistence._drop_sealed`/`SEALED_KEYS` 다(`seal_passport` 는 봉하기만).
  - `WRITE_WAIT_SECONDS` 기호는 없다. 설정 `write_wait_seconds`(`common/config.py:165`)다.
  - 실행기 = `.agents/skills/verify-day-chart/scripts/staged_tlc.py` · 모델 = `.agents/skills/verify-day-chart/specs/ChartSaveStaged.tla`(루트 `scripts/` 아님).
  - P4 `GET …/signed-agreements` · P1 은 새 경로가 아니다(base `ext.py:332 · 340`). §8.2 「새 경로」에서 빼고 「응답 바뀜」으로 옮긴다.
  - `kos_synced` · `kosSynced` · `kosError` 칸은 남아 있다(`dtos/photos.py:16` · `schemas/photos.py:37` · 앱 `chart_controller.dart:422`). 없앤 것은 표시뿐이다.
  - 0038 은 남은 대기 행이 있으면 스스로 `RuntimeError` 로 멈춘다(`0038:41-53`). 「확인 필요」보다 강하다.
- **N5 · 안내 L139** — `app=True` 의 조회 범위는 그 병원 `event_log` 중 `ext_view` 를 뺀 전부다(`ext_writes.py:329`). 「직원 조작 전부」보다 넓어서 ext · 자동 조작 기록도 포함한다.
- **N6 · 안내 L97 · L42** — 펜차트 새 transaction 재검사는 순서 키 잠금 + `has_open` 만 한다(`pen_charts.py:454-457`). 병원 잠금과 직원 토큰은 다시 보지 않는다. `ext_writes.accepted` 는 7 ~ 9 를 한 번에 한다.

---

## 맞는 것(확인함)

### 공지
- **경로 전수**: 재생성 OpenAPI 의 ext 경로 40개를 대조했다.
  - `POST /reservations` 없음(`test_ext_contract.py:94` 도 확인한다).
  - 새 경로: `/writes/{writeId}` · P2 · P3 · P5 · P6.
  - 그 밖 경로(`/funnels` · `/reservation-groups` · agency · E1 ~ E8 · checkout · payment-requests)는 응답 꼴이 바뀌지 않았다. checkout `status` 값 집합도 같다.
- **쓰기 6경로**:
  - `X-Ext-Staff-Id` 는 필수 · `format: uuid` 다(`mark_writer_headers`).
  - 응답: 202 `{writeId, status}`, P3 는 + `signedAgreementIds`.
  - 검사 순서: ② 헤더 → ③ `staff_not_found` 400 → ④ 404 → ⑤ 본문 → ⑥ → ⑦ → ⑧(`precheck` → `read_body` · `ext.py:617-666`).
  - 언어 같은 값 → `confirmed` 는 ⑦ 뒤 · ⑧ 앞이다(`ext_writes.py:220-227`).
  - 400 · 404 · 409 로 걸리면 아무것도 남지 않는다(event 는 검사 뒤 `add`).
- **직원 조건**: 그 병원 · 활성 · 지우지 않음 · 시스템 계정 아님(`writer_staff`). 조회 경로 헤더는 선택 · 감사 꼴이고, payment-requests · checkout 헤더는 그대로다.
- **입력 검사**: 메모 5,000 · 언어 64 · NUL 400(스키마 · `reject_nul`). 상담 메모 빈 글: 전에는 400(base `_not_empty`), 지금은 비움.
- **base 대조**: 옛 응답 `{ok: true}` · 상담 시작 200 `{reservationId, startedAt}` · `POST /reservations` 본문 `{name, email, start, memo}` → `{reservationId, customerId}` 모두 base 와 같다.
- **펜차트 P1 · P4**:
  - 칸 이름 · 순서(분류 → 양식 → 이름)가 맞다.
  - 옛 `id` · `scheduleId` · `visitorId` · `source` · `syncedAt` 이 맞다.
  - P1 · P4 의 502 를 뺐다.
  - P2 · P5 는 404 · 503 `photo_disabled` 다.
  - 반영 대기 id 는 404 `signed_agreement_not_found` 다.
- **P3 `Idempotency-Key`**: 1 ~ 128자 · 빈칸 없음이다. 같은 키 + 다른 본문 = 409 다. 앞 저장이 있으면 ⑦ ~ ⑨ 를 건너뛴다(`pen_charts.py:323-327`). 같은 예약 안에서는 공지 그대로다.
- **`GET /writes/{writeId}`**:
  - 응답: `{writeId, status, error}` · `error.message = code`(`ExtWriteState.from_internal`) · 다른 병원 · UUID 아님 = 404.
  - 네 값 · 다섯 `error.code` 는 `WriteErrorKind` 와 같다.
  - `unknown` 상한 180(`outbox_sent_stale_seconds`) · `pending` 600(`PENDING_LIMIT_SECONDS`) · 한도 분당 10,000(`KEY_LIMIT`)이다.

### 안내
- §2.2 `enqueue` 시그니처와 칸 표 · §2.3 `write_stage` 함수들이 맞다.
- §2.4 `SYSTEM_ORIGIN_EVENTS` 3개(`charty.consultation_start` 뺌)가 맞다.
- §2.5 kind 8개 · `KIND_SENDERS` · `CHECKS` · `outbox_rules` 판정 함수 · 408/429 = 모름이 맞다.
- §2.6 연결 없는 갈래 예시 · §2.7 `new_key` · `AGREEMENT_PURPOSE` · `kos_file_name` 꼴 · `read_all` · `drop_files` 가 맞다.
- §3 `combine` 규칙 · `X-Day-Write-*` · SSE 이름 · 앱 1초/180초 · `write_state(app=True)` 가 맞다.
- §4.2 코드 · HTTP 대부분이 맞다(W9 빼고).
- §5 파일 지도는 전부 있다.
- §6 `taut.toml` `get_signed_bytes` 가 맞다.
- §8 없앤 경로 7개(base 에 있고 HEAD 에 없음) · 없앤 파일 3개 · migration 0037 ~ 0040 이름과 내용 · 백필 단계 `pen_chart` 가 맞다.

## 확인 방법 · 한계
- 공지는 내가 직접 대조했다: ext 라우터 · 서비스 · 스키마 · base `git show` · OpenAPI 재생성.
- 안내 기호 대조는 보조 에이전트가 했다. FAIL 2건(F2 · F3)과 W 일부(`_block_later` · `write_wait_seconds` · `staged_tlc.py` 위치)는 내가 grep 으로 다시 확인했다.
- F1 은 코드를 따라간 것이고 실행 재현은 아니다.
- SPEC 본문은 SPEC-009 P3 절만 봤다. KOS HAR 폴더는 보지 않았다.
