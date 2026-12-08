# backend fix-6 — 자동 완료 때 방 없는 시술에도 방 (급함 · 고객 시연)

결정(사용자 2026-11-26 · 코디): 「방 배정」 자동 완료(`board_room_assign.py`) 때 그 방문의 시술 작업 중 **방 없고 · 끝나지 않고 · 취소 안 된 것** → `change-tasks-room`(기존 쓰기 · 기존 WriteData) · 넣을 방 = **카드 방(visit.room_id)** · 없으면 「방 배정」 방. 방 있는 작업은 그대로. 순서 = assignees(필요할 때) → room(필요할 때) → complete · 같은 조작 · op 출처 시스템 토큰. [귀가 대기] 경로는 안 함. 스펙은 planner 가 병렬로 PR #967 에 넣는 중(sync-4) — 위 결정이 정본.
시험: 방 없는 시술 있음 → 세 op 순서 · 방 = 카드 방 / 방 있는 시술만 → room op 없음 / 끝난 시술 제외 / 시스템 토큰 분기 세 op 모두.
검증: 고친 시험 + board/emr · ruff · mypy · static. **빨리** — 한 번에. 로컬 스택 11240 은 코디가 다시 띄운다(리로드 괜찮다).
리포트 `/Users/kknaks/orca/workspaces/kknaks_profile/day-room-board/orchestration/work/day-room-board/be-fix-6-report.md`. 완료 보고 두 채널(코디 term_968eb194-bdff-4189-b9a1-1b5c41fdabae).
