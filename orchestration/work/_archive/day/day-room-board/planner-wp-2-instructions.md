# planner wp-2 — 늘어난 범위를 WP 문서에 (PR #967)

이번 작업 범위가 Delivery 발행(#289 · #290 · #291) 뒤 늘었다 — 스펙엔 들어갔고(sync-1 ~ sync-5) WP 문서에는 아직 없다.
늘어난 것: ① 담당자 없는 「방 배정」 = assignees → complete(B1) ② 자동 완료 때 방 없는 시술에 카드 방(sync-4) ③ KOS 담당자 = 누른 직원(규칙 25 · 바로 시작 새 쓰기 · sync-5) ④ 칸 높이 규칙(U1 · 웹 · 앱) ⑤ 검수 결정(fix-1-decisions.md).
할 것:
1. `products/day/30-work*`(이번 작업 WP 자리 · 기존 관례) — WP-1 BE · WP-2 웹 · WP-3 앱 범위 · 완료 조건에 위 ①~⑤ 를 넣는다(어느 WP 인지 · 시험 · 실물 조건). Spec Coverage 행 갱신.
2. Delivery Issue #289 · #290 · #291 — **다시 apply 하지 말고**(승인 receipt 다시 필요) 각 Issue 에 댓글 한 개: 「범위 추가(스펙 PR #967 <sha> · 사용자 2026-11-26) — ①~⑤ 중 해당 줄 · #967 머지 뒤 contract_version 2 재결속 때 같이 반영」. `gh issue comment`.
3. log.md 한 줄 · lint 0 → 커밋 · push(머지 금지).
리포트 `/Users/kknaks/orca/workspaces/kknaks_profile/day-room-board/orchestration/work/day-room-board/planner-wp-2-report.md`. 완료 보고 두 채널(코디 term_968eb194-bdff-4189-b9a1-1b5c41fdabae).
