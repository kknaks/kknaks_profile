# backend fix-1 — 코드 검수 r1 반영

검수 `/Users/kknaks/orca/workspaces/kknaks_profile/day-room-board/orchestration/work/day-room-board/review-code-r1-report.md` 전문 · 코디 결정 `/Users/kknaks/orca/workspaces/kknaks_profile/day-room-board/orchestration/work/day-room-board/fix-1-decisions.md` 를 읽어라. 원 브리프 `/Users/kknaks/orca/workspaces/kknaks_profile/day-room-board/orchestration/work/day-room-board/day-room-board-be-brief.md` 의 제약 · 검증 · 보고 그대로.

고칠 것(전부 · 리포트 「고칠 방향」대로): **F1** · W1 · W4 · W5(생성기 고쳐 `schemas/board_room_view.py` 분리 · 명시 매퍼 되돌림 · `board_rules.py` 여유 확인) · W9 · L1 · L2 · L3(결정대로) · L4 · L5 · L6(결정대로) · L8 · L10 서버 쪽(title null 안 냄).
같은 워크트리에서 frontend · mobile 이 병렬로 고친다 — 네 paths 만.
검증: 새로 · 고친 시험 + `backend/tests/architecture` · `devtools` + 관련 board · emr 시험(각 1회) · ruff · mypy · `scripts/check.sh --static`.
리포트 `/Users/kknaks/orca/workspaces/kknaks_profile/day-room-board/orchestration/work/day-room-board/be-fix-1-report.md`(ID → 파일:줄 · 시험 이름 표). 완료 보고 원 브리프 §9 두 채널.
