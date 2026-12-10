# day-bug-fix code 1 결과 보고 — frontend (웹)
## 상태: done (커밋 · push 안 함)

## 수행
### A 수납 (#358) — `templates/partials/reservations_detail.html`
- 수납 정보 `<dl>`: 상품 합계 → **선불 차감**(`pay.prepaid` · `won()` 이라 0 = 「0 원」 · 상품 합계 비움(D51)과 무관하게 값) → 할인 금액. 총 수납 · 수납 완료 · 수납 필요 그대로.
- 경고 머리 = `pay.warn` 그대로(단계 · 취소 · 노쇼 판정은 서버).
- 버튼: `show_payment = collection_access != hidden ∧ ed.payment_button ∧ (button == paying ∨ unpaid > 0 ∨ payment_required)` — 자리(오늘 ∧ 취소 · 노쇼 아님 ∧ (시술 대기~귀가 대기 ∨ 수납필요))는 **서버 `editable.payment_button`** 이 정한다는 전제.
- `pay_btn()`: 수납 중 → 「KOS에서 수납 중」(그대로) · 미수 > 0 → 「{n}원 수납」 · 미수 0 ∧ 수납필요 → **「수납하기」**(같은 KOS 링크 · 링크 없으면 꺼진 버튼).
- 템플릿 단계 필터 제거(`:399`) · `has_right` = `show_payment` · 예약 가지([접수] 앞) · 접수 가지([상담 대기] 앞) · 그 밖 가지(상담 · 시술 · 귀가 대기 · 귀가)에 수납 버튼.
### B 카드 · 미리보기 · 예약자명 · 바운스 (#359)
- `partials/reservations_parts.html` `card()`: 1줄 `__top`(이름 · `| 국적` · 오른쪽 초진 / `is-re` 재진 / null 없음) · 2줄 `__en`(`english_name` 있고 1줄 이름과 다를 때) · 3줄 `__foot`(왼쪽 담당자 · 오른쪽 [수납 필요] · 둘 다 없으면 없음) · 「보내는 중…」 줄 그대로. 옛 `__vital` 없앰.
- `reservations.html` 미리보기 틀 = 같은 틀(name · nat · 초진 · 재진 · en · 3줄 없음).
- `partials/reservations_dialogs.html` 고객 카드에 `data-day-res-nat`(국적 · 미리보기용).
- `static/day.js`: 미리보기 `ghostInfo{name, nat, en, isNew: true|false|null}` — 새 고객 · 고른 고객 없음 = 초진 · 고른 고객 = `data-day-res-visit` re 재진 / new 초진 / 없음 = 뱃지 없음(**지금 [초진] → 바뀜**). 끌기 유령 = 카드 복제 그대로. `:4660` 「준비중입니다」 토스트 줄 삭제.
- 예약자명: 이름 버튼 `hx-get="/customers/{cu.customer_id}/chart" hx-target="#customer-chart-root" hx-sync="#customer-chart-root:replace" hx-push-url="false" data-cc-open`(요청 창과 같은 방식 · 닫으면 포커스 복귀).
- `styles/app.css`: 카드 `__top · __en · __foot · __nat · __new.is-re` · 취소 `__nat/__en` 회색 · 귀가 뱃지 회색 추가 · 바운스 `html[data-product="crm"]:has(> body > .day-app), … body:has(> .day-app) { overscroll-behavior: none; background: var(--day-secondary) }` (셸 없는 login · questionnaire · agency · public_page 엔 `.day-app` 없음 → 그대로) · `.day-card__scroll` 손대지 않음. `static/day.css` 재빌드(`scripts/build-css.sh` · `--check` 통과).

## 범위 밖 파일 (코디 허용 · 생성물)
- `backend/tests/architecture/test_screen_copy.py` — 코디 허용 1개: VISIBLE 에 「수납하기」 · 「선불 차감」 추가 · 「준비중입니다」 삭제(코드 · 스크립트에 쓰는 곳 없음 grep 확인).
- `scripts/frontend/tests/fixtures/reservations-{page,fragment}.html` — **손으로 고치지 않음**, `DAY_UPDATE_FIXTURES=1` 로 기존 고정본 시험이 재생성(카드 마크업만 바뀜 확인). 코디 확인 필요.
- `scripts/frontend/node_modules` — CSS 빌드용 `npm ci`(gitignore).

## 검증
- `uv run pytest -q` 새 `web/test_reservation_bugfix_screen.py`(17) + 값 바뀐 기존 `test_reservations_screen.py` · `test_reservation_detail_screen.py` · `test_reservation_detail_stages_screen.py`(무변경 · 같은 화면) · `architecture/test_screen_copy.py` → **75 passed**.
- 기존 시험 고친 곳: `test_reservations_screen.py` 국적 `| TW` · `| 중국` 2줄 · `test_reservation_detail_screen.py` 이름 버튼 1곳(정규식) · 고정본 재생성.
- `npm run test`(node) 231 pass / 0 fail · eslint · stylelint · prettier(`day.js` prettier 적용) · ruff check/format 통과.
- 인라인 `<script>` · `<style>` · `style=` 0(바꾼 템플릿 4개 grep).
- 실기(B2 캡처 · B3 맥 Chrome 바운스 · B4 실물) — **pending**: 로컬 스택 · 사용자 포트 금지라 QA 몫.

## 계약 대조
- A `payment.{product_total, prepaid, discount, total, received, unpaid, warn, payment_required, settled, button}` — 템플릿은 이 값과 `editable.payment_button` 만 씀. 같음.
- B 카드 `is_new`(세 값) · `english_name` — 같음. `is_new == true / false` 로 비교해 null 을 접지 않음.
- 예약자명 — **새 값 `detail.customer.customer_id`(str)** 필요(코디 승인 · backend 에 전달됨). 확인 시점에 `services/reservation_detail.py` 에 아직 없으면 이름이 `/customers//chart` 가 됨 → backend 반영 확인 필요.
- 글자: 「선불 차감」 · 「수납하기」 · 「재진」 · 「초진」 — SPEC 글자만.

## 사용자가 실물에서 만날 자리
- 예약 · 접수 · 상담 · 귀가 단계에서도 수납필요면 빨간 경고 + 바닥 줄 수납 버튼 · 미수 0 이면 「수납하기」.
- 수납 정보에 「선불 차감 0 원」 줄이 늘 보임.
- 예약 카드: 「이름 | 국적」 + 초진/재진 · 2줄 영어 이름 · 3줄 담당자 ↔ 수납 필요. 짧은 카드(15분)는 3줄이 잘릴 수 있음(OQ-R56 그대로).
- 등록 미리보기: 고른 고객 is_new 모름 = 뱃지 없음.
- 예약 상세 이름 → 고객 차트가 상세 위에 뜸.
- 직원 셸 화면 끝 튕김 없음 · 바탕 짙은 셸 색.

## 이슈 · 코디가 확인할 것
1. backend `detail.customer.customer_id` 반영 여부(없으면 B4 깨짐).
2. backend `editable.payment_button` 이 수납필요 ∧ 취소 · 노쇼 제외를 반영하는지(템플릿은 자리 판정을 서버에 맡김).
3. 고정본 2개 재생성(scripts/frontend/tests/fixtures) 커밋 포함 여부.
