# [reviewer_doc] fix3 SPEC 검수 2 — 고침 1 재검수

먼저 브리프 전체를 읽어라(역할 · SSOT · 대조 기준 · 검증 — 그대로 적용):
`/Users/kknaks/orca/workspaces/kknaks_profile/수정/orchestration/work/day-reservations-fix3/day-reservations-fix3-review-doc-brief.md`
단, §9 의 보고 부분은 이 파일 맨 아래를 따른다. 너는 앞 맥락이 없다.

## 이번 범위

- 검수 1 리포트 `review-doc-1-report.md`(같은 폴더)의 W1 ~ W5 · 참고 1 ~ 3 · OQ 의견이 **planner 고침 1**(`planner-1-report.md` 「## 고침 1」 · 지시 `planner-fix-1-instructions.md`)로 지시대로 닫혔는지.
- 지시서의 「사용자 결정(OQ-D80)」 · 「코디 기본값」이 SPEC 문장과 같은지(**정본 = 지시서 + `_RESUME.md` §2** — 다르면 SPEC 이 틀림).
- 고침이 다른 절 · 문서와 새로 어긋난 곳이 없는지(007 ↔ 000 ↔ 003 ↔ 008 · 웹 · 앱 JSON 짝 · 케이스 매트릭스 · OQ 목록 · 새 OQ-D86).
- lint `--strict` products/day ERROR 0 직접 실행.
- 검수 1 에서 「맞음」으로 본 부분은 고침이 건드린 곳만 다시 본다.

리포트: `/Users/kknaks/orca/workspaces/kknaks_profile/수정/orchestration/work/day-reservations-fix3/review-doc-2-report.md` — 판정(PASS / WARN / FAIL) · 검수 1 지적별 「닫힘 / 안 닫힘」 표 · 새 지적(파일:줄 + 근거).

read-only. 파일 수정 · 커밋 금지.

## 완료 보고 (둘 다)

```bash
orca orchestration send --to term_75cc1c10-6e79-4dbf-a0e9-7a4092e53976 --from <네 워커handle> --type worker_done --task-id <preamble taskId> --dispatch-id <preamble dispatchId> --subject "reviewer_doc 검수 2: <판정>" --body "<요약>"
orca terminal send --terminal term_75cc1c10-6e79-4dbf-a0e9-7a4092e53976 --text "[worker_done] reviewer_doc 검수 2 완료 — <판정 한 줄>. 상세는 인박스." --enter
```
