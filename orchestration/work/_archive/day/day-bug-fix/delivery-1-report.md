# delivery-1 결과 보고 — 고침 2 · SPEC draft PR · Delivery Issue 2개 발행 (receipt 없음)

## 상태: done (승인 receipt 는 만들지도 적용하지도 않음)

| 항목 | 값 |
|---|---|
| SPEC PR | **mediness#988**(draft · → main · 미머지) · head `238c5287` |
| SPEC 커밋 | `cd3da89c` — 006 ㉒ · 007 고침 23 · 002 ㊸ + 고침 1 · 2 |
| Delivery 발행 커밋 | `238c5287` — 30-work Spec Coverage 002 · 006 · 007 · log 한 줄 |
| pre-commit | 두 커밋 다 통과(`--no-verify` 안 씀) |
| lint `--strict` | 0 error · products/day 0줄(263 warning = 타 제품 기존 · 무관) |
| request baseline | origin/main `3267a1ffc618e99c65d0eb2df17cdaa57de1810c` + target_delta · review_surface 첫 줄 = 계약 원천 #988 `cd3da89c`(미머지 · 머지 뒤 같은 key · v2 재결속) |
| Delivery Issue | **CENTURION_DAY#358**(A 수납) · **#359**(B 카드 · 바운스 · 예약자명) |
| 코드 | 수정 없음(`CENTURION_DAY/day-bug-fix` `62ae72a5` 읽기만 · alembic head `0047_staff_work_day`) |

## ⚠ 번호 바꿈 (내용 변경 없음)

미머지 draft **mediness#987**(day-status-fix1)이 DAY-SPEC-007 **고침 21 · 22 · OQ-D89 ~ D100** 을 먼저 쓰고 있다(브랜치 diff 확인). 두 PR 이 다 머지되면 번호가 겹쳐서, 이 PR 의 번호를 바꿨다.
- 007 **고침 21 → 고침 23** · OQ-D89 · D90 · D91 → **OQ-D101 · D102 · D103**(006 · 20-spec · 10-decision · log 가리킴 포함)
- 007 머리 고침 23 줄 · log 에 「검수 리포트의 고침 21 · OQ-D89 ~ D91 = 이것」을 적음. 006 ㉒ · 002 ㊸ 는 #987 과 겹치지 않음.
- 남는 것: #987 과 `20-spec.md` · `30-work.md` · `log.md` 표 줄은 나중에 머지하는 쪽이 글자 충돌을 푼다(번호 충돌 아님).

## 고침 2 (review-doc-2 N1 ~ N3)

| # | 고친 곳 |
|---|---|
| N1 | 006 케이스 「… 귀가 · 취소 카드는 배지 회색」 취소선 → 귀가 회색 · 예약 취소 · 노쇼 배지 없음(`CLOSED_STATES`) |
| N2 | 007 수납 버튼 표 「수납하기」 줄 생기는 경우에 취소된 수납필요 줄만(006 ㉒ W8) · 여러 회차 상품(OQ-R58) 더함 |
| N3 | `20-spec.md` 요약 — 「단계 무관(예약 취소 · 노쇼 제외)」 · 「직원 셸 화면만 — 로그인 · 문진 등 그대로」 |
| 미러 | log 한 행(고침 2 + 번호 바꿈) |

## CLI 결과

| Issue | 위험 | `--plan` | `--apply` | 라벨(지금) | next_action | plan_digest (receipt = 이 값) |
|---|---|---|---|---|---|---|
| #358 A 수납 | L2 | planned | created | `delivery-plan:review` · `execution-plan:ready` · `spec-baseline:ready` | `review-delivery-plan`(human gate) | `sha256:47be8f77511341ebcdfc19e932da9cab13801bdd62c5a9000b14274116e79aa5` |
| #359 B 카드 · 바운스 · 예약자명 | L2 | planned | created | `delivery-plan:review` · `execution-plan:ready` · `spec-baseline:ready` | `review-delivery-plan`(human gate) | `sha256:7dc19e9e70d3ee70e02225183cfdb61aed0be07b1fc54f9ede66f31486c8af22` |

`.err` 전부 빈 파일. json · 생성기 = `delivery/` — `gen.py`(인자 origin/main SHA · SPEC 커밋 SHA · 버전) · `{a-payment,b-card-bounce-chart}-{request,plan,apply}-v1.json` · `.err`.

## WP 표 (Delivery 2개 · 한 Issue 안에 BE · 웹 · 앱 범위 밖)

| WP | Issue | 범위 | SPEC 절 | 겹치는 파일 |
|---|---|---|---|---|
| A 수납 | #358 | 경고 단계 무관(취소 · 노쇼 없음) · 수납 버튼 자리(오늘 ∧ (시술 대기 ~ 귀가 대기 ∨ 수납필요) · `CUT_STAGES` 뺌) · 금액 0 「수납하기」 · 미수 R54 개정(C · L · F · 한 회 값 VAT 한 번) · 선불 차감 줄(0 원 보임) · 원내 현황 · 고객 차트 미수납 같이 | 007 U-8 · U-9 · 고침 23 / 006 §3 「원내 현황 금액」 「ⓑ 세부 — 개정 ㉒」 · 케이스 조합 표 · 「원내 현황 영향」 | `templates/partials/reservations_detail.html`(A = 수납 칸 · 아래 버튼 / B = :163 이름 버튼) — 나중 PR rebase |
| B 카드 · 바운스 · 예약자명 | #359 | 카드 3줄 배치 · 이름만 말줄임 · 초진/재진/없음 · 영어 이름 · 유령 · 미리보기(null = 뱃지 없음으로 바뀜) · 바운스(직원 셸 화면만) · 예약자명 → 고객 차트 | 006 U-5 「개정 ㉒ — 카드 배치」 · API 「개정 ㉒」 / 002 ㊸ 「스크롤 — 루트」 / 007 U-3 | 같음 |

**BE ↔ 웹 계약 (SPEC 절 이름 그대로)**
- A: 서버 `payment.{product_total, prepaid(새 · 이름 제안), discount, total, received, unpaid, warn, payment_required, settled, button}` · 앱 JSON `payment.prepaid` 추가만 · `warn` · `unpaid` 값은 앱에도 같이 바뀜(칸 그대로).
- B: 카드 `is_new: bool | null` · `english_name: str | null` · 앱 JSON `isNew`(bool 그대로) + `englishName` 추가만(`visitType` 없음).

**완료 조건**
- A: 바꾼 파일 · 그 테스트만 + **로컬 KOS DEMO 실물 e2e 1회**(홍길삼 꼴 — 같은 옵션 산 count 1 · 줄 2 · 하나 수납필요 · 선불카드: 경고 · [n원 수납] · 수납 필요 = 옵션 가격(VAT 한 번) · 선불 차감 줄 · 원내 현황 같은 값) + dev DB SELECT — **OQ-R53**(라라필 옵션 세 칸 vs 108,900 · 옵션 전체 성립 비율) · **OQ-R58**(count > 1 + 같은 옵션 수납필요 줄 실물 유무).
- B: 바꾼 파일 · 그 테스트만 + 카드 표면 × 상태 캡처(초진 · 재진 · 모름 · 직원 유무 · 수납필요 · 긴 이름 · 취소 · 노쇼 · 귀가 · 유령 · 미리보기) · 셸 화면 끝 튕김 없음 · 흰 바탕 안 보임 · 문진 · 로그인 그대로 · 예약 상세 이름 → 고객 차트 열림.

## migration · 되돌리기

- migration 없음(둘 다 기존 칸 — `purchase_item.count` · `visit_task.status` · `customer.name` 이미 있음). 생기면 head `0047` 다음 · 멈추고 보고가 non_goals 에 있음.
- A · B: Code PR revert(외부 쓰기 없음 · 화면 · 셈 · DTO 칸만). 앱 = 칸 추가만 → 배포 순서 제약 없음.

## 막힌 것 · 알아 둘 것

1. **baseline 이 pending 이 아니라 ready 로 찍힘** — CLI 가 `spec_baseline_state` 를 정한다(main 판 006 · 007 · 002 가 stable). request 에 pending 을 정하는 칸이 없다(day-status-fix1 #352 와 같음). 「계약 원천 = 미머지 #988 · 머지 뒤 v2 재결속」은 target_delta · review_surface 첫 줄 · 30-work 에 적었다.
2. **위험 등급(내 판단) — 둘 다 L2**: A = 돈 표시 셈이 4표면(예약 상세 · 원내 현황 탭 · 원내 현황 화면 · 고객 차트 미수납 `customer_collection.py:68`)에 같이 닿음 · 경고 · 버튼이 새 단계에 뜸 / B = 루트 CSS 가 직원 셸 화면 전부 · DTO · 앱 JSON 칸 추가. 외부 쓰기 · migration 없음이라 L3 아님.
3. A 코드 자리에 브리프에 없던 **`services/customer_collection.py:68` `due_tasks_amount`**(고객 차트 미수납)을 넣었다 — 같은 함수라 시그니처가 바뀌면 같이 맞춤(뜻 그대로).
4. 번호 바꿈(위 ⚠) — 코디 · 다음 워커 브리프에서 「007 고침 21 · OQ-D89 ~ D91」 대신 **고침 23 · OQ-D101 ~ D103** 으로 불러야 한다.
5. Task projection(MCP) 안 함 · PR 머지 안 함 · 이슈 2개 그대로 · receipt 없음 → 두 이슈 다 `delivery-plan:review` 에서 멈춤.

## 승인 적용 (2026-12-10)

코디 receipt(사용자 kknaksss 위임 · note 그대로 · 수정 안 함)로 같은 request v1 에 `--apply --plan-approval-receipt` 실행. exit 0 · `.err` 빈 파일.

| Issue | status | 라벨(적용 뒤) | next_action | plan_digest |
|---|---|---|---|---|
| #358 A 수납 | **plan-approved** | `delivery-plan:approved` · `execution-plan:ready` · `spec-baseline:ready` | `implement-and-open-code-pr` (human_gate false · 다음 skill `review-delivery` · when `code-pr-opened`) | `sha256:47be8f77…79aa5`(receipt 와 같음) |
| #359 B 카드 · 바운스 · 예약자명 | **plan-approved** | `delivery-plan:approved` · `execution-plan:ready` · `spec-baseline:ready` | `implement-and-open-code-pr` (human_gate false · 다음 skill `review-delivery`) | `sha256:7dc19e9e…c8af22`(receipt 와 같음) |

결과 json = `delivery/{a-payment,b-card-bounce-chart}-apply-approved-v1.json` · `.err`. 코드 · SPEC 수정 · 머지 없음. #988 머지 뒤 같은 key · contract v2 · 새 main SHA 재결속은 그대로 남음.
