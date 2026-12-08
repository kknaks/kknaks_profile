# planner sync-4 — 새 규칙: 자동 완료 때 방 없는 시술에도 방 (PR #967)

사용자 2026-11-26 E2E: 오소율 방문 — 「방 배정」(A-룸2) 자동 완료됐는데 시술 작업은 방이 비어 있음(KOS 에서 방 없이 만든 시술). 사용자 「방배정 완료하면서 시술담긴 시술도 방배정 해야하는거 아니야?」 → 결정(`_RESUME.md` §2 같은 날 첫 행).

SPEC-002 규칙 41 · KOS 쓰기 표 · X 표에 반영:
- 대상: 자동 완료하는 그 방문의 시술 작업 중 **방이 없고 끝나지 · 취소되지 않은 것** → `change-tasks-room` 「방 배정」 방(HAR · 기존 쓰기 모양 그대로). 방 있는 작업은 건드리지 않음.
- 순서: assignees → room → complete(한 조작 · op 출처 = 시스템 토큰). 방 없는 시술이 없으면 room op 없음.
- [귀가 대기] 경로는 안 함(시술 끝남).
- 알려진 부수 효과(e2e-1 OQ-110 ⓒ 실측): KOS 는 방을 옮긴 시술 작업을 NOT_STARTED → READY 로 바꿈 — DAY 판 영향 · 기존 [방 옮기기]와 같은지 코드로 확인해 X 표 한 행.
- 카드 방(`card_room_of`) · 점유 이동 · 복귀하기와 충돌 행 확인.
lint 0 → 커밋 · push(머지 금지). 리포트 `/Users/kknaks/orca/workspaces/kknaks_profile/day-room-board/orchestration/work/day-room-board/planner-sync-4-report.md`(바뀐 절 · X 행). 완료 보고 두 채널(코디 term_968eb194-bdff-4189-b9a1-1b5c41fdabae).
