# day-bug-fix 고침 4 (배포 계약 시험 · 문서 메모리 표) 결과 보고
## 상태: done

## 수행
- `deploy/compose.edge.yaml:27` caddy `mem_limit: 256m` → **`128m`**(26행 이유 주석은 그대로)
- `backend/tests/deploy/test_deploy_contract.py`
  - `MEMORY["dev"]` api 384→512 · worker 256→384(scheduler 192 · listener 256 · redis 128 그대로)
  - `CADDY_MB = 50` → `128` · `assert total == 3442` → `3776`
- `docs/development/deployment.md:77` 메모리 상한 줄: dev api 512m · worker 384m 와 이유(12-10 OOM kill · 한도 닿음 실측 · migrate 는 worker 값을 따른다)를 추가했다.
  합계는 dev 1472m · prod 2176m · Caddy 128m · VM 전체 3776m 로 바꿨다. Caddy 이유(12-10 장애 · 50m 이 바이너리 48.5MB 에 붙음 · 바이너리 + 힙 ~61MiB 의 두 배)와 VM 실메모리 3906MiB · 스왑 0 도 같이 적었다.
- 전수: `grep -rn "3442\|Caddy 50m\|DAY_MEM_" docs deploy`. 옛 합계 · Caddy 50m 이 남은 곳은 deployment.md:77 하나뿐이었다. deploy/config/*.compose.env 의 DAY_MEM_ 값은 이미 새 값이다. compose.edge.yaml:26 주석의 「50m 이면」은 장애 원인 설명이라 그대로 뒀다.

## 검증
- `uv run pytest -q tests/deploy/test_deploy_contract.py` → **32 passed**
- `scripts/check.sh --static` → exit 0. structure · Jinja(1034 sources) · ruff · format · mypy · taut-audit · taut-check · frontend 모두 통과. 증거: `.local/checks/20261210-163821-24646`

## 이슈 · 코디가 확인할 것
- 합 3776m 은 VM 실메모리 3906MiB 보다 130MiB 작다. OS · docker daemon 몫으로 남는 메모리가 거의 없다(스왑 0). 모든 컨테이너가 동시에 한도까지 차는 일은 드물지만 여유가 크지는 않다.
- AGENTS.md 「문서 관리」는 문서에 작업 날짜를 쌓지 말라고 한다. 지시서가 이유(12-10 장애 · OOM kill)를 넣으라고 해서 날짜를 넣었다. 이 줄에는 이미 「12-09 첫 배포 실측」처럼 날짜를 쓴 선례가 있다.
- 커밋 · push 안 함.
