# day-bug-fix 고침 3 (dev 컨테이너 메모리 한도) 결과 보고
## 상태: done

## 수행
- `deploy/config/dev.compose.env`
  - `DAY_MEM_API` 384m → **512m**
  - `DAY_MEM_WORKER` 256m → **384m**(prod 와 같은 값)
  - 두 변수 바로 위에 이유 주석 한 줄: `# api · worker — 12-10 OOM kill · 한도 닿음 실측(worker peak 268M/256m · api peak 402M/384m)`
- migrate 는 `deploy/compose.yaml:104` 에서 `mem_limit: ${DAY_MEM_WORKER}` 를 쓰기 때문에 같이 **384m** 로 오른다(지시대로 그대로 둠).
- scheduler(192m) · listener(256m) · redis(128m / maxmemory 96mb) · prod 값은 손대지 않음. compose.yaml 도 손대지 않음. 커밋 · push 안 함.

## 검증
- `docker compose -f deploy/compose.yaml --env-file deploy/config/dev.compose.env --profile '*' config`(DAY_DEPLOY_ENV=dev, 나머지 필수 변수는 placeholder, app.env 는 scratch 빈 파일) 1회 실행, exit 0
  - api `536870912`(512MiB) · worker `402653184`(384MiB) · migrate `402653184`(384MiB)
  - 그대로인 값: scheduler `201326592`(192MiB) · listener `268435456`(256MiB) · redis `134217728`(128MiB)
- pytest · ruff: 해당 없음(Python 변경 없음).

## 이슈 · 코디가 확인할 것
- dev 의 합계 한도: api 512 + worker 384 + scheduler 192 + listener 256 + redis 128 = 1472m (+ edge caddy 256m), 이전보다 256m 늘었다. migrate 는 일회성이라 뺐다. VM 메모리 총량과 prod 한도 합계에 여유가 있는지 확인이 필요하다(VM 은 보지 않았음).
- 파일 맨 위 주석 「실측 아님」은 그대로 뒀다. api · worker 두 줄만 실측 근거가 생겼다.
