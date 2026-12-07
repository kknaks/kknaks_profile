# [planner] 8차 — 방 없는 「방 배정」 재사용 · 완료 sequence

같은 워크트리 · 미커밋(커밋 금지). 리포트 `/Users/kknaks/orca/workspaces/kknaks_profile/day-시술현황-피드백/orchestration/work/day-room-hold-stg/review-4-report.md` W5 · 「고치면서 새로 생긴 것」 — 코디 결정(백엔드 같이 구현 중):
- 보내기 직전 확인의 「열린 카드 시술 있음」은 **같은 [종료] 조작이 방금 완료한 시술을 완료로 본다**(KOS 상세가 2xx 직후 늦게 보여도 지우지 않음).
- 그 방문에 **방 없는 열린 「방 배정」**이 있으면 ⓐ · ⓑ 모두 새로 만들지 않고 그것에 카드 방을 넣는다(`change-tasks-room` 하나) — KOS 에 「방 배정」 둘이 생기지 않게. X39 둘째 갈래 · 관련 케이스 행 고침.
spec-002 개정 ㊱ 고침 1 안에서 · lint `--strict` products/day ERROR 0 · WARN 0 · 완료 보고는 preamble 의 worker_done 방식.
