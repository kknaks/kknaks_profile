# [planner] 7차 — 보내기 직전 확인 까닭 · 읽기 실패 · 마무리 길(코드 검수 3차 반영)

같은 워크트리 · 미커밋(커밋 금지). 리포트 `/Users/kknaks/orca/workspaces/kknaks_profile/day-시술현황-피드백/orchestration/work/day-room-hold-stg/review-3-report.md` W2 · W3 · 참고 3 — 코디 결정(백엔드가 같이 구현 중):
- 보내기 직전 확인 까닭 = 귀가 대기 이후 · 카드 방 바뀜 · 열린 「방 배정」 있음 + **열린 카드 시술 있음(KOS 시술 추가)**.
- 상세 읽기 실패 = ⓐ 보냄 · ⓑ 안 보내고 지움(다음 회차 다시 판정) — 「구현 시 정함」 자리를 이걸로.
- 방 넣기(`change-tasks-room`)도 만들기와 같은 보내기 직전 확인(바로 길 · unknown 마무리 길 모두) — X38 의 「남는 틈」 문장을 이 사실로 고친다(마무리 길 틈 없음).
spec-002 개정 ㊱ 고침 1 안에서 고친다 · lint `--strict` products/day ERROR 0 · WARN 0 · 완료 보고는 preamble 의 worker_done 방식.
