# [backend] 고침 3 — dev 컨테이너 메모리 한도 살짝 올림 (같은 PR)

사용자 결정(12-10 「이번 배포에 dev 쪽도 살짝 늘리자」). 근거: `research-3-caddy-incident.md` 「다른 컨테이너」 표 — dev-worker 244M/256M · peak 268M · OOM kill 2(12-09 23:15 · 12-10 04:15 UTC) · dev-api peak 402M = 한도 384m.

- `deploy/config/dev.compose.env`: **dev worker 256m → 384m**(prod 와 같은 값) · **dev api 384m → 512m**. 해당 변수 옆 주석에 이유 한 줄(「12-10 OOM kill · 한도 닿음 실측」).
- migrate 가 worker 값을 따라가면 그대로 둔다(따라 오르는 것 OK — 리포트에 적어라). scheduler · listener · redis · prod 값은 건드리지 마라.
- 검증: dev env 로 `docker compose ... config` 1회(가능하면 · placeholder 보간 OK) — 바뀐 두 값 확인.
- 보고 `code-fix-3-be-report.md`(같은 폴더). 끝나면 `orca terminal send --terminal term_0f3645f9-2804-4417-a607-85a8ac1f3139 --text "[worker_done] backend 고침 3 완료 — <한 줄>" --enter`
