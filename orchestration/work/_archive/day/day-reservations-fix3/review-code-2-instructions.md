# [reviewer] code 검수 2 — 고침 1 재검수

먼저 브리프 전체를 읽어라(SSOT · 대조 기준 · 검증 — 그대로 적용):
`/Users/kknaks/orca/workspaces/kknaks_profile/수정/orchestration/work/day-reservations-fix3/day-reservations-fix3-review-brief.md`
단 §9 보고는 이 파일 맨 아래. 너는 앞 맥락이 없다.

## 이번 범위

- 검수 1 `review-code-1-report.md` 의 F1 ~ F3 · W1 ~ W9 가 고침 1(`code-fix-1-instructions.md` · `code-1-be-report.md` · `code-1-fe-report.md` 「고침 1」)로 **지시서대로** 닫혔는지. 지시서가 정본(코디 기본값 — W1 disabled · W2 · W3 · W4 안 함 · W7 · W8 · W9 그대로).
- **F1 은 실제로 확인**: 화면 form 이 보내는 값 그대로(6칸 전부)로 「아무것도 안 바꿈 → 큐 0 · KOS 0」 · `+82` · 목록 밖 국적 · 성별 null 고객 「통역만 바꿈 → DAY 통역만」 — 시험이 그 경우를 정말 덮는지 읽고 돌려라.
- 고침이 새로 깬 곳(라우터 나눔 뒤 경로 · 권한 · CSRF · 오류 처리 · import · 화면 시험 · JS · 앱 JSON).
- 검수 1 에서 「같음」으로 본 부분은 고침이 건드린 곳만.
- 실행: 바꾼 · 새 시험 1회(격리 DB) · `./scripts/test.sh --pure -q backend/tests/architecture` 1회.

리포트: `/Users/kknaks/orca/workspaces/kknaks_profile/수정/orchestration/work/day-reservations-fix3/review-code-2-report.md` — 판정 · 검수 1 지적별 닫힘/안 닫힘 표 · 새 지적 · 「직원이 실물에서 만날 자리」 갱신. read-only.

## 완료 보고 (둘 다)

```bash
orca orchestration send --to term_75cc1c10-6e79-4dbf-a0e9-7a4092e53976 --from <네 워커handle> --type worker_done --task-id <preamble taskId> --dispatch-id <preamble dispatchId> --subject "reviewer code 검수 2: <판정>" --body "<요약>"
orca terminal send --terminal term_75cc1c10-6e79-4dbf-a0e9-7a4092e53976 --text "[worker_done] reviewer code 검수 2 완료 — <판정 한 줄>. 상세는 인박스." --enter
```
