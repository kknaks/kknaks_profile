# backend fix-10 — 점유 · 자동 완료 · 방 넣기 규칙 개정

결정 정본 `/Users/kknaks/orca/workspaces/kknaks_profile/day-room-board/orchestration/work/day-room-board/room-rule-2-decision.md` 1 ~ 7 · 실물 사례 `/Users/kknaks/orca/workspaces/kknaks_profile/day-room-board/orchestration/work/day-room-board/e2e-feedback.md` E2E 3차 2 · 3 · 4(시연고객06 · 오소율 · 박선호 — 로컬 DB 11242 SELECT 로 볼 수 있음). planner 가 스펙을 병렬로 고친다 — 결정 문서가 정본.
고칠 곳(전수 grep 으로 찾아라 — 목록이 아니라 `room_assigns` · `hold_room` · `room_takers` · 자동 완료 · 관리실 「사용 중」 쓰는 곳 전부): 정책(`board_rules.py` · `board_room_rules.py`) 점유 판정 = 열린 「방 배정」 · 자동 완료 대상 = 카드 방 같은 방 · 방 넣기 회차마다 분리(`board_room_assign.py`) · `queries/reservation_treatments.py` 「사용 중」 · roomView ④ · 방 옮기기 목록. 시험: 결정 1 ~ 7 각각 + 세 실물 사례(점유 이동 직후 A-룸6 열린 채 · KOS 시술만 옮김 → 점유 없음 · 방 배정에 방 나중 입력 → 그 회차 완료 + 시술 방) · 기존 기대값 고침.
검증: 고친 시험 + board · emr · ruff · mypy · static. 로컬 스택 11240 은 사용자가 쓰는 중이 아님 — 리로드 괜찮다(재시작은 코디).
리포트 `/Users/kknaks/orca/workspaces/kknaks_profile/day-room-board/orchestration/work/day-room-board/be-fix-10-report.md`. 완료 보고 두 채널(코디 term_968eb194-bdff-4189-b9a1-1b5c41fdabae).
