# [backend] 고침 2 — edge caddy 메모리 한도 (같은 PR 에 얹음)

사용자 결정(12-10): 이번 dev PR 에 같이 올린다.

- `deploy/compose.edge.yaml:26` `mem_limit: 50m` → **`256m`**. 그 줄 위에 이유 한 줄 주석(「caddy 2.11.4 바이너리 48.5MB + 힙 — 50m 이면 코드 페이지 재읽기로 iowait 장애 · 2026-12-10」).
- 다른 compose · 한도 값은 건드리지 마라. 같은 VM 의 다른 컨테이너 한도도 바이너리 크기에 걸리는지 **읽어서 목록만**(고치지 마라) 리포트에.
- 검증: `docker compose -f deploy/compose.edge.yaml config` 가 되면 1회(안 되면 사유).
- 보고 `code-fix-2-be-report.md`(같은 폴더). 끝나면 `orca terminal send --terminal term_0f3645f9-2804-4417-a607-85a8ac1f3139 --text "[worker_done] backend 고침 2 완료 — <한 줄>" --enter`
