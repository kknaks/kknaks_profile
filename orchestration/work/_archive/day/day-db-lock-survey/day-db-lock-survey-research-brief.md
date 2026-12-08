# [researcher] DAY DB 잠금 · 데드락 · 반복 UPDATE · 스키마 오류 조사 (CENTURION_DAY #333)

너는 **day `researcher` 워커**다. 먼저 역할 문서를 읽어라 (이 워크트리엔 없다 — 절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/day-시술현황-피드백/orchestration/roles/day/researcher/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)

작업 워크트리(리포트 쓰는 곳): `/Users/kknaks/orca/workspaces/kknaks_profile/day-시술현황-피드백`
코드(읽기만): `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-db-lock-survey` — origin/dev `6536b08f` detached. **수정 · 커밋 금지.**

## 1. SSOT — 먼저 읽을 것

- 이슈: `gh issue view 333 -R MediSolveAIDev/CENTURION_DAY` (인프라 담당 관측 · 요청 체크리스트)
- 관측 방법: 코드 워크트리 `docs/development/observability.md` 「DB 서버 로그와 쿼리 통계」 · 「자주 쓰는 쿼리」 — 아래 도구 그대로
- 쓰기 원칙: `git -C /Users/kknaks/git/harness_works/mediness-mediness show origin/main:products/day/20-spec/spec-000-data-model.md` §2.2(쓰기 큐 · 순서 키 · advisory lock · 잠금 순서)

**기대는 개념**
- `/Users/kknaks/orca/workspaces/kknaks_profile/day-시술현황-피드백/para/areas/concept/back/external-write-queue.md` — 쓰기 큐 · 2xx 뒤 다시 읽기. 「잠금을 쥔 채 외부 호출」이 원칙과 맞는지 판단 기준

## 2. 배경

DB `pg-centurion-day-prod`(B1ms 2GB · dev · prod 함께)에서 12-04 14:05:26~58 KST dev · prod 쿼리가 동시에 statement timeout(30초). 코디 조사로는 서버 메모리 96% 순간 멈춤(앱 쿼리 · 잠금 원인 아님 — 잠금 안 쓰는 prod SELECT 도 멈춤 · 12-07 14시 급등 때도 1초 넘는 앱 쿼리 0). 인프라 담당이 12-07 서버 로그 · 쿼리 통계를 켰고 이슈 #333 에 앱 쪽 확인 셋을 요청했다. 코디가 로그에서 하나 더 봤다: **prod 에서 같은 advisory lock `[24764,2596242778,1875018041,1]` 을 1초 넘게 기다림이 12-07 오후에만 5번**(05:09 · 06:46 · 07:16 · 07:20 · 07:23 UTC). **이번 일은 조사만** — 고침은 결과를 보고 사용자가 정한다.

## 3. 질문(계약) — 리포트는 이 번호대로

**Q1 데드락(12-07 13:55:43 KST · prod)** — `UPDATE day_prod.visit SET consultation_info_note=$1, updated_at=now() WHERE id=$2` 가 `deadlock detected`.
- `consultation_info_note` 를 쓰는 경로 **전수**(grep · ORM 속성 대입 · core update · 동기화 스냅샷 반영 포함) → 표(파일:줄 · 트랜잭션 경계 · 같은 tx 에서 먼저 잡는 잠금 · 다른 행 갱신 순서).
- 코디 메모(검증할 것): `services/memo_writes.py` `check_consultation_memo` 의 UPDATE 는 새 세션 한 문장이라 **실패 쪽(상대가 쥔 것을 기다리며 자기도 무언가 쥔 쪽)이 될 수 없다** — 맞는지. `customer_visit_memos.py:150` 은 연결 없는 병원 길이라 prod 명동점과 무관한지.
- 실제 그 시각 앞뒤 로그(`PGSQLServerLogs` · `DayContainerLogs_CL` AppEnv prod · 13:54~13:57 KST)로 어떤 작업 · 요청이었는지 좁힌다. 짝 문장을 특정 못 하면 「후보 + 근거」.

**Q2 advisory lock 1초 대기** — `[24764,2596242778,1875018041,1]` 이 어느 잠금 이름인지 특정(코드의 `hashtextextended(name, 0)` 후보 이름을 DB 에서 `select hashtextextended('<이름>',0)` 으로 계산해 classid/objid(상위 · 하위 32비트)와 맞춰 본다 — 후보: 순서 키 `order_lock_name` · `day:ext-write:{병원}` · 방문 `board:` 등). 그 잠금을 쥔 트랜잭션 안에서 **KOS 같은 외부 HTTP 호출 · 1초 넘는 작업**이 있는지 경로 전수. 대기 시각들의 앱 로그로 누가 쥐고 있었는지.

**Q3 값이 같아도 반복되는 UPDATE** — `customer`(`sync_schedule_customers.write_customer_type`) · `visit` · `visit_occupied_resource` · `external_ref` 갱신 경로마다: 값이 같을 때도 쓰는지 · 매 회차 바뀌는 칸(관측 시각 · synced_at · updated_at 등)이 무엇이고 그 칸이 **어디서 읽히는지**(안 읽히면 안 써도 됨). `pg_stat_statements` 상위 UPDATE(calls · total) 와 `pg_stat_user_tables` n_tup_upd 현재값 기록(고친 뒤 비교 기준).

**Q4 스키마 불일치 오류** — 12-07 13:50:58 `column "title" does not exist`(위치 96) · 13:51:55 `invalid input value for enum task_status: "in_progress"`(위치 720), 각 같은 초 2건. 로그 접두사(14:17 이후 적용)가 없어 사용자 미상 — 같은 시각 `DayContainerLogs_CL`(dev · prod) · Sentry · GitHub 배포 기록 · 다른 브랜치(`git log --all` 에서 `title` · `in_progress` 를 쓰는 코드)로 출처(환경 · 브랜치 · 사람/작업) 특정.

**Q5 (참고) 12-04 · 12-07 14시 메모리** — 12-07 14:00~14:15 KST Query Store(`azure_sys` `query_store.qs_view`) · 대기 샘플링에서 그 시각 상위 쿼리 · 대기. 코디 결론(앱 쿼리 원인 아님)과 맞는지 · 다르면 근거.

## 4. 도구 · 접근(읽기만)

- Log Analytics: `az monitor log-analytics query -w "$(jq -r .log_analytics.prod_workspace_id ~/.config/day/infra.json)" --analytics-query "..."`(log-centurion-prod · `PGSQLServerLogs` · `DayContainerLogs_CL` · 시각 UTC). 열 이름 `first`/`last` 는 예약어라 쓰지 마라.
- DB: 터널 `ssh -N -o ExitOnForwardFailure=yes day-db &` → `psql service=day`(dayadmin · 읽기 SELECT 만). `azure_sys` · `postgres` DB 는 `PGPASSWORD="$(awk -F: '$4=="dayadmin"{print $5; exit}' ~/.pgpass)" psql "service=day dbname=azure_sys"`. **끝나면 터널 닫기**(`pkill -f 'ssh -N .*day-db'`).
- Sentry: `sentry issue list --org medisolveai --project day-backend` · `sentry event view <id> --org medisolveai --project day-backend`.
- 코드: 위 코드 워크트리 · `git -C /Users/kknaks/git/CENTURION_DAY log --all` (fetch 만 · checkout 금지).

## 5. allowed_paths

- `(read-only — 리포트 1개만 생성)` → `/Users/kknaks/orca/workspaces/kknaks_profile/day-시술현황-피드백/orchestration/work/day-db-lock-survey/research-1-report.md`

## 6. 단계

1. 이슈 · observability 문서 · 개념 노트 읽기.
2. Q1 ~ Q5 순서로 코드 전수 + 로그/DB 실측. 각 답에 근거(파일:줄 · 쿼리와 결과 요약 · 시각).
3. 리포트: 질문마다 「답 · 근거 · 확신(확인됨/추정)」 + 끝에 **「고칠 후보」 표**(무엇 · 어디 · 효과 · 위험)와 **「정할 것」**(사용자 결정 필요한 것). 결정은 하지 마라.

## 7. 범위 제약 — 하지 말 것

- 코드 · DB · 설정 변경 금지(DB 는 SELECT 만 · `pg_stat_*_reset` 금지 · ALTER · 확장 생성 금지). 이슈에 댓글 · PR 금지(코디가 한다).
- 비밀값 · 비밀번호 · 고객 실명 · 전화 · 메모 본문 출력 금지(로그 문장에 값이 섞이면 가린다). id 는 앞 8자만.
- 서버(VM) 컨테이너 · docker 조작 금지. ssh 는 `day-db` 터널만.

## 8. 검증

```
질문마다 답 + 근거(파일:줄 · git ref · 쿼리 결과). 확인 못 한 것은 「확인 안 됨」. 결정하지 않고 「정할 것」으로 모은다
```

## 9. 완료 보고 — **문구 변경 금지**

> **⚠ 핸들은 dispatch preamble 의 값을 믿어라.** 아래 명령에 박힌 코디handle 은 **브리프 작성 시점** 값이라 오래됐을 수 있다 — 세션이 재연결되면 핸들이 바뀐다(2026-07-28·29 두 번 겪음). preamble 의 코디네이터 핸들과 아래 값이 다르면 **preamble 이 맞다.** 두 곳에 다 보내지 말고 preamble 쪽으로만 보내라.


- **커밋·push·PR 하지 마라.** 워크트리에 변경만 남긴다. 검증·PR 은 코디네이터가 한다.
- 끝나면 **아래 두 명령을 모두** 실행한다. 하나만 하면 안 된다.

```bash
# (1) 인박스 적재 — 태스크 완료 처리·영구 기록. 코디네이터를 깨우지 않는다.
orca orchestration send \
  --to term_b54c6419-568c-4dd0-978d-7ba0c4ec0262 --from <네 워커handle> \
  --type worker_done \
  --task-id <이 태스크의 taskId — dispatch 로 받은 context 에 들어 있다> \
  --dispatch-id <이 태스크의 dispatchId — dispatch 로 받은 context 에 들어 있다> \
  --subject "researcher 완료: <한 줄>" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_b54c6419-568c-4dd0-978d-7ba0c4ec0262 \
  --text "[worker_done] researcher 완료 — <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_b54c6419-568c-4dd0-978d-7ba0c4ec0262 --text "[질문] researcher: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
