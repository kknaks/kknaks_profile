# @day-fix — 도구

- **가장 먼저 읽는다**: 코드 워크트리 `docs/development/observability.md` — 로그 · 오류 · 요청 추적 · DB 서버 로그를 어디서 어떻게 보는지의 정본. 그리고 `AGENTS.md`.
- 코드: 브리프가 준 읽기용 워크트리(origin/dev 또는 배포 SHA detached). 없으면 `git -C /Users/kknaks/git/CENTURION_DAY show <ref>:<path>`(fetch 만 · checkout 금지). 배포된 판은 `GIT_SHA`(Sentry release · 컨테이너 env)로 맞춘다.

| 원천 | 명령 |
|---|---|
| 앱 로그(dev · prod 한 표 — `AppEnv` 로 거름) | `az monitor log-analytics query -w "$(jq -r .log_analytics.prod_workspace_id ~/.config/day/infra.json)" --analytics-query "DayContainerLogs_CL \| ..."` |
| DB 서버 로그(느린 쿼리 · 잠금 대기 · 데드락 · 임시 파일 · 시각 UTC) | 같은 작업 영역 `PGSQLServerLogs` — 사용자 접두사 `-day_dev_app-` / `-day_prod_app-` |
| VM 지표 | 같은 작업 영역 `Perf`(Computer `vm-centurion-day-prod`) |
| 요청 추적(dev) | `-w "$(jq -r .log_analytics.dev_workspace_id ~/.config/day/infra.json)"` `AppRequests` · `AppDependencies` · `AppTraces` · `AppExceptions`(`OperationId` = trace_id) |
| DB 지표 | `az monitor metrics list --resource <pg-centurion-day-prod id> --metric memory_percent cpu_percent active_connections ...` |
| Sentry | `sentry issue list --org medisolveai --project day-backend` · `sentry issue view <ID>` · `sentry event view <id> --org medisolveai --project day-backend` |
| DB 직접(읽기) | 터널 `ssh -N -o ExitOnForwardFailure=yes day-db &` → `psql service=day`(dayadmin) · `azure_sys` · `postgres` DB 는 `PGPASSWORD="$(awk -F: '$4=="dayadmin"{print $5; exit}' ~/.pgpass)" psql "service=day dbname=azure_sys"` |
| VM 원본 로그(재배포 때 사라짐 · 10MB×5) | `ssh day-vm "docker logs --since <t> --until <t> day-<env>-<service>-1"` — 읽기만 |
| 배포 이력 | `gh run list -R MediSolveAIDev/CENTURION_DAY --workflow deploy-prod.yaml`(dev 는 `Deploy DAY dev`) |

- KQL 주의: 열 이름 `first` · `last` 는 예약어. `az ... 2>/dev/null` 로 오류를 숨기면 빈 결과와 구분이 안 된다 — 빈 결과면 오류 출력을 다시 본다.
- 데이터 규칙: `orchestration/config/projects/day.json` 의 `data_rules`. KOS 조회가 필요하면 researcher `tools.md` 의 「KOS 확인」 규칙 그대로(조회만 · 데모 키만).
