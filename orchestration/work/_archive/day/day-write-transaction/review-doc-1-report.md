# 리뷰 리포트 — day-write-transaction / doc 검수 1 (2026-12-01)

- 검수자: day `reviewer_doc` (read-only) · task `task_8e96eceb63d0` · dispatch `ctx_47e9e50a649c`
- 대상: `/Users/kknaks/orca/workspaces/mediness-mediness/day-write-transaction-spec` (base `origin/main` `ae8effbc`) · planner 미커밋 변경 12파일 + 새 `products/day/20-spec/spec-009-pen-chart.md`
- 기준: `_RESUME.md` §2 결정 표 전부 · `research-1-kos-calls.md` §1 ~ §9 · `planner-1-report.md` · KOS HAR `reference/2026-12-01-pen-chart/` · 코드 CENTURION_DAY `8f13d7ba` · `config/projects/day.json` `data_rules`
- 줄 번호 = 이 워크트리의 지금 파일 기준(`products/day/20-spec/` 밑은 파일 이름만 적음)

## 판정: **FAIL**

FAIL 3건이다. 원칙 5줄 · 결정 표는 빠짐없이 반영됐고, KOS 경로 · 칸은 HAR · 코드와 맞으며, lint 는 0 error 다. 그래도 FAIL 인 이유는 셋이다.
① 확인 전에는 DAY 값을 바꾸지 않는 새 모델에서, 그 사이 다음 조작을 무엇으로 판정할지 비어 있다.
② 서명본 행을 확인 전에 `status = pending` 으로 만든다. 결정 표의 순서(「확인 → 서명본 기록」)와 같은 SPEC 의 「상태 칸 두지 않음」 원칙에 어긋난다.
③ 뒤집은 계약의 옛 본문(API 경로표 · 케이스 매트릭스 · 실패 처리 줄)이 취소선 없이 6개 SPEC 에 살아 있다.

## 1. 빠짐 — 원칙 ① ~ ⑤ × research 행 대조 (PASS)

| research 행 | 덮는 SPEC 규칙 | 판정 |
|---|---|---|
| W-1 ~ W-9 (현황판) | 000 §2.2.6 1 · 2 · 3행(`:317 ~ 319`) · 002 개정 ㉟ ① ~ ⑥ · 규칙 21 · 22 · 24(`:1340 ~ 1343`) | 반영 |
| W-5r · W-10 ~ W-16 (예약 상세) | 000 §2.2.6 `:318 · 320 · 321` · 007 고침 11 ① ~ ⑤ · ⑧ | 반영 |
| W-13 예약 취소 (공개 → 내부) | 000 `:322` · 007 고침 11 ⑥ · W5 행 `:745` (HAR `예약취소.har` #39 `{scheduleId, reason}` → `{eventId}` 확인) | 반영. 단 옛 글이 남아 있음 → F3 |
| P-1 ~ P-3 (ext 3종) | 000 `:323 ~ 325` · 008 개정 ② · §3 「기존 ext 쓰기」 `:776 ~ 783` | 반영 (HAR `상담저장.har` #16 · `상담수정새로추가.har` #0 · #2 칸 확인) |
| P-4 ext 예약 | 008 개정 ② ① · `:780` · OQ-Q40 | 반영 (§7 의 지워지는 것: `partner_outbox` 예약 종류 · `is_provisional` · `pending_bookings` · `Idempotency-Key`) |
| D-1 공지 | 006 개정 ⑱ · 000 `:327` | 반영. 단 `:571` 옛 글 → F3 |
| D-2 · D-3 여권 | 007 고침 11 ⑦ · 003 개정 ㉕ ④ · 000 id_photo | 반영. 단 옛 글 → F3 |
| D-4 · D-5 사진 | 002 개정 ㉟ ⑦ · 규칙 39 머리말 · 000 visit_photo `:1520` | 반영. 단 본문 · 매트릭스 · API 옛 글 → F3 |
| D-6 문진 | 000 §2.2.2 `:256` (공개 3경로 예외) | 반영 |
| R-5s · R-11s · R-12s · R-13s · R-15s · 가져오기 | 000 §2.2.2 `:253` · 001 개정 ⑱ ③ · 002 ㉟ ⑦ · 006 ⑱ ⑤ · 007 ⑦ | 반영 |
| R-7 고객 방문 이력 | 008 `:785` + 칸 대조표 (HAR `펜차트 실작성2.har` #33 키 · 코드 `ext_reads.py:131` `_history_rows` 의 `detail_keys` · `booking_keys` 와 표가 맞음 — 확인함) | 반영 |
| R-13 · R-14 (ext 동의서 KOS 읽기) | 009 Functional Rule 4 · 5 | 반영 |
| L-1 ~ L-6 · L-10 · L-12 | 000 §2.2.5 `:309` · 002 ㉟ ⑥ | 반영 |
| L-7 ~ L-9 | 007 고침 11 ④ | 반영 |
| L-11 · L-13 | 000 `:309` (보호 없앰) · 사진 「KOS 미반영」 없앰 | 반영 |
| §6 자동 조작 목록 | 000 `:255` · 001 규칙 4 · 002 규칙 24 = `room_assign.auto_complete` · `task.auto_room` · `task.auto_start` | research §6 과 같음 |
| ext OpenAPI 글 | 008 `:806 ~ 818` · 009 `:174 ~ 181` | 반영 |
| 펜차트: 표 셋 · ext 흐름 · 삭제 · 백필 · 여러 장 = 한 건 · 32 hex · `agreement` | 009 전체 · 000 `:1523 ~ 1569` | 반영. 단 서명본 기록 시점 → F2 |
| KOS 없는 병원 | 000 §2.2.0 · 001 · 002 · 003 · 006 · 007 · 008 · 009 | 모든 쓰기에 같은 응답 모양으로 일관됨 |
| WORK · Delivery | 30-work 는 Spec Coverage 한 줄만(lint 동기용) | 허용 범위 |

## FAIL

| # | 파일:줄 | 지적 | 근거 | 고칠 방향 |
|---|---|---|---|---|
| F1 | `spec-000-data-model.md:270 · 307` · `spec-002-procedure-board.md:1340 · 1341` | **확인 전 다음 조작의 판정 기준이 비어 있다.** 새 모델은 DAY 값을 `confirmed` 때 반영한다(`:307`). 반면 규칙 22 는 「반영 중이어도 조작을 막지 않는다」 그대로다. `unknown` 상태는 최대 180초 간다(OQ-W-2). 그동안 판 카드는 옛 값이고, 다음 조작의 정책 검사(`policies/board_*`)도 옛 DAY 값으로 판정한다. 예를 들어 [시작]이 `unknown` 인데 다른 기기에서 [시작]을 다시 누르면 「이미 목표 단계면 큐 행을 안 만든다」(`:282`)가 DAY 값을 보고 큐 행을 또 만든다. 같은 상태에서 [종료]를 누르면 「시작 안 됨」 409 가 난다. 옛 규칙 22 는 DAY 값이 바로 바뀌었기 때문에 성립했다. OQ-W-3 은 큐 발송 순서만, OQ-W-6 은 보관 위치만 다룬다 | 원칙 ④ 「KOS 실패면 DAY 도 실패」를 따르면 이 빈칸이 생긴다. 체크리스트 「워커가 추측으로 메워야 하는 빈칸」에 해당한다 | §2.2.5 에 한 줄로 정한다. 후보 둘: ⓐ 같은 순서 키에 `pending` · `sent` · `unknown` 행이 있으면 그 방문의 KOS 쓰기 조작은 409(예약 상세 D52 를 판에도 일반화) ⓑ 정책 검사가 「반영 대기 행의 목표 값」을 덮어 본다. 어느 쪽인지 사용자 결정이 필요하면 OQ 로 올리고, 규칙 22 의 「막지 않는다」에 이 예외를 적는다 |
| F2 | `spec-009-pen-chart.md:82 · 99 · 136 · 140 · 197 · 200 ~ 202` · `spec-000-data-model.md:1562` | **서명본 행을 확인 전에 `status = pending` 으로 만들고 상태 칸을 둔다** (planner 미결 ③). 근거 셋: ⓐ 결정 표 ext 흐름은 「저장(블롭 + 큐) → 확인 → **서명본 기록**」 순서다. ⓑ 같은 SPEC-000 §2.2.5 `:307` 은 「DAY 전용 행(`visit_photo` …) 은 `confirmed` 때」라고 하고, `visit_photo` · `id_photo` 는 「반영 상태 칸을 두지 않는다」(`:1520` · id_photo 행). ⓒ 이 칸은 쓰기 큐 상태의 사본이라 한 곳 원칙에 어긋난다. KOS 를 떼면 늘 `confirmed` 인 업체 흔적 칸이 된다(`data_rules` 「핵심 테이블에 업체 칸 금지」의 취지) | `_RESUME` §2 「ext 펜차트 흐름」 행 · 000 `:307` · `:1520` | `signed_agreement.status` 를 뺀다. 서명본 id(= 32 hex)는 P3 때 미리 정해 202 `signedAgreementIds` 로 준다. 행은 `confirmed` 때 만든다(연결 없는 병원은 바로). 결과는 P7(`writeId`)로만 본다. P4 는 살아 있는 행만, P5 · P6 은 아직 없는 id 에 404(또는 「그 저장이 반영 대기」 409 — P7 로 판정)를 준다. 009 의 「상태 / Lifecycle」 절과 케이스 행 `:197` 도 그에 맞춘다 |
| F3 | 아래 「F3 옛 글 목록」 | **뒤집은 계약의 옛 본문이 취소선 · 표시 없이 살아 있다.** 개정 머리말이 「앞 판보다 우선」이라고 말하는 절도 있다. 그러나 **API 경로표 · 케이스 매트릭스 · 실패 처리 줄**은 구현자가 그대로 옮기는 계약 표면이다. 없앤 경로(`kos-retry` · `retry`) · 상태(「KOS 미반영」) · 공개 경로(`schedule/open/...cancel-reservation` · `get-schedules-by-visitor`)가 살아 있는 행으로 남아 있다 | 브리프 §2-3 「문서끼리 옛말이 남아 어긋나지 않나」 · 체크리스트 「닫힌 것을 다시 연 곳」 | 아래 목록의 줄마다 `~~…~~(→ 2026-12-01 개정 N)` 으로 긋는다. 표의 행은 행째 긋는다(SPEC-007 `:550` 처럼) |

### F3 옛 글 목록 (살아 있는 본문 · 취소선 없음)

| 파일:줄 | 남은 옛 글 | 무엇과 어긋남 |
|---|---|---|
| `spec-002-procedure-board.md:1340` (규칙 21) | 「시술전후사진은 쓰기 큐를 쓰지 않고 … 규칙 39 ⑤」 | 같은 규칙의 새 앞문장 · 개정 ㉟ ⑦ (사진 = 큐) |
| `spec-002-procedure-board.md:1230` | 「`attempts` 3 이면 `failed`」가 긋지 않은 채 남음 · 개정 ㉝ 예외의 「실패 토스트 [다시 시도]」 | 재전송 · [다시 시도] 없앰 |
| `spec-002-procedure-board.md:747` | 「사진 올리기는 DAY 저장 뒤 KOS 를 기다린다 … 「KOS 미반영」을 그린다」 | 개정 ㉟ ⑦ |
| `spec-002-procedure-board.md:758` | API 행 「사진 다시 시도 `POST …/photos/{photo_id}/kos-retry`」(웹 · 앱) | [다시 시도] 없앰 |
| `spec-002-procedure-board.md:921 · 922 · 924 · 930 · 998` | 케이스 매트릭스 「DAY 행 남김 · 「KOS 미반영」 + [다시 시도]」 · 「장마다 성패」 · 글자 표 「KOS 미반영」 | 000 §2.2.8 사진 행 · 여러 장 = 한 건 |
| `spec-002-procedure-board.md:1082 · 1083` | KOS 경로표 「`schedule/open/v1/commands/cancel-reservation` — 쓰기 큐가 받는 유일한 공개 경로」 · 「`get-schedules-by-visitor` 고객 일정 이력 읽기」 | 공개 API 남김 = 문진 3개만 |
| `spec-002-procedure-board.md:1279` | `write_open` 표 「open 을 받는 유일한 경로」 | 007 고침 11 ⑥ (쓰기 = 내부만) |
| `spec-003-mobile-app.md:684 · 781 · 783 · 1117 · 1271 · 1452 · 1636` | `photos/{photoId}/kos-retry` · `id-photos/{id}/kos-retry` 경로 · 「KOS 미반영」 + [다시 시도] · [사진 다시 올리기] · 인수 A-58 「KOS 실패 = 「KOS 미반영」 + [다시 시도] → 성공」 | 003 개정 ㉕ ③ ④ |
| `spec-007-reservation-detail.md:745` (W5 행) | 「`write_open` 이 지금 internal 만 받음 → 이 경로 하나만 open 을 엶」 | 같은 행의 새 내부 경로 |
| `spec-007-reservation-detail.md:626` (여권 2) | 「요청 세션의 직원 KOS 토큰 직접(쓰기 큐 없음) … 503 `kos_unavailable` · 401」(머리에 「뒤집힘」 표시는 있음) | 고침 11 ⑦ — 오류 코드가 `unknown` · `staff_login_required` 로 바뀜 |
| `spec-007-reservation-detail.md:767` | 실패 처리 「+ 「다시 시도」(API `retry`)」 | 고침 11 ⑤ |
| `spec-008-reservation-request.md:245 · 835 · 836 · 881` | 스레드 [다시 시도] · `POST /reservations/requests/{request_id}/retry` · 공용 `POST /reservations/visits/{visit_id}/retry` · `POST /reservations/retry` · 409 `request_thread_write` | 008 개정 ② 끝 줄 「재전송 · [다시 시도] 없음」 |
| `spec-006-reservation-board.md:571` | 「쓰기 큐(`external_outbox`)는 쓰지 않는다 — 큐는 방문 단위 …」 | 006 개정 ⑱ ① |
| `spec-000-data-model.md:573` | `external_ref` `visit_photo` — 「DAY 행을 먼저 만들고 KOS 등록 뒤 … 없음 = 「KOS 미반영」」 | 000 `:1520` · §2.2.5 |

## WARN

| # | 파일:줄 | 지적 | 근거 | 고칠 방향 |
|---|---|---|---|---|
| W1 | `spec-000-data-model.md:324` · `spec-008-reservation-request.md:782` | **ext 상담 메모의 DAY 사본 칸 연결이 확인 안 됨.** SPEC 은 `content.text` 를 `consultation` · `visit.consultation_info_note` 로 맞춘다고 쓴다. 그런데 코드에서 `consultation_info_note` 는 일정의 `consultation.consultationMemo` 에서 온다(`emr/kos/mapper_kos_keys.py:300`). HAR 의 `get-schedule-summaries` 응답에도 `consultation.consultationMemo` 가 `consultations[].content.text` 와 **따로** 있다(`펜차트삭제.har` #5). 내부 `change-consultation-information` 이 `consultationMemo` 까지 바꾸는지 근거가 없다. 바꾸지 않으면 10초 동기화가 `consultation_info_note` 를 옛 값으로 되돌린다 | 코드 · HAR | 데모 실물 확인 OQ 를 하나 더한다(쓴 뒤 `get-schedule-detail` `consultation.consultationMemo` 가 바뀌는지). 그 전까지 사본 칸은 `consultation` 행만 적는다 |
| W2 | `spec-000-data-model.md:283` · OQ-W-4 `:2844` · `spec-007-reservation-detail.md:45` ⑤ | 「여러 호출 중 뒤 호출 4xx → KOS 에 들어간 앞 호출은 되돌리지 않는다」를 **규칙으로 적었다.** 결정 표에 없는 정책이다. 원칙 ④ 「쓰기 한 건 = DAY + KOS」의 빈자리로, OQ-W-4 는 글자만 열어 두었다 | 결정 표에 근거 없음 | 규칙 문장은 「기본값(planner 제안)」으로 표시한다. OQ-W-4 를 「사용자 확인 — 보상 명령 없음을 받아들이나」로 바꾼다 |
| W3 | `spec-000-data-model.md:303` · `spec-003-mobile-app.md:104` ① | 화면 응답 `writeStatus = "unknown"` 은 `pending` · `sent` · `unknown` 을 다 뜻한다. 그러나 큐 상태 · ext `status` 의 `unknown` 은 「5xx · 시간 초과」만이다. 같은 낱말이 표면마다 다른 뜻이다 | 구현 · QA 혼동 | 화면 값을 따로 두거나(`reflecting` 등 · 이름 제안) ext 와 같게 `pending` · `unknown` 을 가른다 |
| W4 | `spec-002-procedure-board.md:1341` (규칙 22) · `spec-000-data-model.md:303` | 6초 안에 `failed` 면 요청이 실패 응답을 주고, 「`failed` 가 된 순간 SSE `kos_failed` 토스트 한 번」도 그대로라 누른 화면에 알림이 두 번 갈 수 있다 | 규칙 22 · §2.2.5 | 「요청 안에서 끝난 실패는 토스트를 보내지 않음(또는 응답이 토스트)」 중 하나로 적는다 · OQ-W-5 와 묶어도 된다 |
| W5 | `spec-008-reservation-request.md:781` · `spec-009-pen-chart.md:120` | P7 `error.code` 목록에 `unsupported` 가 없다(`error_kind` `:1242` 에는 있음) | 000 `:295` | 넣거나 「ext 에는 안 나옴」을 적는다 |
| W6 | `spec-000-data-model.md:569 ~ 575` | `external_ref` 「`entity_type` 값 추가」 목록에 `agreement_category` · `agreement_template` · `signed_agreement` 가 없다(표 머리말 `:1525` 에만 있음) | §3 02 정본 목록 | 한 줄을 더한다 |
| W7 | `spec-009-pen-chart.md:136` | 기록 종류 `agreement.sign` 이 같은 ext 쓰기의 이름 규칙 `ext_<kind>`(`ext_language` 등 · 008 `:787`)와 다르다 | 008 개정 ② 「기록」 | `ext_signed_agreement` · `ext_signed_agreement_delete` 같은 꼴로 맞춘다(이름 제안) |
| W8 | `spec-000-data-model.md:334 · 349` | 절 번호 2.2.8 이 2.2.7 보다 앞에 있다 | 형식 | 순서를 바꾼다 |
| W9 | `spec-002-procedure-board.md` 개정 ㉟ ② (`:56` 근처) | 「「확인(다음 조회)」 칸은 「확인(바로 다시 읽기)」로 읽는다」 — 표를 고치지 않고 읽는 법만 지시했다 | F3 과 같은 위험 | 표 머리 글자를 고친다 |
| W10 | `spec-009-pen-chart.md:140 · 157` | P6 의 pending 서명본 409 `conflict` · 「연결 있는 병원인데 방문 · 고객 KOS id 없음 → 409」 — 결정에 없는 기본값이다(157 은 「기본값」 표시가 있음, 140 은 없음) | 발명(경미) | 140 에도 「기본값(planner 제안)」 표시를 단다(F2 를 고치면 140 은 바뀜) |

## 발명 점검 (PASS — 경미한 것은 W10)

- KOS 경로 · 칸 · 응답 키: HAR 로 전부 확인했다 — `cancel-reservation` `{scheduleId, reason}` → `{eventId}` · `delete-visitor-images {ids}` → `{}` (#23) · `create-consultation` · `change-consultation-information` 요청 칸 · `get-consultations-by-visitor-id` 응답 칸(`consultationStartedDateTimeUtc` · `createdDateTimeUtc` — OQ-W-12 기준 칸 실재) · `get-schedule-summaries` 요청 `{visitorId, sort{by, order}}` · 응답 키(#33) · 업로드 #259 ~ #270 · 템플릿 읽기 #49 · #50 · `펜차트 다운로드 .har` #6(`query` 없는 서명 주소).
- 새 공개(open) KOS 경로: 없음.
- 화면 문구: 지어내지 않음(OQ-W-5 · OQ-P6). OpenAPI 설명 글 초안(`008:810` · `009:178`)은 사용자 지시 「Ext 스웨거도 업데이트」 범위이고 결정 뜻 안이다.
- 새 ext 경로 P2 · P5(이미지) · P3 multipart · `staff_not_found` · `write_not_found` · `GET /writes/{writeId}`: 결정 표 흐름(목록 → 외부 작성 → 저장 → 상태 URL 폴링)을 구현하는 데 필요한 이름 제안이다. 발명으로 보지 않는다.

## 뒤집기 이력 (PASS — 본문 옛 글은 F3)

| 뒤집은 앞 결정 | 이력 · 근거 자리 |
|---|---|
| 002 규칙 21 | `spec-002:1340` 취소선 + 개정 ㉟ ① |
| 002 개정 ⑭ ⑰ (규칙 4 예외) | 001 규칙 4 · 개정 ⑱ ① — 자동 조작 유지 명시 |
| 001 `:248` (S-4 3) · OQ-5 | `spec-001:252` · OQ-5 취소선 |
| 007 D52 · D53 | 고침 11 ① ④ · `:737` |
| [다시 시도] | 007 `:550` 취소선 · 고침 11 ⑤ · 000 §2.2.3 `:278` (본문 잔존은 F3) |
| 008 RQ6 | `:97` 취소선 · 개정 ② ① |
| 006 R58 ~ R61 | 개정 ⑱ ① ~ ③ (R58 「다시 시도」는 사람이 새로 누르는 저장이라 그대로 — 타당) |
| 007 고침 6 | 고침 11 ⑦ · `:621` 취소선 |
| 002 규칙 39 | 규칙 머리 `:1370` + 개정 ㉟ ⑦ (본문 · 매트릭스는 F3) |
| ext 동의서 캐시 | 000 `:1569` · 009 FR 5 |
| 10-decision | 「현재 결론」에 원칙 5줄과 뒤집은 목록 — 새 ESC 없음 · ESC-001 참조만 (타당) |

## 원칙 정합

- **상태 전이**: `pending → sent → confirmed/failed/unknown` · 4xx 바로 `failed` · 5xx · 시간 초과만 `unknown` · 재전송 없음 · `failed → pending` 없앰(`:268 ~ 279`). 원칙 ③ ④ · 결정 ⑤ ⑥ 과 맞는다. 「2xx 인데 6초 안 확인 안 됨 = `unknown`」은 결정 A(「넘으면 `unknown`」)에서 나오는 기본값이다. 같은 단계 400 을 다시 읽어 `confirmed` 로 보는 것(`:282`)도 재전송이 아니어서 맞다. **DAY 값 반영 시점 = `confirmed`** 는 원칙 ④ 와 맞지만 F1 의 빈칸이 생긴다.
- **연결 없는 병원**: 쓰기 전부에서 큐 없음 · 바로 `confirmed` · 같은 응답 · ext 는 연결 유무를 모름. 일관됨.
- **직원 토큰 없음**: 화면 = 세션 401 · ext = 요청 때 409 · 보낼 때 = `failed(staff_login_required)` · 대신 보내기 없음. 일관됨(001 · 002 · 000 · 008 · 009).
- **자동 조작 목록**: research §6 과 같음.
- **큐 모양 구현 가능성**: `order_key`(유일 · 잠금) · `visit_id` NULL 허용 · `kind` + 고정 `body` · `file_keys` · `confirm` · `error_kind` · `attempts` 0/1. 코드 `outbox_persistence`(`(visit_id, seq)` · advisory lock) · `expect` 를 바꾸는 범위가 명확하다. 요청이 6초 기다리는 방식(DB 폴링 · pub/sub)은 WORK 몫으로 둬도 된다. PASS.

## 데이터 규칙

- 새 표 셋에 업체 칸 · KOS id 칸이 없다(KOS id = `external_ref`) · `deleted_at` 이 있다 · `created_at` · `updated_at` 만 있다. PASS. 다만 `signed_agreement.status` 는 F2.
- `agreement_template.file_name` 은 사용자 결정(「`fileName` 필수」)이라 업체 칸으로 보지 않는다.
- **planner 미결 ③ 판단**: `signed_agreement.status` 는 **빼야 한다**(F2). 근거: 사본 상태 칸 = 「핵심 테이블에 `kos_status` 두지 않음」 선례(`visit_photo` · `id_photo`) · 큐 상태와 이중 원장 · KOS 를 떼면 의미 없음 · 결정 흐름 순서.

## OQ 분류

| OQ | 분류 | 이유 |
|---|---|---|
| OQ-W-1 | 기본값으로 닫을 것 | 결정 A 「6초 넘으면 `unknown`」에서 바로 나옴 |
| OQ-W-2 | 기본값으로 닫을 것 | 지금 `STALE` 180초 재사용 · 정책 변화 없음 |
| OQ-W-3 | 기본값으로 닫을 것 | 순서 키 · 재전송 없음에서 나옴 |
| OQ-W-4 | **사용자 몫**(지금은 근거 없이 닫힘 — W2) | KOS 보상 없음 = 고객 데이터 결과가 갈림 |
| OQ-W-5 | 사용자(기획) 몫 | 화면 글자 |
| OQ-W-6 | WORK 몫(사용자 몫 아님) | 내부 저장 위치 — WP Open Issues 로 |
| OQ-W-7 | WORK 몫 + 실물 확인 | 중복 생성 위험의 구현 방법 |
| OQ-W-8 | 기본값으로 닫을 것 | 선례 「DB 커밋 실패면 지움」(002 규칙 39 ⓒ) |
| OQ-W-9 | 사용자 몫(가벼움) | ext 로 메모를 비우는 뜻이 갈림 |
| OQ-W-10 | 기본값으로 닫을 것 | 다른 병원 404 는 이미 008 `:781` 에 있음 · 보관 = `event_log` 그대로 |
| OQ-W-11 | 확인 작업(researcher · 데모) | 결정 ⑳ 이 「데모에서 확인 뒤」로 이미 정함 |
| OQ-W-12 | 기본값으로 닫을 것 | 「가장 최근 상담」은 결정됨 · 기준 칸은 HAR 로 실재 |
| OQ-W-13 | 결정으로 닫힘 | 결정 「공개 API 남김 = 문진 3개」 |
| OQ-W-14 | 확인 안 됨 사실(OQ 아님) | 결정 거리가 아님 — 참고로 옮김 |
| OQ-Q40 | 코디 몫(결정 D) | 타당 |
| OQ-Q41 | 기본값으로 닫을 것 | 원칙 ① 은 KOS 쓰기만 — 「그대로」 |
| OQ-Q42 | WORK 몫 | 타당 |
| OQ-Q43 | 코디 몫(결정 C) | 타당 |
| OQ-P1 | 사용자 몫 | 범위(단독 운영 양식 관리) |
| OQ-P2 | 사용자 몫 | 정기 동기화 여부 |
| OQ-P3 | 기본값으로 닫을 것 | research ⑯ 추천(32 hex 로 구분)이 결정됨 |
| OQ-P4 | 코디 몫(결정 C 와 같은 순서) | 타당 |
| OQ-P5 | 기본값으로 닫을 것(장 수 한도만 사용자) | 5MB · 형식은 사진 선례 |
| OQ-P6 | 사용자(기획) 몫 | 글자 |
| OQ-P7 | 기본값으로 닫을 것 | 백필 재실행이 멱등 |
| OQ-P8 | 확인 작업(데모) | 사용자 몫 아님 |
| OQ-P9 | 닫을 것(외부 몫) | DAY 는 둘 다 줌 |
| OQ-P10 | ESC-001 참조 | 타당 |
| (빠짐) | **사용자 몫으로 새로 열 것** | F1(확인 전 다음 조작 판정) · W1(상담 메모 사본 칸 — 실물 확인) |

## 직원이 실물에서 만날 자리

- 현황판에서 [시작] · 방 이동 직후 카드가 최대 6초 그대로이고, `unknown` 이면 최대 180초 「반영 중」이다. 그동안 다른 직원이 같은 카드를 조작하면 F1 이 실물에서 드러난다.
- ext 쓰기는 연동처 직원이 DAY 에 로그인해 있지 않으면 409 다. 차티 태블릿처럼 DAY 로그인이 없는 연동처는 첫날부터 쓰기가 막힌다(OQ-Q43 · 결정 C 의 알림 순서가 중요).
- 사진 · 여권은 KOS 가 실패하면 사진이 남지 않는다. 직원은 「사진이 사라졌다」로 느낄 수 있다(실패 글자 = OQ-W-5).

## 참고 (기존 부채 · 범위 밖)

- `orchestration/config/projects/day.json` `data_rules` 의 「쓰기(DAY → 외부): 외부에 먼저 쓴다 … 안 맞으면 다시 보낸다 · 확인 전까지 「반영 중」」 줄이 원칙 ③ ④ 와 어긋난다. 설정 SSoT 라 코디가 갱신할 몫이다(이 검수의 allowed_paths 밖).
- CENTURION_DAY `docs/development/backend-reliability.md:28` · `AGENTS.md:110` 은 코드 쪽에서 고친다고 000 `:308` 에 적혀 있다(코드 단계 확인 거리).

## lint

```
python3 scripts/lint-pipeline.py --strict   (워크트리 루트 · 2026-12-01)
→ 0 error, 263 warning · exit 0
products/day/ 범위: ERROR 0 · WARN 0
263 warning 은 전부 다른 제품(예: products/selly/30-work.md frontmatter 없음) — 무관
```

## allowed_paths

이 리포트 1개만 만들었다. 워크트리의 파일은 고치지 않았다(lint 1회 실행만).
