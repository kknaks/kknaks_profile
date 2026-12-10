# code 1 frontend 진행
- A 수납: reservations_detail.html(선불 차감 줄 · show_payment += payment_required · pay_btn 「수납하기」 · 단계 필터 제거 · 예약/접수 가지 pay_btn) — 테스트 전
- B4 예약자명: reservations_detail.html 이름 버튼 hx-get /customers/{cu.customer_id}/chart(코디 승인 이름) · day.js 「준비중입니다」 제거
- B 카드: reservations_parts.html card() 3줄 · reservations.html 미리보기 틀 · reservations_dialogs.html data-day-res-nat · day.js 미리보기 is_new 세 값 · app.css 카드 · 바운스(:has .day-app) · day.css 빌드 — lint/format 통과
- 테스트: 새 test_reservation_bugfix_screen.py 17 + 기존 값 바뀐 3곳(test_reservations_screen nat `| ` 2 · detail 이름 버튼 1) · test_screen_copy(코디 허용) · 고정본 재생성 2 — 관련 5파일 75 passed · JS node test 231/0 · eslint/stylelint/prettier/ruff 통과
