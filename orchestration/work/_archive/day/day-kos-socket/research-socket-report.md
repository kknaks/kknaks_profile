# research — KOS 일정 소켓: 시스템 계정 실물 + DAY 붙일 자리

- 작성: day researcher · 2026-12-08
- DAY 코드 기준: `CENTURION_DAY` `d855df18`(origin/dev · 워크트리 `day-kos-socket` · 읽기만)
- 소켓 사실의 정본: memory `reference_kos_schedule_socket`(HAR 6개) — 여기서는 거기 없는 것만 적는다
- 값(토큰 · 비밀번호 · 테넌트 id · 고객 정보)은 적지 않는다. 키 이름 · 상태 코드 · 건수만.

> ⚠ **연결한 테넌트가 DEMO(`6a793cd9…`)인지 명동점인지 확인 안 됨.** 시스템 계정의 `get-user-tenants` 가 **2건**을 돌려줬고, 탐침은 첫 행의 `id` 로 토큰을 받아 그 room 에 3분 연결했다. tenantId 를 기록하지 않아(값 비기록 원칙) 지금은 가를 수 없다. 한 일은 토큰 발급 · 소켓 수신뿐이고 쓰기 0 · 이벤트 0건이다. 가르려면 sign-in 1회가 더 필요하다(지금 다시 5/5).
>
> **세션 해제는 2건뿐이다 — 「모든 세션 해제」는 하지 않았다.** ① 사용자 승인 1건(표시 없는 브라우저) ② 내 세션 1건. `(local)` · `(dev)` · `(prod)` 는 건드리지 않았다(16:2x 재조회로 셋 다 남아 있음 확인).

## 요약

| # | 질문 | 답 |
|---|---|---|
| A1 | 시스템 계정 → 소켓 토큰 200? | **된다.** 시스템 계정 Bearer 로 `issue-schedule-socket-token` 200 · `{token}` · JWT 60초(16:12 KST). 첫 시도(16:07)는 5/5 로 막혀 사용자 승인으로 표시 없는 브라우저 세션 1개를 해제한 뒤 다시 돌렸다 |
| A2 | 연결 · `40{"sid"}` · userId | 연결 101 → `40{"sid"}` 를 받는다. JWT `userId` 는 get-user-account `data.id` 와 **다르다** — sign-in Bearer JWT 의 값 하나와 같다(사용자 계정 id 로 보임) |
| A3 | 3분 유지 · 이벤트 | 180초 유지 · ping 25초 간격 7회 모두 pong · **이벤트 0건**(연결은 유지됨) |
| A4 | Origin · UA · 토큰 없음 | Origin 을 빼도, UA 를 `python-websockets` 로 바꿔도 **거절되지 않는다**(101 + `40{sid}`). 토큰 없이 `40` → `44{"message":"token is required"}` · 잘못된 토큰 → `44 invalid token` |
| A5 | 60초 만료 뒤 | 이미 연결된 소켓은 **유지된다**(발급 59초 뒤 만료 → 180초까지 OPEN · 끊김 0). 만료 토큰으로 **새** 연결 → `44 invalid token` |
| B6 | 토큰 진입점 | `KosClient.internal_token()` + Redis 공유 토큰(`shared_adapter_for`) — 리스너가 그대로 쓰면 sign-in 이 늘지 않는다 |
| B7 | payload 그대로 넣기 | 소켓 `schedule` 과 폴링 일정 행의 **최상위 23키가 같다**. 1건을 넣는 길(`ext_reads._schedules` → `apply_schedules(reconcile_absent=False)`)이 이미 있다 |
| B8 | 매출 · 문진 1건 단위 | 문진은 고객 목록 입력이라 1건도 된다. 매출은 **병원 단위 가정**(병원 확인 시각 · 메시지 순서 가드)이 있어 1건으로 부르면 어긋난다 |
| B9 | 쓰기 큐 확인 입력 | `outbox.confirm(session, hospital, vendor, {VisitId: NormalizedVisitData}, now)` — 방문 dict 하나만 있으면 된다 |
| B10 | 잠금 | Redis `day:lock:emr:schedules:<병원>`(잡지 못하면 **건너뜀**) + PG advisory `day:ext-write:<병원>`(**기다림**) + 방문 잠금(기다림) |
| B11 | 배포 | `x-backend` 앵커로 서비스 하나를 더 두면 된다. 서버 환경은 dev · prod 둘이고 stg 는 브랜치 관문뿐(서버 없음) |
| B12 | 병원 목록 · 자격 | `syncable_hospital_ids()` 를 그대로 쓸 수 있다. 자격은 `crm_connection.config`(tenant_id 평문 · email/password 암호화) |

---

## A. 실물 (DEMO 테넌트 · 시스템 계정)

### 진행 기록 (KST)

| 시각 | 요청 | 결과 |
|---|---|---|
| 16:07:19 | sign-in 1차(DAY 와 같은 UA · Origin · kos-client-uri, UA 끝 표시 ` (research-socket)`) | **401** `SignInLimitExceeded` · 본문 키 `className · errorProperties · message · properties · status` |
| 16:08 경 | (실수) 목록 스크립트가 탐침 모듈을 import 하면서 sign-in 을 한 번 더 시도 | 401 · 세션 생기지 않음 |
| 16:08 경 | `get-active-sign-ins`(email/password · 읽기) | 200 · 5건 · 행 키 `id · ipAddress · signedInDateTimeUtc · userAgent` |
| 16:12 직전 | 사용자 승인(코디 전달)으로 **표시 없는 브라우저 세션 1개 해제** | revoke 200 · 5 → 4 |
| 16:12:28 | sign-in(1회) → 테스트 → 16:16:13 내 세션 해제 | 아래 · 해제 200 · 끝난 뒤 4건(내 UA 0) |

**활성 로그인 5건(16:08 · UA 끝 표시)** — ⚠ 앞서 코디에게 보낸 「표시 없음 4 · (local) 1 · (dev) 없음」은 내 판독 오류였다. 바로잡은 목록:

| 로그인 시각(UTC) | 표시 | UA 요약 |
|---|---|---|
| 03:04:18 | `(local)` | Mac · Chrome/150(DAY 웹 UA) |
| 04:25:51 | `(dev)` | Mac · Chrome/150(DAY 웹 UA) |
| 05:03:51 | `(prod)` | Mac · Chrome/150(DAY 웹 UA) |
| 05:04:17 | 표시 없음 | Mac · Chrome/156 — **해제함** |
| 06:14:27 | 표시 없음 | Mac · Chrome/156 — 둠 |

- 해제한 세션: UA = Macintosh · Chrome/156(표시 없음 · 사람 브라우저로 보임). 기준 시각은 로그인 05:04:17Z 다. 목록에 「마지막 활동」 칸이 없어서(행 키 4개뿐) 표시 없는 2개 중 **로그인 시각이 더 이른 것**을 골랐다.
- **`(prod)` 표시가 이 DEMO 시스템 계정에 있다** — DAY prod 가 같은 계정으로 로그인해 있다는 뜻이다. 5기기 자리를 local · dev · prod · 사람이 함께 쓴다. 리스너를 붙여도 B6 의 공유 토큰을 쓰면 자리는 늘지 않는다.

### 해제한 세션 — 정확히 2건

| # | 언제(KST) | 무엇 | UA 표시 | UA 요약 | 마지막 활동 시각 |
|---|---|---|---|---|---|
| 1 | 16:12 직전 | 사용자 승인 해제 | 없음(브라우저) | Macintosh · Chrome/156 | 확인 안 됨 — 목록에 활동 칸이 없음 · 로그인 05:04:17Z(14:04 KST) |
| 2 | 16:16:13 | 내 세션(탐침 · 표시 ` (research-socket)`) | `research-socket` | Macintosh · Chrome/150 | 로그인 16:12:28 KST |

- `get-active-sign-ins` 행 키는 `id · ipAddress · signedInDateTimeUtc · userAgent` 넷뿐이다. 「마지막 활동」 칸이 없어 로그인 시각을 적었다
- 탐침 코드의 해제 조건 = `userAgent == 내 UA(…(research-socket))` **그리고** 로그인 시각 ≥ 시작 시각 → 1건(`probe2.log` 「mine=1 · revoke 200 · after total=4 mine=0」)
- 16:2x 재조회(읽기) 5건:
  - 03:04:18Z `(local)` · 04:25:51Z `(dev)` · 05:03:51Z `(prod)` — 모두 Mac · Chrome/150 · DAY 웹 UA
  - 06:14:27Z 표시 없음 · Chrome/156
  - **07:16:21Z(16:16:21 KST) 표시 없음 · Chrome/150** — 내 해제 8초 뒤 새로 생긴 로그인. 내 UA 가 아니다(표시 없음) → 사람 로그인으로 보인다
  - → 지금 다시 5/5

### A1. 소켓 토큰 발급 — **200**

- sign-in 200 · 본문 키 `data{channelTalkMemberHash · email · id · name · tenantIds · token} · tokenExpiredDateTimeUtc`. Bearer JWT 키 `email · exp · iat · id · signInId · tenantIds`
- tenantId: DAY 는 sign-in 응답을 쓰지 않고 `crm_connection.config.tenant_id` 를 쓴다(아래 「코드에서」). 탐침은 config 가 없어 `common/v1/tenant/queries/get-user-tenants` 를 읽었다 — 행 키 `hospitalCode · hospitalId · hospitalName · hospitalNationality · id · mode · namespace`
  - **2건이 왔고, 탐침은 첫 행의 `id` 로 연결했다.** ⚠ **그 행이 DEMO(`6a793cd9`)인지 명동점인지 확인 안 됨** — tenantId · 이름 · mode 를 출력하지 않았다(맨 위 경고)
  - 이 계정에 테넌트가 2개 붙어 있고 `(prod)` 세션도 있으므로 다른 한 곳은 운영 지점일 수 있다
  - 한 일은 토큰 발급(`issue-*` · 허용된 예외)과 소켓 수신뿐이다. 쓰기 0 · 이벤트 0건이라 받은 데이터도 없다
- `POST /tenants/{t}/schedule/socket/v1/commands/issue-schedule-socket-token` `{}` + Bearer → **200** · 본문 키 `token` · JWT 키 `exp · iat · tenantId · typ · userId` · `typ = schedule-socket` · 수명 60초 · `tenantId == 요청 테넌트`
- 같은 httpx 클라이언트에서 **Authorization 헤더를 빼고** 발급해도 200 이었다. 다만 sign-in 응답 쿠키가 클라이언트에 남아 실렸을 수 있다(쿠키를 기록하지 않음). → **Bearer 가 꼭 필요한지는 확인 안 됨.** 「Bearer 로 된다」만 확인됨

### A2. 연결

- `wss://schedule-socket.kos-solution.com/socket.io/?room={t}&EIO=4&transport=websocket` + Origin `https://app.kos-solution.com` + DAY 웹 UA
  - 101 → open 패킷 `0{maxPayload · pingInterval=25000 · pingTimeout=20000 · sid · upgrades=[]}`
  - `40{"token"}` 를 보내면 → `40{"sid"}`(+0.0초)
- JWT `userId` ≠ `get-user-account` `data.id`(DAY 가 「시스템 계정 id」로 쓰는 테넌트 직원 계정 id · `client.py:567-577`)
  - 대신 sign-in Bearer JWT payload 값 하나와 같았다. 키는 기록하지 않았는데 `id`(사용자 계정 id)로 보인다 — 확인 안 됨
  - → 소켓 토큰의 userId 는 **사용자 계정 id** 이지 테넌트 직원 id 가 아니다. 이벤트의 「누가」 판단에 이 값을 쓰려면 정할 것(아래 15)

### A3. 3분 유지

- 16:13:04 ~ 16:16:04 · 180.0초 · 끝 상태 OPEN
- ping(서버 `2`) 7회 · 간격 25.0~25.1초 · 모두 `3` 으로 답함 · 끊김 0
- **이벤트 0건** — 그 시간 그 테넌트에 조작이 없었던 것으로 본다. 그래서 「연결은 유지됨, 수신 확인은 안 됨」이다. 시스템 계정 토큰으로 `updated` 가 실제로 오는지는 **확인 안 됨**(조작을 일으키는 것은 금지라 기다림만)

### A4. 거절 조건 (각 1회 · 새 토큰)

| 시험 | 결과 |
|---|---|
| Origin 헤더 없음 | 101 · `40{sid}` — **거절 안 됨** |
| UA = `python-websockets/16`(브라우저 UA 아님) | 101 · `40{sid}` — **거절 안 됨**(REST 내부 API 의 UA 403 과 다름) |
| 토큰 없이 `40` | 101 뒤 `44{"message":"token is required"}` · 소켓은 열린 채(서버가 닫지 않음 · 8초 관찰) |
| 잘못된 토큰 | `44{"message":"invalid token"}` |

### A5. 토큰 60초 만료 뒤

- 이미 붙은 연결은 만료(발급 +59초) 뒤에도 180초까지 유지됐다 — **연결 시점에만 검사**
- 발급 181초 지난 토큰으로 새 연결 → `44 invalid token` — 재연결마다 새 토큰이 필요하다(memory 와 같음)

### 정리

- 16:16:13 `get-active-sign-ins` 5건(내 것 1) → 내 UA 1건 revoke 200 → 4건 · 내 것 0
- 스크립트는 scratchpad(레포 밖) `sock_probe.py` · `revoke_one.py`

### 코드에서 미리 확인한 것 (A1 관련)

- **tenantId 는 sign-in 으로 얻지 않는다.** `crm_connection.config.tenant_id`(평문) → `KosCredentials.tenant_id`(`backend/day/emr/kos/client.py:128-143`). 내부 경로는 `tenants/{tenant_id}/…`(`client.py:339-343`)다. 평문인 이유: `backend/day/models/hospital.py:29-31`(`CRM_CONFIG_SENSITIVE_KEYS = open_api_key · system_email · system_password`)
- 내부 헤더 = UA + `Origin <web>` + `kos-client-uri <web>/<tenant>/reservation/schedule/`(`client.py:324-334`) · UA = 웹 UA + ` (<KOS_CLIENT_TAG>)`(`client.py:65-76`)

---

## B. DAY 코드 — 붙일 자리 (`d855df18`)

### B6. 시스템 계정 Bearer 진입점

| 무엇 | 위치 |
|---|---|
| Bearer 얻기(캐시 · 10분 전 갱신 · 401 이면 다시) | `KosClient.internal_token(force, rejected)` `client.py:384-401` · `REFRESH_BEFORE = 10분` `client.py:59` · `_usable` `client.py:403-405` |
| 프로세스 사이 공유(Redis 암호화 저장 + 잠금, C35) | `KosClient._shared` `client.py:407-449` · `RedisSystemTokenStore` `backend/day/bootstrap/kos_tokens.py:45-58` |
| 병원별 어댑터(공유 토큰 포함) | `shared_adapter_for(connection, settings)` `kos_tokens.py:67-69` → `adapter_for` `backend/day/emr/factory.py:130-150` → `build_adapter` `factory.py:77-98` |
| 내부 POST 한 번(401 → 새 토큰으로 한 번 더) | `KosClient.internal(path, body)` `client.py:626-627` · `call` `client.py:580-601` |
| 헤더 | `KosClient.internal_headers(token)` `client.py:324-334` |
| 5기기 제한 자동 정리(같은 표시 중 가장 오래된 것 하나) | `_new_internal_token` `client.py:480-498` · `_revoke_oldest_own` `client.py:507-542` |

리스너의 소켓 토큰 발급은 `adapter.client.internal("schedule/socket/v1/commands/issue-schedule-socket-token", {})` 한 줄로 부를 수 있다. 이 호출은 `call("internal")` 경로라 Bearer 401 재시도도 탄다. 응답 `{token}` 은 `_json` 으로 받는다. **같은 `shared_adapter_for` 를 쓰면** Redis 공유 토큰을 함께 쓰게 되어, 리스너 프로세스가 생겨도 시스템 계정 sign-in 수(= 5기기 자리)가 늘지 않는다. 공유 키는 tenant · email · `KOS_CLIENT_TAG` 의 해시다(`factory.py:68-75`). 단 이 경로는 A1 이 막혀 실물로는 확인하지 못했다.

### B7. 일정 1건 반영 — payload 를 그대로 넣을 수 있나

**지금 폴링 경로**

`tasks/emr.py:255-260 sync_schedules`(10초) → `sync_schedules_hospital` `emr.py:113-156` → `emr_sync.run_schedules` `backend/day/services/emr_sync.py:287-414` → `adapter.fetch_schedules`(`backend/day/emr/kos/__init__.py:328-378`)
- 응답 `schedule/v2/queries/get-schedules-grouped-by-zone`(`__init__.py:93`)의 `data[].schedules[]` 를 `mapper.flatten_schedules`(`mapper.py:290-301`)로 펼친다
- 행마다 `mapper.visit(row)`(`mapper.py:539`) · `mapper_purchase.schedule_sale(row)`(`mapper_purchase.py:95`) · `schedule_kos_keys(rows)`
- → `NormalizedSchedulesData` → `sync_schedules.apply_schedules(...)`(`backend/day/emr/sync_schedules.py:79-378`)
- 같은 transaction 에서 이어지는 단계(`emr_sync.py:321-366`): `kos_calls.apply` · 공지 · 동행 정리 · `outbox.confirm` · 방 배정 연쇄 · `board_room_assign.complete_isolated` · `write_settle` · commit → `_signal`

**키 비교** — 소켓 `updated.schedule` 과 폴링 일정 행, 키 이름만

- 소켓 표본: Downloads HAR 4개(`소켓2` · `이건학3전체` · `이건학3전체2` · `이건학3day`)의 schedule-socket `updated` 61건
- 폴링 표본: `reference/2026-12-02-kos-har` 의 v2 응답(`귀가` · `방배정` · `시술이동` · `시술현황_새로고침`) 일정 30건
- 이번에 본 Downloads HAR 4개에는 폴링 응답이 없었다(KOS 웹은 소켓 뒤 재조회 0 — memory 와 같음)
- 같은 HAR 안의 `42/front-v8-2,…` 프레임은 channel.io 채팅 위젯 소켓이다. KOS 일정과 무관해서 뺐다

| 비교 | 결과 |
|---|---|
| 최상위 키 | **둘 다 23개 · 완전히 같다**: `consultation · consultations · createdDateTimeUtc · deleted · etceteraWorks · flowStep · flowStepUpdatedDateTimeUtc · id · occupiedResources · orderMemo · prescriptionIds · purchaseIds · purchases · reactions · receptionDateTimeUtc · reservation · reservationTagIds · taskTimers · tasks · updatedDateTimeUtc · visitor · visitorLocation · zone` |
| 소켓에만 있는 중첩 키 | 0 |
| 폴링에만 있는 중첩 키 | `etceteraWorks[].*` · `visitor.categories[].*` · `consultations[].consultationDoctors[].*` · `tasks[].procedureConfiguration.medicalServiceConfiguration.machines[].*` · `…productOptionConfiguration.translsMap.*.translation.{en,ja,ko,zh-*}` 등 29경로 |
| 위 차이의 원인 | 소켓 표본 61건 모두 `etceteraWorks` · `visitor.categories` · `consultationDoctors` 가 **빈 목록**이었다(키는 있음 — 예: `visitor.categories` 키 61/61, 값 비어 있음 61/61). 폴링은 `etceteraWorks` 1/30 · `categories` 4/30 이 채워져 있었다. → **빠진 것인지 표본에 없었던 것인지 확인 안 됨.** 채워진 소켓 표본이 필요하다 |

**1건을 넣을 수 있는 함수 — 이미 있다**

- `ext_reads._schedules(rows, now)`(`backend/day/emr/kos/ext_reads.py:265-277`): 원 일정 행 목록 → `NormalizedSchedulesData`(`mapper.visit` · `schedule_kos_keys`)
  - 지금은 상세 조회 `fetch_ext_visit`(`ext_reads.py:142-149`, `get-schedule-detail` 한 건)가 쓴다
  - **이 함수는 `sales`(매출 참조)를 채우지 않는다** — 폴링 `fetch_schedules` 와 다른 점
- `ext_sync._save_scoped_schedules`(`backend/day/services/ext_sync.py:376-424`): `lock_hospital` → `apply_schedules(..., reconcile_absent=False, snapshot_started_at=now)` → `kos_calls.apply` → `apply_kos_keys`. 이것이 「일부 일정만 반영」의 선례다(`ext_sync.refresh_visit` `ext_sync.py:350-373`)
- `apply_schedules` 의 `reconcile_absent=False`(`sync_schedules.py:87 · 349-350`)는 창 안의 「이번에 없던 방문 → 사라짐」을 건너뛴다. 1건 반영에 꼭 필요한 스위치다
- 폴링 회차에만 있고 위 선례에는 **없는** 단계: `outbox.confirm` · 방 배정 연쇄 · `board_room_assign.complete_isolated` · `sale_rereads` · `write_settle.apply_stages/announce` · `reservation_request_settle` · 공지 · 동행 정리 · `_signal`(`emr_sync.py:321-366`). 이벤트 경로가 이 가운데 무엇을 함께 돌지는 정할 것이다
- 주의:
  - `board_events.changed_since_last` 는 **병원 전체 방문 목록의 지문**을 Redis 키 하나에 둔다(`backend/day/services/board_events.py:141-157`, scope 인자 있음). 1건으로 같은 키를 덮으면 다음 10초 회차가 「바뀜」으로 판단한다
  - `NormalizedSchedulesData` 의 창(`window_start/end`)은 `_schedules` 가 그 1건 시각으로 만든다(`ext_reads.py:270-275`)

### B8. 매출 · 문진 · 고객 — 1건 단위로 부를 수 있나

| 대상 | 입력 | 1건 단위 | 근거 |
|---|---|---|---|
| 문진 `sync_questionnaires_hospital(hospital_id, customers)` | 고객 KOS id 목록 | **된다** — 목록이 1개여도 됨. 잠금은 병원 단위 `questionnaires`(바쁘면 건너뜀) | `tasks/emr.py:187-205` · `emr_questionnaire_sync.run_questionnaires` → `run_job("questionnaires")`(`emr_questionnaire_sync.py` ~170-195) |
| 매출 `sync_sales_hospital(hospital_id, message)` | `sales_message(sales, published_at, rereads, observed_at, unread)` | **형식은 되지만 의미가 병원 단위다** | `tasks/emr.py:123-141 · 173-184` · `emr_sale_sync.run_sales` `emr_sale_sync.py:401-474` |
| 고객 | 일정 반영 안 `apply_customers`(같은 transaction) | 일정 1건과 함께 들어간다 | `sync_schedules.py:102-110` |
| KOS 키 보충 | `_kos_keys` → `emr_kos_keys.apply_isolated` | 1건 응답으로도 부를 수 있음(`ext_sync` 선례는 `apply_kos_keys` 직접) | `tasks/emr.py:96-105` · `ext_sync.py:414-420` |

매출을 1건으로 부를 때 걸리는 점:

1. `apply_prescriptions(..., hospital_checked=True)` 는 확인 시각을 **병원 한 칸**(`hospital.prescriptions_checked_at`)에 쓴다(#333, `backend/day/emr/sync_schedule_sales.py:79-87 · 113-121 · 172-180`). 1건 메시지로 이 시각을 올리면, 그 회차에 보지 않은 다른 방문도 확인된 것처럼 된다
2. 메시지 순서 가드 `published_key(병원)` 에 따라 같은 병원에서 `published_at <= 마지막` 인 메시지는 버린다(`emr_sale_sync.py:378-380 · 430-439`). 이벤트 메시지가 먼저 처리되면, 그보다 앞서 발행된 10초 전체 메시지가 stale 로 버려질 수 있다
3. 잠금 `sales` 가 병원 단위라(`emr_sync.py:167`) 이벤트와 폴링이 서로 건너뛸 수 있다
4. `_schedules`(1건 경로)는 `sales` 를 만들지 않는다 — 소켓 행에 `mapper_purchase.schedule_sale(row)` 를 따로 불러야 한다(최상위 키 `purchaseIds · prescriptionIds · tasks` 는 소켓에도 있음)

### B9. 쓰기 큐 확인 — 무엇을 보고, 소켓이면 입력이 무엇인가

- `outbox.confirm(session, hospital_id, vendor, visits, now)`(`backend/day/emr/outbox_confirmation.py:43-81`)
  - 입력 `visits` = `{VisitId: NormalizedVisitData}` — `apply_schedules` 가 두 번째 값으로 돌려주는 dict 그대로(`sync_schedules.py:377` · `emr_sync.py:341`)
  - 그 방문들의 `ExternalOutbox` 행(`status ∈ SENT · UNKNOWN`)만 본다. 범위 밖이나 방문 없는 쓰기는 보지 않는다(docstring `:50-55`)
- `decide_on_poll(op, same_visit, received)`(`backend/day/emr/outbox_rules.py:140-164`)가 보는 것:
  - `expect_met(op.expect, 받은 방문)` — 칸별 확인 조건(`outbox_rules.py:407-433` · `reservation_met :337` · `_task_met :187` · `visitor_fields_met :391`)
  - 같은 순서 키의 뒤 쓰기가 같은 칸을 바꿨나(`_superseded :466`)
  - 메모(`memo_overtaken :226`) · 원장 호출(`call_overtaken :254`) · 상담 시작(`consultation_overtaken :171`)
- 소켓으로 바로 확인하려면: 소켓 `schedule` → `mapper.visit` → `apply_schedules`(1건) → 돌려받은 dict 를 `outbox.confirm` 에 넣는다. 입력은 폴링과 같은 타입이다
  - 확인되면 방 배정 연쇄(`confirmed.room_assign_added` → `board.follow_room_assign`, `emr_sync.py:343-344`)도 이어진다
- 키 비교(B7)에서 `tasks[]` 최상위는 같았다. 다만 확인 조건이 쓰는 `etceteraWorks`(방 배정 기타 작업 — `with_card_room` · `room_assign_etc_task_id`)는 소켓 표본에서 비어 있어 **확인 안 됨**

### B10. 잠금 — 이벤트 1건이 10초 회차와 겹치면

| 잠금 | 종류 | 범위 | 못 잡으면 | 위치 |
|---|---|---|---|---|
| `day:lock:emr:schedules:<병원>` | Redis `SET NX EX` | 병원 | **기다리지 않고 회차를 건너뜀**(`skipped_locked`) | `common/redis.py:74-90` · `emr_sync.py:153-154 · 201-216` · TTL 60초(`common/config.py:130`) · 상한 = TTL − 5초(`emr_sync.py:178-180` · `config.py:133`) |
| `day:ext-write:<병원>` | PG `pg_advisory_xact_lock` | 병원 · transaction 끝까지 | **기다림** | `backend/day/emr/sync_partner_guards.py:17-20` · `apply_schedules` 첫 줄 `sync_schedules.py:97` · `ext_sync.py:382` |
| `outbox:visit:<방문>` → `board:<방문>` | PG advisory(정렬된 순서) | 방문 | **기다림** | `backend/day/emr/sync_tasks.py:120-140` · `sync_schedules.py:167` |
| 시스템 토큰 발급 | Redis 잠금 + 프로세스 `asyncio.Lock` | 병원 · 종류 | 20초까지 다시 읽으며 기다리다 혼자 받음 | `client.py:311 · 407-449` |

- 이벤트 경로가 **같은 Redis `schedules` 키**를 쓰면, 10초 회차가 도는 동안 들어온 이벤트는 건너뛰어진다. 다음 회차가 덮으므로 최대 10초 늦어진다. 반대로 이벤트가 키를 잡고 있으면 그 10초 회차가 건너뛰어진다
- **다른 키(또는 Redis 잠금 없음)**로 가면 PG advisory `day:ext-write:<병원>` 이 둘을 직렬로 세운다(기다림). 이 경우 10초 회차의 KOS 조회는 transaction 밖(`emr_sync.py:303-306`)이라, 이벤트 1건이 commit 된 뒤에 그보다 **먼저 받은 옛 전체 스냅샷**이 반영될 수 있다
  - 지금 이 틈은 `snapshot_started_at` · `refs.link(external_updated_at=…)`(`sync_schedules.py:157-163`)로 얼마나 막히는지 **확인 안 됨**(갱신 시각 순서 가드가 방문 행 전 칸에 걸리는지 미확인)
- `ext_sync` 1건 반영(선례)은 Redis 잠금 없이 `_refresh_once` 중복 제거 + PG advisory 만 쓴다(`ext_sync.py:76-93 · 372 · 382`)

### B11. 배포 — 리스너 서비스를 같은 꼴로

- 서버 compose `deploy/compose.yaml`:
  - 공통 앵커 `x-backend`(`:24-40`) = 이미지 digest · env_file(`config/<env>.env` + `/etc/day/<env>/app.env`) · `internal` 네트워크 · redis healthy 의존 · `init` · `restart unless-stopped` · 로깅
  - `worker`(`:76-80`) · `scheduler`(`:82-85`)는 앵커 + `command` + `mem_limit ${DAY_MEM_*}` 가 전부다
- 리스너를 같은 꼴로 두려면:
  1. `compose.yaml` 서비스 하나(`<<: *backend` · `command` · `mem_limit: ${DAY_MEM_<리스너>:?…}`)
  2. `deploy/config/dev.compose.env` · `prod.compose.env` 에 메모리 값(지금 dev worker 256m · scheduler 192m / prod 384m · 384m)
  3. 진입점 모듈 — `runtime/` 은 `day.public` 만 import 할 수 있다(`backend/tests/architecture/test_import_boundaries.py:3-12`)
     - worker · scheduler 는 taskiq CLI 모듈 인자로 `day.tasks` 를 읽어 이 경계를 피한다(`backend/runtime/worker.py:1-6` · `scheduler.py:1-6`)
     - 리스너는 taskiq 가 아니라서 `day.public` 에 진입점을 내보내거나 `python -m day.<…>` 형태가 필요하다 — 정할 것
  4. `scripts/deploy/vm-deploy.sh:211-225` — 배포 뒤 「worker · scheduler · redis 가 돌고 있나」 확인 목록에 리스너 추가
  5. env: 새 비밀값은 필요 없다. KOS 주소 · `KOS_CLIENT_TAG`(dev `config/dev.env:45` · prod `config/prod.env:46`) · DB · Redis · 암호화 키를 같은 env_file 에서 받는다. 소켓 주소(`wss://schedule-socket.kos-solution.com`)를 env 로 둘지는 정할 것 — 지금 `KosEndpoints` 에 칸이 없다(`client.py:85-125`)
- 로컬 `deploy/compose.local.yaml`: 같은 `x-backend` 앵커(`:10-57`, `profiles: ["app"]`) · worker(`:138-145`) · scheduler(`:147-152`) 꼴로 하나를 더 두고 `migrate` 완료에 의존시킨다
- 환경 수:
  - 서버는 **dev · prod 두 project**(`day-dev` · `day-prod`, 한 VM · `compose.yaml:1-12` · `name: day-${DAY_DEPLOY_ENV}`)
  - **stg 는 서버 · DB · env 가 없는 브랜치 관문**이다(`.github/workflows/stg-gate.yaml:1-5`). 「dev · stg · prod 세 환경」 중 리스너가 뜨는 곳은 dev · prod(+ 로컬)
  - 환경마다 리스너 1개: scheduler 처럼 여러 개 띄우면 같은 이벤트를 겹쳐 받는다(`runtime/scheduler.py:6` 의 같은 이유)

### B12. 병원 목록 · 병원별 KOS 자격

- 목록: `syncable_hospital_ids(session)`(`backend/day/services/crm_connections.py:53-61`)
  - 조건: `crm_connection.deleted_at IS NULL · hospital.deleted_at IS NULL · hospital.is_active`(`:37-42`)
  - 태스크는 `_hospitals()`(`tasks/emr.py:108-110`)로 쓴다. 리스너도 **같은 함수를 그대로** 쓸 수 있다
- 병원 하나의 연결: `syncable_connection(session, hospital_id)` → `ConnectionConfig(hospital_id, vendor, config)`(`crm_connections.py:64-73 · 49-50`)
- 자격: `crm_connection.config` 의 `open_api_key · tenant_id · system_email · system_password`(`client.py:128-143`)
  - email · password · open key 는 암호화 칸이고, `tenant_id` 는 평문(`models/hospital.py:29-31`)
  - 소켓 room = tenantId 이므로 연결 주소는 평문 칸만으로 만들 수 있다. 토큰 발급에는 시스템 계정 Bearer 가 필요하다
- 병원이 추가 · 비활성 · 설정 변경되는 것을 리스너가 언제 알아챌지(목록을 다시 읽는 주기) — 정할 것. 어댑터 캐시는 설정 지문이 바뀌면 새로 만든다(`factory.py:142-150`)
- 시스템 계정 sign-in 은 병원(테넌트 · 계정 · 표시)마다 하나를 Redis 로 공유한다. 리스너가 같은 저장소를 쓰면 병원당 로그인 자리가 늘지 않는다(B6)

---

## 정할 것 (SPEC 몫 — 여기서 결정하지 않음)

1. **실물 남은 것**: ① 연결한 테넌트가 DEMO 였는지(get-user-tenants 2건 중 첫 행) ② 시스템 계정 토큰으로 `updated` 실제 수신(3분 0건) ③ Bearer 없이도 발급되는지(쿠키 영향 배제)
2. **반영 방식**: payload 직접 반영(`mapper.visit` → `apply_schedules(reconcile_absent=False)`) vs 이벤트를 신호로만 받고 1건 재조회(`fetch_ext_visit` = get-schedule-detail) vs 병원 전체 회차를 즉시 1번 발행
3. **이벤트 경로가 함께 돌 단계**: `outbox.confirm` · 방 배정 연쇄 · `kos_calls.apply` · `write_settle` · `sale_rereads` · `_signal` 중 무엇을
4. **잠금 키**: 같은 Redis `schedules` 키(건너뜀) vs 별도 키 + PG advisory 직렬(기다림) — 그리고 옛 전체 스냅샷이 새 이벤트를 덮는 순서 문제의 가드
5. **매출 · 문진**: 이벤트마다 발행할지, 병원 단위 회차에만 둘지 — 매출은 병원 확인 시각 · 메시지 순서 가드와 충돌(B8 ①②)
6. **화면 신호 지문**: `changed_since_last` 를 이벤트 경로에서 어떤 scope 로 쓸지 / 바로 `board_changed` 를 쓸지
7. **안전망 폴링 주기**: 10초 그대로 / 늘림 — DB 부하(1단계 측정)와 함께
8. **재연결 정책**: 토큰 60초 · 재연결마다 새 토큰 · 백오프 · 끊긴 동안 놓친 이벤트를 안전망 회차로 메울지
9. **중복 · 순서**: `version` 이 늘 0 — 멱등 upsert 와 순서 판단 기준(`updatedDateTimeUtc`?)
10. **`ticketUpdated`(시술권) 처리**: 매출 경로로 보낼지
11. **리스너 진입점과 import 경계**: `day.public` 내보내기 vs `python -m day.…` · 헬스 체크 · `vm-deploy.sh` 확인 목록
12. **소켓 주소 env 칸**: `KosEndpoints` 에 추가할지
13. **병원 목록 새로 읽기 주기**와 병원별 연결 수(병원 N = 소켓 N)
15. **소켓 JWT userId = 사용자 계정 id**(직원 계정 id 아님) — DAY 쓰기 메아리를 가르는 데 쓸지 · 어떻게 대응할지
16. **5기기 자리**: DEMO 시스템 계정을 local · dev · prod · 사람이 같이 씀 — 리스너는 공유 토큰을 꼭 쓸지
14. **비어 있던 중첩 키 확인**: `etceteraWorks`(방 배정) · `visitor.categories` · `consultationDoctors` 가 소켓에서도 채워져 오는지 — 채워진 표본(HAR 또는 A3 실측) 필요

## 근거 목록

- DAY 코드: `CENTURION_DAY` `d855df18` — 위 각 절의 파일:줄
- 실측: 2026-12-08 KST — 16:07~16:08 sign-in 401 ×2 · 16:12 표시 없는 브라우저 세션 1개 해제(승인) · 16:12:28 sign-in 200 · 토큰 발급 200 ×6 · 소켓 연결 6회(3분 1회) · 16:16:13 내 세션 해제 200
- HAR(키 이름만 추출, 원문 · 값 미기록):
  - `~/Downloads/{소켓2,이건학3전체,이건학3전체2,이건학3day}.har`(소켓 `updated` 61 · `ticketUpdated` 13)
  - `toy_pr2/kknaks_profile/reference/2026-12-02-kos-har/{귀가,방배정,시술이동,시술현황_새로고침}.har`(폴링 v2 일정 30)
- 스크립트: scratchpad(레포 밖) `sock_probe.py` · `scripts/cmp.py` · `scripts/cnt.py`
