# [fix] 매일 14시대 PostgreSQL 비쿼리 디스크 쓰기 증가 원인 조사

너는 DAY fix 조사 워커다. 앞 대화 맥락이 없으므로 아래를 먼저 읽는다.
- /Users/kknaks/orca/workspaces/kknaks_profile/day-bug-fix/orchestration/roles/day/fix/role.md 및 rules.md, skills.md, tools.md, workflow.md
- /Users/kknaks/orca/workspaces/CENTURION_DAY/day-bug-fix/AGENTS.md
- /Users/kknaks/orca/workspaces/CENTURION_DAY/day-bug-fix/docs/development/observability.md

작업 워크트리: /Users/kknaks/orca/workspaces/kknaks_profile/day-bug-fix. 다른 워커와 공유한다. 산출물 1개 외에는 수정하지 않는다.

## 1. SSOT
- /Users/kknaks/orca/workspaces/kknaks_profile/day-bug-fix/orchestration/work/day-bug-fix/research-3-caddy-incident.md — VM 사고 조사. DB 쓰기 원인의 증거로 오용하지 말 것.
- 접속 값은 ~/.config/day/infra.json, SSH day-vm 및 day-db, psql service=day. 비밀값 출력 금지.
- 본문 끝 §9는 레거시 템플릿이다. 실제 런타임 dispatch preamble의 정확한 worker_done/ask 명령·outcome·ID가 우선하며, 완료 시 그 명령을 실행한다.

## 2. 배경 / 사용자 질문
사용자: Azure PG 서버에서 매일 14시대에 디스크 쓰기가 급증한다. VM의 14:13 apt-daily·PackageKit 작업은 이해했으며, 별도 DB 서버에서 같은 시간에 쓰기가 증가하는 이유를 묻는다.
사용자는 명확히 "쿼리가 아니라고" 지시했다. 앱 쿼리 조사로 되돌리지 말고 PG 내부 및 Azure 관리 작업을 중심으로 실제 원인을 규명하라. 사용자가 말한 쓰기가 어떤 지표인지 데이터에서 확인한다. 원인 모르면 확인 안 됨으로 남기되 후보를 검증/반증한다.

코디가 읽기 확인한 현재 설정: PG Flexible Server, Burstable, Premium_LRS P4 32GB, 설정 IOPS 120, 자동 증가 Enabled, 백업 보존 35일, geoRedundantBackup Enabled, customWindow Disabled. 이것만으로 백업 원인이라고 단정 금지.
과거 문서에 12/04 14시 메모리 96%, 12/07 14시 급등 당시 느린 쿼리/임시파일/잠금 근거 없고 원인 불명이라고 남아 있다.

## 3. 계약
조사만. 운영 상태/설정 변경 없음. 다른 워커 발주 금지.

## 4. 먼저 볼 것
Azure DB 지표 write_iops / write_throughput / read_iops / read_throughput / iops / disk_queue_depth / disk_iops_consumed_percentage / cpu_percent / memory_percent / txlogs_storage_used / backup_storage_used, PGSQLServerLogs, 필요 시 PostgreSQL 통계. 14시 KST = 05시 UTC.

## 5. allowed_paths
리포트 /Users/kknaks/orca/workspaces/kknaks_profile/day-bug-fix/orchestration/work/day-bug-fix/research-4-pg-daily-writes.md 단 1개. 다른 레포/문서/코드/설정 수정 금지.

## 6. 조사
1. 최근 7일 가능한 범위에서 13~16시 KST 쓰기 급증의 시작/종료/최고와 평소 기준을 비교. 매일 같은 시각인지, 어떤 지표가 증가하는지 확인.
2. PG 서버 로그에서 checkpoint 시작·완료와 원인(time/wal/force 등), restartpoint, autovacuum/analyze, WAL 보관, 백업 관련 흔적을 분류해 같은 시각에 맞춘다. SQL 문자열/고객 값은 출력하지 말고 분류와 건수만.
3. Azure 기본 백업 이력/시간이 읽기 권한으로 조회 가능하면 조사. 일별 백업 시각과 쓰기 급등이 일치하는가. 스냅샷이니까 write spike라는 단정 금지. checkpoint와 연결되는지 증거 확인.
4. 내부 관리 DB azure_sys, Query Store 플러시/보존 정리 등도 검증 가능한 경우 후보로 확인. 실제 스키마/버전부터 조회 후 SQL. pg_stat_bgwriter/pg_stat_checkpointer/pg_stat_io/pg_stat_wal 등은 버전·뷰 존재 먼저 확인. 누적 통계로 특정 시간 원인 확정 금지.
5. 터널 필요하면 기존 터널 소유 확인. 자신이 연 PID만 닫고 다른 세션의 터널을 pkill하지 말 것. 앱/VM과 DB는 별도 자원임을 유지. VM 패키지 점검을 DB 쓰기의 직접 원인으로 엮지 말 것.
6. 결과는 원인(확인됨/추정/미확인) → 일별 시각표(KST와 UTC) → 후보별 증거/반증 → 정확한 재조회 명령과 수치 → 정할 것. 원인 미확정이면 남은 증거가 정확히 무엇인지, Azure 지원만 확인 가능한지도 구분.

## 7. 하지 말 것
DB SELECT 외 작업, 설정 변경, checkpoint/vacuum 강제 실행, 통계 reset, 서버/컨테이너 재시작, 코드 수정, 커밋/push/PR/외부 메시지. 비밀값 및 고객 정보 노출 금지. 무거운 테이블 스캔 금지.

## 8. 검증
원인 한 줄(확인됨/추정) + 타임라인(KST) + 근거(로그 쿼리 · 결과 요약 · 파일:줄). 같은 시각 dev · prod · DB 를 함께 봤는지. 확인 못 한 것은 「확인 안 됨」 · 결정은 「정할 것」
관문인 지표 조회 또는 로그 집계 1개의 재현 명령을 리포트에 반드시 남길 것. 권한 실패는 정확히 기록하고 다른 읽기 경로로 진행. 10분 안에 주요 근거 및 조사 상태 중간 보고. 보고는 preamble 채널을 사용.

## 9. 완료 보고 — **문구 변경 금지**

> **⚠ 핸들은 dispatch preamble 의 값을 믿어라.** 아래 명령에 박힌 코디handle 은 **브리프 작성 시점** 값이라 오래됐을 수 있다 — 세션이 재연결되면 핸들이 바뀐다(2026-07-28·29 두 번 겪음). preamble 의 코디네이터 핸들과 아래 값이 다르면 **preamble 이 맞다.** 두 곳에 다 보내지 말고 preamble 쪽으로만 보내라.


- **커밋·push·PR 하지 마라.** 워크트리에 변경만 남긴다. 검증·PR 은 코디네이터가 한다.
- 끝나면 **아래 두 명령을 모두** 실행한다. 하나만 하면 안 된다.

```bash
# (1) 인박스 적재 — 태스크 완료 처리·영구 기록. 코디네이터를 깨우지 않는다.
orca orchestration send \
  --to term_32c812b2-a039-4498-b770-fed18e4de5c1 --from term_2634ae1d-ad53-4918-a2da-13b6ea7438a4 \
  --type worker_done \
  --task-id <이 태스크의 taskId — dispatch 로 받은 context 에 들어 있다> \
  --dispatch-id <이 태스크의 dispatchId — dispatch 로 받은 context 에 들어 있다> \
  --subject "fix 완료: <한 줄>" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_32c812b2-a039-4498-b770-fed18e4de5c1 \
  --text "[worker_done] fix 완료 — <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_32c812b2-a039-4498-b770-fed18e4de5c1 --text "[질문] fix: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
