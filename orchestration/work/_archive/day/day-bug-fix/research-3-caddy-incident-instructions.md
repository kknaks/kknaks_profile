# [researcher] 3차 — 12-10 prod · dev 동시 접속 불가 원인 조사 (read-only)

같은 터미널이면 앞 맥락 그대로(브리프 `day-bug-fix-research-brief.md` 규칙 그대로 — 읽기만 · 리포트 1개).

## 사실(코디가 본 것 — 출발점 · 다시 확인해라)
- 2026-12-10 약 14:25 ~ 14:32 KST(05:25 ~ 05:32 UTC) day.medisolveai.com · day-dev.medisolveai.com 둘 다 응답 없음(VM 안 127.0.0.1 로도 8초 타임아웃). 컨테이너는 다 Up.
- VM(`ssh day-vm` · B2s) iowait 94% · `/proc/pressure/io` some avg10 94 · 가장 많이 읽는 프로세스 = `caddy`(초당 ~93MB) · `jbd2/sda1` D 상태.
- `day-edge-caddy-1` `mem_limit 50m`(`deploy/compose.edge.yaml:26` · 11-09 부터) · 바이너리 `/usr/bin/caddy` 48.5MB · 재시작 뒤 anon 12MiB · file ~36MiB · `memory.events max` 가 초당 몇 번씩 증가.
- 조치: 14:32 caddy 재시작 → `docker update --memory 256m` → max 이벤트 멈춤 · 51MiB.
- 장애 시각 api 요청량 dev · prod 각 ~24/분(평소 수준 · 급증 없음).

## 물음
1. **왜 오늘 그 시각에 터졌나**(한도는 한 달째 50m). 후보: ① VM · 디스크 속도 제한(Azure B2s CPU 크레딧 · 디스크 IOPS/처리량 버스트 소진) ② 같은 VM 다른 프로세스의 디스크 사용(로그 · DB 없음? · docker 이미지 정리 · 백업 · 배포) ③ caddy 쪽 변화(인증서 갱신 · HTTP/3 · 요청 패턴) ④ 그 밖. 각 후보에 근거(로그 시각 · 지표) 또는 「확인 안 됨」.
2. 그 전에도 같은 스래싱이 있었나(작게라도) — 남은 흔적(커널 로그 · journald · docker 이벤트 · caddy 로그 · Azure 지표)으로.
3. 같은 VM 의 다른 컨테이너 한도 중 같은 위험(바이너리 · 런타임 파일 > 한도 여유)이 있는 것.
4. 다시 안 나게 하려면 무엇을 보면 되나(지표 · 경보 후보) — 결정하지 말고 후보만.

## 방법 · 금지
- VM: `ssh day-vm` 읽기 명령만(`journalctl` · `dmesg` · `docker logs` · `docker inspect` · `/proc` · `/sys/fs/cgroup`). **재시작 · update · 설정 변경 · 파일 쓰기 금지.**
- Azure 지표: `az` CLI 가 로그인돼 있으면 `az monitor metrics list`(VM · OS 디스크: CPU Credits Remaining · OS Disk Bandwidth/IOPS Consumed Percentage · Disk Read Bytes) 05:00 ~ 05:40 UTC 와 지난 며칠 비교. 안 되면 「확인 안 됨 — az 로그인 필요」.
- 비밀값 · 키 리포트 금지.

## 보고
`research-3-caddy-incident.md`(같은 폴더) — 머리 3줄 요약(원인 · 계기 · 확신도) · 물음별 답 + 근거 · 「정할 것」. 끝나면:
`orca terminal send --terminal term_0f3645f9-2804-4417-a607-85a8ac1f3139 --text "[worker_done] researcher 3차 완료 — <한 줄>" --enter`
