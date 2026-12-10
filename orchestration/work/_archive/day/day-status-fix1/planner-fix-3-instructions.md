# [planner] 개정 3 검수 고침 — review-doc-3 W1 ~ W3 (리뷰 제안 문장 그대로 · 짧게)

같은 터미널 · 같은 PR #987. 근거 `review-doc-3-report.md`.
- W1 :863 · :1404 리뷰 문장대로(취소선 + 고침 22) · :862 · :1401 · :1426 메신저 아이디 칸 꼴도 고침 22 로.
- W2 Issue #357 완료 조건에 「약관 2개 장면 — 불러오기 응답 agreements 를 prod 꼴 2개로 바꾼 로컬 화면 1회(필수 배지 1 · 개인정보만 켜면 [시작] 켜짐 · 제출 agreements[1].agreed=false)」 한 줄 + D97 = 닫음. 계약 바뀌면 새 receipt(위임).
- W3 :1262 순서 = 시안(방문 유형 맨 끝).
lint 0 → 커밋 push. 보고 한 단락 `planner-fix-3-report.md`. 끝나면:
`orca orchestration send --to term_575e3f80-595d-481a-8578-87443433e0f3 --from <네 handle> --type worker_done --task-id <preamble taskId> --dispatch-id <preamble dispatchId> --subject "planner 완료: 개정 3 고침" --body "<요약>"`
`orca terminal send --terminal term_575e3f80-595d-481a-8578-87443433e0f3 --text "[worker_done] planner 개정 3 고침 완료 — <한 줄>" --enter`
