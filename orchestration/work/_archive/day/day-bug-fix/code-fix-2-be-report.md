# day-bug-fix 고침 2 (edge caddy mem_limit) 결과 보고
## 상태: done

## 수행
- `deploy/compose.edge.yaml` caddy `mem_limit: 50m` → `256m`, 바로 위에 이유 주석 한 줄
  (`# caddy 2.11.4 바이너리 48.5MB + 힙 — 50m 이면 코드 페이지 재읽기로 iowait 장애 · 2026-12-10`).
- 다른 compose · 한도 값 · 워크트리의 다른 미커밋 변경(code 1 · 고침 1)은 건드리지 않음. 커밋 · push 안 함.

## 검증
- `DAY_DEV_DOMAIN=dev.invalid DAY_PROD_DOMAIN=prod.invalid docker compose -f deploy/compose.edge.yaml config` → exit 0,
  `mem_limit: "268435456"`(=256MiB) 확인. 도메인은 필수 보간 변수라 placeholder 로 채워 1회 실행(실제 edge.env 미사용).
- pytest · ruff: 해당 없음(Python 변경 없음).

## 같은 VM 의 다른 컨테이너 한도 — 읽기만 (고치지 않음)
| 서비스 | 이미지 | dev | prod | 판단 |
|---|---|---|---|---|
| api | DAY_IMAGE(Python) | 384m | 768m | 여유 |
| worker | DAY_IMAGE | 256m | 384m | 여유 |
| scheduler | DAY_IMAGE | 192m | 384m | dev 가장 낮음. 실측 뒤 확인 권장 |
| listener | DAY_IMAGE | 256m | 384m | 여유 |
| migrate | DAY_IMAGE | DAY_MEM_WORKER(256m) | 384m | 일회성 |
| redis | redis:7.4.7-alpine | 128m (maxmemory 96mb) | 256m (192mb) | redis-server 바이너리는 수 MB. 여유 |
- 출처: `deploy/compose.yaml` · `deploy/config/{dev,prod}.compose.env`. 이 값들의 주석에 "실측 아님"이라고 되어 있음.
- 50m 처럼 바이너리 크기(수십 MB) 가까이 붙은 한도는 caddy 말고 없음. 다만 Python 컨테이너는 바이너리 하나가 아니라
  인터프리터 + import 된 패키지(.so) 코드 페이지가 모두 페이지 캐시 대상이므로, 하한은 `docker stats` 실측으로 확인해야 함.

## 이슈 · 코디가 확인할 것
- edge 는 env 배포(day-dev/day-prod) 와 따로 돈다 — 반영하려면 VM 에서
  `docker compose -p day-edge -f /opt/day/edge/compose.edge.yaml --env-file /opt/day/edge/edge.env up -d` 로 caddy 재생성이 필요한지
  배포 스크립트가 edge 파일을 다시 올리는지 확인 필요(배포 · VM 접근은 하지 않았음).
