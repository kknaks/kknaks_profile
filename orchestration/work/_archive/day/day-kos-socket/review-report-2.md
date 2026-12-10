# 리뷰 리포트 — day-kos-socket / code (2026-12-08)

대상: 워크트리 `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-kos-socket` · base `origin/dev` `d855df18` · `git diff`(16 파일) + 미추적 새 파일 10개.
대조 기준: Delivery #343(A1 ~ A9 · WORK ①~⑦ · 하지 않는 것) · DAY-SPEC-012(R1 ~ R10 · 케이스 매트릭스) · be-report-2 · 소켓 실측 memory.
리포 파일은 고치지 않았다(돌연변이 시험은 scratchpad 복사본에서 돌리고 지웠다 · 워크트리 `git status` 26줄 그대로).

## 판정: **WARN** (FAIL 없음)

계약 충실도 · 「하지 않는 것」 위반 없음. 이벤트를 **조용히 영구히 잃는** 길과 **폴링이 멈추는** 길은 찾지 못했다 — 모든 실패는 「붙어 있음」 TTL 30초 만료(→ 10초 폴링)나 60초 안전망으로 떨어진다. 다만 60초 안전망까지 **늦어지는** 좁은 길이 셋 있다(W1 · W2 · W3). dev 배포를 막을 정도는 아니고, W1 은 고치기가 한 줄이라 머지 전에 고치는 것을 권한다.

## 검증

| 명령 | 결과 |
|---|---|
| `./scripts/test.sh --pure -q backend/tests/day/emr backend/tests/deploy backend/tests/architecture` (Docker 없음) | **943 passed**, 155 deselected (58.7초) |
| 새 시험 4개(29건) 돌연변이 9종 — scratchpad 복사본 | 8종 잡음 · **1종 못 잡음**(아래 §9) |
| infra 시험 · check.sh 전체 | **pending** — 브리프 §7(디스크 2.5GB · Docker 금지). 디스크 정리 뒤 `./scripts/check.sh` 1회 필요 |

## §3 항목별 판정

### 1. 계약 충실도 — **PASS**
- R1 주소 `socket_url` `schedule_socket.py:66-68`(room = tenant · `EIO=4&transport=websocket`) · `40{"token"}` `:123` · `40` = 붙음 `:128` · 헤더 = `client.internal_headers()` `:199`(UA+태그 · Origin · kos-client-uri).
- R2 연결마다 새 발급 `schedule_socket.py:194`(`listen_schedule_signals` 호출마다) · 토큰 저장 · 로그 없음.
- R3 이름 → 종류 `EVENT_KINDS` `:40` · `visitorId` 만 읽음 `:106-110` · `other` 는 세기만 `schedule_listener.py:175-177` · 발행 = 같은 태스크 이름 `schedule_signal_marks.py:27` + label `schedule_listener.py:50-56`(인자 그대로).
- R4 1초 묶음 `schedule_listener.py:189-208` · 「한 번 더」 = worker `schedule_signal_marks.py:117-145`(WORK ⑤ · `_run_outbox_passes` `emr_sync.py:529` 선례와 같은 모양).
- R5 / WORK ①⑦ `ATTACHED_TTL_SECONDS=30` · 갱신 10초 `schedule_signal_marks.py:29-30` · `safety_net_due` `:63-93` → `tasks/emr.py:280`.
- R6 / WORK ② `policies/schedule_signals.py:12-14` · 붙으면 1초 초기화 `schedule_listener.py:166` · 붙으면(처음 포함) 회차 1번 `:172`.
- R7 60초 목록 · 추가/삭제/접속값 변경 `schedule_listener.py:277-312` · 조건은 기존 `_syncable()` 그대로 `crm_connections.py:64-72`.
- R8 `KosEndpoints.kos_schedule_socket_base` `client.py:96`(require 밖) · 비면 미지원 `schedule_socket.py:184-186`.
- R10 / WORK ③④ `runtime/listener.py` · `day.public.run_listener` 하나 · healthcheck 없음.
- WORK ⑥ `emr_sale_sync.queue_customers` `emr_sale_sync.py:230-236` = 기존 `pending_key` · `_queue_customers` 그대로.
- 하지 않는 것: payload 반영 없음(`ticketBundles` 미사용) · 이벤트 전용 잠금 · 매출 · 문진 · 화면 신호 없음 · 10초 폴링 그대로(안 붙은 병원) · migration 없음(미추적 파일에 `migrations/` 없음) · 다른 주기 작업 손대지 않음 · 자체 sign-in 없음(§4). **위반 없음**.
- 계층: router 변경 없음 · repository 없음 · 리스너 DB 쓰기 없음(읽기 `syncable_connections` 만) · runtime → `day.public` 만(architecture 시험 통과).

### 2. 이벤트 유실 · 폴링 정지 경로 전수 — **WARN**

「붙어 있음」이 남아 60초로 굳는 길 — **없음**:
| 경로 | 결과 | 근거 |
|---|---|---|
| 프로세스 죽음 · 멈춤(event loop 막힘) | 갱신 중단 → ≤30초 뒤 표시 만료 → 10초 | `mark_attached` 는 늘 `ex=30` `schedule_signal_marks.py:53-56` (TTL 없는 표시 불가) |
| SIGTERM · 취소 | 소켓 닫고 표시 지움 → 바로 10초 | `runtime/listener.py:28-38` · `ScheduleListener.run` finally `:350` · `_detach` `:225-240` |
| 소켓 끊김 · 핑 초과(45초) · `44` · 토큰 실패 · 예외 | `connect_once` finally `_detach` → 표시 지움 | `schedule_listener.py:160-161` |
| Redis 실패(표시 쓰기) | 표시 없음 → 10초 | `_mark` `:210-218` |
| Redis 실패(안전망 판단 읽기) | 모든 병원 발행(10초) | `schedule_signal_marks.py:70-74` · `set_once` 실패 = 발행 `:81-89` |
| 병원 목록 읽기 실패 · 어댑터 생성 실패 | 지금 소켓 유지 / 그 병원 안 들음(10초) | `:279-283` · `:314-324` |
| 안 붙은 병원 | 매번 발행 = 지금과 같음 | `:78-80` |

이벤트가 늦어지는 좁은 길(유실은 아님 — 60초 안전망이 메움):

- **W1 (권장 수정) 1초 창 경계 — 발행 중 도착한 이벤트가 「묶임」 처리됨.** `_fire` 는 `sleep(1)` 뒤 `await publish` 동안에도 `self._window.done()` 이 False 라(`schedule_listener.py:191` · `:196-199`), 발행이 이미 Redis 로 나간 뒤(최대 2초 `PUBLISH_TIMEOUT_SECONDS`) 온 이벤트가 `bundled += 1` 로 버려진다. worker 가 메시지를 집어 KOS 를 이미 읽었다면 그 변경은 다음 안전망(붙은 병원 = 최대 60초)까지 안 보인다. 「한 번 더」 표시도 남지 않는다(그 회차가 잠금으로 건너뛰지 않았으므로). 고칠 것: 1초 잠든 뒤 발행 **전에** 창을 닫는다(예: `_fire` 에서 sleep 직후 `self._window = None` 또는 「발행 중」 플래그 → `request` 는 새 창을 연다). 시험: 발행이 멈춰 있는 동안 신호 → 두 번째 발행이 생기는지.
- **W2 `SCHEDULE_PASSES=3` 상한에 걸린 「한 번 더」.** `run_passes` 루프가 상한을 다 쓴 뒤 마지막 회차 도중 다른 신호 회차가 남긴 표시는 아무도 안 가져간다(`schedule_signal_marks.py:136-144`) → TTL 60초 안의 다음 회차(붙은 병원은 안전망 ≤60초)가 가져간다. 바쁜 시간 연속 이벤트에서만 · 쓰기 큐 선례와 같은 성질. 유실은 아님 — 기록만.
- **W3 발행 실패 시 60초에 머묾.** `_fire` 발행 실패(`schedule_listener.py:200-207`)는 수만 세고 끝 — 표시는 그대로라 그 병원은 60초 안전망. Redis 가 같으면 표시 갱신도 실패해 10초로 떨어지므로 실제로는 「브로커만 느림(2초 초과)」 경우뿐. R9 「어떤 실패도 10초로 되돌릴 뿐」 문장과는 엄밀히 어긋남 → 필요하면 발행 실패 시 표시 지움(또는 1회 재시도). 낮음.
- 잠금 쥔 회차가 죽은 경우(잠금 TTL 60초): 신호 회차 표시(TTL 60) → 다음 안전망이 가져감. 늦어질 뿐.
- 「한 번 더」 경쟁(신호 회차 skip → 표시 → 재시도 skip → 쥔 회차 끝 `_take_again`): 표시 쓰기가 재시도보다 먼저라 쥔 회차가 반드시 본다 — **PASS**. 안전망 회차(signal=False)도 루프로 표시를 가져간다 `:136` — PASS.
- 감독 공백(낮음): `HospitalSocket.run` 이 `Exception` 밖으로 끝나면(사실상 불가 — `connect_once` 가 전부 잡음) `_Running` 이 남아 그 병원은 재연결되지 않는다(`refresh` 는 지문이 같으면 다시 안 띄움 `:297`). 안전 방향(10초) 이라 기록만.

### 3. Socket.IO 프로토콜 — **PASS** (작은 WARN 1)
- 열림 `0{…}` 아니면 끊음 `schedule_socket.py:73-74` · `pingInterval+pingTimeout` = 45초 `:80-82` · 서버 `2` → `3` (붙기 전 `:126-127` · 붙은 뒤 `:154-156`) · `40` 붙음 · `44` 거절 · `41`/`1` 서버 끊음 · `42`(이름공간 · ack id 처리) `:89-111` · 알 수 없는 패킷(`3` `6` `45` 등) 무시 · websockets 자체 핑 끔 · `max_size` 8MB `:56-62` · 연결 시간 10초 · 붙음 대기 10초.
- 끊김 감지: `ConnectionClosedOK` → server · `ConnectionClosed`/`OSError` → network · recv 시간 초과 → ping_timeout.
- WARN(로그 정확도만): 붙기 전 `ATTACH_TIMEOUT` 시간 초과도 `ping_timeout` 으로 기록된다(`:162-163` 이 `_attach` 의 `TimeoutError` 도 잡음). 운영 판단엔 영향 없음.
- 바이너리 이벤트(`45…`)는 세지도 않고 무시 — 실측에 없음, 기록만.

### 4. 로그인 자리 — **PASS** (WARN 1)
- 토큰 = `self.client.internal(...)` `schedule_socket.py:194` → `KosClient.call("internal")` `client.py:582-603` = 기존 공유 토큰(`shared_adapter_for` → `store_for` · Redis 잠금 잡은 한 프로세스만 sign-in `client.py:482-500`) · 401 이면 새 공유 토큰으로 1번. 리스너 전용 sign-in 코드 없음. 어댑터는 병원별 캐시 `factory.py:130-150`(연결마다 새 HTTP 클라이언트 아님).
- 발급 빈도: 연결 시도마다 1회 · 백오프 1 → 30초 · 붙으면 1초로 초기화(WORK ② 그대로).
- **W4** 깜빡임(붙자마자 끊김 반복)이면 백오프가 매번 1초로 돌아가 **병원마다 초당 ≈ 토큰 발급 1 + 재연결 회차 1** 이 된다(`schedule_listener.py:166` · `:172`). 계약대로지만 KOS 쪽 이상 때 부하가 커질 수 있다 → 「붙은 뒤 N초 유지되면 초기화」 같은 안정 조건은 후속 결정(사용자) 거리. 주기 요약 `disconnects` · `published=reconnect` 로 보인다.
- 참고: `KOS_CLIENT_TAG` 가 비면 `store_for` 가 None(`kos_tokens.py:62-66`) → 프로세스마다 혼자 sign-in(기존 worker · api 와 같은 규칙). dev/prod 는 `deploy/config/*.env` 에 태그 있음 · `local.env.example` 도 `local` → 문제 없음. 로컬 `local.env` 에 태그를 지운 사람만 자리 1개 더 씀.

### 5. 안전망 거름 — **PASS**
- `sync_schedules` `tasks/emr.py:277-283`: 표시 없는 병원은 그대로 매 주기 발행(10초) — 회귀 없음. 표시 있으면 `SET NX EX 55`(`policies/schedule_signals.py:17-24` — 10초 확인 주기에 60초 맞춤) · 실패는 발행 쪽.
- 다른 주기 작업(`sync_master` · `sync_purchase_history` · outbox) 변경 없음.
- 기존 직접 호출 시험(`test_emr_rules.py:204` 등)은 `context` 기본값으로 그대로 통과. 안전망 회차는 `run_passes(signal=False)` 라 skip 시 표시 안 남김(지금 규칙 그대로) — 회차마다 Redis DELETE 1회가 늘 뿐.

### 6. 로그 — **PASS** (WARN 1)
- 리스너 · worker 새 로그 줄은 병원 id · 이유 · 상태 코드 · KOS 오류 이름(`_error_of` 는 `className` 끝 60자 + `errorProperties` key:reason 만 `client.py:158-171`) · 예외 **타입 이름**만. payload · 토큰 · `visitorId` · 테넌트 없음. `ScheduleSignalClosed` 메시지 = 이유만 `base.py:84-91`. `ConnectionConfig.__repr__` 접속값 숨김. httpx 로거 조용함(`common/logs.py:36-41`) · websockets 는 DEBUG 에만 프레임을 남김.
- visitorId 판단: 고객 외부 id 는 개인 식별 값이라 로그에 안 나가는 것이 맞고 실제로 안 나간다(`queue customer failed` 줄도 타입만 `schedule_listener.py:181-186`).
- **W5 (시험 공백)**: 로그 금지 시험은 요약 한 줄만 본다(`test_요약_한_줄에_값_토큰_고객이_없다`). 끊김 · 토큰 실패 · 대기 고객 실패 줄은 caplog 로 막혀 있지 않다(지금 코드는 문제 없음 · 회귀 방지만).
- R9 지표 일부 간접: 「안전망 회차 · 한 번 더 회차」 수는 worker 의 줄 단위 로그(`emr schedules safety net … attached` · `emr schedules again`)로만 · 「회차가 부른 KOS 호출 수」는 따로 세지 않는다(요약 `kos_calls` = 토큰 발급 수). SPEC 은 「회차 쪽에서 셈」이라 했으므로 dev 부하 비교 때 `emr schedules … done` 줄 수로 대신 셀 수 있음 — WARN(낮음). R8 「주소가 비면 그 사실을 로그」 = `hospitals … unsupported=N` 으로 간접 표기(명시 문구 없음).

### 7. 배포 — **PASS** (WARN 1)
- `compose.yaml:87-93` listener(`<<: *backend` · restart unless-stopped · `mem_limit ${DAY_MEM_LISTENER:?…}`) · `dev.compose.env` 192m · `prod.compose.env` 384m · `compose.local.yaml:156-162`(profile app · migrate 뒤) · `local.env.example` 빈 값 · `configuration.py` 선택 비밀 `kos-schedule-socket-base` + `COMPOSE_CONFIG_KEYS` · `vm-deploy.sh:214` 확인 목록. 서비스 1개 · replicas 없음 → 환경마다 1개. 주소 비면 미지원 → 연결 안 함(`test_소켓_주소가_비면_지원하지_않음`).
- **W6 문서**: `docs/development/deployment.md` 의 Key Vault 비밀 · 메모리 표, `AGENTS.md` 저장소 구조의 `runtime/` 줄(listener.py)이 갱신되지 않았다(backend 리포트도 allowed_paths 밖이라 남김). 코디가 같은 PR 에 넣을지 결정.
- 주의: `others_running` 에 listener 가 들어가 **리스너가 기동 직후 죽으면(설정 · import 오류) 배포 자체가 실패 · 롤백**된다. 의도된 동작이지만 실물 항목 참고.

### 8. 「다르게 한 곳」 — **PASS**
- taskiq label `schedule_origin=signal`: 태스크 이름 · 인자 그대로 유지하면서 「신호 회차 skip 만 표시」(안전망끼리 겹침 규칙 불변)를 가능하게 하는 최소 장치. scheduler 발행엔 label 없음 → `_from_signal` False `tasks/emr.py:117-122`. 직접 호출(시험)도 False. 타당.
- `ScheduleSignalClosed(Exception)`: 화면 · API 로 안 나가는 리스너 내부 흐름 신호이고 `connect_once` 가 `EmrError` 보다 먼저 잡는다 `schedule_listener.py:130-145`. 차트 정형 검증 receipt(`error_codes.py`)를 건드리지 않은 것도 맞다. 타당.

### 9. 시험이 회귀를 잡는가 — **WARN**
scratchpad 복사본에서 되돌려 본 결과(새 시험 29건):

| 돌연변이 | 결과 |
|---|---|
| 신호 회차 skip 때 「한 번 더」 표시 안 남김 | 3 failed ✅ |
| 안전망이 「붙어 있음」 무시(항상 발행) | 2 failed ✅ |
| 끊김 때 표시 안 지움 | 2 failed ✅ |
| 1초 묶음 없음 | 1 failed ✅ |
| 붙을 때 재연결 회차 없음 | 1 failed ✅ |
| 핑에 퐁 안 보냄 | 1 failed ✅ |
| 안전망 회차가 「한 번 더」를 안 가져감 | 3 failed ✅ |
| 붙어도 백오프 초기화 안 함 | 1 failed ✅ |
| **「붙어 있음」 10초 갱신 태스크 제거** | **29 passed ❌** |

- **W7**: 갱신(`_keep_marked` `schedule_listener.py:171` · `:220-223`)이 빠지면 붙은 병원이 30초 뒤 조용히 10초 폴링으로 돌아간다 — 안전 방향이라 기능은 깨지지 않지만 「60초 안전망」 목표(A5)가 실물에서만 드러난다. 가짜 sleep 으로 갱신 횟수를 세는 시험 1개 권장.
- A4 시험은 대기 집합 → `_pending_customers` 까지 확인(회차의 `_customer_pass` 가 읽는 그 함수) — 적정. 다만 실제 소비는 매출 태스크가 발행될 때(오늘 일정 있음 · `tasks/emr.py:145`)만이라는 점은 실물 항목 참고.

## FAIL

없음.

## WARN (고칠 것 — 우선순위)

1. **W1** 1초 창 경계 — 발행 중 이벤트 묶임 → 최대 60초 늦음. 발행 전에 창 닫기 + 시험 1개. (`schedule_listener.py:189-208`) — **머지 전 권장**
2. **W7** 「붙어 있음」 갱신 시험 없음 — 돌연변이 생존. 시험 1개.
3. **W3** 발행 실패 시 붙은 병원이 60초에 머묾 — 표시 지움 또는 재시도(선택).
4. **W5** 금지 로그 시험이 요약 줄만 — caplog 로 끊김 · 토큰 실패 · 대기 고객 실패 줄에 visitorId · 토큰 없음 확인(선택).
5. **W6** `deployment.md` 비밀 · 메모리 표 · `AGENTS.md` runtime 줄 갱신(코디 결정).
6. **W4** 깜빡임 시 초당 토큰 발급 — 계약대로 · 후속 결정 거리(관측만).
7. **W2** 「한 번 더」 상한 3 뒤 표시 잔류 · 붙기 전 timeout 을 `ping_timeout` 으로 기록 · R9 회차 쪽 KOS 호출 수 미집계 — 기록만.

## 직원 · 사용자가 실물(dev 배포 뒤)에서 만날 자리

- **Key Vault `day-dev-kos-schedule-socket-base` 를 안 넣고 배포하면** 리스너는 떠 있지만 아무 병원도 안 듣는다 — 로그 `schedule listener hospitals added=0 … unsupported=N` 만. 화면은 지금(10초)과 똑같아 「소켓이 안 먹는다」로 보인다.
- **VM 메모리 상한 합계 2802 → 3378MB** — VM 크기 여유 확인 전 배포하면 OOM 위험. `others_running` 에 listener 가 들어가 **리스너가 바로 죽으면 dev 배포가 롤백**된다.
- 붙은 병원은 **조용할 때 worker 의 `emr schedules … done` 줄이 10초 → 60초 간격**으로 줄어든다(의도). 로그 보던 사람에겐 「동기화가 느려졌다」로 보일 수 있음.
- 데스크 변경 반영은 **1초 묶음 + 회차 시간**(첫 이벤트가 최대 1초 늦음 · OQ-KS-2). 드물게(W1) 60초까지 늦는 변경이 있을 수 있다.
- 배포 · 재시작 순간: 옛 리스너 SIGTERM 이 표시를 지우고 새 리스너가 붙기까지 10초 폴링 + 붙는 병원마다 회차 1번 — 잠깐 회차가 몰린다(무해).
- `ticketUpdated` 의 고객 시술권은 **그 병원에 오늘 일정이 있어 매출 태스크가 발행될 때** 읽힌다 — 오늘 일정 없는 고객의 시술권 변경은 다음 매출 회차까지 대기 집합(7일 TTL)에 남는다.
- KOS 소켓이 붙었다 바로 끊기기를 반복하면 요약 줄 `disconnects` · `published=reconnect` 가 크게 늘고 병원마다 초당 토큰 발급이 생긴다(W4) — 보이면 listener 정지(`compose stop listener` → 30초 안 10초 폴링 복귀)가 되돌리기.
- 시스템 계정 KOS 로그인 자리: 리스너는 늘리지 않는다(공유 토큰) — A1 은 `get-active-sign-ins` `(dev)` 줄 수로 실물 확인 필요(pending).

## pending (실행 못 한 검증)

- `scripts/check.sh` 의 infra 시험(실 PostgreSQL · Redis) — 디스크 꽉 참 · 브리프 §7 금지. 디스크 정리 뒤 1회.
- A1 · A2 · A5 실물(DEMO 지점) — 코디 몫(P5).

## 참고(기존 부채)

- `_schedules_once` 는 `skipped_locked` 에서도 `_kos_keys` 를 부르지만 `status != "done"` 이면 바로 돌아간다(`tasks/emr.py:102`) — 신호 skip 재시도로 1번 더 불려도 무해.
- `run_passes` 는 쓰기 큐 `_run_outbox_passes` 와 같은 모양의 두 번째 사본 — 나중에 공통화 여지(이번 범위 아님).
