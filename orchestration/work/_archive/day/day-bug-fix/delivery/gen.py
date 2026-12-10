import json, sys
BASE = sys.argv[1]      # fetched origin/main (full SHA)
SPECSHA = sys.argv[2]   # PR #988 SPEC commit
VER = sys.argv[3] if len(sys.argv) > 3 else "v1"
OUT = "/Users/kknaks/orca/workspaces/kknaks_profile/day-bug-fix/orchestration/work/day-bug-fix/delivery/"

SRC = ("[계약 원천] mediness draft PR #988 브랜치 kknaksss/day-bug-fix-spec " + SPECSHA +
 "(+ 이번 Delivery 발행 커밋 — 30-work Spec Coverage · log) — DAY-SPEC-006 개정 ㉒(+ 고침 1 · 2) · DAY-SPEC-007 고침 23(+ 고침 1 · 2 · 번호 = 미머지 #987 의 고침 21 · 22 · OQ-D89 ~ D100 과 안 겹치게) · DAY-SPEC-002 개정 ㊸(+ 고침 1) · 문서 검수 review-doc-1(WARN 8) · review-doc-2(N1 ~ N3) 반영 · 미머지(최초 Delivery = spec-baseline:pending · 구현 끝난 뒤 사람이 머지 · 머지 뒤 같은 idempotency key · contract_version 2 · 새 main SHA 로 재결속). main(" + BASE[:8] +
 ") 판 DAY-SPEC-002 · 006 · 007 은 개정 전이라 이 계약의 근거가 아니다. 사용자 결정 2026-12-10(day-bug-fix `_RESUME.md` §2 결정 표 · 코디 결정 5 — 취소 · 노쇼 경고 · 버튼 없음 · 바운스 셸 화면만 · 금액 0 「수납하기」 · 선불 차감 0 원 보임 · `visitType` 뺌): Delivery 2개(A 수납 / B 예약 카드 · 바운스 · 예약자명) · 한 Issue 안에 BE · 웹(앱 Flutter 범위 밖 — 앱 JSON 은 추가만) · 테스트 = 건드린 부분만 · A · B 독립 · migration 없음(기존 칸만 — 생기면 head `0047_staff_work_day` 다음 번호 · 멈추고 보고) · 코드 기준 CENTURION_DAY origin/dev 62ae72a5 · 코드 자리 = research-day-bug-fix.md.")
COMMON_NG = [
 "앱(Flutter) 화면 · DAY-SPEC-003 — 범위 밖(사용자 12-10 「앱은 신경 쓰지 마」 · 앱 JSON 은 칸 추가만 · 기존 칸 뜻 · 값 그대로).",
 "KOS 쓰기 · 새 KOS 경로 — 없음(수납은 KOS 웹 딥링크 그대로 · D35).",
 "화면 글자 짓기 — SPEC · 결정에 있는 글자만.",
 "migration · 새 칸 — 없음(기존 칸만 · 생기면 멈추고 보고 · 번호 = head 0047 다음).",
 "전체 테스트 스위트 반복 — 바꾼 파일 · 그 테스트만(사용자).",
 "dev → prod 배포 · SPEC PR #988 머지 — 이 Delivery 밖(사람 gate).",
]
KOS_E2E = "로컬 스택 + KOS DEMO 지점 실물 1회(데모 지점 키만 · 명동점 금지 · KOS 화면 · DB · 화면 캡처 증거)"

A = {
 "idempotency_key": "day/day-bug-fix-a-payment",
 "title": "A. 수납 — 경고 · 수납 버튼 단계 무관 · 미수 R54 「같은 옵션 산 count vs 줄 수」 · 선불 차감 줄 (DAY-SPEC-007 고침 23 · 006 ㉒ 원내 현황 금액)",
 "product_id": "day", "document_root": "products/day", "contract_version": 1, "risk_level": "L2",
 "target_specs": ["DAY-SPEC-007", "DAY-SPEC-006"],
 "spec_baseline_revision": BASE,
 "target_delta": [SRC,
  "[경고] DAY-SPEC-007 U-8 「머리」(고침 23 · 고침 1): 경고 「수납되지 않은 금액이 있습니다」 = 살아 있는 작업 중 `payment_required` 하나라도 · **내원 단계(`flow_step`) 무관** · **예약 취소 · 노쇼 = 경고 없음** — 코드 `policies/reservation_treatments.py:37` `WARN_STAGES` · `:272` warn 식을 이 본문대로 고침.",
  "[수납 버튼] DAY-SPEC-007 U-9 「고침 23 — 수납필요가 있으면 수납 버튼 자리 = 단계 무관」 · 단계 표 · 수납 버튼 표 · 단계 × 날짜 표: 자리 = 오늘 ∧ (시술 대기 · 시술 진행 · 귀가 대기 ∨ `payment_required`) · 예약 취소 · 노쇼(`CUT_STAGES`) = 자리 없음(정책에서 명시적으로 뺌) · 「귀가 = —」 뒤집음 · 미수 > 0 = [{미수}원 수납] · **미수 0 ∧ `payment_required` = 「수납하기」**(같은 KOS 웹 수납 탭) · 수납 중 = 「KOS에서 수납 중」 그대로 · 코드 `policies/reservation_detail.py:87` `PAY_STAGES` · `:142` `payment_button`(오더 메모 `:139` 는 그대로) · 템플릿 `reservations_detail.html:353 · 357-361 · 392-399`(단계 필터 · `due > 0`).",
  "[미수 R54 개정] DAY-SPEC-006 §3 「원내 현황 금액」 「ⓑ 세부 — 개정 ㉒」 · 케이스 조합 표: 옵션 o 마다 C = 이 방문 살아 있는 수납 건 같은 옵션 항목 `count` 합 · L = 같은 옵션 작업 줄(취소 `status = canceled` 제외 · 수납필요 무관) · F = 그중 수납필요 줄(취소 제외) · 회차 환산 = R50 횟수 규칙 · 셀 회차 = C ≥ L 이면 0 · 아니면 min(F, L − C) · ⓑ = Σ 셀 회차 × 한 회 값 · **한 회 값 = 옵션 가격 VAT 포함 하나(VAT 를 두 번 더하지 않음 — OQ-R53 확인 결과로 `option_vat` · null 가지 함께)** · 코드 `policies/reservation_amounts.py:35-88`(`option_vat` · `_due_tasks_unpaid` · `visit_amounts` · `due_tasks_amount`) · `queries/reservation_treatments.py:426-525`(`payment_rows` — `purchase_item.count` · 같은 옵션 전체 작업 줄 `status` 더 읽음) · 같은 원천을 쓰는 `queries/reservation_inhouse.py`(:215-216 근처).",
  "[원내 현황 영향] DAY-SPEC-006 「원내 현황 영향(개정 ㉒ ⑥)」: 같은 `visit_amounts` 를 쓰는 원내 현황 탭 카드 금액(U-8) · 원내 현황 화면(DAY-SPEC-011 — 006 U-8 정본) · 예약 상세 수납 정보가 같이 바뀜 · 정렬 · 배지 · 대상은 그대로 · `services/customer_collection.py:68` `due_tasks_amount` 호출(고객 차트 미수납)도 같은 함수라 시그니처가 바뀌면 같이 맞춤(뜻 그대로).",
  "[선불 차감] DAY-SPEC-007 U-8 표 · 「고침 23 『선불 차감』 줄」: 순서 = 상품 합계 → 선불 차감 → 할인 금액 → 총 수납 금액 · 값 = 살아 있는 수납 건 거래 중 `payment_type = prepaid_card` 금액 합(부호 그대로 · 승인 · 취소 · `SPENT` · R49 · R53 과 같은 규칙) · **0 이면 「0 원」 보임** · 상품 합계 · 할인 비움(D51)에도 값 보임 · 총 수납 금액 · 수납 완료 = R49 그대로 · 상품 합계 행의 옵션가 몫 = 006 ㉒ ⓑ 와 같은 셈 · 등식 상품 합계 − 선불 차감 − 할인 = 총 수납.",
  "[BE ↔ 웹 계약 — SPEC 절 이름 그대로] 서버 수납 값 `payment.{product_total, prepaid(이름 제안 · 새), discount, total, received, unpaid, warn, payment_required, settled, button}` · 웹 템플릿이 이 값만 그림 · 앱 JSON `payment` 는 `prepaid` 추가만(앱은 그리지 않음 · DAY-SPEC-007 OQ-D103) · `warn` · `unpaid` 값은 앱에도 같이 바뀜(칸 그대로)."],
 "acceptance": [
  "A1(미수 셈 · 정책 단위): 006 ㉒ 케이스 조합 표 줄 전부(C0L1F1 · C0L2F2 · C1L1F1 · **C1L2F1 버그 방문 = 한 회 값 × 1** · C2L2F1 · C1L3F2 · 다른 날 시술권 C0L2F1 · 취소 줄 L · F 제외 · 옵션 · 가격 없는 줄 안 셈) · R52 기준값(OQ-R53 결과에 따라 고친 값) — 바꾼 파일 시험만(test_reservation_amounts · 원내 현황 · 상세 수납 정책 시험).",
  "A2(경고 · 버튼): 예약 · 접수 · 상담 대기 · 상담 진행 · 시술 대기 · 시술 진행 · 귀가 대기 · 귀가 × 수납필요 있음 / 없음 × 미수 > 0 / 0 → 경고 · 버튼 자리 · 글자([{미수}원 수납] · 「수납하기」 · 「KOS에서 수납 중」) · 예약 취소 · 노쇼 = 경고 · 버튼 없음 · 지난 날 = 버튼 없음 — 바꾼 화면 시험만(test_reservation_detail_screen · test_reservation_detail_stages_screen · 정책 시험).",
  "A3(선불 차감 줄): 줄 순서 · 값(선불카드만 · 선불 0 = 「0 원」 · 상품 합계 비움 때도 값) · 수납 완료 · 총 수납 R49 그대로 — 바꾼 화면 시험만.",
  "A4(완료 조건 · 실물 QA): " + KOS_E2E + " — 홍길삼(DEMO · 12-10) 방문과 같은 꼴(같은 옵션 산 `count` 1 · 같은 옵션 줄 2 · 하나 수납필요 · 선불카드 결제): 예약 상세 경고 · [{n}원 수납] · 수납 필요 = 옵션 가격(VAT 한 번) · 선불 차감 줄 · 원내 현황 카드 금액 같은 값.",
  "A5(완료 조건 · 데이터 확인 — 결과는 Issue 에 적고 spec-sync 에서 SPEC 반영): OQ-R53 — dev DB SELECT 로 2차 원문 라라필 `product_option` `price_amount` · `supplied_amount` · `vat_amount` 를 구매 항목 108,900 과 대조 + 옵션 전체 `price_amount = supplied_amount + vat_amount (+ tax_free_amount)` 성립 비율 · OQ-R58 — dev DB SELECT 로 「`count` > 1 항목 + 같은 방문 · 같은 옵션 수납필요 줄」 실물 있는지만(있으면 사람 판단 · 새 정책 짓지 않음)."],
 "non_goals": COMMON_NG + [
  "플래그 표면(경고 · 카드 배지)의 원천을 금액 원천으로 통일하기 — 결정 밖(취소된 수납필요 줄 · 여러 회차 상품은 「수납하기」 · 금액 0 그대로).",
  "미수 기준 R49(그날 실입금) 바꾸기 · 「수납 완료」 배지 조건 바꾸기.",
  "OQ-R55(다른 날 시술권 + 플래그 늦게) · OQ-R54(`count` 빈 값 · 구성 여러 줄) 정하기 — 열린 채.",
  "예약 카드 · 바운스 · 예약자명 — B 몫."],
 "review_surface": [SRC,
  "위험 L2 근거: 돈 표시(미수 · 결제총액) 셈이 바뀌어 예약 상세 · 원내 현황 탭 · 원내 현황 화면 · 고객 차트 미수납이 같은 함수로 같이 움직임 · 경고 · 수납 버튼이 예약 · 접수 · 상담 · 귀가 단계에도 새로 뜸 · 외부 쓰기 · migration 없음.",
  "동작 변화: 같은 옵션 추가 회차가 미수에 잡힘(이번 버그) · 예약 · 접수 · 상담 · 귀가 단계에도 빨간 경고 + 수납 버튼 · 취소 · 노쇼는 경고 없음 · 금액 0 인데 수납필요면 「수납하기」 · 수납 정보에 「선불 차감」 줄.",
  "확인으로 닫을 것 = OQ-R53(VAT 한 번) · OQ-R58(여러 회차 상품 실물 유무). 열린 채 = OQ-R54 · R55."],
 "execution": {
  "code_surface": [
   "backend/day/policies/reservation_amounts.py(:35-40 `option_vat` · :42-59 `_due_tasks_unpaid` · :62-88 `visit_amounts` · :91-97 `due_tasks_amount`) · backend/day/dtos/reservation_inhouse.py(행 DTO — `count` · 작업 `status` 칸)",
   "backend/day/queries/reservation_treatments.py(:426-525 `payment_rows` — :461-479 항목 `count` · :496-524 같은 옵션 작업 줄 전부 + `status`) · backend/day/queries/reservation_inhouse.py(:215-216 같은 원천)",
   "backend/day/policies/reservation_treatments.py(:37 `WARN_STAGES` · :239-276 `payment` — warn · button · `prepaid`) · backend/day/policies/reservation_detail.py(:78 · :87 `PAY_STAGES` · :89 `CUT_STAGES` · :142 `payment_button`) · backend/day/services/reservation_detail_care.py(:102-114)",
   "backend/day/templates/partials/reservations_detail.html(:326-345 수납 정보 칸 · 선불 차감 줄 · :351-363 `show_payment` · `pay_btn()` · :392-401 단계 가지 · 단계 필터)",
   "backend/day/policies/reservation_inhouse.py(:106 `visit_amounts`) · backend/day/services/customer_collection.py(:68 `due_tasks_amount`) · backend/day/schemas/reservation_detail.py(:159-160 · :375-386 앱 `payment` — `prepaid` 추가만)",
   "tests: backend/tests/day/test_reservation_amounts.py · test_reservation_inhouse_rules.py · test_reservation_inhouse_queries.py · test_reservation_detail_rules.py · test_reservation_care_rules.py · web/test_reservation_detail_screen.py · web/test_reservation_detail_stages_screen.py · web/test_reservations_inhouse_screen.py(값 바뀌는 것만)"],
  "domain_candidates": [],
  "dependencies": [
   "B 와 계약 겹침 없음(독립) · 같은 파일 = `templates/partials/reservations_detail.html`(A = 수납 칸 · 아래 버튼 / B = :163 이름 버튼) · `static/day.js`(B 만) — 나중 PR 이 rebase",
   "SPEC PR mediness#988 머지 뒤 baseline 재결속(사람)"],
  "phases": [
   "P0 dev DB SELECT — OQ-R53(VAT 포함 여부 · 성립 비율) · OQ-R58(실물 유무) 결과를 Issue 에 적음",
   "P1 미수 셈(R54 개정 · 한 회 값 VAT 한 번) · 쿼리 `count` · 작업 `status` · 원내 현황 · 고객 차트 미수납 같이",
   "P2 경고 · 수납 버튼(정책 + 템플릿 · 취소 · 노쇼 제외 · 「수납하기」)",
   "P3 선불 차감 줄 · 앱 JSON `prepaid` 추가",
   "P4 바꾼 테스트만 · 로컬 KOS DEMO 실물 QA(A4)"],
  "verification": [
   "uv run pytest -q 바꾼 파일의 테스트만(위 tests 목록 중 바뀐 것)",
   "dev DB SELECT 두 건(A5) — 결과 Issue 기록",
   "로컬 KOS DEMO 지점 실물 1회(A4) — 예약 상세 · 원내 현황 캡처"],
  "predeploy": ["앱 = 칸 추가만(`payment.prepaid` 없으면 앱이 무시) — 배포 순서 제약 없음"],
  "rollback": ["Code PR revert — migration 없음 · 외부 쓰기 없음 · 화면 · 셈만 되돌아감"],
  "open_questions": ["DAY-SPEC-006 OQ-R53(VAT — P0 로 닫음) · OQ-R58(P0 실물 유무) · OQ-R54 · R55(열린 채) · DAY-SPEC-007 OQ-D103(앱)"]
 }
}

B = {
 "idempotency_key": "day/day-bug-fix-b-card-bounce-chart",
 "title": "B. 예약 카드 배치 · 재진 뱃지 · 바운스(직원 셸) · 예약자명 → 고객 차트 (DAY-SPEC-006 ㉒ · 002 ㊸ · 007 고침 23 U-3)",
 "product_id": "day", "document_root": "products/day", "contract_version": 1, "risk_level": "L2",
 "target_specs": ["DAY-SPEC-006", "DAY-SPEC-002", "DAY-SPEC-007"],
 "spec_baseline_revision": BASE,
 "target_delta": [SRC,
  "[카드 배치] DAY-SPEC-006 U-5 「개정 ㉒ — 카드 배치」 줄 표 · 표면 × 상태 표: 1줄 `이름 | 국적`(국적 없으면 이름만 · 구분자 없음) + 오른쪽 [초진] / [재진] · 2줄 영어 이름(= `customer.name` · 1줄 이름과 같으면 없음) · 3줄 직원(왼쪽 · 지금 단계 규칙 R57 · R63 그대로) + [수납 필요](오른쪽 · R42 · 생길 때만) · **말줄임 = 이름만**(국적 · 뱃지 늘 보임) · 예약 취소 · 노쇼 카드 = [수납 필요] 없음(지금 코드 그대로) · 귀가 카드 흐림 · 뱃지 회색 · 짧은 카드 넘치는 줄은 잘림(OQ-R56 열린 채) · 코드 `templates/partials/reservations_parts.html:73-97` `card()` · `styles/app.css` `.day-res-card*`.",
  "[초진 / 재진] DAY-SPEC-006 U-5 「초진 / 재진 뱃지」(R11 뒤집음): `visit.is_new` true 「초진」 · false 「재진」(모양 = 예약 상세 `day-res-dt__vbadge` 재진 뱃지) · null 뱃지 없음 · 코드 `policies/reservations.py:320`(지금 null 을 false 로 접음).",
  "[유령 · 미리보기] DAY-SPEC-006 U-5 표면 × 상태 표: 끌기 유령 = 카드 복제라 같음(`static/day.js` `resGhostAt` 근처 :4062-4082) · 등록 미리보기(`templates/reservations.html:34` `data-day-res-ghost`) = 같은 틀 · 고른 고객 `customer_card` 의 `name` · `local` · `nationality` · `is_new` 로 1 · 2줄 · 3줄 없음 · 고른 고객 `is_new` null = 뱃지 없음(**지금 [초진] → 바뀜** · `day.js:4144-4147`) · 새 고객 · 고른 고객 없음 = [초진] 그대로.",
  "[바운스] DAY-SPEC-002 개정 ㊸ 「스크롤 — 루트」 행 ① ~ ⑤ · 고침 1: **직원 셸(`.day-app`) 화면만** 루트 문서(`html` · `body`)가 스크롤 끝에서 튕기지 않음 · 루트 바탕 = 셸 색(`--day-secondary`) · 덮기는 `styles/app.css`(`medikit.css` 는 고치지 않음 · `app.css:29` · `:269` 근처) · 개정 ⑬ 「판으로 넘김」(`.day-card__scroll` 체인) 유지 · 셸 없는 화면(로그인 · 약관 · 문진 `/q` · 에이전시 `/agency`)은 그대로 · 안쪽 상자 자신의 튕김은 2루프.",
  "[예약자명 → 고객 차트] DAY-SPEC-007 U-3 이름(고침 23): 이름 버튼 `data-day-res-chart`(`templates/partials/reservations_detail.html:163`) = 예약 요청 창 「고객 차트」(`reservations_request_window.html:30-31`)와 같은 방식 — `GET /customers/{visit.customer_id}/chart` → `#customer-chart-root`(`hx-sync=\"#customer-chart-root:replace\"` · 주소 줄 안 바꿈) · `static/day.js:4660` 「준비중입니다」 토스트 없앰 · 모든 단계 · 날짜 · 고객 id 늘 있음(`models/visit.py:82`) · 차트 권한 · 오류 = 고객 차트 경로 그대로.",
  "[BE ↔ 웹 계약 — SPEC 절 이름 그대로 · DAY-SPEC-006 §3 API 「개정 ㉒(카드 배치 · 이름 제안)」] 카드 보기 값 `is_new: bool | null`(세 값 · `dtos/reservation.py:148`) · 새 `english_name: str | null`(= `customer.name` · 원료 행 `queries/reservations.py:175` 에 이미 있음) · 전체 · 조각 · `poll=1` 같은 값 · 앱 JSON `cards[]` = `isNew`(bool · 뜻 · 값 그대로) + 새 `englishName` 추가만(`schemas/reservations.py:61` 근처 · 원내 현황 `englishName` 과 같은 이름)."],
 "acceptance": [
  "B1(카드 서버): 카드 보기 값 `is_new` 세 값 · `english_name` · 앱 JSON `isNew` 그대로 + `englishName` — 바꾼 파일 시험만(test_reservation_rules · test_reservation_queries · 앱 JSON 스키마 시험 중 바뀐 것).",
  "B2(카드 화면 · 완료 조건): 표면 × 상태 화면 캡처 — 초진 · 재진 · 모름(null) · 직원 있음 / 없음 · 수납 필요 있음 / 없음 · 긴 이름(이름만 말줄임 · 국적 · 뱃지 보임) · 영어 이름 같음 / 다름 · 국적 없음 · 취소 · 노쇼 · 귀가 · 끌기 유령 · 등록 미리보기(고른 고객 null · 새 고객 · 고른 고객 없음) — 바꾼 화면 시험만(test_reservations_screen 등).",
  "B3(바운스 · 완료 조건): 직원 셸 화면(예약 현황 · 시술 현황 · 원내 현황 · 고객 차트 · 설정)에서 스크롤 끝 문서 튕김 없음 · 흰 바탕 안 보임 · 카드 안 → 판 스크롤 넘김 그대로 · 문진 `/q` · 로그인 · 약관 · 에이전시 그대로 — 실기(맥 Chrome) 확인 캡처 · 녹화.",
  "B4(예약자명 · 완료 조건): 예약 상세 이름 누르면 고객 차트가 예약 상세 위에 열림 · 닫으면 상세 그대로 · 「준비중입니다」 없음 — 바꾼 화면 시험 + 실물 캡처."],
 "non_goals": COMMON_NG + [
  "안쪽 상자 자신의 튕김(표 머리 줄 튕김) — 2루프.",
  "셸 없는 화면(로그인 · 약관 · 문진 · 에이전시)의 overscroll · 바탕 — 그대로.",
  "카드 짧을 때 줄 순서 · 최소 높이(OQ-R56) — 열린 채 · 넘치는 글자 잘림 그대로.",
  "수납 금액 · 경고 · 버튼 — A 몫."],
 "review_surface": [SRC,
  "위험 L2 근거: 루트 CSS 가 직원 셸 화면 전부에 닿음 · 카드 DTO · 앱 JSON 칸 추가 · 미리보기 뱃지 동작이 바뀜 · 외부 쓰기 · migration 없음.",
  "동작 변화: 예약 카드 3줄 배치 · 재진 뱃지 · 영어 이름 줄 · 모름(null) 고객 미리보기 [초진] 사라짐 · 셸 화면 끝 튕김 · 흰 바탕 사라짐 · 예약자명 = 고객 차트.",
  "열린 채 = DAY-SPEC-006 OQ-R56(짧은 카드) · OQ-R57(앱)."],
 "execution": {
  "code_surface": [
   "backend/day/dtos/reservation.py(:135-158 `ReservationCardData` — :148 `is_new` · `english_name`) · backend/day/policies/reservations.py(:312-332 카드 만들기 · :320 `is_new`) · backend/day/queries/reservations.py(:150-185 — :175 `Customer.name` 이미 있음) · backend/day/schemas/reservations.py(:58-61 · :246-251 앱 카드 `englishName` 추가)",
   "backend/day/templates/partials/reservations_parts.html(:73-97 `card()`) · backend/day/templates/reservations.html(:34 미리보기 틀) · backend/day/static/day.js(:4062-4082 유령 · :4144-4147 미리보기 `isNew` · :4660 「준비중입니다」) · backend/day/templates/partials/reservations_dialogs.html(:111 `data-day-res-visit`)",
   "backend/day/styles/app.css(:29 `html[data-product=\"crm\"]` · :269 body · `.day-res-card*` 3570 근처 · :1444 판으로 넘김 주석) · backend/day/templates/base.html(:27 `.day-app` 셸 — 셸 화면 판별 근거)",
   "backend/day/templates/partials/reservations_detail.html(:163 이름 버튼 → hx-get) · 참고 backend/day/templates/partials/reservations_request_window.html(:30-31) · backend/day/routers/customers.py(:87-97 그대로)",
   "tests: backend/tests/day/test_reservation_rules.py · test_reservation_queries.py · web/test_reservations_screen.py · web/test_reservation_page.py · web/test_reservation_detail_screen.py(이름 버튼) — 바뀐 것만"],
  "domain_candidates": [],
  "dependencies": [
   "A 와 계약 겹침 없음(독립) · 같은 파일 = `templates/partials/reservations_detail.html`(B = :163 이름 버튼 / A = 수납 칸 · 아래 버튼) — 나중 PR 이 rebase",
   "SPEC PR mediness#988 머지 뒤 baseline 재결속(사람)"],
  "phases": [
   "P1 카드 DTO · 정책 · 앱 JSON 추가(`is_new` 세 값 · `english_name`)",
   "P2 카드 템플릿 · CSS 배치(이름만 말줄임) · 유령 · 미리보기",
   "P3 바운스 CSS(직원 셸 화면만)",
   "P4 예약자명 → 고객 차트(템플릿 hx-get · day.js 토스트 없앰)",
   "P5 바꾼 테스트만 · 화면 캡처(B2 · B3 · B4)"],
  "verification": [
   "uv run pytest -q 바꾼 파일의 테스트만",
   "카드 표면 × 상태 화면 캡처(B2)",
   "맥 Chrome 실기 — 셸 화면 끝 튕김 · 흰 바탕 · 문진 · 로그인 그대로(B3)",
   "예약 상세 이름 → 고객 차트 캡처(B4)"],
  "predeploy": ["앱 = 칸 추가만(`englishName` 없으면 앱이 무시 · `isNew` 그대로) — 배포 순서 제약 없음"],
  "rollback": ["Code PR revert — migration 없음 · 외부 쓰기 없음 · 화면 · DTO 칸만 되돌아감"],
  "open_questions": ["DAY-SPEC-006 OQ-R56(짧은 카드 3줄 잘림) · OQ-R57(앱) — 열린 채"]
 }
}

for name, d in (("a-payment", A), ("b-card-bounce-chart", B)):
    json.dump(d, open(OUT + name + "-request-" + VER + ".json", "w"), ensure_ascii=False, indent=1)
print("ok")
