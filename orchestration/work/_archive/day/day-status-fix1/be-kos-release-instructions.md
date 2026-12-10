# [backend] KOS 데모 시스템 계정 로컬 자리 해제

코디가 로컬 스택(포트 11440 · `--kos-demo --scheduler` · 클라이언트 표시 `local`)을 16:30 ~ 17:05 KST 에 돌리고 내렸다. 그 동안 worker 가 KOS 데모 시스템 계정으로 로그인해 기기 자리(5개 공유 — dev 서버도 씀)를 썼을 수 있다. 네가 앞서 실물 때 쓴 방식(같은 `deploy/kos-demo.env` 경로 · `/Users/kknaks/.config/day/worktree-env-20261208-day-room-settings/kos-demo.env`)으로 **표시 `local` 의 남은 로그인 세션만** 해제해라. 다른 표시(dev 서버 등)는 건드리지 마라. 남은 자리 수(전 · 후)를 숫자로. 값 출력 금지.
보고 = 짧게 `be-kos-release-report.md` · 끝나면:
`orca orchestration send --to term_575e3f80-595d-481a-8578-87443433e0f3 --from <네 handle> --type worker_done --task-id <preamble taskId> --dispatch-id <preamble dispatchId> --subject "backend 완료: KOS local 자리 해제" --body "<요약>"`
`orca terminal send --terminal term_575e3f80-595d-481a-8578-87443433e0f3 --text "[worker_done] backend KOS local 해제 — <한 줄>" --enter`
