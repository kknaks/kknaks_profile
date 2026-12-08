# planner — Delivery #335 넓히기(원내 현황 추가) + 계획 승인 적용

같은 작업 · 같은 PR(사용자 결정). `start-delivery` 로 **#335 를 같은 idempotency key `day/day-room-settings` · 다음 contract version** 으로 다시 apply:
- target_specs += DAY-SPEC-011 · 000 ⑩ · 002 ㊳ · 006 ⑲ · 007 고침 14(기존 010 · 000 ⑨ · 002 ㊲ · 007 고침 13 · 008 ④ 유지)
- Target Delta · Acceptance · Execution phase 에 원내 현황 추가: WP-4 데이터(staff_away · migration 0042) · WP-5 원내 현황 서버(쿼리 · 정책 · presentation · 자리 비움 쓰기 · board_events) · WP-6 원내 현황 화면(도면 · 직원/고객/상세 탭) · WP-7 고객 탭 교체(예약 현황) · WP-8 방 고르기 팝오버 공통(관리실 선택 · 이동 · 점유 이동). Acceptance 에 로컬 + KOS 데모 실물 e2e(목데이터) 추가.
- baseline = origin/main 그대로(spec-baseline:pending · 계약 원천 = mediness#980 head `6c650e1d`).
- plan 결과 `delivery-plan:review` 면 **승인 receipt 바로 적용** — 사용자(kknaksss)가 이 작업 계획 승인을 코디에게 위임(12-08 「이슈 너가 승인한 다음에」): `{"decision":"approved","reviewer_type":"human","reviewer":"kknaksss","plan_digest":"<새 digest>"}` → `delivery/plan-approval-receipt-v2.json` 로 저장 후 `--apply --plan-approval-receipt`.
- 결과 json = `delivery/` 폴더. 보고 `delivery-3-report.md` · 처음 브리프 §9 두 명령(subject 「planner 완료: #335 넓힘 · 승인」).
