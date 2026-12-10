# [backend] 고침 4 — 배포 계약 시험 · 문서 표를 새 메모리 한도에 맞춤

로컬 전체 검사(`scripts/check.sh`) 결과 1 failed · 4359 passed: `backend/tests/deploy/test_deploy_contract.py::test_메모리_상한이_배포_문서_표와_같다` — 문서 표(MB) 기대값이 옛 값.

## 코디 결정
- **caddy 는 256m 대신 `128m`**(바이너리 48.5MB + 힙 12MiB = ~61MiB 의 두 배). 이유: 256m 면 한도 합이 dev 1472 + prod 2176 + 256 = 3904m 로 VM 실메모리(3906MiB · 스왑 0)와 같아진다. 128m 면 3776m.
- dev: api 512 · worker 384(고침 3 그대로) · scheduler 192 · listener 256 · redis 128 → 합 1472.

## 할 것
1. `deploy/compose.edge.yaml` caddy `mem_limit: 256m` → `128m`(주석 그대로 두고 값만).
2. 시험 `MEMORY["dev"]` · `CADDY_MB = 128` · `assert total == 3776`.
3. 배포 문서의 「메모리 상한」 표 · 합계 문장 전부(`docs/development/deployment.md:77` 와 시험 주석의 「DAY-DEPLOYMENT 메모리 상한 표」 — 레포 안을 `grep -rn "3442\|Caddy 50m\|DAY_MEM_" docs deploy` 로 전수)를 새 값 · 합계(dev 1472m · prod 2176m · Caddy 128m · VM 전체 3776m)와 이유(12-10 장애 · OOM kill)로.
4. 검증: 그 시험 파일 1회 + `scripts/check.sh --static` 1회.
- 보고 `code-fix-4-be-report.md`. 끝나면 `orca terminal send --terminal term_0f3645f9-2804-4417-a607-85a8ac1f3139 --text "[worker_done] backend 고침 4 완료 — <한 줄>" --enter`
