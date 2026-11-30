# [planner] SPEC-008 고침 8 — A4 글을 BE 에 맞춤 (review-doc-4 W4-1 ~ W4-3)

같은 spec 워크트리 · 브랜치. 커밋 · push(PR #973 · 머지 금지 · lint 0 error).
리포트 = `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약요청/orchestration/work/day-agency-request/review-doc-4-report.md` · BE 계약 = 같은 폴더 `be-fix-4-report.md`. 코디 결정 = **BE 동작이 정본**(예약 현황 함수 재사용): W4-1 `times` = `gray_spans` 전부(쉬는 시간 포함) 뺌 · W4-2 줄 늘림에 취소 · 노쇼 듦(예약 현황 `_seat_visits` 그대로)을 적음 · W4-3 구간 = [startMin, 다음 줄 시작). 008:714 근처 · 케이스 줄 · 머리 이력 · log 한 줄.

완료 보고 — preamble 의 `worker_done` + 아래 (2) 모두.

```bash
orca terminal send --terminal term_47dc15ce-95b0-4f24-a74f-7a41211e1e7f \
  --text "[worker_done] planner 완료 — 고침 8. 상세는 인박스." --enter
```
