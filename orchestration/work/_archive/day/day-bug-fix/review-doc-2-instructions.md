# [reviewer_doc] 재검수 2 — planner 고침 1

같은 터미널이면 앞 맥락 그대로(브리프 `day-bug-fix-review-doc-brief.md` · 앞 리포트 `review-doc-1-report.md`).

- 고침 지시: `planner-fix-1-instructions.md`(코디 결정 5 — **정본 · 다시 열지 마라**) · planner 보고: `planner-fix-1-report.md`
- 대상: 같은 워크트리 미커밋 diff(전체 다시)

## 볼 것
1. W1 ~ W8 이 지시대로 닫혔나(파일:줄)
2. 코디 결정 5(취소 · 노쇼 경고/버튼 없음 · 바운스 셸 화면만 · 「수납하기」 · 선불 0 원 · visitType 뺌)가 SPEC 문장 · 케이스에 일관되게 들어갔나 · 새로 생긴 어긋남
3. 새 OQ(OQ-R58 등)가 근거 있고 남은 것만인가
4. lint `--strict` products/day ERROR 0

## 보고
`review-doc-2-report.md`(같은 폴더) · 판정 PASS/WARN/FAIL. 끝나면:
`orca terminal send --terminal term_0f3645f9-2804-4417-a607-85a8ac1f3139 --text "[worker_done] reviewer_doc 재검수 2 완료 — <판정 한 줄>" --enter`
