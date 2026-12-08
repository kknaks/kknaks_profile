# backend fix-7 — KOS 담당자 = 누른 직원 + fix-6 시험

스펙(PR #967 `d5dfab8f` · 워크트리 `/Users/kknaks/orca/workspaces/mediness-mediness/day-room-board-spec`) — SPEC-002 규칙 25 · 34 · 17 · 41 ④ · KOS 쓰기 표 · X20 · X21. planner 리포트 `/Users/kknaks/orca/workspaces/kknaks_profile/day-room-board/orchestration/work/day-room-board/planner-sync-5-report.md` · `planner-sync-4-report.md`.
1. 규칙 25: `change-tasks-assignees` 값 = 누른 직원(로그인 세션 직원)의 KOS id · 없으면 시스템 계정 — 호출 · 재호출(`board_calls.py:86`) · 바로 시작(`board_quick_start.py` — 새 쓰기 · 순서 doctors → assignees → flow-step · 시작하는 줄 전부) · [귀가 대기](`board_tasks.py` home). 자동 완료(규칙 41)는 시스템 계정 그대로. 확인 조건 `assignees_contain`.
2. fix-6(방 없는 시술에 카드 방) 시험 — 지난번 미룬 것: 세 op 순서 · 방 = 카드 방 · 방 있는 시술만 → room op 없음 · 끝난 시술 제외 · 시스템 토큰 세 op.
3. 규칙 25 시험: 누른 직원 KOS id 있음 / 없음(시스템 계정) · 호출 · 재호출 · 바로 시작 · [귀가 대기] 각각 · 기존 기대값 고침.
검증: 고친 · 새 시험 + board · emr · ruff · mypy · `check.sh --static`. **스택 11240 이 떠 있다 — 사용자 안 씀 · 리로드 괜찮다.**
같은 작업에 [복귀하기] 오판 수정이 붙을 수 있다(사용자 결정 대기 · 코디가 따로 보냄).
리포트 `/Users/kknaks/orca/workspaces/kknaks_profile/day-room-board/orchestration/work/day-room-board/be-fix-7-report.md`. 완료 보고 두 채널(코디 term_968eb194-bdff-4189-b9a1-1b5c41fdabae).
