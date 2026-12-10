# [planner] Delivery 승인 receipt 적용 — #358 · #359

코디가 사용자 위임으로 receipt 를 만들었다(note 에 위임 근거):
- `/Users/kknaks/orca/workspaces/kknaks_profile/day-bug-fix/orchestration/work/day-bug-fix/delivery/plan-approval-receipt-a-payment-v1.json`(#358 · digest 47be8f77…)
- `…/delivery/plan-approval-receipt-b-card-bounce-chart-v1.json`(#359 · digest 7dc19e9e…)

할 것: 앞과 같은 request 로 `mediness start-delivery … --apply --plan-approval-receipt <receipt>` 를 이슈마다 실행 → 결과 json `…/delivery/{a-payment,b-card-bounce-chart}-apply-approved-v1.json` · `.err`. 라벨 · next_action 을 보고. 막히면 우회 말고 출력 그대로.

금지: receipt 수정 · 코드 · SPEC 수정 · 머지.

보고: `delivery-1-report.md` 끝에 「## 승인 적용」 절. 끝나면:
`orca terminal send --terminal term_0f3645f9-2804-4417-a607-85a8ac1f3139 --text "[worker_done] planner 승인 적용 완료 — <한 줄>" --enter`
