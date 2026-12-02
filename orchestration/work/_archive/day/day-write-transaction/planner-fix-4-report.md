# planner-fix-4 결과 보고 — 검수 4 X1 ~ X4 · C2 ~ C6 · 마지막 문장 정리 + dev 동기화(`8f13d7ba` → `dbd930fb`)

- 작업: day `planner` · task `task_ed56a4036ccd` · dispatch `ctx_ea8708828e6a` · 2026-12-01
- 워크트리: `/Users/kknaks/orca/workspaces/mediness-mediness/day-write-transaction-spec`(커밋 · push · PR 안 함)

## 상태: done

## A. 검수 4

| # | 고친 곳 | 내용 |
|---|---|---|
| X1 | 002 규칙 32 ③ | 「지금 재전송 규칙 그대로」 취소선 → 6초 안 확인 안 됨 = `unknown` → 동기화 마무리(000 §2.2.3) |
| X2 | 002 케이스 「KOS 장애 · 차단 · 토큰 만료」 행 | 행째 취소선 → §2.2.8 |
| X2 | 002 시나리오(실패 1 · 2) | 「DAY 화면은 바로 바뀐다 · worker 가 다시 보낸다」 · 「다음 조회부터 KOS 값으로 돌아간다」 취소선 → 값은 확인 뒤 · 실패면 그대로 + 알림 |
| X2 | 002 상태 「반영 중」 정의 · 동기화 줄 | 「DAY 가 바꿨고 확인 전 값」 → 큐 행 `pending` · `sent` · `unknown` · DAY 값은 옛 값 · 칸 보호 없음 |
| X2 | 002 동기화 표 방 · 차트 글 행 | 반영 대기 조건(칸 보호) 취소선 |
| X2 | 002 §4 머리 한 줄 | 「반영 중 값 · 바로 바꾼다」(규칙 11 · 12 · 14 · 28 · 29 · 34) = `confirmed` 때 반영 · C1 = WORK 에서 정함 |
| X2 | 002 차트 「최근 저장」 | 「DAY 저장 시각」 취소선 → 확인 시각(OQ-84) |
| X3 | 003 「KOS 반영 중」 행 · 008 D53 줄 | 「버튼도 막지 않는다」 → 서버 409 `conflict` · 「재전송」 취소선 |
| X4 | 002 규칙 41 ② ④ | 확인 = 2xx 뒤 바로 상세 다시 읽기(000 §2.2.6) · 같은 회차 판정 · 쌓기는 그대로(L-4 드물어짐) · 「재전송」 취소선 |
| C2 · C3 · C6 | 002 차트 탭 저장 줄 · 예약 상세 여는 경로 절 · 같은 단계 규칙 · 규칙 40 ⑥ | 「재전송」 취소선 · 「다음 조회」 → 바로 다시 읽기 · 메아리 판별 = `error_kind` |
| C4 | 000 개요 그림 | 「다음 조회로 확인」 → 2xx 뒤 바로 다시 읽기(§2.2) |
| C5 | 007 SSE 「보내는 때」 · 쓰기 확인 행 · 쓰기 경로 줄 | 「상한 넘으면 다음 회차 · 재전송」 → 6초 넘으면 `unknown` |
| C1 | 002 §4 머리 | 「WORK 에서 정함」 |
| 추가(전수에서 찾음) | 002 개요 「KOS 에 먼저 쓰고 다음 조회로 확인」 · 「[종료] · ⋯ 반영 중이어도 숨기지 않는다」 · 예약 상세 쓰기 「짧은 상한 → 다음 회차 · 재전송」 · 점유 이동 「이 연쇄만 10초를 기다리지 않음」 · OQ 「못 찾으면 10초 조회로」 | 취소선 + 000 §2.2 가리킴 |

### 마지막 전수 — 000 · 002 · 003 · 007 · 008 · 취소선 · 「2026-12-01」 표시 줄 · 머리말 인용 뺀 살아 있는 줄

| 낱말 | X 고친 뒤 첫 전수(총 / 살아 있음) | 끝(총 / 살아 있음) | 옛 쓰기 계약 | 남긴 줄 |
|---|---|---|---|---|
| 재전송 | 56 / 9 | 63 / 10 | **0** | 새 원칙 「재전송 없음」 문장(000) · §2.2.9 「재전송 아님」 · 003 A-23 로그인 · 007 문진 「자동 재전송 없음」 |
| DAY 먼저 | 6 / 4 | 7 / 5 | **0** | 문진 공개 3경로 예외(003 · 007) · §2.2.9 N-1 「지금」 칸 |
| DAY 값 | 39 / 9 | 46 / 14 | **0** | 새 원칙 문장 · §2.2.9 「지금」 칸 · 002 차트 응답(보내지 않은 줄 = 지금 값) · 002 §4 규칙 29(머리 한 줄이 덮음) · 규칙 40(동기화의 DAY 전용 쓰기) · 008 「지금」 칸 · 연결 없는 병원 |
| 반영 중 | 53 / 20 | 53 / 19 | **0** | 화면 표시(「반영 중」 그리지 않음 · `reflecting`) · 000 새 정의 · 002 §4 규칙 12 · 13 · 14 · 28 · 34(머리 한 줄) · 003 (`conflict`(반영 중)) · OQ-07 · OQ-36 |
| 다음 조회 | 15 / 2 | 16 / 1 | **0** | 002 시나리오 3(KOS 웹에서 귀가 처리 → 동기화가 받음 — 읽기) |
| 10초 | 110 / 58 | 110 / 55 | **0** | 동기화 · 판 · 사진 탭 · SSE · 통역 주기(읽기 · 화면) |
| 칸 보호 | 11 / 3 | 13 / 4 | **0** | 모두 「없앤다」 문장 |
| 막지 않는다 | 21 / 13 | 21 / 13 | **0** | 쓰기 큐와 무관(스크롤 · 점유 표시 · 차트 · 판정 보이기용 · 같은 고객 예약) |

## B. dev 동기화 — `8f13d7ba..dbd930fb`(#314 · 19 커밋)

### 새로 생기거나 바뀐 KOS 호출 (research-1 §1 칸)

| # | 동작 · 입구 | 읽기/쓰기 · KOS 경로 | 계정 | 큐 | 저장 순서 | 확인 | 실패 |
|---|---|---|---|---|---|---|---|
| N-1 | 차티 상담 시작 · ext `POST /reservations/{id}/consultation-start` | 쓰기 `schedule/v1/commands/change-flow-step {id, step: CONSULTATION}`(새 값) · 보내기 전 읽기 `get-schedule-detail` | **시스템**(`charty.consultation_start` ∈ `SYSTEM_ORIGIN_EVENTS`) | `external_outbox` | DAY 먼저(같은 transaction) | 상세 `reservation.flow_step` · `consultation_overtaken` | 토큰 대기 · stale 때 KOS 다시 읽어 맞으면 confirmed |
| N-2 | 데스크 수납 → 당일 시술권 등록 · 웹 `POST /reservations/visits/{visit_id}/checkout` | 읽기 `get-purchase-summaries {purchaseIds, includeDeleted}` · `get-ticket-bundles` · `get-prepaid-card-charging-events` · `get-schedule-detail` → 쓰기 `schedule/v1/commands/add-flow-tasks`(시술권 작업) | 읽기 시스템 · 쓰기 **그 데스크 직원**(record `staffId` · `sessionId`) | **`partner_outbox` `consultation_checkout`** | DAY 계획 먼저 | `get-ticket-bundles` + 상세(`checkout_attached_tickets`) | 다시 안 보냄 · 모름 = `needs_review` · 401/403 = `awaiting_desk` |
| N-3 | 차티 상담 계획 · ext `GET` · `PUT /reservations/{id}/checkout` | 없음(DAY 만) | — | (`partner_outbox` 행에 계획) | — | — | — |
| N-4 | 고객 차트 예약 메모(웹) | 쓰기 **공개** `schedule/open/v1/commands/change-reservation-memo` · 읽기 상세 `reservationMemo` | 시스템 | `partner_outbox` `reservation_memo` | DAY 값 확인 뒤 | 다시 읽기 | 버전 충돌 `MEMO_CONFLICT` |
| N-5 | 고객 차트 상담 메모(웹 · 상담 기록 없음) | 쓰기 **공개** `update-schedule-consultation-info` | 시스템 | `partner_outbox` `CHART_CONSULTATION_MEMO` | 확인 뒤 | 상세 `consultationMemo` | 같음 |
| N-6 | 고객 차트 상담 기록 메모(웹) | 읽기 `consultation/v1/queries/get-consultation`(새) → 쓰기 `change-consultation-information` | 시스템 | `partner_outbox` `CONSULTATION_RECORD_MEMO` | 확인 뒤 | 같은 읽기 `content.text` | 같음 |
| N-7 | 구매 · 시술권 읽기 보강 | 읽기(`sale_reads` 중복 거름 · `ticket_tasks`) | 시스템 | — | — | — | — |

### 원칙 적용 — 적은 자리

- **000 새 §2.2.9**(정본): 위 표 + 「바뀜」 칸 — N-1 = 시스템 출처에서 빼고 `X-Ext-Staff-Id` 직원 토큰 · DAY 단계는 `confirmed` 때 · 202 / N-2 = `external_outbox`(계정 · 재전송 없음은 그대로) · `needs_review` = `unknown` → 같은 읽기로 마무리 · `CheckoutConflict` = 보내기 전 검사 / N-3 = 원칙 밖 · 저장 자리만 DAY 표 / N-4 = 공개 → 내부 `update-reservation`(최상위 `reservationMemo` · W-12) · 직원 토큰 / N-5 = ext 상담 메모와 같은 길(첫 상담) / N-6 = 직원 토큰 · 큐 · 다시 읽기 `get-consultation`.
- 000 §2.2.2 자동 조작 행(`charty.consultation_start` 뺌) · §2.2.4 `partner_outbox` 없앰 목록(새 종류 넷) · §2.2.6 표 두 행(시술권 등록 · 고객 차트 메모) · §2.2.8 매트릭스 두 행(N-2 · N-4 ~ N-6 / N-1).
- outbox 규칙 부딪힘(§2.2.9 아래): 토큰 대기 · `charty.consultation_start` 시스템 · DAY 먼저 transaction · `sync_partner_guards` 메모 칸 보호 넓힘 = 새 원칙이 이김 / `_consultation_already_resolved` · `consultation_overtaken` · `decide_stale` = 확인 조건 · 마무리 읽기로 맞음(그대로).
- migration: `0034_purchase_open_balance` · `0035_purchase_item_refunding` · `0036_visit_prescription_read` 뒤에 잇는다(번호 WORK).
- 008 개정 ② 고침 4: `consultation-start` 행 = KOS 쓰기 ext 경로(uuid 필수 · 직원 토큰 · 202 · OQ-Q41 이 이 경로만 다시 열리고 원칙으로 닫힘) · `GET` · `PUT …/checkout` 행(KOS 쓰기 없음 · 그대로) · OpenAPI 행 둘(상담 시작 · 상담 계획) · Q41 표 · sources.
- 007 고침 11 보충 3: 웹 `POST /reservations/visits/{visit_id}/checkout` → §2.2.9 N-2 · sources.
- 001 · 002 · 003 · 006 · 009: 코드 기준 = `dbd930fb` 한 줄(001 은 규칙 4 예외에 `charty.consultation_start` 를 넣지 않음).
- 000 · 007 · 008 frontmatter `sources` 첫 줄 = `dbd930fb` · research-1(`8f13d7ba`)은 「조사 기준」으로 남김 · `log.md` 한 행.

## 검증

```
python3 scripts/lint-pipeline.py --strict → 0 error, 263 warning · exit 0
products/day/ 범위: ERROR 0 · WARN 0 (263 은 전부 타 제품 — 무관)
```

## 미결 · 주의점

- N-1 은 차티가 DAY 로그인 없이 상담을 시작하던 흐름이라, 원칙 ① 적용 뒤 그 직원이 DAY 에 로그인해 있지 않으면 409 `staff_login_required` 가 된다(결정 C 의 연동처 알림 대상 — OQ-Q43 · 코디 몫).
- N-2 의 상태 이름(`awaiting_desk` · `registering` · `registered` · `deferred_registered` · `needs_review`)과 네 값의 대응 · 화면 표시는 WORK. 「등록 회차 계산이 모호하면 자동 등록 보류」(`eed97bee`)는 보내기 전 검사라 원칙 밖.
- N-4 의 내부 `update-reservation` 으로 예약 메모만 바꾸는 본문(`{scheduleId, reservationMemo}` 만 · 다른 칸 유지 여부)은 데모 실물 확인 거리 — WORK(구현 전 데모 확인).
