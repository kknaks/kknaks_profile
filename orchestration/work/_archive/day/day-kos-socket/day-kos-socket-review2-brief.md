# [reviewer] 코드 검수 — KOS 일정 소켓 리스너 (Delivery #343 · DAY-SPEC-012)

너는 **day `reviewer` 워커**다. **너는 앞 맥락이 하나도 없다.** 먼저 역할 문서를 읽어라 (절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/코스소켓/orchestration/roles/day/reviewer/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)
- 코드 레포 루트 `AGENTS.md`

작업 워크트리: `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-kos-socket` (read-only · base `origin/dev` `d855df18` · 검수 대상 = `git diff` + 미추적 새 파일)

backend 워커는 끝내고 대기 중이다 — 파일을 고치지 마라.

## 1. SSOT — 대조 기준

- **Delivery #343**(계약): `gh issue view 343 --repo MediSolveAIDev/CENTURION_DAY` — 바뀌는 것 · 완료 조건 A1~A9 · 하지 않는 것 · WORK 결정 ①~⑦
- **SPEC**: `/Users/kknaks/orca/workspaces/mediness-mediness/day-kos-socket-spec/products/day/20-spec/spec-012-kos-schedule-socket.md` (R1~R10 · 케이스 매트릭스 · 상태)
- backend 리포트: `/Users/kknaks/orca/workspaces/kknaks_profile/코스소켓/orchestration/work/day-kos-socket/be-report-2.md` — 「다르게 한 곳」 · 미결
- 소켓 프로토콜 실측: `/Users/kknaks/Library/Application Support/orca/claude-profiles/8654c561-bb3a-4c99-b3d7-e2d0da011a78/home/projects/-Users-kknaks-git-toy-pr2-kknaks-profile/memory/reference_kos_schedule_socket.md`

**기대는 개념** — 해당 없음.

## 2. 배경

DAY 가 10초 폴링 대신 KOS 일정 소켓 이벤트를 신호로 받아 기존 일정 회차를 즉시 발행한다. 안전망 폴링은 붙어 있으면 60초 / 끊기면 10초. 새 상주 프로세스(listener) · compose 서비스 · env. **운영 동기화 경로를 바꾸는 L3 변경**이라 「조용히 이벤트를 잃는 길」과 「폴링이 멈추는 길」을 가장 엄하게 본다.

## 3. 판정할 것

1. **계약 충실도**: R1~R10 · WORK 결정 ①~⑦ · A1~A9 이 코드와 시험에 실제로 있나. 「하지 않는 것」(payload 반영 · 자체 sign-in · 10초 폴링 끄기 · migration 등)을 어기지 않았나.
2. **이벤트 유실 · 폴링 정지 경로 전수**: 리스너가 죽거나 멈출 때(예외 · 취소 · Redis 실패 · KOS 5xx · 토큰 실패 · 병원 목록 실패) 「붙어 있음」 표시가 남아 안전망이 60초로 남는 길이 없는가. 「한 번 더」가 잠금 건너뜀과 맞물려 이벤트를 잃는 경우가 없는가. 1초 묶음 창이 닫히는 경계.
3. **Socket.IO 프로토콜**: `0{…}` 핸드셰이크 · `40{"token"}` · `40{"sid"}` = 붙음 · `44` 처리 · ping `2` → pong `3`(서버 ping 25초 · timeout 20초) · `42[...]` 파싱 · 알 수 없는 이벤트 무시 · 메시지 크기 · 끊김 감지.
4. **로그인 자리**: 자체 sign-in 경로가 정말 없는가(공유 토큰 경로가 비었을 때의 기존 sign-in 만). 연결마다 토큰 발급이 과도하지 않은가(백오프와 함께).
5. **안전망 거름**(`tasks/emr.py` sync_schedules): 붙어 있지 않은 병원은 지금과 똑같이 10초인가 — 회귀 없음.
6. **로그**: payload 값 · 토큰 · 고객 정보(visitorId 포함 여부 판단)가 로그 · 예외 메시지에 안 나가는가.
7. **배포**: compose dev/prod/로컬 · `DAY_MEM_LISTENER` · `vm-deploy.sh` · `configuration.py` 선택 비밀 — 주소 비면 연결 안 함 · 환경마다 1개.
8. **「다르게 한 곳」**(taskiq label `schedule_origin=signal` · `ScheduleSignalClosed` 일반 Exception) 이 타당한가.
9. 시험이 실제로 회귀를 잡는가(핵심 2~3개는 되돌려 보고 실패하는지 확인 권장).

## 4. 먼저 읽을 파일

새: `backend/day/emr/kos/schedule_socket.py` · `backend/day/services/schedule_listener.py` · `backend/day/services/schedule_signal_marks.py` · `backend/day/policies/schedule_signals.py` · `backend/day/emr/normalized_signal.py` · `backend/runtime/listener.py` + 새 시험 4개.
수정: `backend/day/tasks/emr.py` · `backend/day/emr/kos/client.py` · `backend/day/services/emr_sale_sync.py` · `backend/day/services/crm_connections.py` · `deploy/*` · `scripts/deploy/*`.

## 5. allowed_paths — 이 밖은 건드리지 마라

- `(read-only — 리포 파일 수정 금지. 산출물은 브리프가 지정한 리포트 파일 1개뿐)`
- 리포트: `/Users/kknaks/orca/workspaces/kknaks_profile/코스소켓/orchestration/work/day-kos-socket/review-report-2.md`

## 6. 진행

§3 항목마다 PASS/WARN/FAIL + 근거(파일:줄). 종합 판정 · FAIL 이면 고칠 것 목록. 마지막에 「사용자가 실물에서 만날 자리」(dev 배포 뒤 이상해 보일 수 있는 것) 목록.

## 7. 하지 말 것

- 코드 수정 · 커밋 금지. 공유 DB · 서버 · KOS 호출 금지. 사용자 포트 · 프로세스 · 로컬 스택 건드리지 않기.
- ⚠ 호스트 디스크가 거의 꽉 찼다(2.5GB) — Docker 를 띄우는 시험(test.sh 의 infra)은 돌리지 마라. pure 시험(Docker 불필요)만.

## 8. 검증

```
cd <워크트리> && uv run pytest -q <새 시험 4개 + backend/tests/day/emr 의 관련 시험> (Docker 불필요한 것만) · 1회. 실행 못 한 검증은 사유와 함께 pending
```

## 9. 완료 보고 — **문구 변경 금지**

> **⚠ 핸들은 dispatch preamble 의 값을 믿어라.** 아래 명령에 박힌 코디handle 은 **브리프 작성 시점** 값이라 오래됐을 수 있다 — 세션이 재연결되면 핸들이 바뀐다(2026-07-28·29 두 번 겪음). preamble 의 코디네이터 핸들과 아래 값이 다르면 **preamble 이 맞다.** 두 곳에 다 보내지 말고 preamble 쪽으로만 보내라.


- **커밋·push·PR 하지 마라.** 워크트리에 변경만 남긴다. 검증·PR 은 코디네이터가 한다.
- 끝나면 **아래 두 명령을 모두** 실행한다. 하나만 하면 안 된다.

```bash
# (1) 인박스 적재 — 태스크 완료 처리·영구 기록. 코디네이터를 깨우지 않는다.
orca orchestration send \
  --to term_f6208d8f-86b7-4922-b214-ed9b5c55b6a1 --from term_dbffbf66-e0c4-47ee-9007-3308bc9dba3a \
  --type worker_done \
  --task-id <이 태스크의 taskId — dispatch 로 받은 context 에 들어 있다> \
  --dispatch-id <이 태스크의 dispatchId — dispatch 로 받은 context 에 들어 있다> \
  --subject "reviewer 완료(코드2): <한 줄>" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_f6208d8f-86b7-4922-b214-ed9b5c55b6a1 \
  --text "[worker_done] reviewer 완료 — <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_f6208d8f-86b7-4922-b214-ed9b5c55b6a1 --text "[질문] reviewer: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
