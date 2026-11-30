# [planner] SPEC-008 개정 ① 고침 4 — 구현 실물 반영(코드 검수 1 W1 · BE ⑥)

같은 spec 워크트리 · 브랜치 `kknaksss/day-agency-request-spec`. **이번엔 고친 뒤 커밋 · push 해서 PR #973 에 얹어라**(lint 0 error · 머지 금지).
근거: `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약요청/orchestration/work/day-agency-request/review-code-1-report.md` W1 · 처분 표 BE ⑥ · `be-probe-1-report.md`(같은 폴더 · OQ-Q35 실물).

- **W1(코디 결정 = 코드 유지 · SPEC 고침)** Rule 12 · 케이스 매트릭스: 「방문 전」 = 품목 없음 ∧ `visit.reservation_status = reserved`(접수 전). 접수 · 완료 · 노쇼 + 품목 없음 = 「—」. OQ-Q35 닫음(실물 = `reservation_status` · be-probe-1).
- **BE ⑥** SPEC-000 `agency_session.last_used_at` = 「채우지 않음(다음 판)」 한 줄.
- 고침 이력 · log 한 줄.

완료 보고 — preamble 의 `worker_done`(Task · Dispatch ID 그대로) + 아래 (2) 모두.

```bash
orca terminal send --terminal term_47dc15ce-95b0-4f24-a74f-7a41211e1e7f \
  --text "[worker_done] planner 완료 — SPEC-008 개정 ① 고침 4. 상세는 인박스." --enter
```
