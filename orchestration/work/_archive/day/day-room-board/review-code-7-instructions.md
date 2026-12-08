# reviewer code r7 — 점유 · 자동 완료 · 방 넣기 규칙 개정(fix-10)
정본 결정 `/Users/kknaks/orca/workspaces/kknaks_profile/day-room-board/orchestration/work/day-room-board/room-rule-2-decision.md` 1 ~ 8 · 근거 `/Users/kknaks/orca/workspaces/kknaks_profile/day-room-board/orchestration/work/day-room-board/e2e-feedback.md` E2E 3차 2 · 3 · 4 · 수정 `/Users/kknaks/orca/workspaces/kknaks_profile/day-room-board/orchestration/work/day-room-board/be-fix-10-report.md`. 스펙은 planner 가 sync-7 로 고치는 중(PR #967) — 결정 문서가 정본, 스펙 문장과 다르면 따로 적어라. 네 r6 이후 바뀐 것만(`git diff`). 원 브리프 대상 · 제약 · 판정 형식 그대로.
1. 점유 판정을 쓰는 곳 **전수**(grep): 점유 띠 · [복귀하기] · 방 옮기기 목록 · roomView ④ · 예약 상세 「사용 중」 · [점유 이동] 남길 것(결정 8) — 모두 「열린 「방 배정」」 기준인지.
2. 자동 완료 = 카드 방 같은 방만 · 방 없는 방 배정 기다림 · 방 넣기 회차마다(`task.auto_room`) — 반영 대기 · 오늘 실패 · 잠금 · 시스템 토큰 · 같은 회차 한 조작 순서.
3. 세 실물 사례 시험이 진짜 시나리오인지(박선호 점유 이동 직후 · 오소율 KOS 시술만 이동 · 시연고객06 방 나중 입력).
4. 새로 생길 충돌: 점유 이동 직후 자동 완료가 새 「방 배정」을 건드리지 않는지 · [귀가 대기] 가 열린 점유 방 배정까지 완료 · 방 넣기와 점유 이동 연쇄가 같은 회차에 겹칠 때.
5. 작은 지적도 전부. 시험은 고친 · 새 것만(코디가 전체 · static).
리포트 `/Users/kknaks/orca/workspaces/kknaks_profile/day-room-board/orchestration/work/day-room-board/review-code-r7-report.md`. 완료 보고 두 채널(코디 term_968eb194-bdff-4189-b9a1-1b5c41fdabae).
