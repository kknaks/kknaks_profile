# research-4 — PG 서버 14시대 부하: 무엇이 오르고 왜 오르나

- 대상: day DB 서버(`~/.config/day/infra.json` 의 `db.host` · PostgreSQL 16.15 · Flexible · dev/prod 스키마가 한 서버)
- 검토 반영(2026-12-10): 원인 단정 문구를 관측 범위에 맞게 완화. 수치는 재조회하지 않았고 조사 당시 값을 그대로 둔다
- 조사 시각: 2026-12-10 16:00~16:40 KST · 조사만(SELECT · 지표/로그 읽기). 설정 변경 · 강제 checkpoint · 통계 reset 없음
- 기간: Azure 지표 2026-11-10 ~ 12-10(30일 · 1분) · PG 서버 로그는 **12-07 13:30 KST(04:30 UTC) 부터만** 있음(로그 수집을 켠 날)
- 터널: 내가 연 `ssh -N day-db` 하나(PID 18003)만 쓰고 닫음. 다른 세션 터널 없었음

## 0. 결론

| # | 내용 | 판정 |
|---|---|---|
| A | **14시대 쓰기는 같은 날 평소보다 오르지만(1분 최대 기준 중앙값의 3~5배), 하루 쓰기 최고점은 아니다.** 하루 쓰기 최고점은 31일 중 26일이 **11시대(11:29~11:36 KST)** 이고, 이는 Azure 일일 전체 백업 시각 + 같은 시각 PG 로그 `checkpoint starting: immediate force wait` 와 일치 | **확인됨**(지표 · 백업 이력 · 로그 세 원천이 같은 분) |
| B | **31일 중 24일, 같은 창(7~16분)에서 `memory_percent`(평소 60~75% → 80~96%) · `read_throughput` · 쓰기(1분 최대가 평소의 3~5배)가 함께 오른다.** 창은 11-10 ~ 12-08 은 13:48~14:17 KST, **12-09 부터는 16:19~16:20 KST 로 이동**. 주말 · prod 오픈 전(11-10)에도 있음. 7일은 창 없음 | **확인됨**(동시 증가만. 셋 사이 선후 · 인과는 미확정) |
| C | B 의 창에서 **앱 쿼리 · PG 내부 작업(checkpoint · autovacuum · WAL 보관 · Query Store)이 원인과 일치한다는 증거는 찾지 못했다** — 그 창에 해당 흔적이 없거나 평소와 같다. 단 서버 로그는 임계값 이상만 남고(1초 이상 쿼리 · 1초 이상 잠금 대기 · 1초 이상 자동 정리 · 10MB 이상 임시 파일, 접속 줄 끔) 12-07 13:30 KST 이후 4일치뿐이라, 임계값 아래의 많은 작은 작업이나 11월 창은 볼 수 없었다 | **관측 범위에서 근거 없음**(완전 배제 아님) |
| D | 메모리 증가의 주체는 미확정. 정황(주말 포함 · 업무 무관 · PG 로그에 흔적 없음 · 앱과 Azure 관리 계정이 같은 초에 느려짐)으로는 **PG 밖 Azure 관리 측 주기 작업일 가능성**이 있다. 우리가 본 원천(지표 · PG 로그 · pg_* 뷰 · 백업 목록 · 활동 로그)으로는 프로세스를 특정하지 못했다 | **가능성 · 확인 안 됨** — Azure 지원 문의가 유력한 다음 경로(유일한 경로라고 단정하지 않음) |
| E | 메모리 창에서 쓰기 · 읽기가 같이 오르는 것을 **메모리 압박 → OS 페이지 캐시 축출 · 더티 페이지 방출**로 설명하는 가설. 메모리 증가가 쓰기를 일으켰는지, 같은 원인이 둘 다 올렸는지, 쓰기가 먼저인지는 가르지 못했다 | **가설 · 인과 미확정**(정황: 읽기 IOPS 가 평소 0 → 창에서만 오름) |

한 줄: **31일 중 24일, 14시대(12/09 부터는 16시 20분대)에 메모리 · 읽기 · 쓰기가 7~16분 함께 오른다(확인됨). 원인과 셋 사이 인과는 미확정이다 — 관측한 로그(임계값 이상만 · 12-07 이후 수집분만) 안에서는 쿼리 · checkpoint · autovacuum · WAL 보관 · Query Store 가 원인과 일치한다는 증거를 못 찾았고, PG 밖 Azure 관리 측 작업일 가능성이 남는다. 하루 쓰기 최고점은 별개로 11시 반 백업이다(확인됨).**

## 1. 사용자가 본 「쓰기」는 어느 지표인가

- `write_iops` · `write_throughput` · `disk_iops_consumed_percentage` 의 5분 평균은 13~16시에 평소의 p95 근처에 머문다(예: 12-09 write_throughput 5분평균 최고 223 kB/s, 그날 나머지 p95 148 kB/s). 5분 평균만으로는 「급증」 모양이 두드러지지 않는다.
- **1분 최대값으로 보면** 메모리 창 안의 쓰기는 같은 날 나머지 시간 중앙값의 3~5배다(아래 §2 표 `창 write` vs `평소`). 사용자가 포털에서 1분 · 최대 집계로 13~15시를 확대했다면 이 상승을 「쓰기 급증」으로 봤을 가능성이 크다. 즉 **14시대 쓰기는 실제로 오른다**(원인 미확정). 다만 절대값(최대 210~375 kB/s)은 하루 1분 최대값 p99(약 320 kB/s) 수준이라 하루 중 가장 큰 쓰기는 아니다.
- **확인 안 됨**: 사용자가 실제로 본 차트(지표 이름 · 집계 · 시간대 표시). → §6 정할 것 1.

## 2. 일별 시각표 — 메모리 창(1분 · 최대 집계)

KST. UTC = KST − 9h(14:05 KST = 05:05 UTC). 「평소」 = 같은 날 창 밖 1분 write 최대의 중앙값.

| 날짜 KST | mem 평소 | 시작 | 최고(시각) | 끝 | 분 | 창 write 평균/최대 kB/s | 평소 write kB/s | 창 read 평균 kB/s |
|---|---|---|---|---|---|---|---|---|
| 11-10 화 | 59 | 13:48 | 91 (13:53) | 13:55 | 8 | 75/271 | 10 | 48 |
| 11-11 수 | 59 | 13:48 | 91 (13:52) | 13:54 | 7 | 43/279 | 6 | 32 |
| 11-12 목 | 60 | 14:10 | 96 (14:12) | 14:16 | 7 | 88/276 | 17 | 19 |
| 11-13 금 | 63 | 14:12 | 94 (14:14) | 14:19 | 8 | 77/297 | 18 | 21 |
| 11-14 토 | 60 | 13:59 | 93 (14:06) | 14:09 | 11 | 59/303 | 10 | 22 |
| 11-15 일 | 62 | 14:01 | 81 (14:08) | 14:08 | 8 | 49/251 | 15 | 5 |
| 11-16 월 | 63 | — | 급등 없음 | | | | | |
| 11-17 화 | 62 | 14:12 | 91 (14:15) | 14:18 | 7 | 55/251 | 19 | 40 |
| 11-18 수 | 60 | 14:02 | 92 (14:06) | 14:09 | 8 | 80/268 | 14 | 44 |
| 11-19 목 | 60 | 14:01 | 80 (14:09) | 14:11 | 11 | 62/275 | 23 | 10 |
| 11-20 금 | 63 | 14:01 | 81 (14:08) | 14:09 | 9 | 50/306 | 20 | 5 |
| 11-21 토 | 63 | 14:01 | 81 (14:07) | 14:09 | 9 | 71/264 | 13 | 15 |
| 11-22 일 | 63 | — | 급등 없음 | | | | | |
| 11-23 월 | 63 | 14:02 | 83 (14:09) | 14:10 | 9 | 78/287 | 24 | 16 |
| 11-24 화 | 64 | 14:16 | 93 (14:20) | 14:23 | 8 | 84/262 | 20 | 51 |
| 11-25 수 | 65 | 14:14 | 95 (14:16) | 14:22 | 9 | 98/242 | 32 | 29 |
| 11-26 목 | 66 | 14:14 | 95 (14:16) | 14:22 | 9 | 82/278 | 25 | 19 |
| 11-27 금 · 11-28 토 | 67 | — | 급등 없음 | | | | | |
| 11-29 일 | 66 | 14:04 | 83 (14:08) | 14:10 | 7 | 48/206 | 24 | 9 |
| 11-30 월 · 12-02 수 | 68~70 | — | 급등 없음 | | | | | |
| 12-01 화 | 69 | 14:16 | 96 (14:18) | 14:24 | 9 | 80/239 | 29 | 30 |
| 12-03 목 | 71 | 14:05 | 94 (14:08) | 14:14 | 10 | 92/318 | 32 | 40 |
| 12-04 금 | 73 | 14:02 | 96 (14:05) | 14:12 | 11 | 79/253 | 28 | 48 |
| 12-05 토 | 72 | 14:17 | 95 (14:21) | 14:27 | 11 | 103/285 | 34 | 49 |
| 12-06 일 | 71 | — | 급등 없음 | | | | | |
| 12-07 월 | 72 | 14:05 | 87 (14:08) | 14:10 | 6 | 122/295 | 37 | 27 |
| 12-08 화 | 73 | 14:05 | 94 (14:12) | 14:20 | 16 | 84/235 | 53 | 69 |
| **12-09 수** | 74 | **16:19** | 94 (16:23) | 16:33 | 15 | 101/210 | 104 | 56 |
| **12-10 목** | 75 | **16:20** | 90 (16:27) | 16:29 | 10 | 101/375 | 54 | 16 |

읽는 법

- 24/31일(14시대 22일 + 16시대 2일 · 매일 아님 — 11-16 · 11-22 · 11-27 · 11-28 · 11-30 · 12-02 · 12-06 의 7일은 창 없음. 처음 보고의 「23일」은 표를 잘못 센 것). 시작 시각은 13:48~14:17 KST(04:48~05:17 UTC) 사이에서 날마다 흔들리고, **12-09 부터 16:19~16:20 KST(07:19~07:20 UTC) 로 약 2시간 15분 옮겨 갔다.** 우리 쪽 배포 · 설정 변경과 맞는 이벤트는 찾지 못함(§3 C8).
- 창은 7~16분. 끝날 때 메모리가 한 번에 떨어진다(예: 12-04 14:12 88% → 14:13 64%). 점진 반환이 아니라 **무언가가 끝나며 한 번에 놓는 모양**.
- 쓰기 · 읽기는 창 안에서만 평소보다 오른다. 읽기 IOPS 는 평소 1분 최대 0(전부 캐시 적중)인데 창에서만 1~6.
- 1분 표본(12-04 KST): 14:01 mem 74 → 14:02 79 → 14:03 86 → 14:04 90 → **14:05 96** → 14:08 88 → 14:12 88 → **14:13 64**. 같은 구간 write 20~250 kB/s, read 1~257 kB/s, active_connections 28~37(14:06 은 0 = 지표 수집 빈칸).

## 3. 후보별 증거 / 반증

| 후보 | 이게 원인이면 보여야 할 것 | 본 것 | 판정 |
|---|---|---|---|
| C1 앱 쿼리 · 접속 증가 | 창에 느린 쿼리 · 임시 파일 · 접속 수 상승, 업무일만 | 주말(11-14 · 11-15 · 11-21 · 11-29 · 12-05)과 prod 오픈 전(11-10 · 11-11)에도 같은 모양. 앱 코드에 14시 정각 스케줄 없음(`grep CronTrigger|hour=` — `notifications.py:100` 자정 계산뿐). 접속 수는 창에서도 평소 ±5. 단 1초 미만 쿼리는 로그에 없어 「작은 쿼리 다수」는 볼 수 없었다 | **관측 범위에서 근거 없음**(완전 배제 아님 · 사용자 지시대로 깊게 파지 않음) |
| C2 checkpoint | 창에 checkpoint 가 몰리거나 buffers · distance 가 커짐 | 12-07~12-10 checkpoint 452회 중 449회 `time`(10분 주기) · 3회 `immediate force wait`(아래 C3). 시간대별 평균 buffers 1,730~2,340 · WAL distance 32~36 MB 로 **14시가 다른 시간과 같다** | **근거 없음**(로그 있는 12-07 이후 기준. 11월은 미관측) |
| C3 Azure 일일 전체 백업 | 쓰기 최고 시각 = 백업 시각, 같은 분에 강제 checkpoint | 백업 목록 `Full` 매일 **02:29~02:36 UTC = 11:29~11:36 KST**. 같은 분 로그 `checkpoint starting: immediate force wait`(12-08 02:30:58 · 12-09 02:32:43 · 12-10 02:34:00 UTC). 쓰기 1분 최대의 하루 최고 시각이 31일 중 26일 11시대(12-03~12-10 은 11:32~11:36) | **확인됨 — 단 11시 반의 쓰기 원인이고, 14시와는 무관**(백업 시각이 14시가 아님) |
| C4 WAL 보관(archive) | 창에 archive 실패 · 밀림 | `archive_mode=always` · `archive_timeout=300s`. pg_stat_archiver 실패 누계 5(11-04 이후) — 로그로 볼 수 있는 2건이 **12-08 05:12:34 UTC(14:12 KST) · 12-09 07:24:17 UTC(16:24 KST)**, 둘 다 메모리 창 **최고점 근처**. 나머지 날 창엔 실패 없음 | **창을 여는 원인이라는 근거 없음**: 실패 없는 날도 메모리는 오름. 최고점 근처에서만 실패한 것으로 보아 압박의 결과일 수 있다는 **추정**(인과 미확정) |
| C5 autovacuum / analyze | 창에 큰 테이블 vacuum | 4일 동안 autovacuum 4건 · 모두 작은 테이블. 12-09 07:24~07:27 UTC 3건은 창 **안**에서 시작 — 창을 연 것이 아님. 12-07 · 12-10 창엔 0건. 1초 미만 자동 정리는 로그에 없음 | **근거 없음**(임계값 아래는 미관측) |
| C6 Query Store(azure_sys) 플러시 · 보존 정리 | 15분 주기 기록 · 일 1회 정리 · azure_sys 쓰기 | `pg_qs.query_capture_mode=none` · `pgms_wait_sampling.query_capture_mode=none`(지금 꺼짐). azure_sys 전체 테이블 합계 수 MB, n_tup_del 0(query_store). `pgms_stats` 기록은 매시 58분 · 15분 주기 `entry_reset` — **14시만 특별하지 않음**. 조사 시점 설정 기준이며 11월 당시 capture 설정은 미확인 | **근거 없음** |
| C7 pg_cron | 05:00 UTC 등록 잡 | `cron.database_name=postgres` 지만 postgres DB 에 `cron.job` 테이블 없음 = 확장 미생성 → 잡 없음 | **배제**(등록 잡 자체가 없음) |
| C8 서버 재시작 · 설정 변경 · 활동 로그 | 창 시각의 Azure 작업 | `pg_postmaster_start_time` 2026-11-17 14:57 UTC(그 뒤 재시작 없음). 활동 로그(11-26 이후) 빈 목록. 12-07 05:10~07:17 UTC SIGHUP 은 우리 쪽 로그 설정 변경(그날 창 14:05 시작과 무관하게 이전 날들도 있음) | **근거 없음**(14시 → 16시 이동도 설명 못 함) |
| **C9 PG 밖 Azure 관리 측 주기 작업**(호스트 에이전트 · 패치 확인 · 텔레메트리 · 모니터링 수집 등 — 이름 모름) | PG 로그에 흔적 없음 · 주말 포함 매일 · 업무 무관 · 시작 시각이 무작위로 흔들림 · 메모리가 한 번에 반환 · 모든 세션이 동시에 느려짐 | 정황상 해당. 특히 **창 안에서 dev · prod 앱 계정과 Azure 관리 계정(`azuresu`)이 같은 초에 함께 느려짐**: 12-08 05:06:24~05:08:50 UTC(14:06~14:08 KST) · 12-09 07:20:35~07:22:56 UTC(16:20~16:22 KST) — 한 앱의 쿼리보다는 서버 전체 자원 압박에 가까운 모양(해석). 메모리 상승이 느려짐보다 1~2분 먼저 시작 | **가능성**(인과 미확정). 프로세스 이름 · 스케줄은 우리가 본 원천으로 특정 못 함 → Azure 지원 문의가 유력한 경로 |

정리: C7(pg_cron)만 등록 잡이 없어 배제. C3 은 11시 반 쓰기와 일치(14시 무관). C1 · C2 · C4 · C5 · C6 · C8 은 **관측 범위(임계값 이상 로그 · 12-07 이후 4일 · 조사 시점 설정)에서 원인과 일치하는 증거를 못 찾음**이지 완전 배제가 아니다. C9 는 가능성으로 남는다.

VM 쪽: VM 의 14:13 apt-daily · PackageKit 과는 **별도 자원**이라 원인으로 엮지 않았다. 시각이 비슷한 것은 기록만 한다(DB 서버 OS 의 스케줄은 우리가 볼 수 없음).

## 4. 평소 쓰기의 바닥(참고)

- `archive_timeout=300s` 라 5분마다 WAL 세그먼트(16 MB)를 강제로 넘긴다 → checkpoint 마다 WAL distance 가 시간대와 상관없이 약 32 MB(10분) 로 일정. 새벽에도 쓰기 5분평균 70~100 kB/s 가 깔리는 이유. 14시와는 무관.
- `checkpoint_timeout=600s` · `max_wal_size=2048MB` · `log_checkpoints=on` · `full_page_writes=on` · `wal_compression=pglz` · `shared_buffers≈320MB`.
- pg_stat_bgwriter(11-04 이후 누적): checkpoints_timed 5,209 · req 40. 누적값이라 특정 시각 원인 근거로는 안 씀.

## 5. 재조회 명령과 수치

공통(ID 는 하드코딩하지 않고 infra.json 에서 얻는다):

```sh
CFG=~/.config/day/infra.json
RG=$(jq -r .azure.resource_group $CFG)
PG=$(jq -r .db.host $CFG | cut -d. -f1)          # 서버 이름 = host 첫 마디
ID=$(az postgres flexible-server show -g "$RG" -n "$PG" --query id -o tsv)
WS=$(jq -r .log_analytics.prod_workspace_id $CFG)
```

**관문 1 — 메모리 창과 쓰기(1분 · 최대)**

```sh
az monitor metrics list --resource $ID \
  --metric memory_percent write_throughput read_throughput active_connections \
  --start-time 2026-12-04T04:55:00Z --end-time 2026-12-04T05:20:00Z \
  --interval PT1M --aggregation Maximum -o table
```
기대: 05:05 UTC(14:05 KST) memory 96, 05:13 UTC 64. 10일 넘게 받으면 BadRequest → 10일씩 나눠 받는다.

**관문 2 — 백업 시각 = 쓰기 최고 시각**

```sh
az postgres flexible-server backup list -g "$RG" -n "$PG" \
  --query "[].{type:backupType,t:completedTime}" -o tsv | tail -7
az monitor log-analytics query -w "$WS" --analytics-query \
  "PGSQLServerLogs | where TimeGenerated > ago(8d) | where Message has 'checkpoint starting' \
   | summarize n=count() by reason=extract('starting: (.*)$',1,Message)" -o table
```
결과(12-10): Full 매일 02:29~02:36 UTC · reason `time` 449 · `immediate force wait` 3(02:30~02:34 UTC).

**관문 3 — PG 로그 분류(SQL 본문 없이 건수만)**

```sh
az monitor log-analytics query -w "$WS" --analytics-query "PGSQLServerLogs | where TimeGenerated > ago(8d) \
 | extend k=case(Message has 'checkpoint starting','ckpt_start', Message has 'checkpoint complete','ckpt_complete', \
   Message has 'automatic vacuum','autovacuum', Message has 'automatic analyze','autoanalyze', Message has 'duration:','slow', \
   Message has 'temporary file','tempfile', Message has 'still waiting','lockwait', Message has 'deadlock','deadlock', \
   Message has 'archive','archive', 'other') | summarize n=count(), t0=min(TimeGenerated), t1=max(TimeGenerated) by k" -o table
```
결과(12-07 04:30 ~ 12-10 07:31 UTC): autoanalyze 1,151 · other 921 · ckpt_start/complete 452/452 · slow 357 · lockwait 120 · tempfile 10 · deadlock 6 · autovacuum 4 · archive 2.

**관문 4 — checkpoint 를 시간대별로(KST)**

```sh
az monitor log-analytics query -w "$WS" --analytics-query "PGSQLServerLogs | where TimeGenerated > ago(8d) \
 | where Message has 'checkpoint complete' | extend buf=toint(extract('wrote ([0-9]+) buffers',1,Message)), \
   dist=toint(extract('distance=([0-9]+) kB',1,Message)) | extend h=datetime_part('hour', TimeGenerated+9h) \
 | summarize n=count(), buf_avg=avg(buf), dist_avg_kB=avg(dist) by h | order by h asc" -o table
```
결과: 14시 buf_avg 2,045 · dist 32,769 kB — 12 · 13 · 15 · 16시(2,078~2,086 · 32,762~32,861)와 같음.

**DB 읽기(SELECT 만 · 터널 `ssh -N -o ExitOnForwardFailure=yes day-db &` → 끝나면 그 PID 만 kill)**

```sql
-- service=day
select name, setting, unit from pg_settings where name in ('archive_mode','archive_timeout','checkpoint_timeout','max_wal_size','log_checkpoints','pg_qs.query_capture_mode','pgms_wait_sampling.query_capture_mode');
select archived_count, last_archived_time, failed_count, last_failed_time from pg_stat_archiver;   -- 10508 · 12-10 07:29 · 5 · 12-09 07:24 UTC
select pg_postmaster_start_time();                                                                  -- 2026-11-17 14:57 UTC
-- service=day dbname=azure_sys
select schemaname, relname, n_tup_ins, n_tup_del, pg_size_pretty(pg_total_relation_size(relid)) from pg_stat_user_tables order by pg_total_relation_size(relid) desc limit 10;
```
※ 내가 `postgres` DB 에 `select ... from cron.job` 을 한 번 쳐서 서버 로그에 `ERROR: relation "cron.job" does not exist`(12-10 07:33:54 UTC · dayadmin) 한 줄이 남았다 — 조사 흔적이지 장애 아님.

권한: 지표 · 로그 · 백업 목록 · pg_* 뷰 · azure_sys 읽기 모두 성공. 실패 없음. 활동 로그는 빈 목록(권한 오류 아님).

## 6. 정할 것

1. **사용자가 본 차트 확인** — 지표 이름 · 집계(평균/최대) · 시간 단위. `write_*` 였다면 §2 창의 쓰기 증가(메모리 · 읽기와 동시 · 원인 미확정)와 같은 것인지 맞춰 볼지.
2. **Azure 지원 문의 여부** — 묻는다면 내용: 「day DB 서버에서 31일 중 24일, 04:48~05:17 UTC(12-09 부터 07:19~07:20 UTC) 7~16분간 memory_percent 가 +20~35%p 오르고 읽기 · 쓰기도 함께 오르며, 임계값 이상 PG 로그엔 맞는 흔적 없음. 그 시각 호스트에서 도는 관리 작업이 무엇이고, 12-09 에 시각이 바뀐 이유는?」. 우리가 본 원천으로는 더 좁히지 못했다.
3. **조치가 필요한 수준인지** — 창 안에서 메모리 96%까지, 그 시각에 앱 · Azure 관리 쿼리가 함께 느려지고(12-08 · 12-09) WAL 보관이 2회 실패했다. Burstable · 메모리 여유가 작은 것이 바탕이다. 사양 상향 · 유지보수 창 지정(customWindow Disabled) 등은 사용자 결정 — 이 조사에서는 효과를 검증하지 않았다.
4. 11시 반 백업 쓰기(C3)는 정상 동작으로 둘지 — 쓰기 최고점이지만 1분 최대 410~780 kB/s(12-03~12-10), IOPS 소비 최대 12% 로 한도와 거리가 멀다.

## 7. 확인 안 됨

- 메모리 증가의 주체와 메모리 ↔ 읽기 · 쓰기 사이 인과.
- C9 의 실제 프로세스 · 스케줄 · 12-09 시각 이동 이유(Azure 지원 문의가 유력).
- 서버 로그 임계값(1초 · 10MB) 아래의 쿼리 · 자동 정리 · 임시 파일.
- 12-07 이전 창의 PG 로그(수집 전) — 11월 창에 PG 내부 작업이 있었는지는 로그로 확인 불가. 지표 모양은 12월과 같음.
- pg_stat_archiver 실패 5건 중 3건(12-07 이전)의 시각.
- 메모리 압박 → 캐시 축출 → 읽기 · 쓰기 증가(E)는 OS 수준 지표가 없어 가설로 남음.
- WAL 보관 실패 2건이 메모리 압박의 결과인지(C4)는 추정.
