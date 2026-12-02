# 리뷰 리포트 — day-write-transaction / doc 검수 5 (고침 4 · dev 동기화 `dbd930fb` · 2026-12-01)

- 검수자: day `reviewer_doc` (read-only) · task `task_1897f9962bb9` · dispatch `ctx_4f14c411d53b`
- 대상: `/Users/kknaks/orca/workspaces/mediness-mediness/day-write-transaction-spec`(planner 미커밋 · SPEC 1 + 고침 1 ~ 4)
- 코드 기준: CENTURION_DAY `8f13d7ba` → **`dbd930fb`** — `git -C /Users/kknaks/git/CENTURION_DAY diff 8f13d7ba dbd930fb -- backend/day`(97 파일 · +4916 / −727)
- 기준 문서: 처음 브리프 §1 · §2 · `review-doc-4-report.md` · `planner-fix-4-report.md`
- 줄 번호는 지금 파일 기준이다. `products/day/20-spec/` 밑은 파일 이름만 적는다.

## 판정: **PASS** (FAIL 0 · 가벼운 것 6건은 「코드 단계에서 함께」)

## 1. 검수 4 지적 — 고쳐졌나

| # | 확인 | 결과 |
|---|---|---|
| X1 규칙 32 ③ 재전송 | `spec-002` 규칙 32 | 고쳐졌다(살아 있는 「재전송」 0) |
| X2 케이스 964 · 시나리오 549 · 550 · 상태 정의 622 · 649 · 동기화 표 1047 · 1048 · 차트 최근 저장 439 | 직접 grep(「DAY 먼저」 · 「반영 중」 · 「다음 조회」 · 「칸 보호」) | 고쳐졌다. 남은 「다음 조회」 1줄(`spec-002:542` — KOS 웹 귀가를 동기화가 받음)은 읽기라 맞다 |
| X2 「반영 중 값」 괄호 다섯 | `spec-002:1319` §4 머리 한 줄 | 규칙 12 · 14 · 28 · 34 · 41 의 괄호(`:1334 · 1336 · 1358 · 1367 · 1395`)를 「등」으로 덮는다. C1(섞인 줄)은 WORK 로 넘김 — 타당하다 |
| X3 003 「버튼도 막지 않는다」 · 008 D53 「재전송」 | grep 「버튼도 막지」 0 · 008 「재전송」 0 | 고쳐졌다 |
| X4 규칙 41 확인 · 재전송 | `spec-002:1395` | 「재전송」이 없고, 확인은 §2.2.6 을 가리킨다 |
| C2 · C3 · C4 · C5 · C6 | `spec-002` 포인터 · 같은 단계 · 규칙 40 ⑥ · `spec-000` 개요 그림 · `spec-007` SSE | 고쳐졌다(살아 있는 「재전송」 · 「다음 회차(확인)」 0) |

**planner 8낱말 전수 표본 확인**: 000 · 001 · 002 · 003 · 006 · 007 · 008 · 009 에서 낱말 12개(재전송 · 다시 보낸 · DAY 먼저 · transaction 안 · 칸 보호 · 다음 조회 · 반영 중 값 · 바로 바꾼다 · 버튼도 막지 · `outbox.confirm` · 다음 회차 · 10초 조회)를 직접 grep 했다. 2026-12-01 표시 창 밖의 살아 있는 줄은 아래와 같고, 모두 「새 원칙 · 예외 · 무관」이다. planner 의 「옛 쓰기 계약 0」과 맞다.

- 재전송 8줄: 새 원칙 문장 · §2.2.9 「재전송 아님」 · 규칙 39 옛 판(머리 우선) · 로그인 · 문진
- 다시 보낸 3줄: 재호출 = 새 호출이지 재전송이 아님 · 시스템 토큰 401 뒤 다시 받기
- DAY 먼저 4줄: 문진 공개 3경로 예외
- transaction 안 2줄: KOS 를 부르지 않는 DAY transaction
- 다음 회차 15줄: 로그인 · 기준 정보 · 문진 · 공지 읽기 회차
- 걸린 것 하나: `spec-006:537 · 560` 의 `outbox.confirm` 이 남았다 → 아래 L5

## 2. dev 동기화 독립 대조 — `8f13d7ba..dbd930fb`

`backend/day`(tests 제외)의 추가 줄에서 아래를 직접 셌다: 경로 글자 · `.internal(` · `.open(` · `.send(` · `enqueue(` · `PartnerOutbox(` · `SYSTEM_ORIGIN_EVENTS` · `staff_token` · `kind` 상수.

| 코드에서 찾은 것 | 파일 | planner 행 |
|---|---|---|
| `SYSTEM_ORIGIN_EVENTS` 에 `CHARTY_CONSULTATION_START_EVENT` 추가 · `outbox.enqueue(FlowStepWriteData(flow_step=CONSULTATION))` | `dtos/emr_writes.py:37 ~ 40` · `services/ext_charty.py:72 ~ 92` · `emr/outbox_delivery.py`(`is_consultation_start` · `_consultation_already_resolved`) | N-1 ✓ |
| `get-purchase-summaries {purchaseIds, includeDeleted}` · `get-ticket-bundles` · `get-prepaid-card-charging-events` · `get-schedule-detail` 읽기 → `OutboxCommand(INTERNAL, ADD_TASKS, {scheduleId, tasks})` | `emr/kos/checkout_tickets.py:155 ~ 251` | N-2 ✓ |
| `PartnerOutbox(kind = "consultation_checkout")` · `adapter.send(command, delivery.token)` · 토큰 = `LoginSession.staff_id == record.staffId` 의 `ExternalSession`(직원) | `services/consultation_checkout.py` · `services/checkout_delivery.py:72 ~ 195` | N-2 ✓(계정 = 데스크 직원 — 맞음) |
| ext `GET` · `PUT …/checkout` | `routers/api/ext_checkout.py` · `ext.py`(`add_routes`) | N-3 ✓ |
| **공개** `self.client.open("schedule/open/v1/commands/change-reservation-memo", {scheduleId, memo})` | `emr/kos/ext_reads.py` | N-4 ✓ — **새 공개 쓰기 경로는 이것 하나다** |
| `PartnerField` 에 `reservation_memo` · `consultation_record_memo` · `CHART_CONSULTATION_MEMO`(공개 `update-schedule-consultation-info` 재사용) | `emr/base.py` · `dtos/visit_memos.py` · `services/customer_visit_memos.py` · `ext_delivery.py` | N-4 · N-5 ✓ |
| 새 읽기 `consultation/v1/queries/get-consultation` → `change-consultation-information` | `emr/kos/ext_reads.py` | N-6 ✓ |
| `sale_reads` 구매 중복 id 거름 · `ticket_tasks` | `emr/kos/sale_reads.py` · `ticket_tasks.py` | N-7 ✓ |
| **새 주기 작업 `day.emr.sync_purchase_history`**(60초 · 병원마다 · 지난 방문 구매를 `fetch_purchases` → `get-purchase-summaries` 로 나눠 다시 읽음 · 시스템 계정 읽기) | `services/emr_purchase_history.py` · `tasks/emr.py:7 ~ 8 · 61` · `emr_sync.py:67 · 152` | **N-7 에 없음 → L1**(읽기라 원칙 ① 과 맞음 · 바꿀 것 없음 · 목록만 빠짐) |

- **새 시스템 계정 쓰기**: 둘이다. 하나는 N-1(`charty.consultation_start` 출처)이고, 다른 하나는 N-4 ~ N-6(`partner_outbox` 메모 셋 — 지금 P-1 ~ P-3 과 같은 시스템 경로)이다. planner 표와 같다.
- **새 공개(open) 경로**: N-4 `change-reservation-memo` 하나다. N-5 는 기존 공개 `update-schedule-consultation-info` 를 새 입구에서 다시 쓴다. 둘 다 §2.2.9 가 내부로 바꾸므로 「공개 API = 문진 3개만」을 지킨다.
- 빠진 쓰기는 없다. 빠진 것은 L1(읽기 작업 하나)뿐이다.

## 3. N-1 ~ N-7 원칙 적용

| # | 계정 | 큐 | 2xx 뒤 다시 읽기 | 409 · 검사 순서 | 연결 없는 병원 | ext OpenAPI | 판정 |
|---|---|---|---|---|---|---|---|
| N-1 상담 시작 | 시스템 출처에서 빼고 `X-Ext-Staff-Id` 직원(원칙 ①) | `external_outbox` | 상세 `reservation.flow_step` · `consultation_overtaken` = 확인 조건(재전송 아님) | §2.2.5 ① ~ ⑨ 그대로(`spec-008:796`) | §2.2.0 | `spec-008:828` 202 · 409 셋 · 헤더 설명 | 맞음. 연동처 영향(DAY 로그인 필요)은 OQ-Q43 · 결정 C 로 넘김 — 타당 |
| N-2 수납 시술권 | 데스크 직원 토큰(지금과 같음) | `partner_outbox` → `external_outbox` · `visit:` 키 | §2.2.6 `:341`(`get-ticket-bundles` + 상세) | 웹 화면 쓰기 — F1 409 적용(§2.2.5) · `CheckoutConflict` = 보내기 전 검사 | §2.2.0 | (웹 · ext 아님) | 맞음. 상태 이름 대응(`needs_review` = `unknown` 등) · 화면 = WORK |
| N-3 상담 계획 | — | KOS 쓰기 없음 | — | — | — | `spec-008:797` 그대로 | 맞음 |
| N-4 예약 메모 | 누른 직원 | `external_outbox` | 상세 `reservationMemo` | 버전 충돌 = 보내기 전 409(지금 그대로) | §2.2.0 | — | 맞음. 단 「실물 확인됨」 표현 → L2 |
| N-5 상담 메모(상담 기록 없음) | 누른 직원 | `external_outbox` | 상세 `consultationMemo`(W1 첫 상담) | 같음 | §2.2.0 | — | 맞음(ext 상담 메모와 같은 길) |
| N-6 상담 기록 메모 | 누른 직원 · 읽기 = 시스템 | `external_outbox` | `get-consultation` `content.text`(§2.2.6 행 더함) | 같음 | §2.2.0 | — | 맞음 |
| N-7 읽기 | 시스템 | — | — | — | — | — | 맞음(L1 은 빠진 목록뿐) |

- `partner_outbox` 없앰 목록(§2.2.9): `consultation_checkout` · `reservation_memo` · `CHART_CONSULTATION_MEMO` · `CONSULTATION_RECORD_MEMO` 이 들어갔다. N-3 의 계획 저장 자리는 DAY 표로(WORK) 옮긴다. 빠짐이 없다.
- `sync_partner_guards` 가 메모 칸 보호를 넓힌 것 → 「칸 보호 없앰」이 이긴다. 맞다.
- `outbox_delivery` 의 토큰 대기 → §2.2.2 바로 실패가 이긴다. 맞다.

## 4. 새로 생긴 어긋남 — 없음(FAIL 0)

## 코드 단계에서 함께 (가벼움)

| # | 파일:줄 | 내용 |
|---|---|---|
| L1 | `spec-000` §2.2.9 N-7 | 새 주기 읽기 작업 `day.emr.sync_purchase_history`(60초 · `get-purchase-summaries`) 를 목록에 한 줄 더한다(시스템 계정 읽기 · 바꿀 것 없음) |
| L2 | `spec-000:376` N-4 「바뀜」 | 「`update-reservation` … 실물 확인됨」 — 확인된 것은 **전체 본문 안의 최상위 `reservationMemo`** 다(007 고침 7). 메모만 담은 본문은 OQ-W-15 「구현 전 데모 확인」이다. 「실물 확인됨(전체 본문) · 메모만 본문 = OQ-W-15」로 고쳐 적는다 |
| L3 | `spec-000` N-5 | 「상담 기록 없는 방문의 상담 메모」를 고치면 KOS 에 상담 기록이 새로 생긴다(`create-consultation` — W1 결정의 결과). 고객 차트 화면에서도 같은 결과인지(웹 직원이 메모만 고쳤는데 상담 기록이 생김) 구현 때 화면 · QA 가 알게 적는다 — 결정은 W1 그대로 |
| L4 | `spec-008:796` · N-1 | 차티가 상담 시작 때 DAY 로그인 직원 uuid 를 보내야 한다. 배포 전 연동처 알림 순서(결정 C · OQ-Q43)에 이 경로를 넣는다(코디 몫) |
| L5 | `spec-006-reservation-board.md:537 · 560` | 다른 날짜 최신화 절의 「쓰기 큐 확인(`outbox.confirm`)은 오늘 회차에만」 — 확인은 이제 2xx 뒤 바로 다시 읽기다(§2.2.3). 회차에 남는 것은 `unknown` 마무리다. 「쓰기 큐 확인」을 「`unknown` 마무리 · 「방 배정」 잇기」로 바꿔 적는다 |
| L6 | WORK | N-2 상태 이름 ↔ 네 값 대응 · 화면 표시 · C1(섞인 줄 반영 시점) · OQ-W-15 — 이미 WORK · 데모 확인으로 표시돼 있음 |

## lint

```
python3 scripts/lint-pipeline.py --strict   (워크트리 루트)
→ 0 error, 263 warning · exit 0 · products/day/ ERROR 0 · WARN 0 (263 은 전부 다른 제품 — 무관)
```

## allowed_paths

이 리포트 1개만 만들었다. 워크트리 · 코드 저장소는 고치지 않았다(lint 1회 · `git diff` / `git show` 읽기만).
