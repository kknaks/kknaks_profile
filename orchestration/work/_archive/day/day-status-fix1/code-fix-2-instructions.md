# [frontend] code 고침 2 — QA 1 WARN: 입력 칸 글자 +2px

근거 `qa-1/qa-1-report.md` 「WARN — 입력 칸 글자가 콤보 글자보다 2px 안쪽」. ① 예약 카드 모달 수정(`label.ms-input.day-input--ss` 안 `<input>`) · ③ 고객 차트 `customer_info_editor.html` `field()` 의 `ms-input` 안 `<input>` 에 브라우저 기본 `padding-left: 2px` 가 남아 콤보보다 2px 안쪽. 범위 표 A3 「입력 = 콤보」를 숫자로 맞춰라(① · ③ 만 · ② 는 이미 같음). `.ms-input` 전역을 바꾸면 다른 화면이 움직이니 **① · ③ 자리만**. 바꾼 · 새 시험 1회 + CSS 빌드 + ruff. 커밋 금지.
보고 `code-fix-2-fe-report.md` · 끝나면:
`orca orchestration send --to term_575e3f80-595d-481a-8578-87443433e0f3 --from <네 handle> --type worker_done --task-id <preamble taskId> --dispatch-id <preamble dispatchId> --subject "frontend 완료: code 고침 2" --body "<요약>"`
`orca terminal send --terminal term_575e3f80-595d-481a-8578-87443433e0f3 --text "[worker_done] frontend 고침 2 완료 — <한 줄>" --enter`
