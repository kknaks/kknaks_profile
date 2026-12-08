# planner sync-5 — KOS 담당자 = 누른 직원 (규칙 25 개정 · PR #967)

결정(사용자 2026-11-26 · `_RESUME.md` §2 「KOS 담당자」 행 — 정본):
- `change-tasks-assignees.assigneeIds` = **누른 직원(로그인 세션 직원)의 KOS id** — 의사 호출 · 재호출 · 바로 시작 · [귀가 대기]의 「방 배정」 담당자. 그 직원 KOS id 가 없으면(연결 안 됨) 병원 시스템 계정(지금 값). 근거 「사용자 2026-11-26 — 이벤트 로그 · KOS 기록에 실제 한 사람」.
- 집도의(`change-tasks-doctors`)는 지금 그대로(수락 = 수락한 원장 · 바로 시작 = 규칙 34).
- 「방 배정」 자동 완료(규칙 41)만 시스템 계정 그대로(누른 사람 없음).
- 바로 시작은 지금 `change-tasks-assignees` 를 안 보낸다면 보내기 추가인지 코드(`board_quick_start.py`)로 확인하고 KOS 쓰기 표에 순서 · 확인 조건(`assignees_contain`) 적기.
고칠 곳: SPEC-002 규칙 25(cc D-24 옛 문장 취소선) · KOS 쓰기 표 호출 2 · 바로 시작 · [귀가 대기] 0 행 · 규칙 17 · 34 언급 · 이벤트 로그 actor 와 같은 사람이 됨 한 줄 · 간호관리차트 담당자(DAY 전용 · l.405)와 헷갈리지 않게 한 줄 · X 표에 필요하면 행. 정식 앱 · 웹 화면 변화 없음.
lint 0 → 커밋 · push(머지 금지). 리포트 `/Users/kknaks/orca/workspaces/kknaks_profile/day-room-board/orchestration/work/day-room-board/planner-sync-5-report.md`. 완료 보고 두 채널(코디 term_968eb194-bdff-4189-b9a1-1b5c41fdabae).
