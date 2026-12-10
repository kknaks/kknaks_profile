# [frontend] code 고침 4 — 검수 3 WARN (짧게 · QA 3 진행 중이라 스택 · 로컬 DB 건드리지 마라)

같은 터미널 · 같은 워크트리 · 미커밋 위. 근거 `review-code-3-report.md`.
- **W1** basic [다음] 이 마지막 쪽이면 제출: `if (lastPage === "basic") return submit();`(또는 버튼 글자 submit) · node 시험 1(시술 · 건강 둘 다 빈 양식).
- **W2** `static/SIMPLE-ICONS-LICENSE.txt`(CC0 1.0 · Simple Icons 13.21.0 · 쓴 아이콘 4개 이름) 추가.
- **W3 완화(결정 ④ 유지)**: 쪽 묶음 제목 비교를 글자 정규화 뒤 비교로 — 공백 · 「/」 앞뒤 공백 · 전각/반각 · 끝 물음표 차이 무시(의미 바꾸지 않는 차이만). node 시험(띄어쓰기 다른 제목도 건강 쪽).
- **W4** 생년월일 손 입력: 오늘 뒤 · 1900 전 = 빠진 칸 빨강. 시험 1.
검증: 바꾼 시험 1회 · `npm --prefix scripts/frontend run check` · ruff. 커밋 금지. 보고 `code-fix-4-fe-report.md` 한 단락. 끝나면:
`orca orchestration send --to term_575e3f80-595d-481a-8578-87443433e0f3 --from <네 handle> --type worker_done --task-id <preamble taskId> --dispatch-id <preamble dispatchId> --subject "frontend 완료: 고침 4" --body "<요약>"`
`orca terminal send --terminal term_575e3f80-595d-481a-8578-87443433e0f3 --text "[worker_done] frontend 고침 4 완료 — <한 줄>" --enter`
