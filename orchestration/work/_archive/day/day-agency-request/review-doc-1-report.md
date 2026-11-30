# 리뷰 리포트 — day-agency-request / doc (2026-11-28)

- 역할: day `reviewer_doc` · read-only · 대상 = 워크트리 `mediness-mediness/day-agency-request-spec` 미커밋 변경 8파일(base `origin/main` `dd7a2331`)
- 대조 기준: 결정 `agency-request-decisions.md` AQ1 ~ AQ19 · 코디 답 `planner-answer-1.md` ① ~ ④ · 조사 `research-1-report.md` · 시안 v6(base64 뺀 grep) · agency-design-2 ~ 6 · 링키 안내서 · 코드 CENTURION_DAY `origin/dev` = `7af15621`(fetch 안 함 · `git show` 만)
- 줄 번호 = 워크트리 현재 파일 기준(`products/day/20-spec/spec-008-reservation-request.md` = 「008」, `spec-000-data-model.md` = 「000」)

## 판정: **FAIL** (FAIL 1 · WARN 8)

| # | 등급 | 파일:줄 | 무엇이 | 근거 | 고칠 방향 |
|---|---|---|---|---|---|
| F-1 | **FAIL** | 008:683(A7 「그대로」) · 008:630 · 008:417 · 008:337 · 008:645 · 008:1020(OQ-Q24) · log.md:17 · 10-decision.md:43 | 직원 목록 `GET /api/ext/clinics/{clinicId}/staff` 를 토큰에 「**그대로**」 연다고 쓰면서, 근거로 「직원 id · 이름 · 직무만 · 고객 정보 아님」이라고 적었다. **실제 응답은 그보다 넓다** — `ExtStaff` = `staffId` · `name` · `roleName` · `roleTags` · `active`(**비활성 직원도 싣는다**) · **`email`** · **`realName`** · **`kosAccountId`**(KOS 계정 id). 그대로 열면 외부 회사에 병원 직원 이메일 · 실명 · KOS 계정 id 가 나간다. 같은 SPEC E5 는 「KOS id 는 싣지 않는다」(008:604)로 정해 두었다. 사용자 확인(OQ-Q24)도 틀린 전제로 묻게 된다 | 코드 `backend/day/schemas/ext_directory.py:119-172`(`ExtStaff` 칸) · `routers/api/ext.py:402-410` · 코디 답 ①(「직원 id · 이름 · 직무만」) · 008:604 | 토큰일 때 응답을 **좁힌다**(예: `staffId` · `name` · `roleTags` 만 · `active = true` 만 — 이름 제안) 또는 에이전시 전용 직원 목록 새 경로(A 계열)로 분리. A7 줄 「그대로」를 고치고, OQ-Q24 질문 글에 「지금 응답엔 이메일 · 실명 · KOS 계정 id 가 있다 → 토큰엔 뺀다」를 적어 사용자 확인. 결정을 새로 만들지 않으려면 「좁힌 응답」을 코디 기본값으로 두고 Q24 에 같이 묻는다 |
| W-1 | WARN | 008:414(U-A6 「`customerId` 칸 없음(화면이 고객 id 를 얻는 길이 없음)」) · 008:500 E4 · 008:598 E5 · 008:658 표 | 「화면이 고객 id 를 얻는 길이 없다」는 사실이 아니다 — 토큰 E4 `items[].customerId` · E5 `customerId` 가 판정된 DAY 고객 UUID 를 그대로 돌려준다(E1 ~ E8 응답 그대로라서). 또 토큰 E1 본문 `customer.customerId` 를 받는지 · 무시하는지가 없다(지금 계약: 있으면 비교 없이 재진 — 008:545). AQ10 「`customerId` 안 받음 · 안 줌」이 판정 조회에만 걸리는지, 토큰 E1 ~ E8 전체에 걸리는지 문서가 갈라져 있다 | AQ10 · 코드 `services/reservation_request_ext.py:164-173`(`customerId` → 재진) · 008:545 · 008:598 | 「에이전시 토큰일 때 E1 ~ E8」 표(008:656-667)에 두 줄을 더한다: ① 토큰 E1 · E2 본문 `customer.customerId` = 무시(또는 400) ② 토큰 E4 · E5 `customerId` = 그대로 줄지 null 로 가릴지. 기본값은 코디(① 무시 · ② null 이 AQ10 글자와 가깝다 — 단 「E1 ~ E8 응답 그대로」와 부딪치니 코디 결정). U-A6 의 이유 글을 고친다 |
| W-2 | WARN | 008:665(`Idempotency-Key` 범위 「같은 병원 안 키 겹침 = 409」) | 겹침의 결과가 409 만이 아니다. 지금 코드는 `Idempotency-Key` 재생을 **병원 단위로 스레드 범위 검사보다 먼저** 한다 — 같은 키 + 같은 본문이면 **다른 호출자(링키 · 다른 에이전시)의 처음 응답(`requestId` · 버전 · 상태)** 을 그대로 돌려준다(E1 · E2 · E6). AQ6 「그 에이전시 스레드만」 · 코디 답 ② 「키는 에이전시 스레드 안 봄」의 범위 밖 재생 구멍이다(키가 무작위면 확률은 낮다) | 코드 `services/reservation_request_ext.py:305-324` `_replay`(병원 + 키 해시만) · `:335-339` · `:480-495`(E6 재생이 `threads.load` 보다 먼저) · AQ6 · 코디 답 ② | 재생 범위에 호출자를 넣는다(이름 제안: 키 해시 조회에 `agency_id` 일치 · 키 호출은 `agency_id IS NULL` 만) 또는 「재생은 같은 호출자 범위 · 아니면 409 `idempotency_conflict`」로 한 줄 정한다(코디 기본값) |
| W-3 | WARN | 008:942(Rule 12 「취소」) · 008:906(케이스) | 코디 답 ④ 「**수납 자체가 취소 · 삭제된 건**은 취소선」 중 「취소」가 `deleted_at` 으로만 옮겨졌다. `purchase.status` 에는 `refunded`(전액 환불) · `partially_refunded` · `process = revoking` 이 있고, 수납 건이 환불됐을 때 항목 `adjusted_amount` 가 0 으로 채워지는지는 조사에서 확인 안 됨. 0 이 안 채워지면 전액 환불된 시술이 금액 그대로 합에 든다 | 코디 답 ④ · `enums/purchase.py:9-26`(`PurchaseStatus` · `PurchaseProcess`) · 조사 Q8 · Q10(「확인 안 됨」) | Rule 12 「취소」 정의에 `purchase.status = refunded`(또는 「수납 건 환불 · 취소」의 DAY 값)를 명시하거나 「전액 환불 수납 건의 항목 `adjusted_amount` 값 = **구현 때 실물 확인**」 OQ 를 새로 연다 |
| W-4 | WARN | 008:938(Rule 10 ②) · 008:939(Rule 11) · 008:907 케이스 | Rule 10 ② 「그 병원 **살아 있는 예약**(`visit`) 중」 — 이 SPEC · 코디 답 ③ 에서 「살아 있음」은 「취소 아님」 뜻으로 쓰인다(Rule 11 「예약 살아 있음 = 확정 · 취소 = 취소됨」). 그대로 읽으면 취소된 예약은 ② 줄에 안 들어 「취소됨」 줄이 생길 수 없다(Rule 11 과 모순). 또 `reservation_status = NO_SHOW` 예약의 상태(확정 / 취소됨)가 없다 | 코디 답 ③ · 코드 `services/reservation_request_reads.py:49` `NOT_COUNTED = (CANCELED, NO_SHOW)` | ② 를 「`deleted_at` 없는 `visit`(취소 포함)」으로 고치고, 노쇼 줄 상태를 한 줄(코디 기본값 — 예: 「확정」 그대로 / 「취소됨」)로 둔다 |
| W-5 | WARN | 000:795-806(`agency_session` 표) | `agency_session` 에 `updated_at` · `deleted_at` 이 없다. SPEC-000 §2 「삭제」는 **모든 테이블에 `deleted_at`**(쌓기만 하는 표 포함)이고, 짝인 `login_session`(000:902-915)도 `created_at · updated_at` ✓ + `deleted_at` 을 둔다 | 000:186 · 000:195 · 000:912-914 | `created_at · updated_at` · `deleted_at` 줄을 `login_session` 과 같은 꼴로 더한다 |
| W-6 | WARN | 008:677(A1) · 008:618(실패 한도) | A1 의 검사 순서가 없다 — 실패 한도(429 `too_many_login_attempts`)를 **비밀번호 비교 전에** 보는지 뒤에 보는지. 뒤에 보면 잠긴 동안에도 맞는 비밀번호 여부가 드러난다(401 ↔ 200). ext 공통 순서(401 → 429 → 400)는 「인증된 호출」 얘기라 로그인에 그대로 옮길 수 없다 | AQ3(「로그인 실패 한도 있음」) · 008:508 | A1 줄에 순서 한 줄: 400(form) → 429(잠김 · 비교 안 함) → 401 → 200(코디 기본값). 값은 OQ-Q26 그대로 |
| W-7 | WARN | 008:510-533(「ext 오류 코드 목록 (스웨거와 같음)」) | 새 코드 `invalid_credentials`(A1 401) · `too_many_login_attempts`(A1 429) · `agency_only`(A5 · A6 403) · A3 ~ A6 의 400 이 이 표에 없다. 표 머리가 「스웨거와 같음」이라 구현이 이 표만 보고 스웨거를 쓰면 빠진다(공통 401 · 429 줄만 고쳐짐 — :515 · :517 · :526) | AQ19(에이전시 경로는 스웨거에만) · 008:493 | A1 ~ A6 줄을 이 표에 더한다(경로 · HTTP · `code` · 뜻) |
| W-8 | WARN | 008:938(Rule 10 「없으면 … 희망 시작 `start_at`」) · 008:345 · 008:323(U-A4 「예약 있음」 판단) | 근거가 결정 · 시안이 아닌 planner 보탬이 「기본값」 표시 없이 규칙으로 들어갔다: ① 예약 없는 스레드 줄의 날짜 = 희망 일시(AQ14 는 「내원일(예약 카드)」만 · 카드 없는 줄은 결정 없음) ② 스레드가 「확정」인데 KOS 에서 예약이 취소된 줄(Rule 10 ① — 스레드 상태 그대로 「확정」 · 금액 「—」)의 보이기. 둘 다 그럴 만하지만 열린 것을 닫힌 것처럼 썼다 | AQ14 · RQ2(스레드는 예약 생애를 안 따라감) · 조사 Q8 「빈 곳」 | ① 에 「(코디 기본값)」 표시 + OQ 한 줄 · ② 는 케이스 매트릭스에 「확정 스레드 · 예약 취소됨 → 상태 확정 · 금액 「—」」 줄을 더하고 기본값 표시(또는 OQ-Q36 에 묶음) |

> **log.md:17 `PR` 칸** = 「(PR 전 · 코디가 PR)」 — 규칙(`rules/document-pipeline.md` 「`PR` 컬럼」 — PR 번호 또는 닿는 링크 · 모호한 글 단독 금지)상 PR 을 올릴 때 번호로 채워야 한다(코디 몫 · 지적 아님 — 같은 관례의 앞 행 「mediness #971(draft · 같은 PR)」).

## 축별 결과

| 축 | 결과 | 메모 |
|---|---|---|
| 1 결정 반영(AQ · 코디 답) | WARN | 아래 표 — 빠진 AQ 0 · 코디 답 ① 전제 틀림(F-1) · ④ 일부(W-3) |
| 2 기존 ext 계약 · 링키 동작 | **PASS** | E1 ~ E8 본문 · 상태 · 오류 표 · 상태 표 손대지 않음(diff = 인증 줄 · 한도 줄 · 401/404/429 설명 덧붙임 · 「링키」 자리만). 키 경로 = `X-Api-Key` 있으면 지금 그대로(008:633). 링키에 보이는 변화 = 한도 60 → 10000(AQ7 · 안내서 고칠 줄) · 스웨거에 새 경로(AQ19)뿐 · 에이전시 스레드 404 는 지금 에이전시 스레드가 없어 동작 변화 0 |
| 3 인증 · 토큰 | FAIL(F-1) · WARN(W-1 · W-2 · W-6) | `partner` 전수 대조 = 일치(아래 표) |
| 4 새 경로 A1 ~ A7 | FAIL(F-1) · WARN(W-7) | 모양 = camelCase · `ExtErrorResponse` · `no-store` ✓(A1 만 OAuth2 snake_case — 의도 · 이름 제안). **A3 은 고객 정보를 안 돌려줌** ✓(결과 enum 하나 · `customerId` 넣으면 400). **A4 = `read_day` 같은 숫자** ✓ — 줄 `range(10, 22 + 1)` · 열 순서 `sort_order, created_at, id` = E7 과 같음 · 빼는 상태 `CANCELED` · `NO_SHOW` · `deleted_at IS NULL` · 병원 시간대(`reservation_request_reads.py:47-49` · `:118-128` · `:458-483` · `reservation_request_ext_reads.py:203-215`) |
| 5 금액 | WARN(W-3) | FAIL 조건 없음 — 결제 수단 · 할인 줄 · 환불 줄 · 결제 배지 · 실입금 셈 **들어가 있지 않음**(Rule 12 「없다」 명시). 범위(유입 채널) · 날짜(내원일) · `coalesce(adjusted_amount, price_amount)` · 취소선(원 `price_amount`) · `item_type = product_option` · 선불카드 충전 뺌 · 기타 상품 OQ ✓. 칸 이름 = `models/purchase.py` 와 일치(`purchase.visit_id` · `item_type` · `product_title` · `title` · `price_amount` · `adjusted_amount` · `purchase_item_composition`) — 구성 시술 이름 칸(`treatment_item_title` · 조사 Q10)은 「이름」으로만 적힘(사소) |
| 6 데이터(SPEC-000 ⑤) | WARN(W-5) | `agency`(FK hospital · funnel · `login_id` · `funnel_id` · (`hospital_id`, `client_code`) 살아 있는 행 유일) · `reservation_request.agency_id` FK · 인덱스 · migration `0033`(head `0032` ✓ 조사 Q12) ✓ |
| 7 한도 | PASS | 「분당 60」 남은 곳 = 모두 취소선 또는 「→ 10000」 동반(008:487 · :517 · :644 · :691 · :709 · :722 · :806). 링키 안내서 고칠 줄 = **§2 :34**(「병원 단위로 분당 60회」) · **§11 표 :263**(「병원 단위 분당 60회 넘음」) — planner 보고와 같음. :36 순서 줄 · :402 「에이전시 페이지는 범위 밖」은 그대로(AQ19) |
| 8 지어낸 정책 · 문구 | WARN(W-8) | 화면 글자 = 시안 v6 글자만 · 「임시(기획 확인)」 표시 · 새 글자 = 비움 ✓(시안 grep: 「for agency」 · 「조회 결과가 없습니다」 · 「아이디 또는 비밀번호가 맞지 않습니다」 · 「엑셀 파일을 내려받았어요」 · 「시술 금액」 모두 있음 · 「정한 글자」 = AQ8 · agency-design-4:119 「사용자 참고 화면 글자」) |
| 9 문서끼리 어긋남 | PASS | 008 ↔ 000 ⑤ ↔ 001 ⑯ ↔ 006 · 007 보충 ↔ 20-spec · 10-decision · log 이름 · 경로 · 숫자 같음(`/agency` · `POST /api/ext/agency/token` · `agency` · `agency_session` · `agency_id` · 10000 · 500 · R49 다른 지표). F-1 의 「id · 이름 · 직무만」 전제만 log · 10-decision 에도 같이 틀림 |
| 10 OQ 품질 | WARN | 아래 표 — Q33 은 문서 규칙상 escalation 후보 |
| 11 lint | **PASS** | `python3 scripts/lint-pipeline.py --strict` → exit 0 · **0 error** · 263 warning · **products/day 범위 ERROR 0 · WARN 0**(warning 은 모두 다른 제품 — 무관) |

## AQ 대조 표

| AQ | 반영 | 자리 | 판정 |
|---|---|---|---|
| AQ1 | 에이전시 = 계정 = funnel = 병원 하나 · 채널 유일 | 008:610 · 000:780-791(`funnel_id` 살아 있는 행 유일) | ✓ |
| AQ2 | 관리 화면 없음 · DB 직접 · 병원 승인 뒤 운영 | 008:611 · 008:81 범위 밖 | ✓ |
| AQ3 | DAY 발급 · OAuth2 모양 · 불투명 + SHA-256 · Bearer · scrypt · 실패 한도 | 008:612-618 · A1 · A2 · 000 `agency_session` | ✓(순서 W-6 · 값 OQ-Q25 · Q26) |
| AQ4 | 같은 서버 · 같은 도메인 · 화면은 키 안 씀 | 008:262 · :267 · :619 | ✓ |
| AQ5 | 8경로 + 새 경로만 「키 또는 토큰」 · 그 밖 키만 | 008:621-636 | ✓ — 예외 둘(A5 · A6 토큰만 = OQ-Q34 · 직원 목록 = OQ-Q24)을 OQ 로 표시함 |
| AQ6 | 에이전시 FK · 그 에이전시 스레드만 · `funnelId` 무시 · 닫힌 채널 400 · `client` = 표시값 · 글쓴이 = 계정 이름 | 008:652-669 · Rule 13 · 000 `agency_id` | ✓(W-1 · W-2 보강) |
| AQ7 | 키 60 → 10000 · 에이전시 분당 500 · 401 → 429 → 400 | 008:687-697 · :508 · :634 | ✓ |
| AQ8 | 로그인 · 탭 둘 · [새 요청] 머리 오른쪽 끝 · 폼 + 시간 표 · 왼쪽 「요청」 하나 · 반응형 | 008:254-304 · :268 | ✓ |
| AQ9 | 버튼 · 상태 계약 §5 · §6 그대로 | U-A4 008:393-404 · 008:323-327 | ✓ |
| AQ10 | `/customers/lookup` 안 엶 · 새 경로 판정만 · 고객 정보 0 · `customerId` 안 받음 / 안 줌 · 횟수 제한 없음 | A3 008:679 · :631 · 케이스 :890-893 | ✓(판정 조회) · E4/E5 `customerId` 는 W-1 |
| AQ11 | `read_day` 같은 집계 · 판정 없음 · KOS 새로 안 받음 · `/availability` 안 건드림 | A4 008:680 · U-A7 | ✓(코드 대조 일치) |
| AQ12 | 「링키」 고정 자리 = 보낸 쪽 이름 · 글자 지어 넣지 않음 | Rule 14 008:944 · U-1 · U-8 · 알림 글자 · 006 보충 | ✓(코드 자리 3곳 = 조사 요약 7 과 같음) |
| AQ13 | 유입 채널이 이 에이전시인 예약 전부 | Rule 10 · 007 보충 · OQ-Q32 | ✓(W-4 글 고침) |
| AQ14 | 내원일(예약 카드) | Rule 10 · A5 `from`/`to` | ✓(카드 없는 줄 = W-8 ①) |
| AQ15 | 받은 시술 이름 · 금액만 · `visit → purchase → purchase_item` · 결제 수단 무관 · 취소 = 취소선 · 할인 · 환불 · 결제 배지 없음 · R49 와 다른 지표 | Rule 12 · 006:427 · 000:807 | ✓(W-3) |
| AQ16 | 방문 뒤 환불 동기화 = 밖 | Rule 12 끝 · 008:81 | ✓ |
| AQ17 | 기간 · 상태 다중 · 이름 · 합계 셋 · 접기 · 엑셀 서버 같은 규칙 | U-A8 · A5 · A6 | ✓ |
| AQ18 | SPEC-008 개정 + SPEC-000 + 닿는 스펙 근거와 함께 | 008 개정 ① · 000 ⑤ · 001 ⑯ · 006 · 007 보충 · log 사유 | ✓ |
| AQ19 | 안내서는 한도만 · 에이전시 경로는 스웨거만 | 008:673 · :697 | ✓ |
| 코디 ① | 직원 목록 토큰에 엶 · 「id · 이름 · 직무만」 · OQ 사용자 확인 | A7 · OQ-Q24 | **✗ F-1**(응답이 더 넓음) |
| 코디 ② | 키로는 에이전시 스레드 안 봄(E2 · E3 · E4 · E5 · E6 404) | 008:658 · 케이스 · Rule 13 | ✓(재생 구멍 W-2) |
| 코디 ③ | 예약 살아 있음 = 확정 · 취소 = 취소됨 · 요청 일시 「—」 | Rule 11 · 케이스 | ✓(W-4 글) |
| 코디 ④ | coalesce · 0 = 취소선(원 가격) · 부분 환불 = 남은 금액 · 수납 상태 무관 · 수납 취소 · 삭제 = 취소선 · `product_option` 만 · 기타 상품 OQ | Rule 12 · OQ-Q28 | △ W-3(「수납 취소」) |

## `partner` 의존성 전수 대조 (`git grep -n -w partner origin/dev -- backend` · 테스트 · migration 뺌 · `7af15621`)

| 코드 줄 | 실제 | SPEC 표(008:642-650 · :705-716) | 판정 |
|---|---|---|---|
| `routers/api/ext.py:111` `async def partner(` | 키 → 401 · `ext_authenticated` · 한도 `day:ext:key:{hospital}` **60**(`:129-131`) · 활성 병원 · `X-Day-Client` 400 | :644 「`:111` 정의 · 60 → 10000」 · :691 「`ext.py:130` 하드코딩」 | 일치 |
| `ext.py:140` `Partner = Annotated[…]` | 쓰는 경로 19개 = `:286` `:295` `:301` `:313` `:345` `:368` `:395` `:405` `:413` `:418` `:436` `:465` `:482` `:499` `:550` `:597` `:617` `:634` `:653` | :645 19개 같은 줄 · 같은 경로 | 일치 |
| `ext.py:210` 접근 로그 `ext_call partner=%s` | `request.state.ext_client` 를 찍음(`:203-216`) | :635 · :649 | 일치 |
| `ext.py:664` `add_routes(app, partner)` | 8경로에 의존성 넘김 | :646 | 일치 |
| `ext_reservation_requests.py:42-43` `add_routes` · `caller_of = Depends(partner)` | E1 ~ E8 | :647 | 일치 |
| `dtos/ext_caller.py` `ExtCallerData` | `hospital_id` · `client` | :650 · :636 | 일치 |
| `models/ext.py:39 · 55 · 72` `partner` 칸 · `services/ext_writes.py:55-94` · `ext_charty.py:55-179` · `ext_audit.py:13-26` | 「누가」 기록 값(RQ7 뒤 `X-Day-Client`) | :640 「이름 · 값 = 그대로」 · RQ7 표 :705-716 | 일치(이번 개정과 무관) |
| `emr/base.py` · `ext_delivery` · `ext_refresh` · `ext_sync` 오류 글 · `enums/reservation_request.py:39` `PARTNER` · `schemas/ext_reservation_request.py:117 · 291` `side: "partner"` | 이름 · 값 | :640 그대로 · :663(토큰도 `side: "partner"`) | 일치 |
| `routers/reservation_requests.py:35` (주석 `side(hospital|partner)`) | 웹 조각 주석 | 표에 없음 | 무관(의존성 아님) |

→ **빠진 의존성 0 · 줄 번호 틀림 0.** 다만 `:405` 직원 목록을 토큰에 열 때 응답 칸 문제는 F-1.

## OQ 분류 제안 (Q24 ~ Q36)

| OQ | 정말 열린 것? | 분류 제안 | 메모 |
|---|---|---|---|
| Q24 직원 목록 토큰 | 예 | **사용자 질문** | F-1 반영해 「좁힌 응답(이메일 · 실명 · KOS id · 비활성 뺌)」으로 물을 것 |
| Q25 토큰 수명 · refresh · 동시 토큰 | 예(AQ3 에 값 없음) | **코디 기본값**(제안값 그대로 · 수명 숫자만 하나 정함) | 수명 숫자 없이는 구현이 추측 — WORK 전에 값 필요 |
| Q26 실패 한도 값 | 예 | **코디 기본값** | W-6 순서와 같이 |
| Q27 토큰 보관 자리 | 예 | **코디 기본값**(구현 몫에 가까움) | `sessionStorage` 제안 무난 |
| Q28 기타 상품 | 예(코디 답 ④ 가 OQ 로 남김) | **코디 기본값 → 닫아도 됨**(기본 = 넣음 이미 있음) · 사용자에게 한 줄 알림 | |
| Q29 스레드 없는 예약 줄 상세 | 예(시안 장면 없음) | **코디 기본값** | |
| Q30 상한 · 엑셀 열 · 파일 이름 | 예 | **코디 기본값**(+ xlsx 부품 = WORK — 조사 Q10 「DAY 에 xlsx 의존성 없음」) | |
| Q31 빨간 점 · 카드 순서 | 예 | **코디 기본값** | |
| Q32 웹 예약 등록 유입 필수 | 예(AQ13 = 운영 약속만) | **사용자 질문**(다음 판) | 비면 요청 목록에서 빠짐 — 사용자 약속의 실효와 직결 |
| **Q33 외부 노출 범위** | 예 | **사용자 질문 + escalation 후보** — `rules/document-pipeline.md` 「의사결정 레벨」: 「환불 · 정산 · 법무 · 재무 · **개인정보** … 비개발 조직의 책임」은 `10-decision.md` ESC 조건. 유입 채널만 같은 예약(병원 직접 등록 포함)의 고객 이름 · 국적 · 시술 · 금액이 외부 회사에 나간다 | 「escalation 여부 = 코디 판단」으로 두지 말고 사용자에게 ESC 로 올릴지 묻는 것을 권함(DAY-ESC-001 과 같은 결의 참조 · 비차단) |
| **Q34 A5 · A6 토큰만** | 반쯤(키에는 「이 에이전시」 범위가 없어 논리상 정해짐) | **코디 기본값으로 닫음** | AQ5 글자를 좁히는 쪽이라 노출이 늘지 않음 — 사용자 질문 불필요 |
| Q35 「방문 전」 | 예 | **구현 때 실물 확인**(`visit` 접수 단계 칸 — 조사 「확인 안 됨」 1) | |
| Q36 유입이 바뀐 예약 | 예 | **코디 기본값** | W-8 ② 와 묶어도 됨 |
| (새로 열 것) | — | W-3(전액 환불 항목 값) = **구현 때 실물 확인** · W-1 · W-2 · W-4 노쇼 · W-8 ① = **코디 기본값** | |

## 직원이 실물에서 만날 자리

- 병원 화면 글쓴이: `_partner()`(`reservation_request_reads.py:104-107`)는 `client in (None, "linky")` 만 「링키」라서, Rule 14 없이 구현하면 에이전시 댓글은 머리 없이 이름만 보인다 — Rule 14 대로 `agency_id` 먼저 보게 할 것.
- 요청 목록 ② 줄은 병원 직원이 예약 등록에서 유입 경로를 고르지 않으면 비어 버린다(OQ-Q32 · 007 보충).
- 확정 스레드인데 KOS 에서 예약이 취소된 줄은 상태 「확정」 · 금액 「—」로 보인다(W-8 ②).
- 미래 날짜 시간 표 숫자가 낡을 수 있음(U-A7 · 받아들임 · 조사 Q7).

## 참고(기존 부채 · 지적 아님)

- 링키 키는 지금도 `/reservations/board` · `/customers/lookup` 등으로 병원 고객 전부(에이전시가 데려온 고객 포함)를 본다 — 코디 답 ② 는 「스레드」만 가린다. 이번 범위와 맞음.
- A6 엑셀은 DAY 에 xlsx 부품이 없어 새 의존성이 든다(조사 Q10) — WORK.
- 008 머리의 고침 이력 순서: 「2026-11-28 개정 ①」이 「2026-11-26 고침 4」 위에 끼어 있다(:48 · :50) — 읽기만 불편.
