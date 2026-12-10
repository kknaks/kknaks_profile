# researcher 3차 — 12-10 prod · dev 동시 접속 불가 원인 (read-only)

- **원인(확정)**: caddy 컨테이너 메모리 한도 50m 에서 여유가 2MiB 남짓뿐이었다(실행 파일 48.5MB + Go 힙 ~12MiB). 그래서 커널이 caddy 자기 실행 파일 페이지를 계속 내쫓고, 다시 디스크에서 읽었다(file 페이지 스래싱). 디스크 읽기가 약 55MB/s 에서 평평해지자(상한에 닿은 모양) caddy 가 멈췄고, prod · dev 가 같이 막혔다.
- **계기(정황 · 확정 아님)**: 05:13 UTC 에 apt-daily · PackageKit 가 돌았고, 1분 뒤인 05:14 부터 디스크 읽기가 늘었다. 05:29 WALinuxAgent 로그 수집(약 13.5MB 압축) 직후 읽기가 55MB/s 평탄으로 올라갔다. 그 순간 caddy 의 익명 메모리 크기는 재시작 때문에 남아 있지 않아, 「무엇이 마지막 2MiB 를 넘겼나」는 확인하지 못했다.
- **확신도**: 원인 = 높음(memory.events max 증가 · caddy 가 읽기 1위 · 256m 로 올리자 바로 멈춤 · 05:34 부터 읽기 0). 계기 = 중간(시각만 겹친다). 디스크 상한 수치 = 낮음(디스크 읽기 권한 없음).

## 조사한 자료 (모두 읽기만)

- VM `ssh day-vm`: `/sys/fs/cgroup/.../memory.{current,max,peak,stat,events}` · `io.pressure` · `/proc/pressure/*` · `journalctl -k` · `journalctl`(05:00~05:45) · `sar`(sysstat `sa02`~`sa10`, 10분 간격) · `iostat` · `docker logs day-edge-caddy-1`(12-01~) · `docker inspect` · `/var/log/apt/history.log` · `ss -s`(caddy netns).
- Azure: `az monitor metrics list`(VM)는 **빈 값**이었다. 이 계정에는 VM · 디스크 Reader 권한이 없다(`disks/read` AuthorizationFailed). 대신 Log Analytics `log-centurion-prod` 의 `Perf`(VM 에이전트 1분 표본, **12-03 05:49 부터만 남음**)로 `Disk Read Bytes/sec` · `% Used Memory` 를 봤다.
- 실패 1건: 원격 `docker events --since …` 는 아무것도 내지 않고 오래 걸렸다(결과 없음).
- 중간에 `ssh day-vm` 접속이 두 번 일시 타임아웃 됐다(05:39 · 05:41 UTC 무렵). 바로 재시도해서 붙었고, 그때 prod · dev 는 정상 응답(303)이었다.

## 시각표 (UTC · KST = +9)

| 시각 | 무엇 | 출처 |
|---|---|---|
| 04:15:03 | dev-worker 컨테이너 안 taskiq 가 메모리 한도로 OOM kill(256m) | `journalctl -k` |
| 05:04:49 | caddy ACME 갱신 정보 조회(6시간 주기 · 평소와 같음) | caddy 로그 |
| 05:13:00 | apt-daily · apt-news · esm-cache · PackageKit 시작 | journald |
| 05:14 | 디스크 읽기 24.3MB/s(1분 표본) — 이 뒤로 계속 0 이 아님 | Perf |
| 05:10~05:20 | sar: 읽기 평균 7.6MB/s · pgscank 491/s(전역 회수) · 버퍼 88→42MB · 캐시 691→549MB · 커밋 7.8GB 최고치 | sar -B · -r |
| 05:16 · 05:17 | 9.2 · 28.0MB/s | Perf |
| 05:18:07 | PackageKit 종료 | journald |
| 05:19:02 | caddy 첫 오류: `dial tcp <prod-api>:8000: i/o timeout` | caddy 로그 |
| 05:19~05:27 | 읽기 4~16MB/s 오르내림 | Perf |
| 05:28:36 | caddy: `lookup day-dev-api: i/o timeout`(도커 내부 DNS 응답 못 받음) | caddy 로그 |
| 05:28 | 23.2MB/s | Perf |
| 05:29:05~05:30:20 | WALinuxAgent 로그 수집(약 13.5MB 압축 업로드) | journald |
| 05:29~05:33 | **57.2 · 53.5 · 54.6 · 55.3 · 55.4MB/s — 평평하게 붙음** | Perf |
| 05:20~05:30 / 05:30~05:40 | sar: iowait 13% → 29.4% → 24.3% · `await` 32 → 51ms · 대기열 5 → 13.7 | sar -u · -d |
| 05:32:35 | caddy 재시작(`GOMEMLIMIT` 47,185,920 = 50m 의 90% 로 다시 잡힘) | caddy 로그 |
| 05:34~ | 읽기 0.0~0.4MB/s 로 돌아옴 | Perf |

- 전체 `% Used Memory` 는 05:08~05:40 내내 63.4~63.9% 로 거의 그대로였다. 「VM 전체 메모리가 바닥나서」가 아니라 **caddy cgroup 하나 안의 한도** 문제다.
- 지금(05:38) caddy: 한도 256m · current 51M(anon 13M · file 40M · file_mapped 14.7M) · 연결 estab 22 · `memory.events max 104`. 104 는 재시작 직후 `docker update` 전 몇십 초 동안 쌓인 수로 보인다.

## 물음 1 — 왜 오늘 그 시각에 터졌나

| 후보 | 판단 | 근거 |
|---|---|---|
| **바탕: caddy 50m 한도 여유 부족** | **확정** | 실행 파일 48,521,378B. 재시작 직후 anon 12~13MiB + file 36~40MiB 로 이미 한도에 붙음. `memory.events max` 가 초당 증가(코디 관측). 256m 로 올리자 멈추고 읽기 0. |
| ① 디스크 처리량 상한 | **정황 있음 · 수치 미확인** | 05:29~05:33 읽기가 53~57MB/s 에서 평평. Premium_LRS 이고 파일시스템이 61G 라 64GiB(P6, 기준 처리량 50MiB/s ≈ 52MB/s)로 **추정**된다. 버스트 크레딧 · VM 상한은 `disks/read` 권한이 없어 확인 안 됨. |
| ① CPU 크레딧 소진(B2s) | **근거 없음** | sar `%user` ~10% · `%steal` 0 · idle 58~85%. 크레딧 지표는 VM 지표 권한이 없어 직접 확인 안 됨. |
| ② 같은 VM 다른 프로세스의 디스크 · 메모리 사용 | **계기 후보 1순위(시각 일치)** | 05:13 apt-daily + PackageKit → 05:14 읽기 시작, 전역 회수(pgscank 491/s)와 캐시 140MB 감소. 05:29 WALinuxAgent 로그 수집 → 05:29 평탄 시작. DB 는 VM 밖(Azure PG Flexible)이라 없음. 배포 · 이미지 정리 · 백업 흔적 없음(journald 05:00~05:45 · docker 로그). |
| ③ caddy 쪽 변화 | **없음 확인 / 일부 미확인** | 인증서: 05:04 ARI 조회는 6시간 주기 평소 동작이고 갱신 아님. 설정 · 이미지 변경 없음(12-01 01:34 기동 뒤 첫 재시작이 오늘 05:32). 요청량 평소 수준(코디 관측). SSE 끊김 경고(`aborting with incomplete response`)는 12-10 282건으로 12-08 424 · 12-09 501 보다 적음. HTTP/3 사용 여부는 안 봤음. |
| ④ 그 밖: 스래싱이 스스로 이어짐 | **추정** | 과거 apt 때는 1~2분 튀고 끝났다(물음 2). 오늘은 05:14 부터 20분 이어지다 커졌다. 한도 안 여유가 바닥이면, 한 번 밀려난 페이지를 다시 읽는 동안 또 밀려나서 스스로 이어질 수 있다. 오늘만 이어진 이유(그 순간 anon 이 몇 MiB 늘었나 등)는 재시작으로 증거가 사라져 **확인 안 됨**. |

정리: **「한 달째 50m」가 오늘 터진 직접 이유는 확인하지 못했다.** 확인된 것은 (가) 여유가 거의 0 인 한도와 (나) 그 시각 VM 에서 같이 돈 apt · PackageKit · 로그 수집, (다) 디스크 상한으로 보이는 55MB/s 평탄까지다.

## 물음 2 — 그 전에도 같은 스래싱이 있었나

| 날짜 · 시각(UTC) | 읽기 최고(1분 표본) | 같은 시각 일 | 오류 |
|---|---|---|---|
| 12-03 06:53 | 13.0MB/s | apt-daily-upgrade(메모리 최고 453M) | 06:51~06:52 dev DNS · 연결 거부 6건(배포 겹침) |
| 12-04 06:07 · 06:17 | 30.7 · 11.7 | apt-daily-upgrade(416.6M) · apt-daily | 06:26 연결 거부 31건(배포) |
| 12-05 08:32 | 10.9 | apt-daily | 없음 |
| 12-07 00:07 | 7.9 | 미확인 | 없음 |
| 12-07 06:27~06:28 | 9.2 · 16.6 | apt-daily | 없음 |
| 12-08 07:05~07:06 | 13.4 · 22.4 | apt-daily + 배포(07:04 이미지 pull) | 07:04 연결 거부 41건(배포) |
| 12-08 10:35 · 11:15 · 12:45 | 12.1 · 5.0 · 7.4 | 미확인(배포 시각대) | 10·11·12시 연결 거부(배포) |
| 12-09 00:33 · 00:48 | 18.8 · 6.0 | apt-daily(00:32) | 없음 |
| 12-09 06:10(sar 10분 평균 2.2MB/s · iowait 6.2%) | — | apt-daily-upgrade(558.6M) · libc6 등 업그레이드 | 없음 |
| **12-10 05:14~05:33** | **57.2 · 20분 이어짐** | apt-daily · 로그 수집 | **i/o timeout 2 · 응답 없음** |

- 과거에도 apt 가 돌 때마다 **1~2분짜리 작은 읽기 튐**이 매일 있었다. 다만 caddy 의 것인지는 가를 수 없다(apt 자신의 읽기일 수도 있다. cgroup io.stat 은 재시작으로 지워졌고, Perf 는 VM 전체 값이다).
- caddy 오류는 12-01 이후 모두 배포 때의 `connection refused` 이거나 도커 DNS `server misbehaving` 였다. **`i/o timeout` 은 오늘이 처음이다.**
- 커널 로그에 hung task · 「blocked for more than」은 없다.
- Perf 는 12-03 05:49 부터만 남아 있다. 그 전(11-09 한도 적용 ~ 12-02)은 sar(`sar01`~`sar09` 는 텍스트 · 미열람)로만 볼 수 있다. **확인 안 됨.**

## 물음 3 — 같은 위험이 있는 다른 컨테이너

| 컨테이너 | 한도 | 지금 | 최고(peak) | events max · oom_kill | 판단 |
|---|---|---|---|---|---|
| day-edge-caddy-1 | 256m(임시 · compose 는 아직 **50m**) | 51M | 54.9M | 104 · 0 | `docker compose up` 을 다시 하면 50m 로 돌아간다 |
| **day-dev-worker-1** | 256m | **244M** | **268.5M(한도 끝)** | **175 · 2** | **같은 위험 + 실제 OOM.** 12-09 23:15 · 12-10 04:15 taskiq OOM kill. anon 236M 이라 file 여유 ~12MiB |
| **day-dev-api-1** | 384m | 282M | **402.7M(= 한도)** | 2 · 0 | 한도에 닿은 적 있음 |
| day-dev-scheduler-1 | 192m | 154M | 162M | 0 | 여유 ~38MiB |
| day-dev-listener-1 | 256m | 166M | 176M | 0 | |
| day-prod-worker-1 | 384m | 271M | 286M | 0 | |
| day-prod-api-1 | 768m | 245M | 425M | 0 | |
| day-prod-scheduler/listener | 384m | 153M / 174M | 162M / 185M | 0 | |
| redis(prod 256m · dev 128m) | | 35M / 33M | 80M / 73M | 0 | 메모리는 여유. 다만 `io.pressure` 누적이 가장 크다(dev 640초 · prod 113초 — AOF `everysec` 쓰기로 추정) |

- 과거 OOM kill(전부 `CONSTRAINT_MEMCG` · 컨테이너 한도): 12-04 04:16 uvicorn(anon 222MB) · 12-04 15:26 · 12-07 21:48 · 12-08 17:44 taskiq(anon ~226MB). 지금은 없는 옛 컨테이너 id 라 dev/prod 어느 쪽인지 **확인 안 됨**. anon ~226MB 에서 죽은 걸 보면 256m 한도 컨테이너(지금의 dev-worker 와 같은 한도)로 **추정**된다.
- 한도 합 ≈ 3.8GB, VM 메모리 3.9GB, 스왑 0. 한도가 겹쳐 차는 경우의 여유는 없다(지금 실제 사용은 63%).
- 실행 파일이 한도 대부분을 차지하는 경우는 caddy 하나다. 파이썬 컨테이너는 anon 이 커서 「anon + 필요한 file > 한도」 쪽으로 같은 스래싱이 날 수 있다. dev-worker 가 그 직전이다.

## 물음 4 — 다시 안 나게 하려면 무엇을 보면 되나 (후보만)

- 컨테이너마다 `memory.events` 의 `max` · `oom_kill` 증가율. 오늘 caddy 는 초당 몇 번이었다. 0 이 아니면 경보 후보.
- 컨테이너마다 `memory.current / memory.max` 비율(예: 90% 넘음)과 `memory.peak`.
- cgroup `memory.pressure` · `io.pressure`(some avg10), VM `/proc/pressure/io`. 오늘 94 까지 올랐다.
- VM 디스크 읽기 MB/s(Perf `Disk Read Bytes/sec` 가 이미 Log Analytics 에 1분 단위로 들어온다). 「5MB/s 이상이 N분 이어짐」 같은 규칙이 후보다.
- Azure 디스크 지표: `OS Disk Bandwidth Consumed Percentage` · `OS Disk Used Burst BPS Credits Percentage` · `CPU Credits Remaining`. 볼 권한(VM · 디스크 Reader)이 먼저 필요하다.
- caddy 로그 `dial … i/o timeout` · `lookup … i/o timeout` 건수. 오늘 처음 나온 종류다.
- 바깥에서 하는 응답 시간 확인(prod · dev 각각). 오늘은 8분 동안 아무도 몰랐다.
- 정기 작업 시각: apt-daily · apt-daily-upgrade(메모리 최고 450~560M) · WALinuxAgent 로그 수집이 업무 시간에 돈다(오늘 05:13 UTC = 14:13 KST).

## 정할 것

1. **caddy 한도 값과 반영 방법**. 지금 256m 는 `docker update` 로만 들어가 있고 `deploy/compose.edge.yaml:26` 은 50m 다. edge 를 다시 올리면 50m 로 돌아간다. 메모리 프로젝트(`project_day_caddy_mem_limit`)의 「compose PR 필요」와 같은 건이다.
2. **dev-worker 256m** 를 그대로 둘지. 지금 244M/256M 이고 OOM kill 2건(12-09 23:15 · 12-10 04:15)이 있었다. dev-api 384m 도 한도에 닿은 적이 있다.
3. **apt 자동 작업 · 무인 업그레이드 시각**(업무 시간 14시대 KST)을 그대로 둘지.
4. **경보**(물음 4 후보 중 무엇을, 어디에 — Log Analytics 경보 규칙 · 외부 응답 확인 · VM 안 스크립트).
5. **Azure 지표 권한**: 디스크 상한 · 버스트 크레딧 · CPU 크레딧을 확인하려면 VM · 디스크 Reader 가 필요하다. 받을지, 받으면 누가 볼지.
6. OS 디스크 등급(P6 로 추정 · 기준 50MiB/s). 바꿀지는 1 을 정한 뒤에 다시 볼지.
7. 11-09 ~ 12-02 구간 과거 흔적을 더 볼지(`sar01`~`sar09` 텍스트 열람 — 읽기만으로 가능).
