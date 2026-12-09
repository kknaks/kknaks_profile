# 리뷰 리포트 — day-kos-socket / doc (2026-12-08)

- 대상: mediness 워크트리 `day-kos-socket-spec`(base `origin/main` `45a2e7e3`) — 새 `products/day/20-spec/spec-012-kos-schedule-socket.md` + diff 6파일(20-spec.md · spec-000 · 30-work.md · system.md · deployment.md · log.md)
- 대조: `_RESUME.md` §2 「소켓 = 신호」 · 발주서 §3 결정 1~7 · `planner-instructions-1.md`(A1~A5) · `research-socket-report.md` · memory `reference_kos_schedule_socket` · DAY 코드 `CENTURION_DAY` `d855df18`(읽기만)
- 아래 `spec-012:N` = `products/day/20-spec/spec-012-kos-schedule-socket.md` N줄. 코드 경로는 `CENTURION_DAY` 기준.

## 판정: WARN (FAIL 0)

결정 7개는 빠짐없이, 바뀌지 않고 들어갔다. 근거 없는 정책도 없다. lint 는 ERROR 0 이다.
WARN 6건은 모두 문장을 바로잡거나 OQ 기본값을 손보는 것이다. 결정을 바꿔야 하는 건 없다.
가장 중요한 건 W1(KS-8)이다. 코드를 보면 기존 회차는 **시술권만 바뀐 `ticketUpdated` 를 못 잡는다.** 그래서 「정할 것 10 = 기존 회차가 처리」라고 쓴 문장이 실제보다 넓다.

---

## §3 항목별 판정

| # | 항목 | 판정 |
|---|---|---|
| 1 | 결정 충실도 | **PASS** |
| 2 | 사실 정확성 | **WARN** (W3 · W4) |
| 3 | 「기존 회차가 처리」 주장 · R4 잠금 | **WARN** (W1 · W5) — R4 는 구현할 수 있다 |
| 4 | OQ 기본값 KS-2~KS-12 | **WARN** (W1 · W2) |
| 5 | 기존 문서 정합 | **WARN** (W2 · W5 · W6) |
| 6 | 범위 | **PASS** |
| 7 | lint `--strict` | **PASS** — `0 error, 263 warning` · exit 0 · products/day ERROR · WARN 0건(WARN 은 모두 selly 쪽 doc_no · frontmatter → 무관) |

### 1. 결정 충실도 — PASS

| 결정(발주서 §3) | SPEC 자리 | 판정 |
|---|---|---|
| 1 신호만 · `updated`/`ticketUpdated` → `sync_schedules_hospital` 즉시 1번 · 정할 것 2·3·4·5·6·9·10·14 = 기존 회차 | R3 `spec-012:99-119` · FR1·2 `:239-240` | 같음 (단 10 은 W1) |
| 2 1초 묶음 · 잠금 중이면 「한 번 더」 | R4 `spec-012:121-126` | 같음 |
| 3 안전망 붙음 60초 / 끊김 10초 · 자동 복귀 | R5 `spec-012:128-139` | 같음 |
| 4 1→30초 지수 백오프 · 매번 새 토큰 · 다시 붙으면 회차 1번 | R2 `:96` · R6 `spec-012:141-146` | 같음 |
| 5 같은 이미지 · 별도 compose 서비스 · 환경마다 1개(dev·prod·로컬) · 병원마다 소켓 1개 · 공유 토큰 | R1 `:84` · R2 `:94-95` · R10 `spec-012:185-192` | 같음 (문장은 W3) |
| 6 `syncable_hospital_ids` 60초마다 · `KosEndpoints` env 칸 | R7 `spec-012:150` · R8 `:156` | 같음 |
| 7 payload 직접 반영 = 범위 밖 | 1차 범위 `:46` · 하지 않는 것 `:250` | 같음 |

결정에 없는데 SPEC 에 들어간 것은 아래뿐이다. 모두 결정이나 기존 규칙에서 바로 따라 나와서 근거 없는 정책으로 보지 않는다.
- R1 `:88`: 소켓은 Origin · UA 를 검사하지 않지만 DAY 내부 헤더를 그대로 싣는다(기존 `KosEndpoints.user_agent` 규칙과 같음).
- R3 `:105`: 두 이벤트 밖의 이벤트는 발행하지 않고 수만 센다(결정이 두 이벤트만 정함).
- R8 `:159`: 소켓 주소가 비면 연결하지 않는다(= 결정 3 의 「끊김 10초」).
- R9: 로그와 지표 목록(발주서 §4 가 쓰라고 함).

### 2. 사실 정확성 — WARN

**맞는 것**

| SPEC 사실 | 코드 · 근거 |
|---|---|
| `sync_schedules_hospital` = 병원 하나 회차 · 끝에 매출 · 문진 발행 | `backend/day/tasks/emr.py:113-156` (매출 `:123-141` · 문진 `:142-153`) |
| 10초 = taskiq interval `sync_schedules` → 병원마다 kiq | `tasks/emr.py:255-260` · `common/config.py:124` |
| Redis `schedules` 잠금 · 못 잡으면 `skipped_locked` · TTL 60 | `services/emr_sync.py:207-216` · `common/redis.py:74-90` · `config.py:130` |
| `syncable_hospital_ids` 조건(연결 · 병원 살아 있음 · 활성) | `services/crm_connections.py:37-42 · 53-61` |
| `KosEndpoints` 에 소켓 칸 없음 | `emr/kos/client.py:85-125` |
| 401 → 새 공유 토큰으로 한 번 더(`call`) | `client.py:580-601` |
| compose `x-backend` · worker/scheduler = `command` + `mem_limit` | `deploy/compose.yaml:24 · 76-85` |
| vm-deploy 「worker · scheduler · redis 돌고 있나」 | `scripts/deploy/vm-deploy.sh:211-220` |
| stg = 서버 없는 관문 | `.github/workflows/stg-gate.yaml:1-5` |
| 실물 사실(토큰 60초 · 만료 뒤에도 연결 유지 · `44 token is required`/`invalid token` · Origin/UA 검사 없음 · ping 25초 · userId ≠ 계정 id · 5자리 공유) | `research-socket-report.md` A1~A5 · `planner-instructions-1.md` — `spec-012:87-97` 과 같음 |
| 이벤트 2종 · 범위 · 사진 없음 | memory `reference_kos_schedule_socket` — `spec-012:39 · 101-105` 과 같음 |

**WARN** — W3 · W4(아래).

### 3. 「기존 회차가 처리」 · R4 — WARN

- 2 · 3 · 5 · 6 · 9 · 14: 맞다. 이벤트 회차는 `sync_schedules_hospital` 과 같은 태스크라 오늘 일정 전체 읽기, `outbox.confirm`, 방 배정 연쇄, `write_settle`, `_signal`(지문 `changed_since_last` 병원 전체), 매출 · 문진 발행을 그대로 탄다(`emr_sync.py:303-394` · `tasks/emr.py:123-153`).
- 4: 맞다. 회차가 하나이고 Redis 잠금도 같으니 「이벤트 1건 vs 옛 전체 스냅샷」 경쟁이 생기지 않는다(조사 B10 의 문제는 잠금을 따로 둘 때만 생김).
- 10: **일부만 맞다** — W1.
- **R4 「잠금 중이면 한 번 더」는 구현할 수 있다.** 같은 모양의 선례가 코드에 있다. 쓰기 큐의 `_run_outbox_passes`(`emr_sync.py:534-555`)는 `skipped_locked` 를 받으면 `day:outbox:dirty:<병원>` 표시를 남긴다. 잠금을 쥔 회차는 끝나면서 그 표시를 보고 다시 돈다. 리스너 쪽에서 처리해도 된다. 결과 저장소 `RedisAsyncResultBackend`(`common/tasks/factory.py`)로 발행한 태스크의 반환값(`"skipped_locked"`)을 받을 수 있다. 다만 「잠금 키가 있나」만 보고 발행하는 방식은 안 된다. 보고 나서 발행하는 사이에 안전망 회차가 잠금을 먼저 잡으면 그 이벤트가 사라진다. R4 `:125` 가 「건너뛰어져도 사라지면 안 됨 · 방법은 WORK」로 막아 둬서 SPEC 으로는 충분하다. 다만 이 위치를 정하는 문장이 system.md 와 어긋난다 → W5.

### 4. OQ 기본값 — WARN

| OQ | 판정 | 근거 |
|---|---|---|
| KS-2 묶음 창 | PASS | 첫 이벤트에서 창을 열고 1초 끝에 1번 발행(trailing) = 결정 2 「1초 안 이벤트 → 1번」. 창 안에 온 이벤트가 빠지지 않는다. 첫 반영이 1초 늦는 대가도 `:273` 에 적혀 있다. 먼저 발행하고 1초를 막는(leading) 방식이면 창 안의 뒤 이벤트를 놓치니 기본값이 맞다 |
| KS-3 | PASS | 「안전망 60초보다 짧게」는 결정 3(리스너가 죽으면 10초로 돌아감)에서 바로 나온다 |
| KS-4 · 5 · 6 · 7 · 9 · 10 · 12 | PASS | 결정과 어긋나지 않는다. KS-6(처음 붙을 때도 회차)은 결정 「다시 붙으면」을 넓힌 것인데 OQ 로 열어 두었다. KS-9 는 deployment.md 「KOS 주소 = Key Vault」 규칙(사용자 2026-11-09)을 따른다 |
| **KS-8** | **WARN** — W1 | 판정 = **못 잡는다(시술권만 바뀐 경우)** · 조건부로는 잡음 |
| **KS-11** | **WARN** — W2 | 기본값 「없음」이면 지금 compose 규칙상 배포가 안 된다 |

**KS-8 판정 근거(코드).** 회차가 고객의 시술권을 다시 읽는(`fetch_ticket_bundles` · `emr_sale_sync.py:286`) 대상은 Redis 「대기 고객」 집합이다. 이 집합에는 아래 세 길로만 들어간다.
1. 그 고객의 **오늘 일정에 붙은 구매**의 KOS `updatedDateTimeUtc` 가 바뀜 — `emr/sync_purchases.py:148-149` → `emr_sale_sync.py:259`
2. 오늘 작업의 `ticketConfiguration.ticketId` 가 DAY `visit_task.ticket_id` 와 다름 — `emr/sync_schedule_sales.py:238-265`(`:264`)
3. 이번 회차에 새로 귀가하거나 작업이 취소된 방문의 고객(`rereads`) — `emr_sync.py:356` → `emr_sale_sync.py:429`

회차는 소켓 payload(`visitorId`)를 보지 않는다(결정 1). 그래서 **위 셋이 모두 안 바뀐 채 시술권만 바뀐 경우는 이벤트 회차도 다시 읽지 않는다.** 예를 들면 잔여 횟수 손 조정, 만료일 변경, 양도처럼 그 고객의 오늘 구매나 작업이 바뀌지 않는 경우다. 시술권 사용(시술 완료)은 보통 작업 · 단계 변경과 함께 오고, 귀가 때 3번 길이 잡는다. 다만 KOS 가 시술권이 바뀔 때 연결된 구매의 `updatedDateTimeUtc` 도 올리는지는 **확인 안 됨**이다. 올린다면 1번 길로 잡힌다. 지금 10초 폴링에도 같은 한계가 있으니, SPEC 기본값 「못 잡으면 지금과 같은 한계」는 맞다.

---

## FAIL

없음.

## WARN

**W1. 정할 것 10(`ticketUpdated`)을 「기존 회차가 처리」로 쓴 문장이 실제보다 넓다** — `spec-012:118` · 케이스 매트릭스 `:202` · OQ-KS-8 `:279`
- 근거: 위 「KS-8 판정 근거」. 회차가 돌기는 하지만 시술권만 바뀐 변경은 반영하지 않는다(`sync_schedule_sales.py:264` · `sync_purchases.py:148`).
- 고칠 것: `:118` 을 「회차를 돌린다. 시술권 다시 읽기는 기존 『바뀐 고객만』 규칙(구매 갱신 · 작업 티켓 바뀜 · 귀가/작업 취소)을 따른다. 시술권만 바뀐 변경은 지금처럼 못 잡는다(OQ-KS-8)」로 좁힌다. KS-8 질문의 「확인 안 됨」을 「코드상 못 잡음 · KOS 가 그때 구매 `updatedDateTimeUtc` 를 올리는지만 확인 안 됨」으로 바꾼다. 결정 1 의 「10 이 닫힌다」와 다른 사실이라 **사용자 확인 1** 로 올린다.

**W2. OQ-KS-11 기본값 「메모리 상한 없음」으로는 지금 compose 규칙상 배포가 안 된다** — `spec-012:282` · deployment.md 「listener 상한은 아직 없다」 줄 · 「미결」 행
- 근거: 서버 compose 의 모든 서비스가 `mem_limit: ${DAY_MEM_*:?… must be set}` 이라 값이 비면 compose 가 실패한다(`deploy/compose.yaml:64 · 80 · 85`). deployment.md 가 리스너를 「`mem_limit ${DAY_MEM_<리스너>}` — worker · scheduler 와 같은 꼴」이라고 쓴 문장과도 맞지 않는다.
- 고칠 것: 기본값을 「첫 배포 전 잠정 값이 필요(WORK 에서 정함) → 배포 뒤 `docker stats` 로 고침」으로 바꾼다. 4GB 예산 표의 「≈ 1.2GB 남음」 안에서 정한다는 말도 함께 적는다. 값은 지어내지 않는다.

**W3. 「리스너는 자기 sign-in 을 하지 않는다」는 코드 사실과 다르다** — `spec-012:95` · FR5 `:243` · 하지 않는 것 `:256`
- 근거: 공유 경로 `KosClient._shared`(`client.py:407-449`)는 Redis 에 쓸 만한 토큰이 없으면 **잠금을 잡은 프로세스가 직접 sign-in** 해서 공유한다. Redis 가 고장 나면 혼자 받는다(`:444-449`). 리스너가 그 프로세스가 될 수 있다. 정본 문장은 DAY-SPEC-000 §2.2.2 「경로마다 새 sign-in 을 만들지 않는다 — 공유 토큰이 없거나 401 일 때 잠금 잡은 한 프로세스만」(`spec-000-data-model.md:296`)이다.
- 고칠 것: 「리스너는 자기 몫의 로그인 자리를 따로 만들지 않는다 — 공유 경로(`shared_adapter_for`)만 쓴다. 공유 토큰이 비었을 때 잠금 잡은 한 프로세스로서 sign-in 하는 것은 기존 규칙 그대로」로 바꾼다. 결정 5 의 뜻(자리 안 늘림)은 그대로 지킨다.

**W4. 인용 절 번호가 틀렸다** — `spec-012:94` · FR5 `:243` 「DAY-SPEC-000 §2.2.1 『시스템 계정 토큰 = 공유 토큰만』」
- 근거: 그 문장은 §2.2.2 「계정 — 누가 어떤 토큰으로」(`spec-000-data-model.md:286 · 296`)에 있다. §2.2.1 은 「원칙 5줄」(`:276`)이다. 개정 ⑦ spec-sync 3 줄(`:78`)도 「§2.2.2 시스템 계정 = 공유 토큰만」이라고 쓴다.
- 고칠 것: 두 군데 모두 §2.2.2 로 고친다.

**W5. 「한 번 더」를 누가 하는지 system.md 는 정했고 SPEC 은 WORK 로 미뤘다** — system.md 「폴링 방식」 새 줄(「건너뛴 이벤트는 **리스너의** 「한 번 더」가 회차 끝에 메운다」) vs `spec-012:125`(「어떻게 알고 끝을 어떻게 받는지는 WORK 몫」)
- 근거: 주체는 리스너(결과 저장소로 반환값 받기)일 수도, worker(쓰기 큐의 dirty 표시 선례 `emr_sync.py:534-555`)일 수도 있다. 둘 다 가능하다. worker 쪽이면 FR6 「리스너는 표시만」과도 맞고 리스너 쪽 상태가 줄어든다. architecture 문서가 SPEC 보다 먼저 정하면 안 된다.
- 고칠 것: system.md 의 「리스너의」를 빼고 「「한 번 더」(R4 · 주체는 WORK)」로 맞춘다. 같은 이유로 FR3 `:241` 의 「붙어 있음은 **scheduler** 가 읽어야」도 고친다. 실제로 10초 `sync_schedules` 태스크 몸통은 worker 가 돈다(scheduler 는 발행만 · `tasks/emr.py:255-260`). 「안전망 발행 쪽(`sync_schedules`)이 읽어야」로 바꾼다.

**W6. 30-work.md Spec Coverage 행 순서** — `products/day/30-work.md:54`
- 근거: DAY-SPEC-012 행이 010 과 011 사이에 들어가 있다. lint 는 통과한다(순서는 검사 안 함).
- 고칠 것: 011 아래로 옮긴다. 「Delivery 미발행 — 사용자 리뷰 뒤 `start-delivery`(spec-baseline:pending · baseline `45a2e7e3`)」라는 내용은 발주서 §6(WORK 는 사용자 리뷰 뒤)과 delivery-workflow 규칙에 맞는다. 이 내용 자체는 PASS.

## 기존 문서 정합 (§3-5) — 위 W2 · W5 · W6 말고는 맞음

- spec-000 개정 ⑬: 번호가 ⑫ 다음이다. 머리 인용 형식, `sources` 줄 추가, §1 서술 「→ (개정 ⑬)」, §2 「동기화」 행의 ~~10초~~ 취소선, §6 OQ-00-1 ~~취소선~~ + 「닫음」 모두 기존 관례대로다. 내용도 SPEC-012 R5 와 같다.
- 20-spec.md: 요약 줄, 표 2개, 읽는 순서 「공통 — 동기화」, OQ 링크가 모두 있다. SPEC List 상태가 `draft` 로 frontmatter 와 같다.
- system.md · deployment.md: 머리에 개정 날짜 줄이 있고, 그림 · 표 · `last_updated` 를 고쳤다. 리스너가 「DB 쓰기 없음」 · 「환경마다 1개」 · 「공유 토큰」 · 「env 칸 하나」라고 쓴 것이 SPEC R10 과 같다.
- log.md: 한 행, 종류는 `spec-add, spec-change, arch-change`, 영향 ID 012 · 000. PR 칸이 「근거 코디 …」인 것은 바로 아래 기존 행과 같은 관례다.

## 범위 (§3-6) — PASS

- `git status` 로 보면 바뀐 파일은 products/day/ 6개와 새 SPEC 1개뿐이다.
- 화면 문구나 UI 는 새로 만들지 않았다(`spec-012:22 · 67` 「화면 변경 없음」).

## 직원이 실물에서 만날 자리

- 데스크에서 시술권만 손봤을 때(잔여 · 만료 · 양도) DAY 시술권 표시는 소켓을 붙여도 지금처럼 바로 바뀌지 않는다. 그 고객의 구매나 작업이 바뀌거나 귀가해야 반영된다(W1).
- 리스너가 죽거나 배포로 재시작하는 동안에는 「붙어 있음」 표시가 만료될 때까지(KS-3) 그 병원 반영이 최대 60초 늦을 수 있다. 만료 시간을 짧게 잡아야 하는 이유다.

## 사용자 확인 (최소)

1. **KS-8**: 결정 1 은 정할 것 10(`ticketUpdated`)을 「기존 회차가 처리」로 닫았다. 그런데 코드상 기존 회차는 **시술권만 바뀐 변경을 못 잡는다**(W1). 이번 범위에서 이 한계를 그대로 두는지(SPEC 기본값 — 지금 10초와 같은 한계) 확인이 필요하다. 「`ticketUpdated` 의 `visitorId` 를 그 회차의 시술권 다시 읽기 대상에 넣는다」는 payload 를 읽는 일이라 결정 1 을 건드린다. 그래서 여기에 판정으로 넣지 않고 질문으로만 남긴다.

## 참고 (판정 밖 · 결정을 건드림)

- **회차 빈도에 상한이 없다.** 이벤트 회차 하나마다 오늘 일정 전체 읽기, 매출 태스크(오늘 구매 id 전부 `fetch_purchases` · `emr_sale_sync.py:456`), 문진 태스크가 따라 돈다. 바쁜 시간에 이벤트가 계속 오면 묶음 1초 + 「한 번 더」 때문에 회차가 끊김 없이 이어 돌 수 있다. 그러면 KOS · DB 호출이 지금(10초에 1번)보다 늘 수 있다. 결정 7 「부하가 남으면 나중」의 범위 안이지만, dev 배포 뒤 측정 항목(발행 수 지표 R9)으로 지켜볼 것.
- `KosEndpoints.require()`(`client.py:117-125`)는 주소 세 칸이 필수다. 새 소켓 칸을 여기 넣으면 R8 「비면 연결만 안 함」이 깨진다. WORK 에서 주의할 것.
- `ticketUpdated` payload 에는 `visitorId` 가 있다(memory). W1 을 나중에 좁히려면 이 값이 가장 싼 입력이다. 결정 7 이후의 일이다.
