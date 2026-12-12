# [planner] 해피콜 스펙 고침 2 — 재검수 WARN 4 반영

**근거**: `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/orchestration/work/day-happycall-schedule/review-doc-happycall-2-report.md` N1 ~ N4 — 고칠 문장 제안이 있다.

| # | 처리 |
|---|---|
| N1 | 리포트 문장 그대로 — 한 건 반영은 옛 스냅샷 가드를 켬(인자 · 감싼 함수 = WORK) · 겹침 묶기 = 읽는 중 온 이벤트는 끝난 뒤 한 번 더 읽음 (014:211 · :212 · 012:149 · 000:382) |
| N2 | **ⓐ** — FR1 예외 = OQ-HC-24 404 처리 하나(방문 잠금 아래 `deleted_at` + 같은 지움 함수 · 판정은 여전히 `apply_schedules` 한 곳) · 014:191 덧붙임 |
| N3 | 리포트 문장 그대로 — 함수는 `home()` · `undo_home()` 의 `_flow` 뒤 같은 transaction 에서 늘 부름 · 되돌려지면 ③ 재생에서 다시(멱등) |
| N4 | 013:439 리포트 문장 그대로(스케줄 탭 표시 조건으로) |

- 검증: `python3 scripts/lint-pipeline.py --strict` → products/day/ ERROR 0.
- 끝나면 브리프 §9 방식으로 worker_done(subject 「planner 완료: 해피콜 고침 2」).
