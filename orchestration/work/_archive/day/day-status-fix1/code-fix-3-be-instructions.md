# [backend] code 고침 3 — 검수 2 WARN 5 (전부 고침)

같은 터미널 · 같은 워크트리(미커밋 C 위). 근거 `review-code-2-report.md` W1 ~ W5 자리 · 고칠 방향 그대로. 커밋 금지.
⚠ QA 가 같은 워크트리 · 로컬 스택(11440)으로 지금 검수 중 — **스택 · 로컬 DB 건드리지 마라.** 코드만 고친다.

- **W1** 같은 계정 id 를 두 이름이 쓰면 `RosterInputError`(종료 1) · 시험 1
- **W2** 사람 칸 0 → `RosterInputError("no people in file")` · 직군 값이 dict 면 오류 · 시험
- **W3** infra 시험: 오늘 work · 오늘 day_off · 지운 work · 어제 work · 다른 병원 work → working == 오늘 work 직원 · day_start UTC 15:00 경계
- **W4** 시험 세계에 비활성 · 시스템 · 직무 없는 직원 추가 → working 에 넣어도 listed_staff 에서 빠짐
- **W5** prod 실행 절차를 `runtime/staff_roster.py` 머리말 + `docs/development/deployment.md` 에: ① 두 원천 합치기(`jq -s '.[0] * .[1]'`) ② `docker compose … exec -T api python -m runtime.staff_roster --hospital <uuid> --file /dev/stdin [--dry-run] < merged.json` ③ dry-run → 실행 · 비밀값 · 실명 0

검증: 바꾼 · 새 시험만 1회 · ruff · mypy. 보고 `code-fix-3-be-report.md`. 끝나면:
`orca orchestration send --to term_575e3f80-595d-481a-8578-87443433e0f3 --from <네 handle> --type worker_done --task-id <preamble taskId> --dispatch-id <preamble dispatchId> --subject "backend 완료: 고침 3" --body "<요약>"`
`orca terminal send --terminal term_575e3f80-595d-481a-8578-87443433e0f3 --text "[worker_done] backend 고침 3 완료 — <한 줄>" --enter`
