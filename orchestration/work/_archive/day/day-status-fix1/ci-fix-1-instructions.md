# [backend] 로컬 CI(check.sh) 실패 3 — taut-check 정적 규칙

같은 터미널 · 같은 워크트리. 코디가 D 까지 커밋했다(HEAD `018f93cc` · A·B `803b323f` · C `9e510895`). 로컬 `./scripts/check.sh` 가 `taut-check` 에서 실패(증거 `.local/checks/20261209-184058-40149/taut-check.log` · `diagnostics` 3):

1. **ERR(사업 예외 코드)** `backend/day/policies/staff_roster.py:44-45` — `RosterInputError` 가 등록된 사업 예외 묶음 밖. 「Assign a unique registered error code to each business exception and reserve unused codes.」 → 기존 예외 등록 방식(다른 정책 예외 선례)대로 코드 등록.
2. **ASYNC001** `backend/runtime/staff_roster.py:68` — `day.public.read_roster_file` 이 async 안의 blocking 호출 → `asyncio.to_thread` 등 선례대로.
3. **ASYNC001** `backend/runtime/staff_roster.py:87` — `runtime.staff_roster.run` 이 async 안에서 blocking 으로 불림 → 구조를 선례(`runtime/backfill.py`)와 같게.

동작 · 계약 · 출력 바꾸지 마라. 고친 뒤 **`./scripts/check.sh` 전체 1회**를 네가 돌려 exit 0 확인(로컬 스택 안 씀). 커밋 금지(코디가 커밋). 보고 `ci-fix-1-report.md` 한 단락(바꾼 곳 · check.sh exit · 수치). 끝나면:
`orca orchestration send --to term_575e3f80-595d-481a-8578-87443433e0f3 --from <네 handle> --type worker_done --task-id <preamble taskId> --dispatch-id <preamble dispatchId> --subject "backend 완료: CI 고침 1" --body "<요약>"`
`orca terminal send --terminal term_575e3f80-595d-481a-8578-87443433e0f3 --text "[worker_done] backend CI 고침 1 — check.sh exit <n>" --enter`
