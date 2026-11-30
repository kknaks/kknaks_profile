# [reviewer] 코드 검수 3 — 고침 9 (생년월일 연 · 월 · 일 콤보 · 판정 뱃지) + SPEC 고침 9

코드 워크트리 `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-agency-request`(미커밋) · spec `/Users/kknaks/orca/workspaces/mediness-mediness/day-agency-request-spec` `1c9deed9`. 읽기 전용 · 사용자 포트 · 스택 금지.
지시 = `planner-fix-9-instructions.md` · `fe-fix-6-instructions.md`(같은 폴더 `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약요청/orchestration/work/day-agency-request/`).

볼 것: ① SPEC 고침 9 ↔ 코드(셋 다 골라야 값 · 비면 판정/보내기 빠짐 · 없는 날 비움(윤년 포함) · 올해 → 1900 · 불러오기 나눠 채움 · 보내는 값 YYYY-MM-DD) ② 콤보 = 고침 6 과 같은 부품 · 새 부품 0 ③ 새 `.day-badge--l` 이 정말 필요했나(기존 큰 뱃지 재사용 가능성 grep) · 토큰만 · 손 CSS · 인라인 0 ④ 판정 뱃지 상태별(판정 전 · 초진 · 재진 · 여러 명 · 실패 = 없음) · 새 글자 0 · 지운 `phBirth` 잔재 ⑤ 모바일 390 ⑥ 고침 6 회귀 0. 관련 시험만.

리포트 = 같은 폴더 `review-code-3-report.md`.

완료 보고 — preamble 의 `worker_done` + 아래 (2) 모두.

```bash
orca terminal send --terminal term_47dc15ce-95b0-4f24-a74f-7a41211e1e7f \
  --text "[worker_done] reviewer 완료 — 코드 검수 3. 상세는 인박스." --enter
```
