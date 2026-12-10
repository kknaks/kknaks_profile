# code-1 backend progress
- P0 SELECT(dev · read-only): OQ-R53 option price_amount 99,000 = supplied(VAT 별도 · 17/17 성립 eq_excl · eq_incl 0) → 지금 price+VAT 그대로(이중 가산 아님) · OQ-R58 0행 · count null 132/1070(group 99 · 그중 같은 옵션 수납필요 5)
- A 코드: dtos/reservation_inhouse(count · payment_required) · policies/reservation_amounts(C/L/F · prepaid_amount) · queries/reservation_inhouse(due_task_scope) · queries/reservation_treatments · policies/reservation_treatments(warn · button · prepaid) · policies/reservation_detail(payment_button) · services/reservation_detail · schemas/reservation_detail(prepaid) — ruff/mypy OK, 테스트 진행 중
- B 코드: dtos/reservation · policies/reservations · presentation/reservations · schemas/reservations(englishName) · services/reservation_detail customer_id(코디 추가) — 테스트 진행 중
- 테스트: 바꾼 8파일 147 passed(scripts/test.sh 격리) · 이웃 web 36 passed · ruff/mypy OK · 리포트 code-1-be-report.md · 완료
- 고침 1: WARN-1 고객 차트 같은 셈(customer_collection query · service · customers) · WARN-3 CUT_STAGES import · WARN-5 infra 시험 · 35 passed + architecture 41 · 리포트 code-fix-1-be-report.md
