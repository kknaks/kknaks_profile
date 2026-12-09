# day-kos-socket backend — KOS 일정 소켓 리스너(Delivery #343 P1 ~ P5) 결과 보고

## 상태: done(코드 P1 ~ P4) · P5 실물(A2 · A5) = 코디 몫 pending · check.sh 의 infra 시험 단계 pending(호스트 디스크 꽉 참)

워크트리 `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-kos-socket` · base `d855df18` · 커밋 · push · PR 없음

## 수행 — 변경 파일

### P1 소켓 클라이언트 · 토큰 · 재연결(R1 · R2 · R6)
| 파일 | 내용 |
|---|---|
| `backend/day/emr/kos/client.py` | `KosEndpoints.kos_schedule_socket_base`(env `KOS_SCHEDULE_SOCKET_BASE`) — `require()` 밖(비면 연결 안 함) |
| `backend/day/emr/normalized_signal.py` (새) | `NormalizedScheduleSignalData(kind=schedule/tickets/other, customer_external_id)` · 끊김 이유 Literal(server · network · ping_timeout · rejected) |
| `backend/day/emr/base.py` | `ScheduleSignalClosed(reason)`(리스너 안 흐름 신호 · 오류 코드 없는 일반 Exception — 아래 「주의」) · `EmrAdapter.supports_schedule_signals()`(기본 False) · `listen_schedule_signals(on_attached, on_signal)`(기본 미지원 `EmrError`) |
| `backend/day/emr/kos/schedule_socket.py` (새) | EIO4: `0{…}` → `40{"token"}` → `40{sid}` 붙음 · `44` 거절 · `2`→`3` · `42[...]` → 신호(이름 · `visitorId` 만 읽음) · `41`/`1` 서버 끊음 · 핑 상한 = pingInterval+pingTimeout(실측 45초). `KosScheduleSignals` mixin — **연결마다** `client.internal("schedule/socket/v1/commands/issue-schedule-socket-token", {})` = 기존 공유 토큰 경로(`shared_adapter_for` 의 `KosClient` · 401 이면 새 공유 토큰으로 한 번 더 · **자체 sign-in 없음**) · 헤더 = `client.internal_headers()`(UA+`(<KOS_CLIENT_TAG>)` · Origin · kos-client-uri) · 토큰 저장 · 로그 없음 · websockets 자체 핑 끔 · 메시지 상한 8MB |
| `backend/day/emr/kos/__init__.py` | `KosAdapter` 에 mixin |
| `backend/day/policies/schedule_signals.py` (새) | 백오프 1→2→4→…→30(흔들림 없음 · WORK ②) · 안전망 표시 수명 = 60 − 반 주기 = 55초(10초 주기 확인이 60초에 맞게) |

### P2 이벤트 → 발행 · 1초 묶음 · 「한 번 더」 · visitorId(R3 · R4)
| 파일 | 내용 |
|---|---|
| `backend/day/services/schedule_listener.py` (새) | `HospitalSocket` — 붙음 → 「붙어 있음」 표시 + 10초 갱신 + 회차 1번(`reconnect`) · 백오프 1초 초기화 / 신호 → 1초 묶음(첫 이벤트에서 창 · 1초 끝 1번) / `tickets` → `visitorId` 를 대기 고객 집합에 넣고 같은 묶음 / `other` → 세기만 / 끊김 · 거절 · 토큰 실패 → 로그 · 백오프. `ScheduleListener` — 목록 60초 · 병원별 요약 60초. `publish_signal_round` = `AsyncKicker("day.emr.sync_schedules_hospital", producer_broker(), {"schedule_origin": "signal"}).kiq(hospital)`(이름 · 인자 그대로 · 2초 상한). 리스너는 DB 에 쓰지 않음 |
| `backend/day/services/schedule_signal_marks.py` (새) | 「붙어 있음」 키 `day:emr:schedule_signal:attached:<병원>` TTL 30 · 안전망 키 `…:safety_net:<병원>`(SET NX EX 55) · 「한 번 더」 키 `…:again:<병원>` TTL 60 · `run_passes`(worker — 신호 회차가 `skipped_locked` 면 표시 + 한 번 더 시도 · 아무 회차든 끝에 표시가 있으면 다시 · 상한 3 · `_run_outbox_passes` 선례) · Redis 실패는 10초 폴링 / 「한 번 더」 없음으로 떨어짐 |
| `backend/day/tasks/emr.py` | `sync_schedules_hospital(hospital_id, context: Context = TaskiqDepends())` → `run_passes(…, signal=label 확인)` · 기존 몸통은 `_schedules_once` 로 그대로 · `SYNC_SCHEDULES_HOSPITAL` 값 같음 · `sync_schedules` 는 `safety_net_due` 로 거름 |
| `backend/day/services/emr_sale_sync.py` | `queue_customers(hospital, customers, redis)` 공개 — 기존 `_queue_customers` · `pending_key`(`day:emr:sale_customers:<병원>`) 그대로(WORK ⑥) |

### P3 「붙어 있음」 · 안전망 · 병원 목록(R5 · R7)
| 파일 | 내용 |
|---|---|
| `backend/day/services/crm_connections.py` | `syncable_connections(session)` — 동기화 대상 연결 + 접속값 한 쿼리(조건 `_syncable` 그대로 · 병원마다 조회 없음) |
| (위 두 새 모듈) | 목록 다시 읽기: 새 병원 연결 · 빠진 병원 닫고 표시 지움 · `ConnectionConfig.fingerprint()` 바뀐 병원 끊고 새로 붙음 · 소켓 미지원(주소 비었음 · 업체) 병원은 듣지 않음 · 목록 읽기 실패면 지금 소켓 그대로 |

### P4 진입점 · compose · env · vm-deploy · 관측(R8 · R9 · R10)
| 파일 | 내용 |
|---|---|
| `backend/day/public.py` | `run_listener` 하나 내보냄 |
| `backend/runtime/listener.py` (새) | `python -m runtime.listener` — JSON 로그 · 오류 추적(`listener`) · DB TLS 기동 확인 · SIGTERM/SIGINT → 소켓 닫고 「붙어 있음」 지움(그 병원 바로 10초) · 어댑터 · 브로커 · Redis · 엔진 닫음 |
| `deploy/compose.yaml` | `listener`(`<<: *backend` · `["python","-m","runtime.listener"]` · `mem_limit: ${DAY_MEM_LISTENER:?…}` · 헬스 체크 없음 · WORK ④) |
| `deploy/config/dev.compose.env` · `prod.compose.env` | `DAY_MEM_LISTENER=192m` · `384m` |
| `deploy/compose.local.yaml` · `deploy/local.env.example` | 로컬 `listener`(migrate 뒤) · `KOS_SCHEDULE_SOCKET_BASE` |
| `scripts/deploy/vm-deploy.sh` | `others_running` 에 listener |
| `scripts/deploy/configuration.py` | `OPTIONAL_SECRETS["KOS_SCHEDULE_SOCKET_BASE"] = "kos-schedule-socket-base"` → Key Vault `day-<env>-kos-schedule-socket-base`(선택 — 없으면 연결 안 함) · `COMPOSE_CONFIG_KEYS` 에 `DAY_MEM_LISTENER` |
| `backend/tests/deploy/test_deploy_contract.py` · `test_day_vm.py` | 서비스 목록 · 메모리 표(합계 2802 → 3378MB) · 선택 비밀 목록 · 물어볼 Vault 이름 갱신 |

### 새 시험
`backend/tests/day/emr/test_kos_schedule_socket.py`(11) · `test_schedule_signal_marks.py`(8) · `test_schedule_listener.py`(7) · `test_schedule_signal_tasks.py`(3) — 모두 DB 없음

## 검증
| 명령 | 결과 |
|---|---|
| `./scripts/test.sh --pure -q`(전체 순수) | **2843 passed**, 1133 deselected |
| `./scripts/test.sh --pure backend/tests/day/emr backend/tests/architecture backend/tests/deploy backend/tests/devtools/test_verification_sync.py` | 959 passed |
| `ruff check` · `ruff format --check`(backend · scripts) · `mypy`(965 파일) | 통과 |
| Taut audit / check(check.sh 와 같은 snapshot) | audit 0 · check 0 · assurance complete · 진단 0 |
| `scripts/check.sh` | structure · ruff · format · mypy · taut-audit · taut-check · frontend **통과** → `tests`(격리 infra) 단계 **실패 = 환경**: 첫 시도 `OSError [Errno 28] No space left on device`(호스트 `/System/Volumes/Data` 남은 공간 502MB ~ 2.5GB · 100%) · 다시 시도 `Docker engine info failed … Timed out after 20s`(디스크로 Docker 멈춤 추정). infra 시험 = **pending** — 디스크를 비운 뒤 `./scripts/check.sh` 한 번 |
| taskiq label 주입 | InMemoryBroker 실물: `AsyncKicker(labels)` → `Context.message.labels["schedule_origin"] == "signal"` · 그냥 `kiq` 은 None |

- 이 워크트리에 `scripts/frontend/node_modules` 가 없어 frontend 검사가 처음 실패 → `npm --prefix scripts/frontend ci --ignore-scripts`(setup-local.sh 와 같은 · 잠근 버전) 로 설치. git 변경 없음.

## 완료 조건
| | 상태 | 근거 |
|---|---|---|
| A1 | 코드 완료 · 실물 pending(P5) | 병원마다 `HospitalSocket` 1개 · 토큰 = `shared_adapter_for` → `client.internal`(Redis 공유 토큰 · sign-in 은 기존 공유 경로가 비었을 때만) · 리스너 전용 sign-in 코드 없음 |
| A2 | **pending — 코디 몫** | 아래 「실물 재현」 |
| A3 | **단위 완료** | `test_1초_안_여러_이벤트는_회차_1번_창이_닫힌_뒤_이벤트는_새_회차` · `test_회차_중_신호_회차_여러_번은_건너뛰어도_끝에_1번_더` · `test_신호_회차가_건너뛰어진_사이_잠금이_풀렸으면_바로_돈다` · `test_안전망_회차가_건너뛰어지면_표시를_남기지_않는다` · `test_한_번_더는_상한까지만` · `test_신호_label_회차만_건너뛰면_한_번_더_표시` |
| A4 | **단위 완료** | `test_ticketUpdated_고객이_대기_집합에_들어가고_다음_회차가_그_고객을_읽는다`(집합 → `_pending_customers` = `_customer_pass` 가 읽는 대상) · `test_이벤트_이름과_visitorId_만_읽는다` |
| A5 | 판단 단위 완료 · 실물 pending | `test_붙은_병원은_60초에_한_번_아닌_병원은_매번` · `test_안전망_발행은_붙은_병원만_60초로_거른다` · 표시 TTL 30 |
| A6 | **단위 완료** | `test_44_와_토큰_실패는_새_토큰으로_백오프_재연결_붙으면_1초로_회차_1번`(대기 1,2,4,8,16,30,30 → 붙음 → 1,2 · 시도마다 새 토큰 · 붙기 전 표시 없음 = 10초) · `test_44_는_거절_붙지_않음` · `test_토큰_발급_실패는_EmrError_그대로` · `test_백오프는_1에서_두_배로_30초까지` |
| A7 | **단위 완료** | `test_목록_다시_읽기는_새_병원_연결_빠진_병원_닫음_접속값_바뀐_병원_재연결` · `test_목록을_못_읽으면_지금_소켓_그대로` |
| A8 | 거의 완료 | compose dev/prod/로컬 listener · `DAY_MEM_LISTENER` · 주소 비면 미지원(`test_소켓_주소가_비면_지원하지_않음`) · vm-deploy · import 경계 통과 · check.sh 는 infra 시험 단계만 pending(환경) |
| A9 | 완료 | 로그 줄(아래) · `test_요약_한_줄에_값_토큰_고객이_없다` |

### R9 로그 줄(그대로 grep 가능)
- `schedule listener started`
- `schedule listener hospitals added=%d removed=%d changed=%d listening=%d unsupported=%d`(첫 읽기 · 변화 때)
- `schedule listener hospital=<id> attached attempt=<n>`
- `schedule listener hospital=<id> disconnected reason=<server|network|ping_timeout> attached_for=<s>s`
- `schedule listener hospital=<id> connect failed reason=<rejected|…> attempt=<n>`
- `schedule listener hospital=<id> token failed status=<401…> error=<SignInLimitExceeded…> attempt=<n>`
- `schedule listener hospital=<id> reconnect in <s>s`
- `schedule listener summary hospital=<id> attached=<bool> events=updated:N,ticketUpdated:N,other:N published=signal:N,reconnect:N bundled=N publish_failed=N kos_calls=N disconnects=N token_failures=N`(60초마다 · 그 주기 수)
- worker: `emr schedules again hospital=<id>`(「한 번 더」 회차) · `emr schedules safety net hospital=<id> attached`(붙은 병원의 60초 안전망 발행)
- payload 값 · 토큰 · 고객 id · 테넌트는 어느 줄에도 없음

## WORK 결정과 다르게 / 덧붙인 곳
1. **⑤ 신호 회차 구별 = taskiq label** — 「리스너는 발행만」 그대로. 표시는 worker 가 남긴다. 단 신호 회차의 건너뜀만 표시해야 지금 규칙(안전망끼리 겹치면 건너뜀)이 바뀌지 않으므로 발행 label `schedule_origin=signal` 을 싣는다. 태스크 이름 · 인자 그대로 · 태스크 함수에 `context = TaskiqDepends()` 기본 인자 추가(직접 부르는 기존 시험 그대로 통과).
2. 다시 잡은 신호 회차 뒤에도 표시가 남아 있으면 1번 더 돈다 — 누가 남겼는지 구별하지 않는다(이벤트를 잃지 않는 쪽 · 회차 멱등). 겹친 경우에만 최대 1회 중복.
3. ⑥ 대기 고객 집합 = 리스너가 `emr_sale_sync.queue_customers` 로 넣음(키 그대로).
4. 「붙어 있음」 TTL 30 · 갱신 10(①) · 백오프(②) · 진입점(③) · 헬스 체크 없음(④) · 안전망 판단 자리 `sync_schedules`(⑦) = 결정 그대로.
5. `ScheduleSignalClosed` 는 오류 코드 없는 일반 Exception — 처음 `EmrError` 하위 + 새 `ErrorCode` 로 했더니 `backend/common/error_codes.py` 가 차트 저장 정형 검증 receipt 의 원천 파일이라 `test_current_formal_sync_receipts_match_reviewed_source` 가 깨짐 → `error_codes.py` 는 되돌림(변경 없음). 화면 · API 로 나가지 않는 리스너 안 흐름 신호라 코드가 필요 없다.

## 실물 재현(P5 — 코디 몫 · DEMO 지점 · 데모 키만 · 명동점 금지)
사용자 로컬 스택을 내리거나 재시작하지 않았다. 리스너를 띄우려면 사용자 스택(DB · Redis)에 붙어야 해서 하지 않았다.
1. `deploy/local.env` 에 `KOS_SCHEDULE_SOCKET_BASE=wss://schedule-socket.kos-solution.com` · `KOS_CLIENT_TAG=local`(이미 있으면 그대로). DB 에는 DEMO 지점 연결만 있어야 한다.
2. A1 전: KOS `get-active-sign-ins` 에서 `(local)` 줄 수를 적는다.
3. `docker compose -f deploy/compose.local.yaml --env-file deploy/local.env --profile app up -d --build listener worker scheduler`(이미지 다시 빌드 — 사용자 결정)
4. `docker compose … logs -f listener` — `schedule listener hospitals added=1 … listening=1 unsupported=0` → `hospital=<DEMO> attached attempt=1` 확인. A1: `get-active-sign-ins` 의 `(local)` 줄 수가 2 와 같음.
5. A2: KOS 웹 DEMO 지점에서 접수 · 메모 1건 → worker 로그 `emr schedules hospital=<DEMO> done` 이 1 ~ 2초 안 · DAY 화면 반영 2초 안. 60초 뒤 summary 에 `events=updated:≥1` · `published=signal:≥1`.
6. A5: worker 로그의 `emr schedules hospital=<DEMO> done` 간격 = 60초 근처 + `emr schedules safety net hospital=<DEMO> attached`. `docker compose … stop listener` → 30초 안에 10초 간격으로 복귀(SIGTERM 이면 바로 — 표시를 지움) · `start listener` → `attached` 줄 + 바로 회차 1번 → 다시 60초.
7. Redis 확인(선택): `day:emr:schedule_signal:attached:<DEMO>` TTL ≤ 30.

## 코디가 확인할 것
- **호스트 디스크 꽉 참**(`/System/Volumes/Data` 100% · 0.5 ~ 2.5GB) → Docker 멈춤 · check.sh infra 시험 미실행. 디스크 정리 뒤 `./scripts/check.sh` 1회 필요.
- `docs/development/deployment.md` 의 Key Vault 비밀 표 · 메모리 표에 `day-<env>-kos-schedule-socket-base` · `DAY_MEM_LISTENER` 줄 추가 필요 — allowed_paths 밖이라 손대지 않음.
- VM 메모리 상한 합계 2802 → 3378MB(listener dev 192 + prod 384) — VM 크기 여유 확인.
- 배포 전: Key Vault `day-dev/prod-kos-schedule-socket-base` 추가(없으면 리스너는 떠 있지만 연결 안 함 · 10초 폴링 그대로).
- 의존성 추가 없음(websockets 17.4 · taskiq 0.12.6 기존) · migration 없음.

---

## 추가 지시 2 — 코드 검수 WARN 반영(`backend-instructions-2.md` · `review-report-2.md`)

상태: done · 커밋 · push 없음 · infra 시험은 돌리지 않음(디스크)

| 항목 | 고친 것 | 시험 |
|---|---|---|
| **W1** 1초 창 경계 | `schedule_listener.py` — 창 = `_window_open` 표시. `_fire` 가 1초 대기 **뒤 발행 전에** 창을 닫는다 → 발행을 기다리는 동안 온 이벤트는 새 창 · 새 발행. 동시에 도는 발행 task 는 `_fires` 집합(닫을 때 모두 취소) | `test_발행을_기다리는_동안_온_이벤트는_묶이지_않고_새_창을_연다` — 돌연변이(발행 뒤 닫기)에서 실패 확인 |
| **W7** 10초 갱신 시험 | 코드 변경 없음(갱신 자리 `_keep_marked`) | `test_붙어_있는_동안_표시를_10초마다_다시_쓴다` — 갱신 줄을 지운 돌연변이에서 실패 확인 |
| **W3** 발행 실패 | 발행 실패면 그 병원 「붙어 있음」을 **지우고**(재시도 루프 없음) 갱신을 두 주기(20초) 쉰다 — 갱신이 10초 안에 다시 써 버리면 10초 주기 판단이 표시 없음을 못 볼 수 있어서. 소켓은 그대로 · 20초 뒤부터 다시 표시 → 60초 | `test_발행이_실패하면_붙어_있음을_지우고_두_주기_다시_쓰지_않는다`(지움 · 실패 수 · 표시 시각 20 · 30초) — 돌연변이(갱신 제거)에서도 실패 |
| **W5** 로그 값 | 코드 변경 없음(이미 상태 코드 · 오류 이름만) | `test_끊김_토큰_실패_대기_고객_실패_로그에_값이_없다` — 토큰이 든 오류 메시지 · visitorId 가 든 예외 · 테넌트 값이 로그 · 요약 줄에 없음, `token failed status=401 error=SignInLimitExceeded` · `queue customer failed: ConnectionError` · `disconnected reason=network` 는 있음 |
| **W6** 문서 | `docs/development/deployment.md` — compose 표에 listener · `compose.env` 줄에 `DAY_MEM_LISTENER`(dev 192m · prod 384m · 합계 dev 1152m · prod 2176m · Caddy 포함 3378m) · 선택 비밀 문단에 `day-<env>-kos-schedule-socket-base`(비면 연결 안 함 · 10초 폴링). 이 문서에는 따로 된 메모리 표가 없어 compose.env 줄에 적음. 루트 `AGENTS.md` runtime 에 `listener.py` 줄 | 기존 docs 검사 통과(devtools · deploy) |

### 검증
- `./scripts/test.sh --pure backend/tests/day/emr backend/tests/deploy backend/tests/architecture backend/tests/devtools` — **1188 passed**, 159 deselected
- `test_schedule_listener.py` 11 passed(새 4개 포함) · ruff check · format --check(backend) · mypy(만진 파일) 통과
- 돌연변이 2개(갱신 제거 · 발행 뒤 창 닫기) 각각 새 시험이 잡음 — 확인 뒤 원래대로

### 후속(코드 변경 없음 — 기록만)
- **W4** 깜빡임(붙자마자 끊김 반복)이면 백오프가 매번 1초로 돌아가 병원마다 초당 ≈ 토큰 발급 1 + 재연결 회차 1. 계약(R6 · OQ-KS-5)대로 · 「붙은 뒤 N초 유지되면 초기화」는 사용자 후속 결정 거리. 요약 줄 `disconnects` · `published=reconnect` 로 보이고, 되돌리기는 `compose stop listener`(30초 안 10초 폴링).
- **W2** `run_passes` 상한(3)을 다 쓴 뒤 마지막 회차 도중 남은 「한 번 더」 표시는 TTL 60초 안의 다음 회차(붙은 병원은 안전망 ≤ 60초)가 가져간다 — 유실 아님 · 쓰기 큐 선례와 같음. 붙기 전 시간 초과를 `ping_timeout` 으로 적는 것 · R9 회차 쪽 KOS 호출 수 미집계도 기록만.

---

## 추가 지시 3 — 확인 대기 줄이기(`backend-instructions-3.md`)

상태: done · base 커밋 `bca8fdd1` 위 워크트리 변경만(커밋 · push 없음) · 로컬 실물 스택(`.run/` · 11240 · listener/worker/scheduler) 프로세스는 건드리지 않음 — **코디가 재시작해야 반영된다**

### ① 묶음 = 즉시 발행 + 뒤따르는 것만 묶기(R4 · OQ-KS-2 바뀜)
- `backend/day/services/schedule_listener.py` — 창이 닫혀 있을 때 온 요청 = **바로 발행**하고 1초 창을 연다(창 길이는 첫 요청 시각부터). 창 안 요청은 표시만(`_trailing`) → 창 끝에 **1번 더**(없으면 발행 없음 · 묶음당 최대 2번). W1 유지 — 끝 발행 **전에** 창을 닫아, 끝 발행을 기다리는 동안 온 이벤트는 새 창(즉시 발행). 발행 실패 처리(W3 — 표시 지움 · 20초 갱신 쉼)는 즉시 · 끝 발행 모두 같음(`_publish`). 「한 번 더」(worker)는 그대로.
- 집계 필드 의미(요약 줄 `published=signal:N,reconnect:N,trailing:N bundled=N`):
  - `signal` = 창이 닫혀 있을 때 온 이벤트의 즉시 발행 · `reconnect` = 붙을 때 즉시 발행 · **`trailing`(새)** = 창 끝 1번 더
  - `bundled` = 창 안에 와서 자기 발행이 없던 요청 수(뜻 그대로 — 이 요청들은 묶음마다 `trailing` 1번으로 처리). 줄어든 발행 수 = `bundled − trailing`.
- 시험(`test_schedule_listener.py`): `test_창이_닫혀_있을_때_온_이벤트는_바로_발행한다` · `test_창_안_여러_이벤트는_창_끝에_1번만_더` · `test_창_안_이벤트가_없으면_창_끝_발행이_없다` · `test_창이_끝난_뒤_이벤트는_다시_바로_발행한다` · W1 시험을 새 규칙으로 고침 `test_창_끝_발행을_기다리는_동안_온_이벤트는_묶이지_않고_새_창을_연다` · 백오프 시험은 묶음 창 대기를 거르는 조건만 고침.
- ⚠ SPEC-012 R4 · OQ-KS-2 · 케이스 매트릭스 문장 갱신은 SPEC 몫(코디).

### ② worker 연쇄 쓰기 즉시 발송 깨우기
- 새 `backend/day/services/outbox_wake.py` — `note(병원)`(ContextVar · `waking()` 밖이면 아무것도 안 함) · `waking()`(감싼 몸통이 끝난 뒤 = commit · 잠금 해제 뒤 모은 병원마다 `outbox_kick.send_now` → `send_outbox_hospital` 1번 · 예외로 끝나도 깨움 · 취소는 안 깨움 · 발행 실패 · 시간 초과(1초)는 `send_now` 가 로그만).
- 걸 자리: `emr/outbox_persistence.py`(`enqueue`)에 바로 걸면 한 곳이지만 그 파일은 **차트 저장 정형 검증 receipt 의 원천 파일**이라(앞 `error_codes.py` 와 같은 함정) 서비스 쪽 넣는 자리에 `note` 를 둠.
- 감싼 worker 진입:
  - `backend/day/services/emr_sync.py` `_run` → `waking()` 안에서 `_run_locked`(잠금 · 상한 · 몸통). 모든 `run_job` 회차(일정 · 쓰기 큐 · 기준 정보 · 메뉴 · 오늘 구매 · 날짜 최신화 · 문진 · 지난 구매 · kos_keys)가 지나는 한 곳. 쓰기 큐 회차가 깨운 발행은 잠금을 놓은 뒤라 다음 회차가 바로 잡거나, 이어 도는 회차와 겹치면 `skipped_locked` → 「다시 돌 것」 표시(기존 `_run_outbox_passes`).
  - `backend/day/tasks/ext_refresh.py` `refresh_ext` → `waking()`(세션 · 시간 상한 밖 — 세션을 닫은 뒤 깨움).

#### 전수 목록 — `outbox.enqueue` 부르는 곳 30곳(grep `outbox.enqueue(` · `await _enqueue(`)
| 파일:줄(함수) | 누가 부르나 | 깨움 |
|---|---|---|
| `services/kos_calls.py:410`(`_queue_flow` — KOS 수락 → 바로 시작) | `kos_calls.apply` ← `emr_sync.run_schedules` · `emr_sync._apply_detail`(쓰기 큐 연쇄) · `ext_sync.refresh_date/refresh_visit`(ext_refresh 태스크) — **worker** | **넣음** `note` |
| `services/board_rooms.py:354 · 381`(`follow_room_assign` — 방 배정 확인 뒤 카드 방 넣기 · 다음 묶음) | `emr_sync.run_schedules:344` · `emr_sync._chain_room_assign:613` · `write_confirm.py:339` — **worker** | **넣음** `note`(두 자리) |
| `services/board_room_assign.py:320`(`_enqueue` ← `complete_room_assigns:457 · 526`) | `complete_isolated` ← `emr_sync.run_schedules:347` — **worker**(실측 「room assign auto complete … queued=1」) | **넣음** `note` |
| `services/board_room_assign.py:647`(`chain_complete`) | `board_rooms.follow_room_assign:372`(worker) · `reservation_care_writes.py:547`(화면) | **넣음** `note`(화면 경로는 `waking()` 밖 → 아무것도 안 함 · 화면은 이미 `send_now`) |
| `services/board_transactions.py:424`(`_finish`) | 화면 조작 | 안 넣음 — 화면 경로 · 이미 `send_now`(:427) |
| `services/staff_role_management.py:128 · 169 · 214` | 설정 화면 | 안 넣음 — 화면 · `send_now`(:144) |
| `services/room_settings.py:126 · 201 · 241 · 276 · 323 · 373 · 439` | 설정 「시술실 관리」 화면 | 안 넣음 — 화면 · `send_now`(:142) |
| `services/catalog_handoff.py:154`(`start`) | 화면 | 안 넣음 — `send_now`(:177) |
| `services/reservation_notice.py:209`(`save`) | 화면 | 안 넣음 — `send_now`(:224) |
| `services/ext_charty.py:151`(`start_consultation`) | ext API(`routers/api/ext.py:366`) | 안 넣음 — ext 쓰기는 `ext_writes` 쪽 `send_now`(:179) 경로 |
| `services/image_writes.py:66 · 103` | `visit_photos` · `pen_charts` · `passport_scan`(화면 · 앱) | 안 넣음 — 각 `send_now`(visit_photos:287 · 431 · pen_charts:379 · 546 · passport_scan:354) |
| `services/reservation_write_base.py:287`(`queue_writes`) | 예약 화면 · 요청 처리 | 안 넣음 — `send_now`(:345 · 347) |
| `services/customer_personal.py:72` | `ext_writes` · `passport_scan` · `customer_profile`(화면 · ext) | 안 넣음 — 각 `send_now` |
| `services/reservation_care_writes.py:115`(`_plan_all`) | 예약 화면 | 안 넣음 — `reservation_write_base` `send_now` |
| `services/memo_writes.py:62 · 92 · 127 · 186` | `customer_visit_memos` · `checkout_submission` · `ext_writes`(화면 · ext) | 안 넣음 — 각 `send_now`(customer_visit_memos:286 등) |
| `services/consultation_checkout.py:579`(`_queue`) | 화면 | 안 넣음 — `send_now`(:596) |
| `services/checkout_submission.py:275`(`_queue_purchase`) | 화면 | 안 넣음 — 화면 경로 `send_now` |
- 확인한 worker 태스크 전부(`day/tasks/*`): emr(일정 · 기준 정보 · 오늘 구매 · 문진 · 날짜 최신화 · 쓰기 큐 · 지난 구매 — 모두 `emr_sync._run` 경유) · `ext_refresh` · `photos`(가져오기 — 큐에 안 넣음) · `chat` · `notifications`(푸시 — 큐에 안 넣음).
- 시험(새 `backend/tests/day/emr/test_outbox_wake.py` · 가짜 브로커): `test_회차_안_방_배정_자동_완료_쓰기가_큐에_들어가면_끝난_뒤_발송_발행`(`emr_sync.run_job` 안에서 `board_room_assign._enqueue` → 회차 중 발행 0 · 끝난 뒤 `day.emr.send_outbox_hospital` 1) · `test_감싼_몸통이_넣은_병원마다_끝난_뒤_한_번_발행` · `test_화면_경로는_따로_깨우므로_note_만으로는_발행하지_않는다` · `test_몸통이_예외로_끝나도_깨우고_예외는_그대로` · `test_발행_실패는_로그만`
- 주의: 쓰기 큐 회차 자체가 연쇄로 넣고 같은 회차에서 이미 보낸 경우(`_chain_room_assign` 의 `send_pending(visit_id)`)도 깨움이 1번 나간다 — 할 일 없는 발송 회차 1번(unknown 행 없으면 KOS 호출 없음).

### ③ 종료 로그
- `ScheduleListener.close()` → `schedule listener stopped hospitals=<N> attached_cleared=<붙어 있던 수>` 한 줄(SIGTERM/SIGINT → `run` 의 finally → `close`).
- 시험 `test_종료하면_stopped_한_줄에_지운_병원_수`

### 검증
- `./scripts/test.sh --pure backend/tests/day/emr backend/tests/day/board backend/tests/deploy backend/tests/architecture backend/tests/devtools/test_verification_sync.py` — **1088 passed**, 678 deselected
- `test_schedule_listener.py` 15 · `test_outbox_wake.py` 5 passed
- ruff check · format --check(backend) · mypy 전체 967 파일 · Taut audit 0 / check 0(assurance complete · 진단 0) — 통과
- Docker infra 시험은 돌리지 않음(지시 · 디스크)

### 변경 파일(추가 지시 3)
`backend/day/services/schedule_listener.py` · `backend/day/services/outbox_wake.py`(새) · `backend/day/services/emr_sync.py` · `backend/day/services/kos_calls.py` · `backend/day/services/board_rooms.py` · `backend/day/services/board_room_assign.py` · `backend/day/tasks/ext_refresh.py` · `backend/tests/day/emr/test_schedule_listener.py` · `backend/tests/day/emr/test_outbox_wake.py`(새)

---

## 추가 지시 4 — 묶음 창 1.0 → 0.3초(사용자 「더 줄여야」)

상태: done · 워크트리 변경만 · 로컬 스택 안 건드림(재시작해야 반영)

- `backend/day/services/schedule_listener.py` `BATCH_SECONDS = 0.3`(주석 · 독스트링 「1초」 → 「0.3초」). 창 안 이벤트의 끝 발행 = 창을 연 즉시 발행 뒤 0.3초. 첫 이벤트는 여전히 즉시 발행.
- 시험: 기존 시험은 창을 0.05초로 고정해 돌아 값과 무관 · 새 `test_묶음_창은_0_3초`(고정 전 값을 모듈 읽을 때 잡아 확인) · 독스트링 정리.
- **부하 상한 전제 확인(코드)**: 회차는 병원마다 하나만 돈다 — `emr_sync._run_locked`(`emr_sync.py:222-229`)가 `day:lock:emr:schedules:<병원>` 을 `SET NX` 로 잡고 못 잡으면 **DB · KOS 를 만지기 전에** `skipped_locked` 로 돌아가며(연결 조회 `_connection` 은 잠금 뒤), 신호 회차의 건너뜀은 「한 번 더」 표시 1개로만 남고(`schedule_signal_marks.run_passes` · 키 하나 · 여러 번 와도 1개) 잡은 회차가 끝에 최대 `SCHEDULE_PASSES=3` 번까지 이어 돈다. 건너뛴 태스크는 `_schedules_once` 의 뒤 단계(오늘 구매 · 문진 발행 · KOS 키 보충)도 `status != "done"` 이라 하지 않는다. → 창을 줄여 발행(병원당 최대 0.3초에 2번)이 늘어도 늘어나는 것은 큐 메시지 + Redis 명령 몇 개뿐이고, KOS · DB 를 치는 회차는 「도는 1개 + 이어 돌 1번」으로 막힌다 — 전제 맞음. 단 조용하지 않은 병원은 회차가 끝나자마자 다음 회차가 이어 도는 「연속 회차」가 될 수 있다(회차 빈도 상한 없음 = SPEC R9 그대로 · 요약 줄 `published` · worker `emr schedules again` 로 본다).
- 검증: `./scripts/test.sh --pure backend/tests/day/emr` — **450 passed**, 155 deselected · ruff check · format --check(backend) · mypy(만진 파일) 통과

---

## 추가 지시 6 — WP0 계측(단계별 시간 로그)

상태: done · 규칙 변경 없음 · 커밋 없음 · 로컬 스택 안 건드림(코디 재시작 뒤 측정)

**원칙**: 회차마다 기존 「done」 줄 **한 줄**에 붙임(줄 수 늘리지 않음) · 단계 이름 · ms · 횟수만(값 · 토큰 · 고객 · KOS id 없음). ⚠ 차트 저장 **정형 검증 원천 파일**(`write_confirm.py` · `outbox_delivery.py` · `sync_tasks.py` · `common/db/session.py` · `common/logs.py` · `runtime/main.py` 등 54개)은 고치면 receipt 시험이 깨져 **그 바깥(호출하는 쪽 · 어댑터)에서 잰다**.

| 대상 | 어디서 | 줄 · 이름 |
|---|---|---|
| 회차 묶음 | 새 `day/emr/stage_timings.py`(ContextVar 묶음 · `timed` · `measure` · `count`) · `emr_sync._run` 이 `scope()` · `_run_locked` 의 done / timed out / failed 줄 끝에 `timing total=…ms …` | 모든 `run_job` 회차(일정 · 쓰기 큐 · 매출 · 문진 · 날짜 등) |
| 일정 회차 단계 | `emr_sync.run_schedules` | `kos_read`(fetch_schedules) · `apply`(apply_schedules 전체) · `hospital_lock_wait` · `visit_lock_wait` · `visits_locked=N`(`sync_schedules.py` 잠금 두 곳) · `confirm`(outbox.confirm) · `commit` |
| 쓰기 큐 회차 단계 | `emr_sync.run_outbox` | `settle_unknown` · `send`(패스마다 `send=Nx…ms`) · `kos_write`(KOS POST · `KosAdapter.send` writer 호출) · `chain` · `confirm`(confirm_sent 전체) · `kos_read_visit`(다시 읽기 KOS GET · `ext_reads.fetch_ext_visit`) · `hospital_lock_wait`(다시 읽기 반영이 회차 뒤 줄 선 시간 · `ext_sync._save_scoped_schedules`) |
| event loop · DB 풀 | 새 `day/bootstrap/runtime_watch.py` · worker = 새 `day/tasks/watch.py`(`WORKER_STARTUP`) · 리스너 = `run_listener` | 60초마다 `runtime watch service=worker loop_lag_max_ms= loop_lag_slow=(≥100ms 수) samples= db_pool_max_out= db_pool_limit=` — 풀은 **대기 ms 대신 점유 최대/한도**(대기를 바로 재려면 `session.py`(원천 파일) 수정 필요) |
| 리스너 이벤트 → 발행 | `schedule_listener` | 요약 줄 끝 `publish_lag_ms(avg/max)=now:a/m,trailing:a/m`(즉시 = 이벤트 도착 → kiq 끝 · trailing = 첫 창 안 이벤트 → 끝 발행) |
| API 결과 기다림 | `write_results.wait` | 쓰기마다 `write result wait status= waited_ms= polls= handoff=`(조작 id 없음) |

- 리팩토링 1건: `emr_sync.py` 700줄 제한(707) — 쓰기 큐 연쇄의 상세 반영 `_apply_detail` 을 `kos_calls.apply_detail` 로 옮김(동작 같음 · `emr_sync._apply_detail` 별칭 유지 — 시험 지원 코드가 씀).
- 못 잰 것: 보낸 뒤 전이 · `_confirm_now` 의 방문 잠금 대기(`outbox_delivery.py` 원천 파일) — `send` 시간에 포함돼 보임. 화면 조작 transaction 의 `writable_visit` 잠금 대기(API) — 이번 범위 밖(필요하면 다음 판).
- 시험: 새 `test_stage_timings.py` 5(묶음 밖 no-op · 한 줄 형식 · 회차 done 줄 1개에 단계 · 값 없음 · 결과 기다림 줄 · 프로세스 상태 줄) · 리스너 요약 줄 · 즉시 발행 지연 검사 추가.
- 검증: `./scripts/test.sh --pure backend/tests/day/emr backend/tests/day/board backend/tests/day/notifications backend/tests/architecture backend/tests/deploy backend/tests/devtools/test_verification_sync.py` **1113 passed** · mypy 971 파일 · ruff · format · Taut audit 0 / check 0
- 변경 파일(6): `day/emr/stage_timings.py`(새) · `day/bootstrap/runtime_watch.py`(새) · `day/tasks/watch.py`(새) · `day/tasks/__init__.py` · `day/services/emr_sync.py` · `day/services/kos_calls.py` · `day/emr/sync_schedules.py` · `day/services/ext_sync.py` · `day/emr/kos/__init__.py` · `day/emr/kos/ext_reads.py` · `day/services/schedule_listener.py` · `day/services/write_results.py` · 시험 `test_stage_timings.py`(새) · `test_schedule_listener.py`

---

## 추가 지시 7 — WP1 · WP2 · WP3 (SPEC-000 개정 ⑭ · SPEC-012 고침 5)

### WP1 — 확인을 회차 잠금에서 떼기 + 옛 스냅샷 가드 — done

- `backend/day/emr/sync_schedules.py` `apply_schedules(..., hospital_lock: bool = True)`:
  - `hospital_lock=False` → 병원 잠금(`day:ext-write`) 안 잡음 · 방문 잠금(`lock_visits` — 그 스냅샷의 방문만)은 그대로.
  - **옛 스냅샷 가드**(회차 = `hospital_lock=True` · `snapshot_started_at` 있을 때): 방문 잠금을 잡은 **뒤** `confirmed_since(session, 방문들, snapshot_started_at)` — `external_outbox.status = confirmed AND updated_at >= 스냅샷 시작` 인 방문은 **이번 회차에서 그 방문을 통째로 안 씀**(방문 행 · 단계 이력 · 요청 시술 · 점유 · 작업 · 상담) · 반환 dict(확인 대상)에서도 빠짐 · 계측 `visits_guarded=N`. 사라짐 판정(`mark_absent`)은 `visit_ids`(전부)를 그대로 써서 가드된 방문이 「사라짐」 되지 않음.
  - 칸 범위(WORK 몫) = **방문 통째** — expect 키(방문 칸 이름 · `reservation` 묶음 · `tasks`)를 DB 칸으로 1:1 옮기는 표가 없어 칸 단위는 빠뜨릴 위험이 큼 → 그 방문을 한 회차 건너뛰고 다음 회차(KOS 원장)가 맞춘다. 같은 시각(`updated_at == 스냅샷 시작`)은 가드 쪽(`>=`).
- `backend/day/services/ext_sync.py` `_save_scoped_schedules(..., hospital_lock=True)` · **`save_visit_snapshot`(쓰기 확인 경로 = `write_confirm._read_visit` · 상담 메모 확인 `memo_writes.check_consultation_memo`) → `hospital_lock=False`**. 이때 KOS 키 보충(`apply_kos_keys` — 안에서 병원 잠금)은 하지 않음 → 그 방문이 든 다음 일정 회차의 보충(`_kos_keys`)이 채움. ext 다시 읽기(`refresh_customer` · `refresh_visit` — 화면 요청)는 병원 잠금 그대로.
- 손대지 않은 것(정형 검증 원천 파일): `write_confirm.py` — CALL 쓰기 확인의 상태 전이(`_settle_in`)는 원래 **방문 잠금만**이라 WP1 의 병원 잠금 대기는 `save_visit_snapshot` 하나였다. 종류별 확인(공지 · 사진 · 직원 · 시술실 설정 등 `_shared_factory`)은 병원 잠금 그대로 — 방문 없는 쓰기 · 드묾.
- 교착 검토: 확인 경로 = (외부 참조 · 고객 행) → 방문 잠금(병원 잠금 없음) · 회차 = 병원 → (행) → 방문 · 화면 = 병원 → 방문 / 방문. 확인은 한 방문 · 같은 단계 순서라 회차와 고리가 안 생김. 드문 고리: 확인이 고객 행을 잡은 채 방문 잠금을 기다리는데, 화면 조작이 그 방문 잠금을 쥔 채 같은 고객 행을 쓰는 경우 → PG 가 교착을 끊고 확인 읽기가 실패 → 1초 뒤 다시 읽기(§2.2.3)가 메움.
- 시험(새 `backend/tests/day/emr/test_snapshot_guard.py` · infra 3):
  - `test_스냅샷_시작_뒤_확인된_쓰기의_방문은_옛_값으로_덮지_않는다` — 회차 스냅샷 T0 → 확인 T1(방문 새 메모 · 행 confirmed) → 회차 반영(옛 메모) ⇒ 그 방문은 새 메모 · 다른 방문은 반영
  - `test_확인보다_뒤에_시작한_스냅샷은_그대로_반영한다` — KOS 원장
  - `test_쓰기_확인_사본_반영은_회차가_쥔_병원_잠금을_기다리지_않는다` — 회차 transaction 이 병원 잠금을 쥔 채 열려 있어도 `save_visit_snapshot` 3초 안 commit (돌연변이: `hospital_lock=True` 로 되돌리면 TimeoutError 로 실패 확인)
- 추가 지시 3 회귀 1건 고침: `tests/day/board/test_board_room_hold.py::test_만들기_확인_뒤_카드_방_넣기를_잇고_다음_회차는_닫지_않는다` — 회차가 넣은 방 넣기를 `outbox_wake` 가 회차 끝에 바로 발송(개정 ⑬ 의도)해 시험의 가짜 KOS 가 즉시 확인 → 「반영 대기」를 보던 시험이 깨짐. 시험을 `kos_hold`(가짜 KOS 붙잡기)로 바꾸고 「회차 끝 발송 깨움」 assert 를 더함(지시 3 때 board infra 는 안 돌렸었음).
- 검증: `./scripts/test.sh backend/tests/day/emr backend/tests/day/board backend/tests/day/notifications`(**infra 포함**) **1337 passed · 1 failed → 위 1건 고친 뒤 그 파일 20 passed** · `test_snapshot_guard.py` 3 passed · pure `architecture · devtools/test_verification_sync · day/emr` 865 passed · mypy 972 · ruff · format

### WP2 — 일정 회차 = 바뀐 방문만 잠금 · 반영 + 병원 단위 단계만 짧게 병원 잠금 — done

- 새 `backend/day/services/schedule_fingerprints.py` — 방문 지문 = `NormalizedVisitData`(고객 · 작업 · 점유 · 상담 포함) repr 의 sha256 앞 16자리 + salt(「방 배정」 기타 작업 id). Redis 해시 `day:emr:visit_fp:<병원>`(필드 = KOS 일정 id) · **transaction 밖**에서 견줌 · 반영 commit **뒤에만** 적음 · 묶음 수명 60초(처음 적을 때만 `EXPIRE NX` → 적어도 1분에 1번 전부 반영 = DAY 쪽 어긋남 치유) · Redis 실패 = 전부 반영(지금과 같음).
- `backend/day/emr/sync_schedules.py` `apply_schedules(..., only=바뀐 방문, guard_confirmed=)` — `only` 밖 방문은 고객 · 참조 · 잠금 · 반영 전부 건너뜀(열린 쓰기 — pending · sent · unknown — 가 있는 방문은 확인을 위해 넣음 `_open_write_visits`) · 계측 `visits_unchanged=N`. 새 `reconcile_absent_visits(…, also_seen=)` — 사라짐 = 스냅샷의 **모든** 방문(+ 매핑 못 한 일정 · 방문 단계가 반영한 방문)을 「본 것」으로(기존 판정과 같음).
- `backend/day/services/emr_sync.py` `run_schedules` = **두 transaction**:
  1. 방문 단계(병원 잠금 없음): 바뀐 방문만 `apply_schedules(hospital_lock=False, guard_confirmed=True, only=…)` · 규칙 40 KOS 호출 · `outbox.confirm` · 방 배정 연쇄(follow) · 귀가/작업 취소 재읽기 표시 · 실패 메시지 · 확인된 조작 DAY 반영(그 방문만) → commit → 반영한 방문 지문 적기
  2. 병원 단계(새 `backend/day/services/emr_schedule_hospital.py` `apply_hospital_steps`): **병원 잠금** → 사라짐 · 공지 · 동행 정리 · 「방 배정」 자동 완료(규칙 41 · 후보 방문만 잠금 — 잠금 순서 병원 → 방문 = 화면 조작과 같음) · 예약 요청 정리 · 6초 뒤 끝난 화면 쓰기 알림 → commit. 사라짐이 생기면 지문 지움(같은 값으로 다시 보인 방문도 되살아나게).
  - 기준 정보 회차(`run_master`)가 끝나면 지문 지움(직원 · 구역 · 방 참조가 바뀔 수 있어 다음 일정 회차는 전부).
- 바뀐 점(코디 확인): ① 일정 회차의 commit 이 2개 — 병원 단계가 실패해도 방문 단계(반영 · 확인)는 남고 다음 회차가 병원 단계를 다시 ② 규칙 41 자동 완료가 방문 단계 commit **뒤** 병원 단계로 옮김(「confirm · follow 뒤」 순서 X3 그대로 — 연쇄 ①② 는 반영 대기로 보여 건너뜀) ③ 안 바뀐 방문의 `external_ref.synced_at` 은 그 회차에 안 올라감(바뀔 때 · 1분마다 전부 반영 때 올라감).
- 교착 검토: 방문 단계 = (고객 · 참조 행) → 바뀐 방문 잠금(병원 잠금 없음 — 확인 경로와 같은 순서) · 병원 단계 = 병원 → 후보 방문(화면 · ext 쓰기와 같은 순서). 방문 단계가 병원 잠금을 쥔 채 방문을 기다리는 일은 없다.
- 시험(새 `backend/tests/day/emr/test_schedule_changed_only.py` 5): 지문 같음/다름/salt · 적은 지문 견주기 · 수명은 처음만 · 지움 · Redis 실패 = 전부 · (infra) 같은 스냅샷 두 번째 회차 = 방문 0 반영 · 한 방문만 바뀌면 1 · 스냅샷에서 빠진 방문 사라짐 → 같은 값으로 다시 보이면 되살아남.
- 고친 것: 첫 판에서 board 시험 9건 실패 — 가짜 `apply_schedules`(시험)가 일정 id 없는 방문을 돌려줘 지문 적기에서 KeyError · 기준 정보가 들어온 뒤 같은 스냅샷을 다시 반영하지 않음(→ 기준 정보 회차 뒤 지문 지움) — 둘 다 고침.
- 검증: **`./scripts/test.sh`(전체 · infra 포함) 4003 passed** · mypy · ruff · format

### WP3 — 쓰기 큐 발송 = 순서 키(방문) 단위 병렬 — done

- 새 `backend/day/services/outbox_keys.py`:
  - `send_by_key` — 보낼 쓰기(pending)가 있는 **방문마다 따로 · 동시에**(`KEY_CONCURRENCY = 4` · 세마포어) 「보내기(`send_pending(visit_id=…)`) → 연쇄 → 바로 다시 읽기(`confirm_sent`)」를 `SEND_PASSES` 번까지(지금 회차의 반복 그대로 · 같은 방문 안은 seq 순서 · 앞 조작 확인 전 뒤 조작 안 보냄).
  - 방문 단위 Redis 잠금 `day:lock:emr:outbox:<병원>:visit:<방문>` · 잡지 못하면 방문 단위 「다시 돌 것」(`day:outbox:dirty:<병원>:visit:<방문>` · 60초) → 쥔 쪽이 끝나며 이어 돎(상한 3).
  - 방문 없는 쓰기(공지 · 시술실 설정 · 직원 관리)는 방문 단위가 끝난 뒤 병원 단위로 한 번(지금 방식).
  - 같은 행 이중 발송 없음 — `outbox_delivery._send_one` 이 보내기 전 `pending → sent` 를 조건부로 잡은 쪽만 보냄(W7 a · 기존). 같은 방문을 두 발송이 동시에 보면 늦은 쪽은 잡기 실패 → 그 키를 멈춤.
- `backend/day/services/emr_sync.py` `run_outbox`:
  - 병원 회차(병원 잠금 · 「다시 돌 것」 그대로 — W12 시험 그대로 통과) = `unknown` 마무리 · `sent` 방치 정리(`outbox.fail_stale` 한 번 — 전엔 첫 `send_pending` 안) · `send_by_key(unbound=True)` · 실패 메시지 · `finish_round` · 신호.
  - **병원 회차가 이미 돌고 있으면**(바로 보내기가 겹침 — `skipped_locked`) 보낼 쓰기가 있는 방문이 있을 때 `send_by_key`(방문만)를 바로 돈다 — 그 회차가 잡은 방문은 방문 잠금이 건너뜀. → 다른 환자 쓰기가 앞 환자 확인(최대 6초)을 기다리지 않는다.
  - `SEND_PASSES` · `CHAIN_NESTED_MAX` 는 `outbox_keys` 로 옮김(emr_sync 700줄 제한).
- F1(같은 방문 앞 쓰기 확인 전 409)은 화면 쪽 그대로 — 손대지 않음.
- 계측: 쓰기 큐 회차 done 줄에 `keys=N`(돈 방문 수) · 방문마다 `send` · `kos_write` · `confirm` 이 쌓임.
- 시험(새 `backend/tests/day/emr/test_outbox_keys.py` · infra 2):
  - `test_다른_방문의_쓰기는_앞_방문_보내기를_기다리지_않는다` — 발송 순서상 먼저인 방문의 KOS 보내기를 멈춘 채 다른 방문의 쓰기가 보내지고 confirmed · 그 뒤 풀면 둘 다 confirmed · sent 2. **돌연변이 `KEY_CONCURRENCY = 1` 이면 실패 확인**(되돌림).
  - `test_같은_방문을_다른_발송이_돌고_있으면_건너뛰고_다시_돌_표시` — 방문 잠금을 다른 쪽이 쥐면 건너뛰고 방문 단위 「다시 돌 것」을 남김.
- 검증: **`./scripts/test.sh`(전체 · infra) 4003 passed**(WP3 코드 · 새 시험 2개는 따로 2 passed) · Taut audit 0 / check 0 · pure architecture · devtools 635 passed · mypy 977 · ruff · format.

### 추가 지시 7 — 남은 것 · 주의
- 실물 재측정은 코디 몫(스택 재시작 필요 — WP0 계측 줄로 단계별 시간 확인).
- 일정 회차가 두 transaction(WP2) · 쓰기 큐가 방문 병렬(WP3) — 화면 · API 계약 · migration 변경 없음.
- 정형 검증 원천 파일(`write_confirm.py` · `outbox_delivery.py` · `sync_tasks.py` 등)은 이번 판 모두 손대지 않음(`test_verification_sync` 통과).
- 종류별 확인(공지 · 사진 · 직원 · 시술실 설정)은 여전히 병원 잠금 — 원천 파일 안이라 그대로.

---

## 추가 지시 8 — 수정 후 실측(요약 · 상세 `measure-after/summary.md`)
- 성공 46건 중간값 1209ms · 최대 4667ms → 목표(1s · 1.5s) 미달. 원인 = 확인 다시 읽기 1초 간격(확인 27건 중 17건 > 1s · KOS 쓰기 165ms · 읽기 88ms). 확인 경로 병원 잠금 대기 0(WP1) · 일정 회차 0.7s.
- 로그인 = 사용자 승인으로 가장 오래된 세션 1개 해제(macOS Chrome · 426분 전). 측정 세션은 로그아웃하지 않음(그 DEMO 계정 KOS 자리 1개 사용 중).

## 추가 지시 9 — 확인을 소켓 이벤트로 · 다시 읽기 간격 · 결과 폴 0.1초 — 코드 done(재측정은 코디 재시작 뒤)

| 항목 | 고친 것 |
|---|---|
| 소켓 이벤트 확인 | `emr/kos/schedule_socket.py` `signal_of` — `updated` 의 원본 일정을 `NormalizedScheduleSignalData.schedule`(repr · 비교 제외 · 로그 없음)에 · `EmrAdapter.signal_visit`(기본 None) · KOS = `mapper.visit`. 리스너(`schedule_listener`)가 `updated` 마다 원본 일정을 **봉해**(`encrypt_value` — 큐에 고객 값 평문 없음 · `ext_refresh` 선례) 새 태스크 `day.emr.confirm_visit_hospital(hospital, sealed)` 로 바로(묶지 않음 · 회차 발행은 그대로). 새 `services/schedule_signal_confirm.py` — 연결 · 방문 찾기 → **열린 쓰기(sent · unknown) 있을 때만** → 옛 이벤트 가드(이벤트 `updatedDateTimeUtc` < 그 방문 열린 쓰기의 가장 이른 보낸 시각이면 버림 · 시각 없으면 버림) → **그 방문 잠금만** → 일정 회차와 같은 `outbox.confirm(그 방문)` → 「방 배정」 연쇄(`follow_room_assign`) → `write_settle.apply_stages(only=[방문])` → commit → 화면 신호. 사본 반영 없음. 안 맞으면 아무것도 안 함(`decide_on_poll` 은 confirmed 아니면 None — unknown · 실패로 옮기지 않음). 열린 쓰기 확인은 리스너가 아니라 태스크가(리스너는 DB 안 씀). |
| 다시 읽기 간격 | `services/outbox_keys.py` `stepped_sleep` — `confirm_sent(sleep=…)` 주입으로 0.2 → 0.4 → 0.8 → 1.6초(· 합 ≤ 상한 6초 · 읽기 7번 그대로). 설정 `reservation_confirm_gap_seconds`(1초)는 `common/config.py` · 읽기 반복은 `write_confirm.py` — 둘 다 차트 저장 정형 검증 원천 파일이라 손대지 않고 부르는 쪽에서 주입. 마무리(`settle_unknown`)는 1번 읽기라 무관. |
| 결과 폴 | `write_results.wait` 간격 = `min(설정 0.25, 0.1)` → 0.1초 |
| 계측 | 소켓 확인 줄 `emr confirm_visit hospital= path=socket status= confirmed= timing …(visit_lock_wait · confirm)` · 쓰기 큐 done 줄에 `confirmed_reread=N`(다시 읽기 확인 수) · 리스너 요약 `confirms=N` |

- 시험: `test_signal_confirm.py`(새 · infra 4 — 보낸 뒤 이벤트 → confirmed · **옛 이벤트 → stale · 그대로 sent**(돌연변이: 가드 지우면 실패 확인) · 열린 쓰기 없음 → no_open · 깨진 메시지 → unreadable) · `test_stage_timings.py` +2(다시 읽기 간격 0.2/0.4/0.8/1.6/1.6/1.4 — 돌연변이 `REREAD_STEPS=(1.0,)` 실패 확인 · 결과 폴 0.1초) · `test_schedule_listener.py` +2(이벤트마다 확인 발행 · 묶지 않음 · 확인 발행 실패해도 회차 발행) · `test_kos_schedule_socket.py` +1(원본 일정 담기 · repr 에 안 나감).
- 검증: mypy 979 · ruff · format · Taut audit 0 / check 0 · **전체 test.sh(infra) 4014 passed** · (마지막 `confirmed_reread` 줄 추가 뒤 outbox · 확인 시험 묶음 다시 통과)
- 주의: 옛 이벤트 가드는 **KOS 시각 vs DAY 보낸 시각** 비교 — KOS 시계가 DAY 보다 늦으면 이벤트가 stale 로 버려지고 다시 읽기(0.2초 간격)가 확인한다(안전한 쪽). 재측정에서 `status=stale` 수로 보인다.

### 지시 9 재측정(`measure-after-2/summary.md`)
- 성공 43건 **중간값 446ms**(지시 8: 1209) · **최대 2281ms**(4667) · 1초 넘음 6 / 43(27 / 46). 확인 경로 = 소켓 35건 · stale 0 · 소켓 확인 한 번 20 ~ 85ms.
- 목표: 중간값 통과 · 최대 미달 — 원인 = 마지막 시술 완료가 잇는 「방 배정」 연쇄의 **상세 다시 읽기 1초 간격**(`CHAIN_DETAIL_GAP_SECONDS`) · 완료 취소의 F1 409(앞 쓰기 반영 중) 대기. 제안 = 연쇄 간격도 0.2/0.4/0.8 또는 소켓 `updated` 로 새 「방 배정」 찾기.
- 로그인: 내 지시 8 세션 1개만 해제(30분 전) · 이번 측정 세션은 로그아웃 안 함(세션 파일 지움 — 그 DEMO 계정 KOS 자리 1개 사용 중).
- 점유 이동 · 복귀는 빈 방이 없어 이번엔 측정 못 함.

---

## 추가 지시 10 — 방 배정 연쇄도 소켓 먼저 + 0.2/0.4/0.8/1.6

- `backend/day/services/emr_sync.py` `_chain_room_assign`: 상세 다시 읽기 사이 = `outbox_keys.stepped_sleep(CHAIN_DETAIL_GAP_SECONDS × (CHAIN_DETAIL_TRIES − 1))`(지시 9 와 같은 함수 · 기본 1초 × 6 = 6초 상한 · 0.2 → 0.4 → 0.8 → 1.6 → 1.6 → 1.4 · 읽기 7번 그대로 · 시험이 간격을 0 으로 두면 0). **다시 읽기 전마다 그 만들기 쓰기가 다른 길(소켓 이벤트 확인 `confirm_visit_hospital` · 일정 회차)에서 이미 confirmed 됐는지 보고, 그렇다면 `taken_by_signal` 로 멈춤** — 소켓 확인이 `outbox.confirm` → `room_assign_added` → `follow_room_assign`(카드 방 넣기)를 이미 잇는다(지시 9 코드).
- 새 `outbox_keys.confirmed_elsewhere(sessions, op)`(읽기만).
- 규칙 범위: SPEC-000 §2.2.3 간격 개정 ⑮(0.2/0.4/0.8/1.6 · 상한 6초) 안 — 벗어남 없음.
- 시험: `test_room_move_chain.py` +2(infra) — `test_소켓_확인이_먼저_잡으면_연쇄는_다시_읽기를_멈춘다`(첫 상세 뒤 확인 → 읽기 1번 · `taken_by_signal` — 돌연변이: 확인 검사를 끄면 실패 확인) · `test_연쇄_상세_다시_읽기_간격은_0_2_에서_늘어난다`(기본 1초 기준 0.2/0.4/0.8/1.6/1.6/1.4 — 돌연변이: 1초 고정이면 실패 확인).
- 검증: mypy 979 · ruff · format · Taut 0 · **전체 test.sh(infra) 4016 passed**

### 지시 10 재측정(`measure-after-3/summary.md`)
- 성공 56건 **중간값 451ms · 최대 1167ms → SPEC 목표(1초 · 1.5초) 통과**. 1초 넘음 6건 = 점유 이동 · 복귀(1.03 ~ 1.17초). 시술 완료 최대 849ms(지시 9: 2.1초 — 연쇄가 소켓 확인을 보고 멈춤). 확인 경로 소켓 48건.
- 예약 화면 흐름(새 테스트 예약 2건): 예약 생성 474 · 접수 445 · 신분 확인 117 · 상담 대기 705 · 관리실 바꾸기 332 · 귀가 376(중간값 ms).
- 빈 방은 코디가 복사한 방 설정으로 충분 — 다른 방문 귀가 없음. 해제 = 내 지시 9 세션 1개(20분 전)만 · **측정 뒤 로그아웃 완료**(204 · 뒤 `/api/auth/me` 401).

---

## 추가 지시 11 — 코드 검수 3 반영(`review-report-3.md`)

**원천 파일 회피 이유**: `emr/outbox_delivery.py`(W1 · W5 의 원래 자리) · `write_confirm.py` · `common/config.py` 는 차트 저장 정형 검증(source-map)의 원천 파일이라 고치면 `test_current_formal_sync_receipts_match_reviewed_source` 가 깨지고 receipt 갱신은 Lean/TLA 실행(maintain-day-chart-checks)이 필요 — 코디 결정으로 그 파일들은 그대로 두고 부르는 쪽 · 클라이언트에서 같은 효과를 냈다.

| 항목 | 고친 것 | 시험(돌연변이) |
|---|---|---|
| **F1** 자동 완료 담당자 = 스냅샷 전체 | `emr_schedule_hospital.apply_hospital_steps` — `kos_assigned` = 스냅샷 전체(`Refs.lookup(VISIT)` → `with_card_room` → `kos_assignees`) ∪ 방문 단계가 반영한 방문(우선) · 인자 `applied` 를 방문 → 받은 일정 사전으로 | `test_board_room_assign_kos_assignee.py::test_안_바뀐_방문도_스냅샷의_KOS_담당자로_판정한다`(infra · 첫 회차 반영 대기로 건너뜀 → 둘째 회차 「안 바뀜」이어도 담당자 쓰기 없음 · 완료만) — 스냅샷 판정 빼면 실패 확인 |
| **F2** 다시 읽기 간격 SPEC ⑮ | `outbox_keys.REREAD_STEPS = (0.2, 0.4, 0.8)`(0.8 뒤 0.8 · 6초 상한) — 확인 · 연쇄 둘 다. 확인 읽기 횟수 = `confirm_sent` 에 설정 사본(`reservation_confirm_gap_seconds = 0.75` → 6/0.75+1 = **9번**) · 연쇄 `CHAIN_DETAIL_TRIES = 9`(0.2+0.4+0.8×6 = 5.4초) | `test_stage_timings` 기대값 0.2/0.4/0.8×6/0.6 · 9번 · `test_room_move_chain` 연쇄 간격 0.2/0.4/0.8×6 |
| **W1** 같은 순간 401 두 건 = sign-in 1번 | `emr/kos/client.py` `internal_token` — 거절 토큰 없이 force 면 이 클라이언트가 **5초 안**(`RENEW_DEBOUNCE`) 새로 받은 토큰을 그대로(`_renewed_at`). 거절 토큰을 준 경로(`call` 401)는 그대로 | `test_kos_shared_token.py` +2(두 force 동시 → sign-in 1번 · 둘 다 새 토큰 / 거절 토큰 주면 5초 안이어도 새로) — 지움 판정 끄면 실패 확인 |
| **W2** 방문 단계 알림을 commit 바로 뒤로 | `emr_sync.run_schedules` — `write_settle.after_commit` · `kos_calls.after_commit` · `_signal` 을 방문 단계 commit 바로 뒤(병원 단계 전) · 병원 단계 메시지 · 사라짐 · 동행 정리는 따로 `_signal` | 기존 board · notifications infra 시험 |
| **W3 ⓐ** 손님 반영만 짧게 병원 잠금 | 새 `emr_schedule_hospital.apply_customers_locked` — 일정 회차의 **고객 반영만** 따로 짧은 transaction(병원 잠금 → 바뀐 방문의 고객 → commit) · 방문 단계는 `apply_schedules(customers_ready=True)`(고객은 찾기만). 고객 가드와 고객 확인이 같은 병원 잠금으로 줄 섬 · 계측 `customer_lock_wait` | 전체 infra |
| **W5** 방문 없는 행만 병원 패스 | 새 `outbox_keys.send_unbound` — `visit_id IS NULL` 행만 · `send_pending` 과 같은 순서 키 · seq 규칙(앞 행 unknown · sent 이면 멈춤 · `independent` 예외) · 행 보내기는 기존 `outbox_delivery._send_one`(보내기 전 CAS 잡기) 재사용. `passes(visit_id=None)` 이 이것을 씀 | `test_outbox_keys.py::test_병원_패스는_방문_없는_행만_보낸다`(infra) — 거름을 빼면 실패 확인 |
| **W7** 소켓이 잡았으면 다시 읽기 일찍 끝 | `stepped_sleep(…, done)` — 간격마다 `all_confirmed(그 행들)` 이 참이면 쉬지 않고 바로 다음 읽기(그 읽기가 CAS no-op 으로 끝남 · 키를 일찍 놓음). `confirm_sent`(원천)는 그대로 | `test_stage_timings::test_다른_길에서_이미_확인됐으면_쉬지_않고_바로_다음_읽기` |
| **W8** 「다시 돌 것」 놓침 | `outbox_keys._visit_key` — 못 잡은 쪽은 표시를 남긴 뒤 잠금을 **한 번 더** 잡아 봄(잡으면 이 쪽이 돈다) | 새 `test_outbox_keys_rules.py`(pure) — 다시 잡기를 빼면 실패 확인 |

- 하지 않음(코디 결정): W4 · W6 — SPEC 에 남는 위험 · 예외(planner).
- 검증: mypy 980 · ruff · format · Taut audit 0 / check 0 · **전체 test.sh(infra) 4022 passed**(첫 실행 1 실패 = W1 의 5초 창이 처음 받기에도 열려 `test_kos_client::…401_뒤엔_새로_받는다` 가 깨짐 → 창은 401 로 새로 받은 때만 열게 고침 · 다시 전체 통과)

---

## 추가 지시 12 — 재검수 3b 반영(`review-report-3b.md` N1 · N2 · N3 · N4 · R1)

rebase 된 HEAD `a06b9143` 위 워크트리 변경. 정형 검증 원천(`emr/outbox_delivery.py` 등) 무변경.

| 항목 | 고친 것 | 시험(돌연변이) |
|---|---|---|
| **N2**(우선) 자동 완료 「담당자 없음」 | `board_room_assign.py` — `bare = unassigned(DAY 사본)` 을 먼저 구하고, 스냅샷 판정이 있으면 `bare &= {스냅샷에 담당자 없는 seq}` — **둘 다 없을 때만** 시스템 계정 담당자 쓰기. 옛 스냅샷 가드 · 단계 사이 확인 둘 다 닫힘 | `test_board_room_assign_kos_assignee.py::test_스냅샷엔_담당자가_없어도_DAY_사본에_있으면_담당자_쓰기를_안_쌓는다`(infra · 완료만) — 교집합을 대입으로 되돌리면 실패 확인 |
| **N1** 거절 토큰 전달 · debounce 제거 | `KosAdapter.send` 가 `StaffTokenRejected` 때 그 토큰이 지금 시스템 계정 토큰이면 `last_rejected` 에 적음(직원 토큰 401 은 안 적음) · `system_write_token(force)` → `internal_token(force, rejected=last_rejected)`. `client.py` 의 5초 창(`RENEW_DEBOUNCE` · `_renewed_at`) 삭제 — 같은 토큰 401 두 건은 기존 「rejected ≠ current 면 그대로」로 sign-in 1번 | `test_kos_client.py::test_쓰기_401_의_토큰을_적어_두고_force_는_그_토큰을_거절로_넘긴다`(같은 토큰 401 두 건 → 새로 받기 1번 · 방금 받은 T2 가 401 → T3 · 직원 토큰 401 은 안 적음) — 거절 전달을 빼면 실패 확인 · `test_kos_shared_token.py` W1 시험 둘을 새 계약으로 바꿈(이름 바로잡기 포함: `…같은_순간_401_두_건이면_sign_in_은_한_번` · `…방금_새로_받은_토큰이_거절되면_다시_새로_받는다`) |
| **N3** `done()` 한 번만 | `outbox_keys.stepped_sleep` — `done()` 이 참이면 **한 번만** 쉬지 않음 · 이후는 보통 간격(0.2/0.4/0.8…) | `test_stage_timings::test_다른_길_확인_뒤_읽기가_실패해도_연달아_읽지_않는다`(done 늘 참 · 8번 → 쉼 7번 · 합 > 0) — 한 번 제한을 빼면 실패 확인 |
| **N4** W2 전용 시험 | — | 새 `tests/day/board/test_schedule_round_after_commit.py`(infra) — 병원 단계를 깨뜨려도 `write_settle.after_commit` → `kos_calls.after_commit` → 판 신호(changed=True)가 **병원 단계 전에** 나감. 그 블록을 병원 단계 뒤로 옮기면 실패 확인 |
| **N4** W3 전용 시험 | — | 새 `tests/day/emr/test_schedule_customers_lock.py`(infra) — 고객 확인이 병원 잠금을 쥔 동안 `apply_customers_locked` 는 고객 반영을 하지 않고 기다리고, 놓으면 진행. 잠금을 빼면 실패 확인 |
| **R1** 계약 시험 | — | `test_outbox_keys.py::test_병원_패스와_병원_전체_보내기는_방문_없는_행에서_같은_결과`(infra) — 같은 대표 사례(키 a=[대기, 대기] · b=[unknown, 대기] · c=[sent, 대기 · 같은 조작])를 `send_unbound` 와 원천 `send_pending` 으로 돌려 보낸 순서(a1 · a2 · c2) · 집계가 같음. `send_unbound` 의 unknown 멈춤을 바꾸면 실패 확인 |

- 검증: `./scripts/check.sh` 전체 1회 **통과**(exit 0 · ruff · format · mypy · Taut audit/check · frontend · 구조/Jinja 1002 · 시험 **4155 passed** · 증거 `.local/checks/20261208-223137-66573`).

### 지시 12 뒤 재측정(`measure-after-4/summary.md` · 커밋 64c2f0b9 · 코디 재시작 스택)
- 시나리오 = 지시 10 과 같음(현황판 두 환자씩 점유 이동 · 복귀 포함 두 바퀴 + 예약 흐름 2건). 성공 200 = 51건.
- **전체 중간값 532ms(목표 1초 통과) · 최대 4786ms(목표 1.5초 넘음 1건 — 예약 「관리실 바꾸기」 d62a73a3)**. 그 1건 빼면 중간값 530 · 최대 1174. 확인 경로 소켓 43 / 다시 읽기만 0.
- 4786ms 건(사실만): API 결과 기다림 4716ms · 리스너에서 13:49:43.20 → 48.52 사이 KOS 소켓 이벤트로 낸 발행 없음(약 5.3초) · 그 사이 발송 회차 상세 다시 읽기 11번으로는 확인 안 됨 · 48.59 소켓 확인. 원인은 1건 기록으로 정하지 않음.
- 로그인: 기기 제한 → 코디 승인대로 83분 전(21:24 KST · 내 지시 10 측정 로그인과 시각 일치) 1개만 해제 · 나머지 4개 손대지 않음 · **측정 뒤 로그아웃**(204 · `/api/auth/me` 401).
- 관찰(사실만): 지시 10 측정 세션은 DAY 로그아웃 204 · `/api/auth/me` 401 을 확인했는데, 이번 로그인 때 기기 목록에 그 로그인 시각과 같은 KOS 기기 자리가 남아 있었다.
- 정리: `measure-after*/requests.csv` 의 `endpoint` 칸에 호출 · 작업 id 가 전체로 들어 있던 것(지시 8 ~ 재측정 4)을 앞 8자로 줄였다(값 · 고객 정보는 원래 없음).

---

## 추가 지시 13 — dev 회귀(빈 카드 · 신호 누락 · 확인 뒤 사본)

### 0. 원인 확정(로컬 11240 · --kos-demo · dev worker/listener 멈춘 동안 · 원문은 scratch 전용)
- 재현: 바로 시작 1번(방문 2a5a9569 · 01:24:19.86 응답 200 548ms) → 판 API(0.1초 폴)에서 그 방문 시술 목록이 **01:24:20.298 빈 목록 → 20.551 다시 4줄** — dev 사례와 같은 모양.
- KOS 쪽(내 별도 소켓 연결 + 이벤트 뒤 +0 / +0.3 / +0.6 / +1.0 / +2.0초 일정 목록 읽기):
  - 소켓 `updated` 2건(19.739 · 19.993 · KOS updatedAt 19.816 · 19.915) — **두 건 모두 그 일정의 tasks 5 · occupiedResources 1**.
  - 일정 목록 읽기 10번(20.058 ~ 22.050) — **모두 tasks 5 · 점유 1**. 시술 0 · 점유 없는 중간 스냅샷은 한 번도 보지 못했다.
- DAY 쪽: 20.267 끝난 일정 회차(KOS 읽기 시작 ≈ 19.76) = `absent: visit_occupied_resource 1 · visit_task 5` · **`visits_guarded=1`**. 그 방문의 쓰기는 19.801 소켓 확인(`confirm_visit status=confirmed`) — 회차 스냅샷 시작 **뒤** 확인이라 옛 스냅샷 가드에 걸림. 20.485 「한 번 더」 회차가 시술 5 · 점유 1 되살림.
- 코드: `sync_schedules.apply_schedules` — 가드가 `visits` 에서 그 방문을 빼지만 `visit_ids`(잠근 방문 전부)는 그대로 → 뒤의 자식 사라짐 판정(점유 `within = visit_ids 전부` · 시술 등)이 **반영 안 한 방문의 자식 행을 「응답에 없음」으로 지움**.
- 결론: 가설 ①(KOS 중간 스냅샷)이 아니라 **DAY 의 옛 스냅샷 가드 ↔ 자식 사라짐 범위 불일치**. 되살림 뒤 신호 0(가설 ②)은 별개로 남음.

### 1. 고친 것(코디 결정: ⓐ 근본 수정 · C · D — A(잠잠 0.3/1.0) · B(두 번 본 뒤 지움 · 1초 확인 회차)는 하지 않음)

| 항목 | 고친 것 | 시험(돌연변이) |
|---|---|---|
| **ⓐ 가드 방문 = 그 회차 사라짐 판정 밖** | `emr/sync_schedules.apply_schedules` — 가드 뒤 `applied_ids`(이번에 반영한 방문만)를 자식 4종(요청 시술 · 방 점유 · 시술(+담당) · 상담) 반영 · 사라짐 범위와 반환 사전에 쓴다. 방문 자체 사라짐은 잠근 방문 전부를 「있음」으로 둔 그대로(가드 방문은 사라지지 않음). 전수 확인: 지문 기억(`remember`) · 쓰기 큐 확인 · 규칙 41(`follow_room_assign`) · `apply_stages` 는 이미 반환 방문(반영분)만 씀 · 병원 단계 사라짐은 스냅샷 전체(가드 방문은 있음) · 자동 완료 담당자 판정의 스냅샷 값은 가드 방문엔 옛것이지만 N2(사본 ∩ 스냅샷)로 덮어쓰기 없음 | `test_snapshot_guard.py::test_가드에_걸린_방문의_시술_점유_상담은_그_회차에_지우지_않는다`(infra · 옛 스냅샷에 그 방문 자식이 없어도 · 같아도 그대로 → 확인 뒤 스냅샷 회차가 정말 없어진 것은 지움) — 범위를 `visit_ids` 로 되돌리면 실패 확인 |
| **C 소켓 확인 = 사본도(같은 commit)** | `schedule_signal_confirm` — 열린 쓰기 · 보낸 뒤 이벤트면 그 방문을 **KOS 상세 한 번 다시 읽어**(다시 읽기 확인과 같은 `fetch_ext_visit` · transaction 밖 · 재검수 W2) `ext_sync.stage_visit_snapshot`(= `save_visit_snapshot` 의 commit 없는 몫 · 흐름 로그 포함 · 사라짐 표시 없음)으로 확인과 **같은 commit**. payload 는 확인 판정에만. 고객 행은 쓰지 않고 찾기만(`customers_ready` — 다시 읽기 확인의 공유 transaction 이 고객 행을 쥔 채 단계 간격 동안 기다려 실측 ~1초 줄섬). 읽기 · 반영 실패면 확인만(사본은 다시 읽기 · 회차) | `test_signal_confirm.py` +3: 접수 소켓 확인 → 사본 flow_step reception · 흐름 기록 행 · 다시 읽기 경로와 같은 결과 / payload 상담 원장이 비어 와도 사본 그대로(상세 읽기 값) / 교착 재현(아래) — 사본 반영을 빼면 2건 · payload 로 반영하면 1건 실패 확인 |
| **D 실제로 바꾼 행이면 신호** | 새 `emr/sync_changes.board_rows_written` — `pg_stat_xact_user_tables`(transaction 의 넣기 · 고치기 · 지우기 · upsert 는 값이 다를 때만 고침)를 판 표만 합해 transaction 시작 · commit 전 차이. 일정 회차 고객 단계 + 방문 단계 차이 > 0 이면 판 신호(지문 · 쓰기 큐 조건과 OR) · 병원 단계도 같게(`steps.wrote`) · **KOS 키 보충(`emr_kos_keys.apply_isolated`)도**(측정에서 찾음 — 새 예약은 방문 키 보충 commit 뒤에야 예약 현황에 보이는데 회차 신호보다 늦게 commit). 기존 counts 의미는 그대로 | `test_schedule_round_signal.py`(infra · 첫 반영 신호 · 그대로 회차 신호 없음 · 지문 같은데 되살림만 한 회차 신호 · 다시 그대로 신호 없음) — `wrote > 0` 빼면 실패 확인 · `test_kos_keys_isolation.py` +2(보충이 판 행 바꿈 → 신호 1 · 안 바꿈 → 0) — 신호 빼면 실패 확인 |

### 1-1. 측정 중 찾아 고친 교착(소켓 확인 ↔ 일정 회차)
- 증상: 점유 이동 · 복귀 반영 2 ~ 4초 · worker 로그 `deadlock detected`(24건) · `confirm_visit failed: DBAPIError` → 다시 읽기 확인으로 밀림.
- 잠금 순서 **전**: 일정 회차 = 외부 id 연결(`external_ref` 행 upsert · 행 잠금) → 방문 잠금(`outbox:visit:` · `board:` advisory). 소켓 확인(C 첫 구현) = **방문 잠금 먼저** → 사본 반영 안의 외부 id 연결(같은 `external_ref` 행) — 회차가 행을 쥐고 방문 잠금을 기다리고, 소켓 확인은 방문 잠금을 쥐고 그 행을 기다림 → 고리.
- 잠금 순서 **후**: 소켓 확인도 사본 반영을 **먼저**(그 안에서 회차와 같은 연결 → 방문 잠금) · 그 뒤 방문 잠금(이미 쥠 · 사본 반영 실패면 새로 잡음) → 확인. 다시 읽기 확인(`save_visit_snapshot`)과 같은 순서.
- 재현 시험: `test_signal_confirm.py::test_소켓_확인과_일정_회차가_겹쳐도_교착하지_않는다`(infra · 회차 transaction 이 연결 행을 고친 채 방문 잠금 직전 → 소켓 확인 동시 실행 → 회차 방문 잠금 5초 안 · 확인 `confirmed`). 방문 잠금을 먼저 잡게 되돌리면 실제 `DeadlockDetectedError` 로 실패 확인. 고친 뒤 재시작 이후 교착 0.

### 2. 변경 파일
`backend/day/emr/sync_schedules.py` · `backend/day/emr/sync_changes.py`(새) · `backend/day/services/emr_sync.py`(699줄) · `emr_schedule_hospital.py` · `ext_sync.py`(`_stage_scoped_schedules` 분리 · `stage_visit_snapshot`) · `schedule_signal_confirm.py` · `emr_kos_keys.py` / 시험 `test_snapshot_guard.py` · `test_signal_confirm.py` · `test_schedule_round_signal.py`(새) · `test_kos_keys_isolation.py`. 정형 검증 원천 무변경(receipt 시험 통과).

### 3. 측정(`measure-after-5/summary.md`)
- 마지막 빌드 30건: **비었다 생김 0 · 되돌아감 0 · 새로고침 필요 0 · 반영 중간값 565ms · 최대 968ms** — 예약 등록 717/804 · 접수 383/510 · 시작 106/153 · 시작 취소 114/166 · 점유 이동 848/968 · 복귀 684/853.
- **원장 호출 · 수락 = 2회(대상 방문 없음)** — 원장 호출 1136/1600 · 수락 481/554(교착 고치기 전 빌드 · 원장 호출 1건 1600ms 는 1.5초 넘음). 시술 대기 방문을 만드는 시드는 KOS 결제 쓰기라 하지 않음(코디 결정 ②).
- 고치기 전 worker 코드 1바퀴: 비었다 생김 3 · 새로고침 필요 3 — 측정 판정이 회귀를 잡음.
- 로그인 = 기기 선택 없이 · 측정 뒤 로그아웃 204 / me 401 · 로컬 스택(내가 띄운 리스너 · 기록 스크립트 포함) 내림 · 코디에 알림(dev 재가동).

### 4. check.sh(전체 1회)
- `./scripts/check.sh` = **exit 1 — 시험 4161 passed · 1 failed**(ruff · format · mypy · Taut · frontend · 구조 통과 · 증거 `.local/checks/20261209-110855-50811`).
- 실패 1건 = `test_reservation_fix3_detail.py::test_고침7_F2_문진_여권_스캔_요청은_각_줄_값으로` — **이번 변경과 무관한 무작위 실패**: 한 transaction 에서 만든 문진 요청 두 행의 `created_at` 이 같고 정렬 두 번째 키가 무작위 UUID(`displays.visit_displays` `order_by(created_at, id)`)라 「마지막 요청」이 반반으로 갈린다. 혼자 6번 = 3 통과 · 3 실패. 관련 파일(`displays.py` · `questionnaire_reads.py` · 그 시험)은 origin/dev 와 같다. 고치지 않음(범위 밖 — 시험이 행마다 commit 하거나 정렬에 순서 칸을 두는 것으로 고칠 수 있음 · 코디 판단).

### 5. 참고
- 스크래치 기록(원문 이벤트 · 스냅샷 · 판 표본)은 레포 밖 scratch 에만 · 리포트엔 id 앞 8자 · 단계 이름 · ms 만.

---

## 추가 지시 14 — 검수 4 W1(소켓 확인 사본 반영: 확인 전 · 가드 없이)

| 항목 | 고친 것 | 시험(고치기 전 실패 확인) |
|---|---|---|
| **ⓑ 확인이 맞을 때만 읽고 싣는다**(SPEC-000 ⑯ C 문구) | `schedule_signal_confirm._confirm` — 첫 짧은 읽기(방문 · 열린 쓰기 · 옛 이벤트 가드) 안에서 그 방문 쓰기들을 payload 로 **순수 판정**(`_would_confirm` = `outbox.confirm` 과 같은 `decide_on_poll` · 같은 순서 키 행 · DB 쓰기 없음). 하나도 안 맞으면 `nothing` — KOS 상세 읽기 · 사본 반영 없음(이벤트마다 상세 읽기 늘던 것 줆) | `test_payload_로_확인이_안_맞으면_KOS_상세를_읽지_않는다`(infra · 보낸 뒤 「예약」 값 이벤트 → 상세 읽기 0 · 쓰기 sent 그대로) — 판정을 빼면 실패 확인 |
| **ⓐ 사본 반영에 옛 스냅샷 가드** | `ext_sync.stage_visit_snapshot(…, read_started_at)` → `apply_schedules(snapshot_started_at=읽기 시작, guard_confirmed=True)`. 읽기 시작 뒤 다른 길(다시 읽기 확인)이 그 방문을 confirmed 로 commit 했으면 반영 안 함(→ `EmrError` · 되돌림 · 확인만 — 이미 confirmed 라 no-op). 이 transaction 의 자기 확인은 반영 뒤라 걸리지 않음. `_stage_scoped_schedules` 에 `snapshot_started_at` · `guard_confirmed` 인자(다시 읽기 경로는 그대로 — 기본값) | `test_소켓_읽기_뒤_다시_읽기_경로가_먼저_확인하면_사본을_옛_값으로_되돌리지_않는다`(infra · 리포트 그대로: 소켓 상세 읽기가 쓰기 **전** 값(예약)을 받는 자리에서 멈춤 → 다시 읽기 경로가 쓰기 **뒤** 값(접수)으로 사본 저장 + confirmed commit → 소켓 이어 감 → 사본 = 접수 그대로) — 가드를 끄면(= 고치기 전) 사본이 「예약」으로 돌아가 실패 확인 |

- 둘 다 넣음: ⓑ 로 대부분(확인 안 되는 이벤트)은 읽기 자체가 없고, ⓑ 를 통과한 경우의 경합(같은 쓰기를 다시 읽기 경로가 먼저 확인)은 ⓐ 가 막는다.
- 변경 파일: `backend/day/services/schedule_signal_confirm.py` · `backend/day/services/ext_sync.py` / 시험 `backend/tests/day/emr/test_signal_confirm.py`(+2 · 가짜 상세 읽기에 호출 기록 · 멈춤 자리). 정형 검증 원천 무변경.
- 후속(범위 밖 · 고치지 않음): **R1** 상담 메모 확인 공유 transaction(`write_confirm._shared_factory` 병원 → 방문 잠금) 안의 `memo_writes.check_consultation_memo` → `save_visit_snapshot`(외부 id 연결 행) = 이번에 고친 교착과 같은 꼴(방문 잠금 → 연결 행 ↔ 연결 행 → 방문 잠금). `write_confirm` 은 정형 검증 원천 — 고치려면 receipt 갱신(maintain-day-chart-checks) 필요. 권고: 사본 저장을 공유 transaction 잠금 앞으로.
- 검증: `./scripts/check.sh` 전체 1회 = exit 1 — **시험 4163 passed · 1 failed**(ruff · format · mypy · Taut · frontend · 구조 통과 · 증거 `.local/checks/20261209-113246-73286`). 실패 1건 = 지시 13 과 같은 무작위 시험 `test_고침7_F2_문진_여권_스캔_요청은_각_줄_값으로`(origin/dev 그대로 · created_at 같고 UUID 정렬 · 이번 변경 무관 · 검수 4 §6 확인).

---

## 추가 지시 15 — 소켓 확인(C) 지연 줄이기(성능만 · 브랜치 kknaksss/day-kos-socket-re2 · origin/dev 809ea247 위)

동작(SPEC-000 ⑯ ⓐ C D)은 그대로 — 판정 · 사본 반영 · 가드 · 잠금 순서 같음. 정형 원천 무변경.

| 항목 | 고친 것 | 시험(고치기 전 실패 확인) |
|---|---|---|
| **① 이미 확인된 방문은 건너뜀** | `schedule_signal_confirm._confirm_once` — KOS 읽기 **전** 판정(열린 쓰기 · 옛 이벤트 · payload 순수 판정 = `_still_needed`)은 그대로 두고, 읽기 **뒤** 일정 회차와 같은 순서(그 방문 `external_ref` 행 `FOR UPDATE` → 방문 잠금)로 잠근 다음 **다시** `_still_needed` — 읽는 동안 다른 길이 확인했으면 rollback · 사본 저장 없이 `nothing`(dev 실측 nothing 22건이 평균 655ms 사본 저장을 하던 자리) | `test_읽는_동안_다른_길이_확인하면_사본_저장_없이_끝`(infra · 읽기 도중 다시 읽기 경로가 confirmed → 사본 저장 0 · 그 뒤 이벤트는 KOS 읽기 0) — 잠금 뒤 다시 보기를 빼면 실패 확인 |
| **② 같은 방문 확인 합치기** | 방문마다 Redis 짧은 잠금(`day:signal-confirm:<병원>:<방문>` · 30초)을 `try_lock` — 돌고 있으면 줄서지 않고 payload 를 **목록 끝에 쌓고**(`RPUSH` · 30초) `merged` 로 끝. 돌던 쪽은 끝나면 목록을 온 순서대로 하나씩(`LPOP`) 다시 판정(대부분 앞 판정에서 읽기 없이 끝) · 놓은 뒤 한 번 더 보고 남았으면 다시 잡음(유실 없음). Redis 가 없거나 실패하면 그냥 한 번(전과 같음 · 다시 읽기 · 회차가 안전망). 결과 줄 = 합친 payload 중 하나라도 확인했으면 `confirmed` | `test_같은_방문_이벤트_셋이_겹치면_한_번만_읽고_확인은_잃지_않는다`(셋 → 읽기 1 · 저장 1 · 둘은 merged · 확인 유실 0) — 합치기를 끄면 실패 확인 / `test_합친_이벤트가_각각_다른_쓰기를_확인해도_하나도_잃지_않는다`(쓰기 A · B 를 다른 이벤트가 확인 · 늦게 온 옛 값 이벤트) — **「최신 하나로 덮어쓰기」면 실패 확인**(측정에서 찾은 버그 · 아래) |
| **③ `kos_read_visit=2x` · copy 300ms~1.6s 원인** | `2x` = **KOS 읽기는 1번** — 소켓 경로가 `timed("kos_read_visit", fetch_ext_visit(...))` 로 겉에서 재고 `fetch_ext_visit` 안에서도 같은 이름으로 재 두 번 센 계측 착오 → 겉 계측 뺌(이제 `kos_read_visit=…ms` 1번). copy 의 큰 값 = 반영 자체가 아니라 **기다림**: 반영만 재면 40~170ms(지시 13 프로파일) · 같은 방문 소켓 확인끼리 · 다시 읽기 확인과 방문 잠금 · 고객 행을 줄서던 시간이 copy 안에 들어 있었다. ① · ② 로 그 줄이 없어짐 — 로컬 copy 중간값 36 · 최대 135ms(같은 반영 결과 — 기존 사본 반영 시험 그대로 통과) | 기존 `test_접수_소켓_확인은_…` · `test_소켓_payload_에_비어_오는_칸은_…` · 교착 · 가드 시험 그대로 통과 |

### 측정 중 찾아 고친 버그(합치기 첫 구현)
- 첫 빌드는 「한 번 더」를 **최신 payload 하나로 덮어썼다**. 상담 대기(쓰기 4개: 흐름 · 담당 방 · 상담 만들기 …) 10건 중 2건이 6.7초 · 그 뒤 그 방문 버튼 409. 원인: 돌던 확인 중 이벤트 3개가 합쳐지며 「상담 만들기」를 확인하는 payload 가 뒤에 온 다른 payload 에 덮여 사라짐 → 그 뒤 이벤트 없음 · 다시 읽기도 6초 안에 못 맞춰 `unknown`. 같은 로컬에서 origin/dev 코드로 3바퀴 = 0건이라 합치기 탓 확정 → 목록에 쌓아 하나씩으로 고침 · 위 시험으로 고정 · 고친 뒤 70건 중 0건.

### 측정(`measure-after-6/summary.md`)
- **예약 화면 70건**(여러 환자 번갈아 · 관리실 바꾸기 연달아): 중간값 **486ms** · 최대 **1175ms** · 비었다 생김 0 · 새로고침 필요 0 · **confirm_visit nothing 의 copy 0** · 교착 0. 소켓 확인: confirmed 67 · merged 62 · nothing 18 · no_open 13 · KOS 상세 읽기 110(이벤트 160) · copy 중간값 36 / 최대 135ms.
- 판 버튼(시작 · 호출 · 수락 · 점유 이동 · 복귀): **로컬에 시술 방문이 없어 dev 배포 뒤 사용자 조작으로 잰다**(코디 결정 ① · 결제 쓰는 시드 안 함).
- 되돌아감 1(접수): 「처리 중」 표시가 새 상태보다 ~0.1초 먼저 사라진 한 표본 — origin/dev 비교에서도 1건(귀가) · 이번 변경 전부터의 표시 순서 · 성능 범위 밖이라 안 고침(후속).

### 변경 파일
`backend/day/services/schedule_signal_confirm.py`(준비 · 한 번 확인 · 합치기 · 잠금 뒤 다시 보기 · 계측) / 시험 `backend/tests/day/emr/test_signal_confirm.py`(+3).
- 검증: `./scripts/check.sh` 전체 1회 = exit 1 — **시험 4166 passed · 1 failed**(ruff · format · mypy · Taut · frontend · 구조 통과 · 증거 `.local/checks/20261209-124837-98092`). 실패 1건 = 알려진 무작위 `test_고침7_F2_문진_여권_스캔_요청은_각_줄_값으로`(origin/dev 그대로 · created_at 같고 UUID 정렬 · 이번 변경 무관).

---

## 추가 지시 16 — 검수 5 W1(합치기 경합 · 상한 유실)

| 항목 | 고친 것 | 시험(고치기 전 실패 확인) |
|---|---|---|
| **놓은 직후 쌓인 payload** | `schedule_signal_confirm._confirm` — 잠금 실패 → 목록에 쌓은(`RPUSH` + `EXPIRE`) 뒤 **바로 끝내지 않고 잠금을 한 번 더** 잡아 본다. 잡히면 이 쪽이 돌던 쪽이 되어 목록을 비운다(`LPOP` 부터). 다시 잡기도 실패면 쥔 쪽이 아직 쥐고 있는 것 — 쌓기가 그쪽 놓기 전이므로 그쪽이 놓은 뒤 마지막 `LPOP` 으로 본다(검수 3 W8 `_visit_key` 와 같은 꼴) | `test_signal_confirm_speed.py::test_돌던_쪽이_놓고_목록을_본_뒤에_쌓인_payload_도_확인된다`(쌓기를 돌던 쪽이 놓고 빈 목록을 본 **뒤**로 늦춤 → 늦게 쌓은 쪽이 다시 잡아 자기 payload 로 쓰기 B 확인 · 잠금 · 목록 남지 않음) — 다시 잡기를 빼면 B 가 sent 로 남아 실패 확인 |
| **상한에서 버림** | 바깥 `AGAIN_ROUNDS`(20)를 다 쓰면 손에 든 `pending` + 목록에 남은 것을 온 순서대로 **같은 확인 태스크(`confirm_visit_hospital`)로 다시 낸다**(`requeue` · 봉한 payload 그대로) + 경고 로그. 처리 중 예외가 나면 손에 든 payload 를 목록에 돌려놓고 올린다(검수 5 「같은 결의 작은 구멍」) | `test_합치기_상한에_닿아도_남은_payload_는_확인_태스크로_다시_낸다`(상한 1 · 놓는 순간 다른 payload 가 쌓임 → 다시 냄 1건 · 그 태스크가 돌면 B 확인) — 다시 내기를 빼면 실패 확인 |

- 결과 줄: 쌓고 다시 잡기도 못 하면 `merged`(전과 같음) · 다시 잡아 처리하면 그 결과(하나라도 확인 = `confirmed`).
- 시험 파일 나눔: `test_signal_confirm.py` 가 700줄을 넘어(794) 지시 15 · 16 의 합치기 · 잠금 뒤 다시 판정 시험을 `test_signal_confirm_speed.py`(새)로 옮김 — 내용 그대로(가짜 상세 읽기 · 멈춤 자리는 원래 모듈 값을 씀).
- 검증(전체 check.sh 생략 — 코디 지시): 소켓 확인 묶음(`test_signal_confirm` · `_speed` · `test_schedule_listener` · `test_schedule_signal_marks` · `_tasks` · `test_kos_schedule_socket` · `test_schedule_round_signal` · `test_snapshot_guard` · `test_kos_keys_isolation` · `test_outbox_keys*`) + `tests/architecture` + `test_verification_sync` = **491 passed**(infra 포함) · ruff · format · mypy · Taut audit 0 / check 0.
- 변경 파일: `backend/day/services/schedule_signal_confirm.py` / 시험 `backend/tests/day/emr/test_signal_confirm.py`(줄임) · `backend/tests/day/emr/test_signal_confirm_speed.py`(새 · +2 시험 포함).
