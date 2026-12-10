# [researcher] KOS 일정 소켓 — 시스템 계정으로 토큰 발급 · 연결 · 이벤트 수신 실물 확인 + DAY 붙일 자리 조사

너는 **day `researcher` 워커**다. **너는 앞 맥락이 하나도 없다** — 이 브리프와 아래 문서가 전부다. 먼저 역할 문서를 읽어라 (절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/코스소켓/orchestration/roles/day/researcher/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)

작업 워크트리: `/Users/kknaks/orca/workspaces/kknaks_profile/코스소켓` (코디 워크트리 — 리포트 파일 1개만 만든다)
읽기 전용 참조: DAY 코드 `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-kos-socket` (base `origin/dev` `d855df18` — **수정 금지**)

## 1. SSOT — 먼저 읽을 것

- 코디가 HAR 6개로 실측한 소켓 사실: `/Users/kknaks/Library/Application Support/orca/claude-profiles/8654c561-bb3a-4c99-b3d7-e2d0da011a78/home/projects/-Users-kknaks-git-toy-pr2-kknaks-profile/memory/reference_kos_schedule_socket.md` ← 소켓 경로 · 토큰 · 이벤트 · 온다/안 온다 목록. **여기 있는 건 다시 재지 마라. 여기 없는 것만 잰다.**
- 재개 노트: `/Users/kknaks/orca/workspaces/kknaks_profile/코스소켓/orchestration/work/day-kos-socket/_RESUME.md` §2 결정

**기대는 개념** — 해당 없음.

## 2. 배경

DAY 는 지금 10초마다 KOS 오늘 일정 전체를 폴링한다(`backend/day/tasks/emr.py`). KOS 웹은 `schedule-socket` 으로 일정 변경을 실시간으로 받는다(실측: 예약~귀가 · 메모 · 결제 · 취소/노쇼 · DAY 쓰기 1~2초). 다음 단계는 **DAY 에 소켓 리스너(같은 이미지 별도 compose 서비스)를 두고, 이벤트로 일정 1건을 반영 · 폴링은 안전망**으로 바꾸는 SPEC 이다. 그 SPEC 전에 **실물로 막히는 지점이 없는지**와 **DAY 코드에서 붙일 자리**를 확인한다.

## 3. 질문 — 각각 답 + 근거

### A. 실물 (DEMO 테넌트 · 시스템 계정)

자격 증명: `/Users/kknaks/git/ax-clinic-project/scripts/.env` 의 `KOS_SYSTEM_EMAIL` · `KOS_SYSTEM_PASSWORD`(DEMO 지점 시스템 계정). **값을 리포트 · 로그 · 터미널 출력에 쓰지 마라.** 명동점 키(`KOS_API_tenent`) 사용 금지.

1. 시스템 계정 sign-in(DAY 와 같은 헤더: `backend/day/emr/kos/client.py` 의 내부 헤더 · UA · Origin · kos-client-uri) → Bearer 로 `POST https://api.kos-solution.com/tenants/{tenantId}/schedule/socket/v1/commands/issue-schedule-socket-token` body `{}` 가 **200 + token** 인가. tenantId 는 sign-in 뒤 DAY 클라이언트가 얻는 방식대로(코드 확인). 실패면 상태 코드 · 응답 형식(값 말고 키 이름).
2. 그 토큰으로 `wss://schedule-socket.kos-solution.com/socket.io/?room={tenantId}&EIO=4&transport=websocket`(헤더 Origin `https://app.kos-solution.com` · 같은 UA) 연결 → `40{"token":…}` → `40{"sid"}` 를 받는가. 받은 JWT payload 의 `userId` 가 시스템 계정 id 인가.
3. 연결을 **최대 3분** 유지하며 이벤트가 오는지(DEMO 에 다른 사람 조작이 없으면 0건일 수 있다 — 그러면 「0건, 연결은 유지됨」으로 적는다). ping/pong(25초) 이 정상인가.
4. Origin 을 빼거나 UA 를 바꾸면 연결이 거절되는가(1회씩만). 토큰 없이 `40` 만 보내면?
5. 토큰 60초 만료 뒤에도 **이미 연결된 소켓이 유지되는가**(3분 유지로 함께 확인).

⚠ **동시 로그인 5기기 제한.** 이 시스템 계정은 DAY dev · 로컬과 공유한다. sign-in 은 **딱 1회**. 401 `SignInLimitExceeded` 면 **남의 세션을 해제하지 말고** 즉시 멈추고 보고한다. 끝나면 **네가 만든 세션만** 해제한다(DAY `client.py` 의 active-sign-ins · revoke 경로 · 네 UA 표시로 식별). 해제 못 하면 보고.
⚠ KOS **commands 호출 금지**(토큰 발급 · sign-in · 세션 해제만 예외). 일정 조작 · 쓰기 없음.
⚠ 스크립트는 scratchpad 에 둔다(레포에 남기지 않는다). Python 은 `-I`.

### B. DAY 코드 — 붙일 자리 (읽기만, `d855df18`)

6. KOS 클라이언트: 시스템 계정 Bearer 를 얻는 함수 · 캐시 · 갱신(10분 전) — 리스너가 재사용할 수 있는 진입점(파일:줄).
7. 일정 1건 반영: 지금 폴링이 일정 목록을 받아 반영하는 경로(`emr_sync.run_schedules` → `apply_schedules` 등). **소켓 payload(`schedule` 객체)를 그대로 넣을 수 있는 함수가 있는가** — 폴링 응답의 일정 객체와 소켓 `schedule` 객체의 키를 비교해라(폴링 응답 shape 은 mapper · 테스트 픽스처에서). 다르면 다른 키 목록.
8. 매출 · 문진 · 고객이 일정 회차 뒤에 따로 발행되는 구조(`tasks/emr.py`) — 일정 1건 단위로 부를 수 있는가, 병원 단위만 되는가.
9. 쓰기 큐 확인(`outbox_confirmation` · `decide_on_poll`) — 무엇을 보고 확인하나. 소켓 이벤트로 바로 확인할 때 쓸 입력이 무엇인가.
10. 잠금: 병원별 Redis 잠금 · advisory 잠금 — 이벤트 1건 반영이 10초 회차와 겹칠 때 무엇이 막고 무엇이 건너뛰나.
11. 배포: `deploy/compose.yaml` · `compose.local.yaml` 의 서비스 정의(api · worker · scheduler) — 리스너 서비스를 같은 꼴로 두려면 무엇이 필요한가(command · env · 환경마다 1개). dev · stg · prod 세 환경 구성.
12. 병원 목록: 동기화 대상 병원을 고르는 곳(`_hospitals()`) — 리스너가 병원마다 연결을 열 때 같은 목록을 쓸 수 있는가. 병원별 KOS 자격(시스템 계정)이 어디 있나.

## 4. 먼저 읽을 핵심 파일 (DAY 워크트리)

- `backend/day/emr/kos/client.py` · `backend/day/emr/kos/__init__.py`
- `backend/day/tasks/emr.py` · `backend/day/services/emr_sync.py` · `backend/day/emr/sync_schedules.py` · `backend/day/emr/kos/mapper.py`
- `backend/day/emr/outbox_confirmation.py` · `outbox_rules.py`
- `deploy/compose.yaml` · `deploy/compose.local.yaml` · `backend/runtime/`

## 5. allowed_paths — 이 밖은 건드리지 마라

- 리포트 1개: `/Users/kknaks/orca/workspaces/kknaks_profile/코스소켓/orchestration/work/day-kos-socket/research-socket-report.md`
- 실험 스크립트는 네 scratchpad(레포 밖). DAY 워크트리 · 프로필 레포 다른 파일 수정 금지.

## 6. 진행

A(실물) 먼저 — 1 이 막히면 2~5 는 건너뛰고 B 로. B 는 질문마다 답 + 파일:줄.

## 7. 하지 말 것

- 개인정보(고객 이름 · 전화 · 메모 · 직원 실명) · 토큰 · 비밀번호를 리포트에 쓰지 마라. 키 이름 · 타입 · 건수만.
- 설계를 결정하지 마라 — 「정할 것」 목록으로 모은다(예: 재연결 정책 · 안전망 주기 · payload 직접 반영 vs 1건 재조회).
- 사용자 포트 · 프로세스 · 로컬 스택 · 공유 DB 건드리지 않기.

## 8. 검증

```
질문마다 답 + 근거(파일:줄 · git ref · 실측 시각/상태코드). 확인 못 한 것은 「확인 안 됨」. 결정하지 않고 「정할 것」으로 모은다
```

## 9. 완료 보고 — **문구 변경 금지**

> **⚠ 핸들은 dispatch preamble 의 값을 믿어라.** 아래 명령에 박힌 코디handle 은 **브리프 작성 시점** 값이라 오래됐을 수 있다 — 세션이 재연결되면 핸들이 바뀐다(2026-07-28·29 두 번 겪음). preamble 의 코디네이터 핸들과 아래 값이 다르면 **preamble 이 맞다.** 두 곳에 다 보내지 말고 preamble 쪽으로만 보내라.


- **커밋·push·PR 하지 마라.** 워크트리에 변경만 남긴다. 검증·PR 은 코디네이터가 한다.
- 끝나면 **아래 두 명령을 모두** 실행한다. 하나만 하면 안 된다.

```bash
# (1) 인박스 적재 — 태스크 완료 처리·영구 기록. 코디네이터를 깨우지 않는다.
orca orchestration send \
  --to term_f6208d8f-86b7-4922-b214-ed9b5c55b6a1 --from term_aedc39ca-3eae-4dbc-aa6d-d95205cfe01c \
  --type worker_done \
  --task-id <이 태스크의 taskId — dispatch 로 받은 context 에 들어 있다> \
  --dispatch-id <이 태스크의 dispatchId — dispatch 로 받은 context 에 들어 있다> \
  --subject "researcher 완료: <한 줄>" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_f6208d8f-86b7-4922-b214-ed9b5c55b6a1 \
  --text "[worker_done] researcher 완료 — <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_f6208d8f-86b7-4922-b214-ed9b5c55b6a1 --text "[질문] researcher: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
