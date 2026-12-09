# [backend] KOS 일정 소켓 리스너 — Delivery #343 P1~P5 (DAY-SPEC-012)

너는 **day `backend` 워커**다. **너는 앞 맥락이 하나도 없다** — 이 브리프와 아래 문서가 전부다. 먼저 역할 문서를 읽어라 (절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/코스소켓/orchestration/roles/day/backend/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)
- 코드 레포 루트 `AGENTS.md`

작업 워크트리: `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-kos-socket` (브랜치 `kknaksss/day-kos-socket` · base `origin/dev` `d855df18` — 이전 판 변경 없음, 깨끗함)
최종 PR 대상 `dev` (PR 은 코디네이터가 올린다)

## 1. SSOT — 먼저 읽을 것

- **Delivery(작업 계약)**: https://github.com/MediSolveAIDev/CENTURION_DAY/issues/343 — `gh issue view 343 --repo MediSolveAIDev/CENTURION_DAY` · 「바뀌는 것」 · 완료 조건 A1~A9 · 실행 단계 P1~P5 · 「검토할 부분」의 WORK 결정 ①~⑦ · 하지 않는 것. **여기 없는 건 발명하지 마라.**
- **SPEC**: `/Users/kknaks/orca/workspaces/mediness-mediness/day-kos-socket-spec/products/day/20-spec/spec-012-kos-schedule-socket.md` (R1~R10 · 케이스 매트릭스 · 상태) + 같은 폴더 `spec-000-data-model.md` 개정 ⑬
- **조사 리포트(코드 자리 · 파일:줄)**: `/Users/kknaks/orca/workspaces/kknaks_profile/코스소켓/orchestration/work/day-kos-socket/research-socket-report.md` — B6~B12
- **소켓 실측**: `/Users/kknaks/Library/Application Support/orca/claude-profiles/8654c561-bb3a-4c99-b3d7-e2d0da011a78/home/projects/-Users-kknaks-git-toy-pr2-kknaks-profile/memory/reference_kos_schedule_socket.md` — 프로토콜(EIO=4 · `0{…}` · `40{"token"}` · `40{"sid"}` · `42["updated",{schedule,version}]` · `42["ticketUpdated",{visitorId,ticketBundles}]` · ping `2`/pong `3` · 거절 `44{"message"}`) · 토큰 경로

**기대는 개념** — 해당 없음.

## 2. 배경

DAY 는 10초마다 병원별로 KOS 오늘 일정 전체를 폴링한다. 사용자 결정: KOS 일정 소켓을 **신호로만** 써서 이벤트가 오면 그 병원의 **기존 일정 회차(`sync_schedules_hospital`)를 즉시 발행**하고, 안전망 폴링은 소켓이 붙어 있으면 60초 / 끊기면 10초. payload 는 반영하지 않는다(`ticketUpdated` 의 `visitorId` 를 대기 고객 집합에 넣는 것만 예외 — 「누가 바뀌었나」 신호).

## 3. 계약

Delivery #343 이 계약이다. 요점:
- R1/R2 병원마다 소켓 1개 · 매 연결 `issue-schedule-socket-token` 새 발급 · 시스템 계정 토큰은 **기존 공유 경로(`bootstrap/kos_tokens.py` `shared_adapter_for` · `KosClient.internal_token`)** 재사용 — 자체 sign-in 금지(5기기 자리 공유)
- R3/R4 `updated` · `ticketUpdated` → 1초 묶음(첫 이벤트 + 1초 끝) → `sync_schedules_hospital` 발행 · 잠금으로 건너뜀 = 「한 번 더」(주체 worker — `emr_sync.py:534-555` `_run_outbox_passes` 선례)
- R5 「붙어 있음」 Redis 키 TTL 30초 · 10초 갱신 · `sync_schedules`(tasks/emr.py:255)가 붙어 있는 병원은 마지막 안전망 발행 60초 안이면 건너뜀
- R6 백오프 1→30초 · 붙으면 1초 초기화 · 붙으면(처음 포함) 회차 1번 · `44` = 새 토큰
- R7 `syncable_hospital_ids` 60초 다시 읽기 · 새 병원 연결 · 빠진 병원 닫음 · 접속값 바뀐 병원 재연결
- R8 `KosEndpoints` 에 `KOS_SCHEDULE_SOCKET_BASE` · 비면 연결 안 함
- R9 구조화 로그 — 연결 · 끊김(이유) · 토큰 실패(상태 코드) · 재연결 대기 · 목록 변화 · 병원별 주기 요약(이벤트 · 발행 · KOS 호출 · 끊김) · **payload 값 · 토큰 · 고객 정보 로그 금지**
- R10 진입점 `backend/runtime/listener.py`(`python -m runtime.listener` · `day.public` 에서 `run_listener` 하나 내보냄 — `runtime.backfill` 선례) · compose dev/prod/로컬 `listener` 서비스(`mem_limit ${DAY_MEM_LISTENER:?…}` dev 192m · prod 384m) · vm-deploy 「돌고 있나」 목록
- 내부 요청 헤더(UA · Origin · kos-client-uri)는 기존 클라이언트와 같게.

## 4. 먼저 읽을 핵심 파일

- Delivery 「수정 후보」 목록 전부 + 조사 리포트 B 절의 파일:줄
- `backend/day/emr/kos/client.py` · `backend/day/bootstrap/kos_tokens.py` · `backend/day/tasks/emr.py` · `backend/day/services/emr_sync.py` · `backend/day/services/emr_sale_sync.py` · `backend/day/services/crm_connections.py` · `backend/runtime/` · `deploy/compose.yaml` · `deploy/compose.local.yaml` · `scripts/deploy/vm-deploy.sh` · `backend/tests/architecture/test_import_boundaries.py`

## 5. allowed_paths — 이 밖은 건드리지 마라

- `backend/` (frontend 몫 — `backend/day/routers/`(api 제외) · `templates/` · `static/` · `styles/` — 제외)
- `deploy/` · `scripts/deploy/` (이 작업이 지정함)
- `pyproject.toml` · `uv.lock` — **의존성 추가는 하지 않는다**(websockets 이미 있음 — 없으면 멈추고 [질문])
- migration 없음.

## 6. 구현 단계

Delivery 실행 정보 P1 → P5 순서. 각 단계에 단위 시험(A3 · A4 · A6 · A7 은 단위 시험이 완료 조건).

- **P5 실물(A2 · A5)**: 로컬 compose 스택이 이미 떠 있을 수 있다 — **사용자 스택을 내리거나 재시작하지 마라.** 실물은 네가 띄울 수 있는 격리 방법이 있으면 하고, 없으면 「코디 몫」으로 pending 하고 재현 절차(명령 · 확인할 로그 줄)를 리포트에 적어라. KOS 는 **DEMO 지점 · 데모 키만**, 명동점 금지. KOS 시스템 계정 5기기 자리 — 새 sign-in 을 만들지 마라(공유 토큰 경로만).

## 7. 범위 제약 — 하지 말 것

- Delivery 「이번에 하지 않는 것」 전부(payload 반영 · 1건 재조회 · 이벤트 전용 잠금/매출/문진/화면 신호 · 다른 주기 변경 · 화면/API 변경 · 회차 빈도 상한 · 리스너 전용 sign-in · 10초 폴링 끄기 · migration).
- 공유 dev/prod DB · 서버 접속 금지. 커밋 · push · PR 금지.

## 8. 검증

```
cd <워크트리> && ./scripts/test.sh <네가 만들거나 고친 테스트 파일> · 관련 묶음(backend/tests/day/emr · architecture) 1회 · uv run ruff check/format --check · mypy(만진 파일). 테스트 DB 는 test.sh 의 일회용 격리 인프라 — 공유 STG·PROD 금지. 사용자 포트·프로세스를 건드리지 않는다. 실행 못 한 검증은 사유와 함께 pending
```

- 리포트: `/Users/kknaks/orca/workspaces/kknaks_profile/코스소켓/orchestration/work/day-kos-socket/be-report-2.md` — A1~A9 별 상태(완료 · 단위 시험 이름 · pending 사유) · 변경 파일 · WORK 결정과 다르게 한 곳(있으면 이유) · 실물 재현 절차.
- 단계(P1~P5)마다 끝나면 리포트를 갱신해 둔다(터미널이 죽어도 이어지게).

## 9. 완료 보고 — **문구 변경 금지**

> **⚠ 핸들은 dispatch preamble 의 값을 믿어라.** 아래 명령에 박힌 코디handle 은 **브리프 작성 시점** 값이라 오래됐을 수 있다 — 세션이 재연결되면 핸들이 바뀐다(2026-07-28·29 두 번 겪음). preamble 의 코디네이터 핸들과 아래 값이 다르면 **preamble 이 맞다.** 두 곳에 다 보내지 말고 preamble 쪽으로만 보내라.


- **커밋·push·PR 하지 마라.** 워크트리에 변경만 남긴다. 검증·PR 은 코디네이터가 한다.
- 끝나면 **아래 두 명령을 모두** 실행한다. 하나만 하면 안 된다.

```bash
# (1) 인박스 적재 — 태스크 완료 처리·영구 기록. 코디네이터를 깨우지 않는다.
orca orchestration send \
  --to term_f6208d8f-86b7-4922-b214-ed9b5c55b6a1 --from term_34508022-6228-47ae-aa23-94d3d27acb21 \
  --type worker_done \
  --task-id <이 태스크의 taskId — dispatch 로 받은 context 에 들어 있다> \
  --dispatch-id <이 태스크의 dispatchId — dispatch 로 받은 context 에 들어 있다> \
  --subject "backend 완료(소켓): <한 줄>" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_f6208d8f-86b7-4922-b214-ed9b5c55b6a1 \
  --text "[worker_done] backend 완료 — <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_f6208d8f-86b7-4922-b214-ed9b5c55b6a1 --text "[질문] backend: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
