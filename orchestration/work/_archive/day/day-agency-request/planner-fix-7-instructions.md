# [planner] SPEC-008 고침 7 — 시간 표 「예약 현황과 동일」 글자 그대로 (review-doc-3 W3-1 ~ W3-3)

같은 spec 워크트리 · 브랜치. 고친 뒤 커밋 · push(PR #973 · 머지 금지 · lint 0 error).
검수 리포트 = `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약요청/orchestration/work/day-agency-request/review-doc-3-report.md` · 코디 결정 = 같은 폴더 `fix6-addendum-2.md`(그대로 옮겨라: 줄 = `row_starts` 경계 · 이른 예약 늘림 · A4 `rows[].startMin` · 회색 = `gray_spans` 그대로(운영 끝 뒤 · 행 없음 회색 아님) · 시각 비움 · U-6 그대로). AG-T2 · U-A7 · A4 · 케이스 줄(09:30 오픈 · 07:40 예약 · 운영 끝 뒤 칸) · 머리 이력 · log 한 줄. 이름 `_hours` 는 BE 워크트리 이름(`opening_hours`)에 맞춰라.

완료 보고 — preamble 의 `worker_done` + 아래 (2) 모두.

```bash
orca terminal send --terminal term_47dc15ce-95b0-4f24-a74f-7a41211e1e7f \
  --text "[worker_done] planner 완료 — 고침 7. 상세는 인박스." --enter
```
