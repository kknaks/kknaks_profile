# [reviewer_doc] SPEC-008 개정 ① 고침 6 검수 (f76526aa)

spec 워크트리 `/Users/kknaks/orca/workspaces/mediness-mediness/day-agency-request-spec` · 커밋 `f76526aa`(PR #973 위). 읽기 전용 · 수정 · 커밋 금지.

사용자(11-29): 에이전시 시간 표 「예약현황이랑 동일 해야지」 · 폼 셀렉터 = DAY 드롭다운. 코디 지시 = `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약요청/orchestration/work/day-agency-request/planner-fix-6-instructions.md` · 보충 = 줄 시작도 예약 현황 `row_starts` 와 같게(이른 예약이 있으면 위로 늘림 — `be-fix-4-addendum.md`).

볼 것: ① 고침 6 이 예약 현황(DAY-SPEC-006 · 코드 `CENTURION_DAY/day-agency-request/backend/day/policies/reservations.py`)의 줄 · 회색 판정과 말이 같은가 ② A4 추가 칸 하위 호환 · 링키(키 호출) 영향 ③ 병원 2열 U-6 안 바뀜 ④ 새 화면 글자 0 ⑤ 위 보충(row_starts)이 SPEC 에 빠져 있으면 WARN 으로.

리포트 = `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약요청/orchestration/work/day-agency-request/review-doc-3-report.md`(PASS/WARN/FAIL · 근거 줄).

완료 보고 — preamble 의 `worker_done` + 아래 (2) 모두.

```bash
orca terminal send --terminal term_47dc15ce-95b0-4f24-a74f-7a41211e1e7f \
  --text "[worker_done] reviewer_doc 완료 — 고침 6 검수. 상세는 인박스." --enter
```
