# research-1 — 에이전시 예약 요청 페이지 baseline 조사

- 역할: day `researcher` · 읽기만 · 브리프 `day-agency-request-research-brief.md`
- 기준 ref
  - 코드: CENTURION_DAY **`7af15621`**(= `origin/dev` · alembic head `0032`). 아래 `파일:줄` 은 모두 이 sha의 `backend/` 아래다(앞의 `backend/` 는 줄였다).
  - 스펙: mediness **`9bfccfb2`**. 조사하는 동안 `origin/main` 이 `dd7a2331` 로 한 커밋 나아갔지만 `products/day/20-spec/` 은 바뀌지 않았다(`30-work.md` · `log.md` 만 바뀜). 스펙 줄 번호는 `9bfccfb2` 기준이다.
- 확인 방법: `git show <sha>:<path>` · `git grep … <sha>` 만 썼다. 체크아웃 · pull · KOS · DB 접속은 하지 않았다.
- 결정 표(`_RESUME.md` §2)는 다시 열지 않는다. 아래 「정할 것」은 그 표에 **없는 것만** 모았다.

---

## 요약 — 결정에 바로 걸리는 사실 7개

1. **ext 인증을 넓힐 자리가 이미 있다.** 예약 요청 8경로는 `add_routes(app, partner)` 로 인증 의존성을 **인자로 받는다**(`day/routers/api/ext_reservation_requests.py:42-44` · 붙이는 곳 `day/routers/api/ext.py:664`). 그래서 이 8경로에만 「ext 키 또는 에이전시 토큰」 의존성을 줄 수 있다. 다른 ext 경로(`/reservations/board` · `/customers/lookup` 같은 고객 정보 경로)는 `Partner` 를 따로 쓴다(`ext.py:140`).
2. **에이전시를 가를 칸이 없다.**
   - E4 목록 · E5 상세는 **병원(`hospital_id`) 하나로만** 거른다(`services/reservation_request_ext_reads.py:57-60` · `services/reservation_request_threads.py:53-57`).
   - `reservation_request.client` 는 호출자가 보낸 `X-Day-Client` 헤더 글자(`String(16)` · `models/reservation_request.py:74`)다. 이 값은 키를 가진 누구나 정할 수 있다.
3. **DAY 로그인은 KOS 위임이다.**
   - 비밀번호를 저장하지 않는다(`day/models/staff.py:23`).
   - 세션 표 `login_session` 은 `account_id` · `staff_id` 가 **필수 FK** 라서(`staff.py:99-101`) 에이전시 계정을 그대로 담을 수 없다.
   - 비밀번호 해시 라이브러리가 없다. 토큰 서명용으로는 `pyjwt[crypto]` 가 이미 의존성에 있다(`pyproject.toml:19`).
4. **판정만 따로 돌려줄 수 있다.** `same_customers()`(`services/reservation_request_ext.py:219-258`)는 고객 **id 를 최대 2개만** 돌려주고, `match_result()`(`policies/reservation_request.py:82-86`)는 그 개수만 받아 초진 / 재진 / 여러 명을 정한다. 고객 정보는 밖으로 나가지 않는다.
5. **시간 표 집계 `read_day` 는 #300 ~ #303 에서 바뀌지 않았다**(`git diff 65506f35 7af15621` 에 이 파일이 없다). 다만 웹 세션(`CurrentSessionData`)과 스레드 id 를 받는 모양이라 **그대로는 못 쓴다.** 집계 본문(`services/reservation_request_reads.py:458-483`)만 떼어 쓸 수 있다. 이 집계는 KOS 갱신 없이 DAY 사본만 읽는다.
6. **수납 데이터는 있고, 길도 이어진다.** `reservation_request.visit_id → purchase.visit_id → purchase_item / purchase_transaction` 순으로 닿는다.
   - 다만 **구매 동기화는 「오늘 일정」 회차만** 받는다. 방문일이 지난 뒤의 환불 · 취소는 수동 백필을 돌리기 전에는 DAY 에 들어오지 않는다(`services/emr_sale_sync.py:7-10` · `services/emr_backfill.py:1-12`).
   - **할인 「줄」(이름 있는 할인)** 은 DAY 에 없다. 남은 것은 할인 전 가격 − 할인 뒤 가격의 차이뿐이다.
7. **병원 화면 · 알림 글자가 「링키」로 고정돼 있다.**
   - 목록 카드: `templates/partials/reservations_request_list.html:23`
   - 글쓴이: `services/reservation_request_reads.py:106`
   - 알림 제목: `services/reservation_request_ext.py:58-60`
   - 에이전시 요청도 지금은 「링키」로 보인다.

---

## 인증 · 입구

### Q1. ext 인증 흐름과 「ext 키 또는 에이전시 토큰」을 붙일 자리

**흐름(`day/routers/api/ext.py`)**

| 순서 | 무엇 | 근거 |
|---|---|---|
| 0 | ext 앱은 `/api/ext` 에 **별도 FastAPI 앱으로 mount** 된다. 미들웨어 · 오류 처리 · 스웨거가 본 앱과 따로다 | `runtime/main.py:69` · `ext.py:242-268` |
| 1 | (미들웨어) IP 버킷 검사. 인증 안 된 400 · 401 · 404 · 405 가 분당 10회를 넘으면 429. 「인증됨」은 `request.state.ext_authenticated` 로 판단한다 | `ext.py:189-206` |
| 2 | `grants()` = env `DAY_EXT_PARTNER_GRANTS` JSON → `PartnerGrant` 목록. 형식이 틀리거나 같은 병원에 키가 둘이면 **503 `ext_unavailable`** | `ext.py:74-83` · `schemas/ext_common.py:11-21`(`hospital_id` · `api_key` · `docs_username` · `docs_password`) |
| 3 | `X-Api-Key` 와 `secrets.compare_digest` 로 비교 → 정확히 1개가 아니면 401 `ext_unauthorized` | `ext.py:121-126` · `_matches` `ext.py:86-87` |
| 4 | `request.state.ext_authenticated = True` · `ext_client = X-Day-Client` | `ext.py:127-128` |
| 5 | 한도: Redis 키 `day:ext:key:{hospital_id}` 에 **병원 단위 분당 60회** → 429 | `ext.py:129-131` · `rate_limit` `ext.py:90-108` |
| 6 | 병원 결정 = 그 grant 의 `hospital_id`(`ext_catalog.active_hospital` 이 없으면 401) | `ext.py:132-134` |
| 7 | `X-Day-Client` 형식 `[a-z0-9-]{1,16}` 이 아니면 400 | `ext.py:110` · `ext.py:135-136` |
| 8 | 돌려주는 값 = `ExtCallerData(hospital_id, client)` | `ext.py:137` · `dtos/ext_caller.py:8-12` |

**붙일 수 있는 자리**

- **A. `add_routes(app, partner)` 인자.** 예약 요청 E1 ~ E8 은 의존성을 인자로 받는다(`ext_reservation_requests.py:42-44` — `caller_of = Depends(partner)`). `ext.py:664` 에서 다른 함수(키 **또는** 토큰 → `ExtCallerData`)를 넘기면 **이 8경로만** 바뀐다. 다른 ext 경로는 `Partner`(`ext.py:140`)를 그대로 쓴다.
- **B. `partner()` 자체를 고치는 방법.** 이렇게 하면 ext 경로 **전부**가 토큰을 받게 된다. `/reservations/board`(오늘 고객 이름 · `schemas/ext_visit.py:401-412`) · `/customers/lookup`(`ext.py:496`) · `/customers/reservations`(`ext.py:479-494`) 같은 고객 정보 경로까지 에이전시에게 열린다. 결정 「고객 정보 0」 · 「`/customers/lookup` 안 엶」(_RESUME §2 11-27)과 부딪친다.
- **새 경로 자리.** 판정 조회 · 시간 표 요약 같은 에이전시 전용 경로를 둘 때도 `add_routes` 안이나 그 옆에 같은 의존성으로 붙일 수 있다.

**막히는 곳 · 맞춰야 할 곳**

- **`ExtCallerData` 에 칸이 2개뿐이다**(`hospital_id` · `client`). 에이전시 id · 계정 이름 · 고정 `funnelId` 를 실어 나를 칸이 없다. 서비스는 모두 `caller.hospital_id` · `caller.client` 만 본다(`services/reservation_request_ext.py:336` · `:345` · `:353` · `:507`).
- **IP 한도 미들웨어**는 `request.state.ext_authenticated` 에 기댄다(`ext.py:203-206`). 토큰 의존성도 이 표시를 세워야 「인증된 실패」가 IP 한도에 안 잡힌다.
- **병원 한도는 공유된다.** 지금 키는 `day:ext:key:{hospital}` 하나다. 에이전시 토큰이 같은 키를 쓰면 링키 · 차티 · 에이전시가 **병원당 분당 60회를 나눠 쓴다**. 에이전시 화면은 사람이 누르는 것이라 호출 수가 적지만, 목록 폴링을 하면 한도를 먹는다.
- **검사 순서.** 스펙 · 안내서는 401 → 429 → 400(`X-Day-Client`) 순서다(SPEC-008 §3 「ext API 계약」 `spec-008…md:298` · `:319` · 안내서 §2). 토큰 쪽 순서는 정해야 한다.
- **스웨거 · 문서 로그인**은 `grants()` 의 `docs_username` · `docs_password` 를 쓴다(`ext.py:177-186`). 에이전시는 여기에 들어오지 않는다(손볼 일 없음).
- **접근 로그**는 `partner=%s` 자리에 `ext_client` 를 찍는다(`ext.py:207-216`). 에이전시를 구분해 찍으려면 값을 정해야 한다.

### Q2. 웹 로그인 · 세션 · 토큰 구조와 재사용 부품

**지금 구조**

- 로그인 = **KOS 계정 위임.** `/login` 이 KOS 로그인을 부르고, DAY 세션 만료는 KOS 토큰 만료와 같다(`services/auth.py:577-601` — `expires_at=signed.token_expires_at` `:585`). `Account` 는 「비밀번호를 저장하지 않는다」(`models/staff.py:22-32`).
- 세션 표 `login_session`
  - 칸: `token_hash` · `csrf_token` · `account_id` · `hospital_id` · `staff_id`(**셋 다 NOT NULL FK**) · `expires_at` · `revoked_at`(`models/staff.py:89-104`)
  - KOS 토큰은 `external_session`(암호화 칸)에 둔다(`staff.py:107-116`).
- 토큰
  - 세션 토큰 = `secrets.token_urlsafe(32)` · DB 에는 SHA-256 만 둔다(`services/sessions.py:30-38`).
  - 쿠키 `day_session`: httpOnly · Secure · SameSite=Lax · path `/`(`day/session.py:30` · `:97-108`)
  - 앱은 같은 토큰을 `Authorization: Bearer` 로 보낸다(`session.py:51-65`).
- CSRF
  - 쿠키 세션의 쓰기에만 `X-CSRF-Token`(또는 form `csrf_token`)을 본다. Bearer 는 CSRF 를 걸지 않는다(`session.py:68-80` · `sessions.py:72-77`).
  - 칸은 마이그레이션 `20261106_0003_login_session_csrf.py` 에서 생겼다.
  - 로그인 POST 에는 CSRF 를 걸지 않는다(`routers/login.py:15-17`).
- 로그인 오류 문구는 표 하나에 모여 있다(`routers/login.py:49-61` · SPEC-001 「화면 글자」 `spec-001…md:163`).
- 화면 템플릿 = `templates/login.html`(1-6줄 · `partials/login_card.html` 포함).

**재사용할 수 있는 것**

| 부품 | 어디 | 쓸 수 있는 데 |
|---|---|---|
| 무작위 토큰 · 해시 | `sessions.new_token` · `token_hash`(`services/sessions.py:33-38`) | 불투명 access/refresh 토큰을 만들고 DB 에 해시만 둘 때 |
| 만료 · 폐기 판정 모양 | `sessions.check_alive`(`sessions.py:41-47` — 없음 · 폐기 → unauthorized, 만료 → session_expired) | 토큰 검사 갈래 |
| JWT 라이브러리 | `pyjwt[crypto]`(`pyproject.toml:19`) — 지금은 APNs · FCM 서명에만 씀(`adapters/apns.py:23` · `adapters/fcm.py:27`) | 서명 토큰(JWT)을 고른다면 |
| form 파서 | `python-multipart`(`pyproject.toml:21`) | OAuth2 password grant(`application/x-www-form-urlencoded`) |
| 민감 칸 암호화 | Fernet `EncryptedText`(`common/crypto.py:1-11` · 키 `ENCRYPTION_KEY` `common/config.py:95-97`) | 암호화이지 해시가 아니다 — 비밀번호 저장에는 맞지 않음 |
| Redis 한도 | `ext.rate_limit`(`ext.py:90-108`) | 로그인 무차별 대입 막기 |
| 비밀값 배포 길 | `scripts/deploy/configuration.py:12-31`(`SECRETS` · `OPTIONAL_SECRETS` → Key Vault 이름) | 서명 키 같은 새 비밀을 더할 때 |
| 화면 모양 | `templates/login.html` · `partials/login_card.html` · `routers/login.py` 오류 표 | 「DAY 로그인 + for agency」(결정 11-27) |

**없는 것**

- 비밀번호 해시(argon2 · bcrypt · passlib 없음 — `git grep` 0). 표준 라이브러리 `hashlib.scrypt` · `pbkdf2_hmac` 는 쓸 수 있지만 지금 쓰는 곳은 없다.
- refresh 토큰 개념(DAY 세션은 KOS 만료에 묶여 있고 갱신이 없다).
- 직원 아닌 주체의 세션 표(`login_session` 은 직원 FK 필수).
- 토큰 서명 키 설정 값(`common/config.py` 에 없음).

### Q3. 에이전시 화면을 내주는 방법 — 선례

- **선례 있음: 고객 문진 웹 `/q`.** 로그인 없이 템플릿 한 장(`templates/questionnaire.html:8`)을 그린다. 화면은 `day.js` 가 그리고, JSON API(`/api/public/questionnaire`)를 **헤더 토큰** `X-Questionnaire-Token` 으로 부른다(`routers/public_pages.py:94-106` · `static/day.js:6152` · `:6288` · `routers/api/public_questionnaire.py:1-15`). 토큰은 주소 `#` 뒤에 두어 서버로 안 가고, Referrer · 캐시를 막는다. 「화면은 템플릿 한 장 + JS 가 JSON 을 부름」의 모양이 이미 있다.
- **정적 파일**
  - `day/static/` 을 `/static` 에 mount 한다(`day/main.py:50-52` · `web.py:30-32` · `runtime/main.py:74-75`).
  - 판 해시를 붙이는 파일은 `ASSET_NAMES = ("day.css", "day.js", "medikit.css", "medikit.js")` 넷뿐이다(`web.py:46`). 새 JS · CSS 파일을 두면 이 목록에 넣어야 판이 붙는다.
- **CSP**: `script-src 'self'` · `style-src 'self'` · `connect-src 'self'` · 인라인 스크립트 · `style` 속성 금지(`web.py:37-41` · AGENTS.md 「웹 화면」). 같은 도메인의 `/api/ext/*` 를 부르는 데는 걸리지 않는다.
- **CORS**: 본 앱 · ext 앱 어디에도 CORS 미들웨어가 없다(`git grep CORSMiddleware` 0). 같은 도메인이면 필요 없고, 다른 도메인이면 막힌다.
- **CSRF**
  - ext 앱은 쿠키를 보지 않는다(키 헤더만).
  - 화면 JS 가 토큰을 **헤더(Bearer 등)** 로 보내면 지금 규칙(Bearer 는 CSRF 없음 · `session.py:8-11`)과 같은 모양이다.
  - **쿠키**로 둔다면, 직원 쿠키 `day_session` 이 path `/` 라서 같은 브라우저에서 둘이 같이 실린다(`session.py:97-108`). 이름 · CSRF 를 따로 정해야 한다.
- **반응형 CSS 선례**
  - `day.css` 에 `@media (width <= 900px)` · `(width <= 480px)` 가 있다(`static/day.css:5896` · `:5906`).
  - 공개 안내문은 `@media (max-width: 480px)`(`day.css:2991`)를 쓴다.
  - 문진 웹은 「모바일 한 칸」이다(`questionnaire.html:5` 주석 OQ-D37).
  - 시안 v5 의 기준 폭 900 과 같은 값이 이미 있다(agency-design-5-report ② 「모바일(≤ 900)」).
- **화면 라우터를 붙이는 곳** = `web_routers()`(`day/main.py:25-39`). 세션 없음 → `/login` 으로 보내는 처리는 `web_errors.py:9-10` · `:70-77` 에 있다(에이전시 로그인으로 보낼 곳은 따로).
- **로그의 경로 갈래**: `common/logs.py:44` 가 `/api/ext` 경로를 따로 다룬다. 에이전시 화면 경로를 새로 두면 로그 분류를 볼 곳이다.

---

## 에이전시 구분 · 유입 채널

### Q4. `reservation_request.client` — 누가 채우나 · 거르는 단위

- **채우는 곳**
  - 스레드: E1 `create` 가 `client=caller.client` 로 넣는다(`services/reservation_request_ext.py:345`).
  - 버전: `_version(…, caller.client, …)`(`:353` · `:398` · 정의 `:261-278`)
  - 댓글: `client=caller.client`(`:507`)
  - 값 = 헤더 `X-Day-Client`(선택 · `ext.py:115-118` · `:128`). **헤더가 없으면 null.** 같은 병원 키를 가진 누구나 아무 값이나 넣을 수 있다(형식만 검사 `ext.py:135`).
- **E4 목록** = `hospital_id == caller.hospital_id ∧ deleted_at IS NULL` 만(`services/reservation_request_ext_reads.py:57-60`). `client` 로 거르지 않는다.
- **E5 상세** = `threads.load(session, hospital_id, request_id)`(`reservation_request_ext_reads.py:128` · `services/reservation_request_threads.py:53-57`). 병원 단위다. **같은 병원의 다른 보낸 곳 스레드도 id 만 알면 읽힌다.** E2 · E3 · E6 도 같은 `threads.load` 를 쓴다.
- **스레드 표에 에이전시 칸이 없다**(`models/reservation_request.py:58-87`). 칸: `hospital_id` · `status` · `customer_id` · `visit_id` · `client` · `last_partner_at` · `hospital_seen_at` · `pending_version_id`.
- **`client` 로 에이전시를 나눌 때의 근거**
  - 찬성 쪽: 칸이 이미 있다. 스레드 · 버전 · 댓글 세 표 모두에 있다.
  - 반대 쪽
    - 헤더라 위조할 수 있다(링키 키로 `X-Day-Client: agency-x` 를 보낼 수 있다).
    - 16자 글자라 FK 가 아니다.
    - 병원 화면이 `client in (None, "linky")` 를 「링키」로 그린다(`reservation_request_reads.py:106`).
    - 결정 「에이전시 테이블 새로」 · 「`funnel` FK」(_RESUME §2 11-28)와 같은 줄에 「에이전시 id」가 없다.
  - 에이전시 FK 를 새로 둔다면 `reservation_request` 에 칸이 하나 늘어난다. 버전 · 댓글은 스레드를 통해 알 수 있다. 정하지 않는다.
- **E5 가 내주는 값**(에이전시가 받게 되는 것 · `reservation_request_ext_reads.py:90-121` · `:191-200`)
  - 버전마다 받은 고객 칸 그대로(이름 · 생년월일 · 연락처 · SNS · 이메일 — 에이전시 자신이 보낸 값)
  - `customerId`(매칭된 DAY 고객 UUID) · `reservationId`(= `visit_id`)
  - 댓글 글쓴이(병원 직원 이름 `:143-170`)
  - 판정 결과(`match_result`)는 E5 에 **없다.**

### Q5. `funnel` 테이블 · 동기화 · 검사하는 곳

- **모델** `funnel`(`models/customer.py:180-189`): `id` · `hospital_id` · `category_id` · `name` · `sort_order` · `is_closed`(nullable bool) · `is_default`(nullable bool) + `Timestamps`(`deleted_at` 포함). 유일 제약은 없다.
- **동기화**
  - KOS 내부 API `meta/codes/v1/queries/get-codes` `category=FUNNEL`(`emr/kos/__init__.py:13-14` · `:181`)
  - mapper 가 `closed` → `is_closed` · `default` → `is_default` · `order` → `sort_order` 로 옮긴다(`emr/kos/mapper.py:257-283` — 데모 응답에 카테고리 칸이 없어 `category_id` 는 비움 `:281`).
  - 기준 정보 회차가 upsert 한다(`emr/sync_master.py:373-399`).
  - 이번 응답에 없던 행은 `external_ref.is_present_in_source=false` + DAY 행 `deleted_at` 으로 표시한다(`sync_master.py:403-426` · `emr/sync_references.py:295-315`).
  - 회차 간격 = `sync_master_interval_seconds` 기본 3600(`common/config.py:125`).
- **`funnelId` 를 검사하는 곳**
  - E1 · E2 `change` 본문: `Funnel.id == funnelId ∧ hospital_id ∧ deleted_at IS NULL ∧ is_closed IS NOT TRUE` → 아니면 400 `invalid_request`(`funnelId`)(`services/reservation_request_ext.py:145-154`)
  - E8 목록: 같은 조건(`is_closed` null 또는 false) · 정렬 `sort_order` → `name` → `id`(`reservation_request_ext_reads.py:218-231`)
  - 웹 예약 등록: `reservation_write_base.py:215-223`(예약 요청과 별개)
  - KOS 쓰기 때는 `funnel` 외부 id 로 바꿔 싣는다(`dtos/emr_writes.py:134-135` · `:185` · `:194-202`).
- **에이전시 ↔ funnel 하나에 걸리는 것(사실만)**
  - KOS 에서 채널이 **닫히면**(`is_closed=true`) E1 · E2 검사가 400 을 낸다. 에이전시에 고정된 채널이 닫히면 그 에이전시는 **요청을 못 보낸다.**
  - KOS 에서 **지워지면** 동기화가 DAY 행에 `deleted_at` 을 넣는다. 에이전시의 FK 는 지워진 행을 가리키게 된다(행은 남음 · 소프트 삭제).
  - `funnel` 에는 유일 칸이 없다. 「에이전시마다 다른 채널」을 막으려면 에이전시 표 쪽에 유일 제약을 둬야 한다.
  - 병원(`hospital_id`) 일치 검사: 에이전시의 병원과 funnel 의 `hospital_id` 가 같아야 한다(지금 검사가 `Funnel.hospital_id == hospital` · `:148`).
  - 에이전시 토큰이면 본문 `funnelId` 를 **무시하고 고정값을 넣을지, 같은지만 검사할지**는 정하지 않았다. 지금 계약(안내서 §4)에서는 `funnelId` 가 필수 칸이다.
- **참고 — 고객 「최초 유입 채널」**
  - `customer.funnel_id` = KOS 고객 `visitorFunnel.funnelId`(`models/customer.py:86` · `emr/kos/mapper_kos_keys.py:466-468`)
  - `visit.funnel_id` = 예약 유입(`models/visit.py:94` · `emr/kos/mapper.py:585`)
  - `customer.legacy_funnel_id` = KOS `funnel`(`customer.py:104` · `mapper_kos_keys.py:482`)
  - 정산 PoC D-04 의 「최초 유입」은 `visitorFunnelName` 이므로 DAY 칸으로는 `customer.funnel_id` 쪽이다(이름 대응만 확인 · 값 대조는 확인 안 됨).

---

## 폼 · 시간 표

### Q6. 재진 판정 함수

- **함수**: `same_customers(session, hospital, who: Identity) -> list[CustomerId]`(`services/reservation_request_ext.py:219-258`)
  - 입력 `Identity` = 이름 · 생년월일 · 연락처(dial · number) · SNS(type · id) · 이메일 · 국적(`:179-216` · `Identity.of_body(ExtRequestCustomer)` `:192-203`)
  - 규칙: 이름(공백 제거 · 소문자) 같음 ∧ 식별값 중 하나 이상 정확히 같음 ∧ 국적은 양쪽 다 있을 때만 비교(`:242-254`)
  - 식별값이 하나도 없으면 빈 목록(`:240-241`)
  - **최대 2개 id**(`.limit(2)` `:255-258`)
- **결과 → 판정**: `match_result(customer_ref: bool, found: int)` → `RETURNING` · `NEW` · `AMBIGUOUS`(`policies/reservation_request.py:82-86`)
- **부르는 곳**(테스트 뺌 · 3곳)
  - E1 · E2 본문 검사 `_check` (`reservation_request_ext.py:174-176`)
  - 병원 버튼 다시 판정: `services/reservation_request_actions.py:263` · `:293`
- **판정만 따로 돌려줄 수 있나**: 그렇다.
  - `same_customers` 는 **DB 만 읽고**(KOS 호출 없음) id 만 돌려준다. 호출하는 쪽이 `len()` → `match_result()` 만 쓰면 「초진 / 재진 / 여러 명」 세 값만 남는다. 이름 · 연락처 같은 고객 칸은 결과에 없다.
  - 입력을 만들 `ExtRequestCustomer` 스키마(이름 필수 · 식별값 하나 이상)도 그대로 쓸 수 있다(안내서 §4 고객 표).
  - `customerId` 를 넣으면 재진으로 치는 갈래는 `_check` 쪽(`:164-173`)에만 있다. 결정 「고객 정보 0」이면 판정 조회에 `customerId` 를 받을 일은 없다(정할 것 R-6).
- **주의(사실)**
  - 판정 응답이 「재진」이면 **그 이름 + 식별값 고객이 이 병원에 있다**는 사실 자체가 드러난다. 결정 표는 이것을 「어차피 공개된 정보」로 받아들였다(_RESUME §2 11-27).
  - 별도 횟수 제한 없음도 결정이다. 이 조회는 병원 분당 60 한도를 같이 쓴다(Q1).

### Q7. 예약 현황 요약 집계 `read_day`

- **위치**: `services/reservation_request_reads.py:437-493`(라우터 `routers/reservation_requests.py:93-101` · `:170-181` · SPEC-008 U-6)
- **집계**
  - 줄: `FIRST_HOUR, LAST_HOUR = 10, 22`(`:47`) → 10:00 ~ 22:00 한 시간씩
  - 열: 그 병원 예약 그룹 전부(`_groups` `:118-128` · `sort_order` 순)
  - 칸: 그 시간에 시작하는 `visit` 수(`reserved_start_at` 기준 · `reservation_status NOT IN (CANCELED, NO_SHOW)` `:49` · `:462-474`)
  - 가능 / 마감 판정 · 정원은 없다.
- **#300 ~ #303 으로 바뀐 것**: 없다. `git diff --stat 65506f35 7af15621` 에 `reservation_request_reads.py` · `policies/reservation_request.py` 가 없다. #303 의 「1시간 행」은 예약 현황판 배치(`policies/reservation_layout.py` +213/−) 쪽이다.
- **에이전시용으로 그대로 쓸 수 있나**: 함수째로는 안 된다.
  - 인자가 `CurrentSessionData`(웹 세션 · `:439`)와 `request_id`(스레드 · `:440`)이다.
  - 스레드가 없으면 `NotFound` 를 낸다(`:448-451`).
  - 기본 날짜를 스레드의 답할 버전에서 고른다(`:452-457`).
  - 화면 조각용 값(`label` · `prev` · `next` · `req_hour`)도 함께 낸다.
  - 「병원 · 날짜 → 그룹 × 시간 숫자」 부분(`:458-483`)은 세션 · 스레드와 상관없다. 떼어 내면 병원 id · 날짜만으로 같은 숫자를 낼 수 있다.
- **사본 신선도(사실)**
  - `read_day` 는 KOS 를 부르지 않는다(DAY 사본만 · SPEC-008 Rule 7).
  - 오늘은 일정 회차가 10초마다 채운다.
  - **다른 날**은 누군가 그 날을 갱신해야 최신이다. ext `/availability` 는 부를 때 `ext_refresh.refresh_date` 를 한다(`ext.py:453-458` · `services/ext_refresh.py:73-74` · `:120-122` — 오늘 아닌 날만). 웹 예약 현황판도 날짜 갱신 경로가 따로 있다(`services/reservations.py:41-48`).
  - 에이전시 시간 표가 미래 날짜를 그냥 읽으면, 그 날을 아무도 열지 않았을 때 낡은 숫자가 나올 수 있다. 「갱신 후 읽기」를 할지는 정할 것이다(KOS 호출이 생긴다 · 502 `kos_unavailable` 갈래).
- **비슷한 ext 경로와 다른 점**

| | `read_day`(병원 2열) | ext `GET /availability` | ext `GET /reservations/board` |
|---|---|---|---|
| 그룹 | 전부 | **기본 그룹 하나**(`is_default` · `services/ext_availability.py:42-57`) | — |
| 값 | 시간 × 그룹 **예약 수** | 간격(`interval_minutes`)마다 **남은 자리**(정원 − 점유 · 시간표 · 휴무 반영 · `ext_availability.py:60-130`) | 오늘 일정 줄 · **고객 이름 · 발음**(`schemas/ext_visit.py:401-412` · `:430-458`) |
| 날짜 | 아무 날 | 오늘 ~ 90일(`ext.py:443-447`) | 오늘만(`ext.py:417-426`) |
| KOS | 안 부름 | 오늘 아닌 날이면 갱신(`ext.py:453-458`) | 안 부름 |
| 에이전시 | 결정 = 이 집계 | 결정 = 안 건드림 | 고객 정보 → 결정 「고객 정보 0」과 부딪침 |

→ 「예약 수」를 시간 × 그룹으로 내주는 ext 경로는 **지금 없다.**

---

## 수납 · 금액 (요청 목록)

### Q8. DAY 의 수납 · 결제 데이터와 이어지는 길

**표(`models/purchase.py` · SPEC-000 §4 08)**

| 표 | 핵심 칸 | 줄 |
|---|---|---|
| `purchase` | `customer_id` · **`visit_id`(필수)** · `status`(initialized · accepted · refunded · partially_refunded · paid) · `process` | `purchase.py:57-72` · enum `enums/purchase.py:9-26` |
| `purchase_item` | `item_type`(product_option · prepaid_card_product · etcetera_product) · `title` · `product_title` · `price_amount`(할인 뒤) · `base_price_amount`(할인 전 · 옛 구매는 null) · **`adjusted_amount`(환불 뒤 남는 금액 · 환불 대상 아니면 null)** · VAT · 과세 칸 · 선불카드 · 기타 스냅샷 | `purchase.py:75-148` · `enums/purchase.py:29-34` |
| `purchase_item_composition` | 코스(group) 옵션의 구성 시술 스냅샷 · 순서 · 금액 칸(null 가능) | `purchase.py:151-172` |
| `purchase_price_adjustment` | **관계 칸만**(`purchase_id` · `purchase_item_id`) — 이름 · 금액 없음(OQ-08-4) | `purchase.py:175-184` |
| `purchase_transaction` | **부호 있는 `amount`**(승인 + · 취소 −) · `status`(approved · canceled · spent · requested · failed) · `canceled_transaction_id`(원거래) · `payment_type`(cash · card · transfer · platform · prepaid_card · easy_pay · medical_loan) · `approved_at` · `canceled_at` | `purchase.py:187-219` · `enums/purchase.py:37-60` |
| 시술권 | `ticket_bundle` → `ticket_set` → `ticket` · 쓴 회차 = `visit_task.ticket_id`(완료 작업) | `queries/customer_sales.py:420-455` |
| 선불카드 | `prepaid_card` · `prepaid_card_customer` · 결제 수단 `prepaid_card` 거래 | `customer_sales.py:198-235` |

**동기화(KOS 어느 경로)**

- 구매 = 내부 API `purchase/v1/queries/get-purchase-summaries`(`purchaseIds` · `includeDeleted`)(`emr/kos/sale_reads.py:61` · `:257`)
- 시술권 `ticket/v1/queries/get-ticket-bundles` · 선불카드 `purchase/prepaid-card/v1/…`(`sale_reads.py:62-65`)
- 공개(open) API 호출은 없다(`sale_reads.py:1-6`).
- **언제 받나**
  - **오늘 일정 회차(10초)** 가 받은 일정 응답의 구매 id 만 받는다(`services/emr_sale_sync.py:6-8` · `run_sales` `:361-373`).
  - 「오늘 밖 고객의 변경은 받지 않는다 … 결제 · 환불 · 카드 사용은 대부분 방문 중이라 오늘 회차가 잡는다」(`emr_sale_sync.py:9-10`)
  - 지난 날은 **수동 백필**(`python -m runtime.backfill` · 어제까지)만 받는다(`services/emr_backfill.py:1-12`).

**이어지는 길(요청 → 예약 → 방문 → 수납)**

- `reservation_request.visit_id`(FK `visit.id`)는 [예약 생성] 묶음의 W3 확인 때 채운다(`models/reservation_request.py:72-73` · SPEC-008 고침 1 F2 `spec-008…md:36`).
- DAY 에서는 **예약 = `visit` 한 행**이고, 수납 건은 `purchase.visit_id`(필수)로 그 방문에 붙는다(`purchase.py:68`).
- 결국 `reservation_request.visit_id` → `purchase(visit_id)` → `purchase_item` · `purchase_transaction` 로 이어진다.
- 예약 현황 「원내 현황 금액」이 이미 이 길(`purchase.visit_id` = 그 방문)로 센다(`policies/reservation_amounts.py:1-11` · SPEC-006 `spec-006…md:422-430`).
- 시술권 차감은 `visit_task.visit_id` · `ticket_id` 로 그 방문에 붙는다(`customer_sales.py:420-437`).

**빈 곳(사실)**

- **방문일 뒤 환불 · 취소**: 그날 일정 회차가 끝나면 다시 받지 않는다(위). 에이전시 목록의 「환불 · 취소」 숫자는 백필 전까지 DAY 에 없을 수 있다.
- 스레드는 예약 생애를 따라가지 않는다(SPEC-008 §1 Business Requirement `spec-008…md:60` · RQ2). 병원이 KOS 에서 예약을 지우고 다시 만들면 `visit_id` 는 옛 방문을 가리킨다(코드에 다시 잇는 길 없음).
- 「확정」인데 아직 수납 건이 없는 방문은 구분할 수 있다(`purchase` 0건). 「방문했는데 수납 0」과 「방문 전」을 가르는 값은 `visit.reservation_status` · 접수 단계 칸 쪽이다(어느 칸으로 볼지는 확인 안 됨).

### Q9. 금액 정의 위치와 정산 PoC 와의 겹침

**DAY 의 금액 정의**

| 정의 | 내용 | 근거 |
|---|---|---|
| 수납(R49) | 그 방문 살아 있는 수납 건의 **거래 금액 합**(부호 그대로 · 취소 음수 포함) · **선불카드 차감 뺌** · 세는 상태 = 승인 · 취소 · spent(requested · failed 안 셈) | SPEC-006 §3 「원내 현황 금액」 `spec-006…md:422-430` · 코드 `policies/reservation_amounts.py:69-95` |
| 미수(R50 · R54) | ⓐ 수납 건마다 (항목 Σ `coalesce(adjusted, price)` − 거래 합(선불카드 포함)) 중 0 초과분 + ⓑ 수납 필요 작업 중 살아 있는 수납 건에 같은 옵션이 없는 것의 (옵션가 + VAT) × 횟수 | 같은 곳 · `reservation_amounts.py:49-66` |
| 결제총액(R51) | 수납 + 미수 | 같은 곳 |
| VAT | 옵션 VAT 있으면 그것 · 없으면 과세 항목이면 10% | `reservation_amounts.py:33-46` |
| 시술권 차감 | 수납 건이 없어 원래 0(SPEC-006 수납 행) · 고객 차트 장부에서는 「시술권 사용」 줄 · 금액 없음 · 「n회 차감」 | `spec-006…md:428` · `queries/customer_sales.py:441-455` · `services/customer_chart_context.py:282-301` |
| 할인 | 예약 상세: 할인 = 할인 전 가격 합 − 할인 뒤 가격 합(빈 할인 전 가격이 있으면 비움 · D51) · **할인 「줄」은 뺌(D28)** | `policies/reservation_treatments.py:189-207` · SPEC-007 U-8 `spec-007…md:305-309` · `:140` · `:296` |
| 환불 | 항목 = `coalesce(adjusted_amount, price_amount)` · 취소 거래는 음수 | SPEC-006 케이스 `spec-006…md:706` |
| 고객 차트 장부 | 결제 · 환불 행 = 거래 한 줄씩(취소 · spent = 「환불 완료」) · 합계에서 선불카드는 뺌 | `customer_sales.py:359-418` |

**정산 PoC(`decision-001-monthly-sales-list.md`)와 비교**

| 항목 | DAY(지금) | 정산 PoC | 같음 / 다름 |
|---|---|---|---|
| 에이전시 판정 | 결정: 에이전시 ↔ funnel 하나 · 요청 목록 = 「이 요청으로 만든 예약의 그 방문만」(_RESUME §2 11-27) | **D-04** 고객의 **최초 유입 채널**(`visitorFunnelName`) · 예약 유입 아님 | **다름** — 범위가 「요청 스레드 → 방문」 vs 「고객 최초 유입」. 같은 손님이 다른 방문에서 낸 돈은 PoC 엔 들고 DAY 결정엔 빠진다. 최초 유입이 에이전시 채널이 아닌 손님의 요청 방문은 그 반대다 |
| 월 · 기간 귀속 | 원내 현황 = **그 방문(그날)** 기준 · 시안 v5 기본 = 내원 일시(v4 ⑤-1 열림) | **D-06** 결제 시각(KST) 월 귀속 · 취소 · 환불은 취소된 달에 음수 줄 · 분할 결제가 달을 넘으면 품목은 첫 승인 달에만 | **다름** — 날짜 축이 방문 vs 결제 · 취소 시각 |
| 최종 결제만 | 원내 현황 수납 = 승인 − 취소(부호 합) · 항목 = `coalesce(adjusted, price)` | **D-18** 최종 결제만 · 취소된 결제 · 전액 환불 품목은 안 보임(건수만) · 부분 환불은 남은 금액 | **셈은 같음**(순액 · adjusted) · **보이기는 다름** — 시안 v5 는 환불 · 수납 취소를 음수 줄 · 배지로 그림(v4 ⑤-10) |
| 선불카드 | 수납에서 **차감 뺌**(이미 받은 돈) | **D-07** 선불카드 · 기타 상품을 빼지 않고 보임 · 충전 · 사용 이중 계산은 뒤 필터 | **다름** — DAY 는 사용(차감)을 뺌 · PoC 는 품목(충전)을 보임 |
| 시술권 차감 | 0원(수납 건 없음) | (PoC 결정에 시술권 항목 없음 — 결제 · 품목 통계만) | 확인 안 됨(PoC 에 정의 없음) |
| VAT | 미수 ⓑ 에만 계산(옵션가 + VAT) · 수납은 거래 금액 그대로 | 품목 금액 그대로(VAT 따로 없음) | 수납 셈은 같음(거래 · 품목 금액 그대로) |
| 품목 단위 | `purchase_item` 한 줄(상품 옵션 · 선불카드 · 기타) + 구성(`composition`) | **D-02** 한 줄 = 품목 · 같은 수납 묶음 | 같음 |
| 상품 키 | `purchase_item.product_option_id` → `product_option.product_id`(`customer_sales.py:318-322`) | **D-20** 상품 키 = KOS 상품 id(옵션 → 상품) | 같음(같은 사슬) |
| 원천 | 내부 API `get-purchase-summaries` 동기화 사본(오늘만) | 결제 통계 · 품목 통계(공개) + `getPurchaseSummaries` · 저장본(D-05 · D-12) | **다름** — DAY 는 방문 뒤 변경을 안 받음(Q8) |
| 손님 수 | — | **D-15** `visitorId` · **D-16** 0원 · 순액 0 이하 포함 | 시안 「수납 손님」 정의 미정(v4 ⑤-12) |

### Q10. 시안 v5 「요청 목록」 칸마다 DAY 데이터로 채울 수 있나

칸 이름은 시안 v4 ④ · v5 리포트 그대로다(`agency-design-4-report.md:126-131` · v5 ②).

| 칸 | O / 가공 / 없음 | 원천 · 근거 |
|---|---|---|
| 내원 일시 | O | 답할 버전 `start_at`(`reservation_request_version.start_at`) 또는 만든 예약 `visit.reserved_start_at`(`visit_id`) — 어느 쪽인지는 v3 ⑤-10 열림 |
| 고객명(발음) | O | 버전 `phonetic_name`(`models/reservation_request.py:110`) |
| 여권 성명 | O | 버전 `name`(요청 본문 `customer.name` = 여권 성명 · 안내서 §4) |
| 국적 | O | 버전 `nationality` · 없으면 null(시안 「없음」) |
| 예약 그룹 | 가공 | 버전 `reservation_group_id` → `reservation_group` 이름(E7 과 같은 값) |
| 상태 | O | 스레드 `status`(요청됨 · 확정 · 취소됨 · 닫힘) |
| 요청 일시 | O | v1 버전 `created_at`(v3 ⑤-11 「첫 버전」 기본값) |
| 실결제(손님 줄) | 가공 | `visit_id` 의 수납 건 거래 합(Q9 수납 셈 · 선불카드를 뺄지는 정할 것) |
| 「취소 n · 환불 n」 | 가공 | 거래 `status` canceled · spent 개수 또는 항목 `adjusted_amount` 있음 — 세는 단위는 정해야 함 |
| 「방문 전」 | 가공 | `visit_id` 있음 ∧ 수납 건 0 ∧ (방문 전 판정 칸 — 확인 안 됨 · Q8 빈 곳) |
| 품목 줄 — 상품 | O | `purchase_item.product_title` / `title`(`customer_sales.py:333-346` · 같은 상품 묶기 `:278-291`) |
| 품목 금액 | O | `price_amount` · 환불 뒤 `adjusted_amount`(`purchase.py:99` · `:105`) |
| 구성 시술(「└ 」) | O | `purchase_item_composition.treatment_item_title`(코스) · 또는 `purchase_item.treatment_item_title`(`customer_sales.py:347-354`) |
| 할인 줄 「[할인] 지인 할인」 | **없음**(이름) · 가공(금액) | 할인 이름을 담은 칸이 없다(`purchase_price_adjustment` 는 관계 칸만 · `purchase.py:175-184` · SPEC-007 D28 「할인 줄 뺌」). 금액은 `base_price_amount − price_amount`(항목마다 · 옛 구매는 base 가 null → 비움 · D51) |
| 환불 줄(음수) | 가공 | spent 거래(음수) 또는 항목 `price − adjusted`. 날짜 = 거래 `approved_at`/`canceled_at`. **방문일 뒤 환불은 DAY 에 없을 수 있음**(Q8) |
| 수납 취소 줄(음수) | 가공 | canceled 거래(음수 · `canceled_transaction_id` 로 원거래) · `canceled_at` |
| 품목 배지(결제 완료 · 부분 환불 · 환불 · 취소) | 가공 | 항목 `adjusted_amount`(null = 환불 없음 · 0 = 전액 · 그 사이 = 부분) + 거래 상태. 「환불」 vs 「취소」 구분은 거래가 `spent` 인지 `canceled` 인지로만 가를 수 있다(어느 항목의 것인지는 거래 ↔ 항목 연결이 없다 — PoC D-02 「결제 수단은 품목과 이어지지 않는다」와 같음) |
| 수납 날짜(품목 줄 날짜 칸) | O | 거래 `approved_at` · 취소는 `canceled_at` |
| 합계 칩 「요청 n건」 · 「확정 n건」 | O | 스레드 수 · `status` |
| 「수납 손님 n명」 | 가공 | `visit_id` 별 수납 건 있음(정의 미정 · v4 ⑤-12) |
| 「수납 합」 · 「환불 · 취소 −n」 · 「실결제 합」 | 가공 | 위 셈의 합(규칙 = Q9 표 · 스펙 단계) |
| 시술권으로 받은 시술 | 가공 | `visit_task.ticket_id` 완료 작업(`customer_sales.py:420-455`) — 시안에 따로 칸 없음 |
| 엑셀 | 가공 | 서버 생성 선례 = 없음(DAY 코드에 xlsx 의존성 없음 · `pyproject.toml:6-26`). PoC 는 별 레포 back 이 만듦(D-14) |

---

## 스펙 · 코드 자리

### Q11. SPEC-008 의 절 구성과 넣을 자리

**SPEC-008 절**(`products/day/20-spec/spec-008-reservation-request.md` @ `9bfccfb2`)

| 절 | 줄 | 내용 |
|---|---|---|
| 머리 · 고침 이력 | 1-44 | status **stable**(2026-11-27 마감) |
| §1 개요(메타 · Business Req · 1차 범위) | 48-74 | `:62` 「같은 API 로 나중에 외부 에이전시 페이지 · 병원 홈페이지가 들어온다 — 그래서 키는 병원 단위」 · `:73` 범위 밖 「외부 에이전시 요청 페이지(OQ-Q23)」 |
| §2 사용자 경험(화면 · 시안 요소 · 임시 글자 · U-1 ~ U-9) | 77-246 | 전부 **병원 쪽 화면** |
| §3 계약 — 용어 · 상태 | 248-295 | |
| §3 ext API 계약 E1 ~ E8 · 검사 순서 | 296-320 | 인증 = 「기존 ext 키」(`:298`) |
| §3 ext 오류 코드 · 요청 본문 · 상세 응답 | 321-416 | |
| §3 ext 키 = 병원당 하나 | 417-440 | |
| §3 웹 경로 | 442-462 | 병원 화면 경로(`/reservations/requests/…`) |
| §3 KOS 쓰기 · 알림 · 케이스 매트릭스 | 464-585 | |
| §4 Functional Rule · 시안과 다른 곳 · 기획안과 다른 곳 · DB | 586-641 | Rule 1 = 판정(`:590`) |
| §5 OQ | 645-736 | **OQ-Q23 = 「이 SPEC 범위 밖 · 따로 스펙」**(`:658`) |

**다른 스펙의 닿는 곳**

- SPEC-001 로그인 · 세션: §3 「API 계약」 `:272` · 「세션 전달」 `:286` · 웹 화면 · 화면 글자 · 케이스 `:126-209` — 에이전시 로그인 · 토큰을 SPEC-001 에 넣을지 새 SPEC 에 둘지가 갈린다.
- SPEC-000 데이터 모델: 새 표(에이전시 · 토큰) · `reservation_request` 새 칸 · §4 08 구매(`spec-000…md:145`)
- SPEC-006 원내 현황 금액 R49 ~ R54(`spec-006…md:422-440`) — 금액 셈을 인용할 경우
- SPEC-007 U-8 수납 정보 · D28 할인 줄(`spec-007…md:305-309` · `:140`)
- SPEC-005 알림 — 알림 제목 「링키 · …」(`reservation_request_ext.py:58-60`)을 바꾸면

**SPEC-008 개정으로 넣을 때(장단 · 고르지 않음)**

- 닿는 절: §1 1차 범위(`:73` 범위 밖 줄을 뒤집음) · §3 ext API 계약 인증 줄(`:298` 「기존 ext 키」) · 검사 순서(`:319`) · ext 키 절(`:417-440`) · §2 화면(병원 화면 · 에이전시 화면이 한 문서에) · §4 Rule 1(판정 조회) · DB(`:636-641`) · OQ-Q23 닫음
- 장점: ext 계약(E1 ~ E8)이 한 곳에 남는다. 「입구 = ext 경로 그대로 + 인증만」(결정 11-27)과 같은 문서다.
- 단점
  - stable 문서가 다시 열린다.
  - §2 가 병원 화면 기준(U-1 ~ U-9)으로 짜여 있어 에이전시 화면 · 로그인 · 금액이 섞인다.
  - 금액(수납 · 환불) 규칙은 SPEC-008 의 「범위 = 요청 흐름만 · 생성 뒤 생애는 안 따라감」(`:60`)과 결이 다르다.

**새 SPEC 으로 둘 때**

- 닿는 절: 새 SPEC 본문 + SPEC-008 은 §3 인증 줄 · 검사 순서 · OQ-Q23 만 고침(인용) · SPEC-000 새 표 · (선택) SPEC-001 세션 갈래
- 장점: 에이전시 화면 · 로그인 · 요청 목록 금액을 한 문서에 담는다. SPEC-008 은 인증 확장만 짧게 고친다. OQ-Q23 의 「따로 스펙」(`:658`) 그대로다.
- 단점
  - ext 계약이 두 문서에 걸친다(E1 ~ E8 본문은 008 · 인증 · 에이전시 전용 경로는 새 SPEC).
  - 링키 안내서 · 스웨거 설명 · `ext_reservation_request_docs.py` 를 두 출처로 맞춰야 한다.

### Q12. 건드릴 표면 전수(`git grep` 기준 · 입구 전부)

> 「이렇게 바꾼다」가 아니라 **지금 그 일을 맡은 곳** 목록이다. 무엇을 고칠지는 decision · spec 몫이다.

**입구 · 인증**

| 곳 | 지금 하는 일 |
|---|---|
| `runtime/main.py:69` | ext 앱 mount(`/api/ext`) |
| `day/routers/api/ext.py:74-137` | `grants` · `partner`(인증 · 한도 · 병원) |
| `day/routers/api/ext.py:189-225` | 미들웨어(IP 한도 · `ext_authenticated` · 접근 로그) |
| `day/routers/api/ext.py:664` | `ext_reservation_requests.add_routes(app, partner)` — 의존성을 넘기는 한 곳 |
| `day/routers/api/ext_reservation_requests.py:42-174` | E1 ~ E8 라우트(의존성 인자) |
| `day/dtos/ext_caller.py:8-12` | `ExtCallerData(hospital_id, client)` — 만드는 곳은 `ext.py:137` 하나(`git grep "ExtCallerData("` 테스트 뺌 1건) |
| `day/schemas/ext_common.py:11-21` | `PartnerGrant` |
| `day/routers/api/ext_reservation_request_docs.py` | 스웨거 글(인증 · 오류 · 흐름) |
| `common/logs.py:44` | `/api/ext` 경로 로그 갈래 |

**서비스(호출자 값을 쓰는 곳)**

| 곳 | 쓰는 값 |
|---|---|
| `services/reservation_request_ext.py:129-176` `_check` | `hospital` · 본문 `funnelId` 검사(`:145-154`) |
| `services/reservation_request_ext.py:219-258` `same_customers` | 판정(새 판정 조회가 부를 곳) |
| `services/reservation_request_ext.py:328-362` `create` · `:365` `add_version` · `:448` `withdraw` · `:471` `comment` | `caller.hospital_id` · `caller.client` · 댓글 `author_name=body.authorName`(`:506`) |
| `services/reservation_request_ext.py:58-60` | 알림 제목 「링키 · …」 |
| `services/reservation_request_ext_reads.py:45-87` `listing` · `:124-200` `detail` · `:203-215` `groups` · `:218-231` `funnels` | 병원 단위 필터 |
| `services/reservation_request_threads.py:45-61` `load` | 스레드 찾기(병원 단위) — E2 · E3 · E5 · E6 공통 |
| `services/reservation_request_reads.py:437-493` `read_day` | 시간 표 집계(웹 세션 인자) |
| `services/reservation_request_reads.py:104-107` `_partner` | 병원 화면 글쓴이 「링키」 |
| `queries/customer_sales.py:294-472` · `policies/reservation_amounts.py` | 수납 · 금액 셈(요청 목록 금액이 기댈 곳) |

**모델 · 마이그레이션**

| 곳 | 지금 |
|---|---|
| `models/reservation_request.py:58-87` | 스레드 칸(에이전시 칸 없음) |
| `models/customer.py:180-189` | `funnel` |
| `models/staff.py:22-32` · `:89-104` | `account` · `login_session`(직원 FK 필수) |
| `models/__init__.py` | 모델 등록 |
| `migrations/versions/` | 마지막 `20261127_0032_questionnaire_customer.py` → 다음 번호 `0033`. 마지막 세 개 이름 꼴: `20261125_0030_display_questionnaire_kos.py` · `20261126_0031_reservation_request.py` |

**웹 화면 · 정적 파일**

| 곳 | 지금 |
|---|---|
| `day/main.py:25-39` | `web_routers()`(화면 라우터 목록) |
| `day/routers/login.py` · `templates/login.html` · `templates/partials/login_card.html` | 직원 로그인 |
| `day/routers/public_pages.py:94-106` · `templates/questionnaire.html` | 로그인 없는 화면 + JS → JSON 선례 |
| `day/web.py:37-41` · `:46` | CSP · 판 해시 붙는 정적 파일 4개 |
| `day/static/day.js` · `day.css` · `medikit.css` · `medikit.js` | 화면 JS · CSS(반응형 `day.css:5896` · `:5906`) |
| `day/session.py:30` · `:97-112` | 직원 쿠키 `day_session`(path `/`) |
| `day/web_errors.py:9-10` · `:70-77` | 세션 없음 → `/login` |
| `templates/partials/reservations_request_list.html:23` | 병원 목록 카드 「링키 / …」 |

**설정 · 배포**

| 곳 | 지금 |
|---|---|
| `common/config.py:104-106` | `DAY_EXT_PROXY_HOST` · `DAY_EXT_PARTNER_GRANTS` |
| `scripts/deploy/configuration.py:12-31` | Key Vault 비밀 목록(새 비밀이 생기면 여기) |
| `deploy/compose.local.yaml:46` | 로컬 env `DAY_EXT_PARTNER_GRANTS` |

**시험(`git grep -l "reservation_request\|reservation-requests" 7af15621 -- backend/tests` 14개 · ext 설정 · 앱 4개)**

- 예약 요청
  - `tests/day/test_reservation_request_flow.py` · `test_reservation_request_rules.py`
  - `tests/day/board/test_reservation_request_actions_flow.py`
  - `tests/day/web/test_reservation_requests_screen.py` · `test_reservations_screen.py` · `test_reservation_page.py` · `test_reservation_detail_screen.py` · `test_board_feedback.py`
  - `tests/day/constraint_request_rows.py`
- 모델 · 제약 · 마이그레이션
  - `tests/day/test_models.py` · `test_column_snapshot.py` · `test_constraints.py`
  - `tests/migrations/test_doctor_call_cancel_migration.py`(enum 계열)
  - `tests/migrations/test_alembic.py`(SPEC-008 ext 키 표 `:435` 인용)
- ext 계약 · 설정
  - `tests/day/test_ext_contract.py` · `test_ext_reads.py`
  - `tests/deploy/test_day_vm.py`(env 모양)

**문서**

| 곳 | 지금 |
|---|---|
| mediness `products/day/20-spec/spec-008-reservation-request.md` | ext E1 ~ E8 · 인증 = ext 키 · OQ-Q23 |
| mediness `spec-000-data-model.md` | 표 정본 |
| mediness `spec-001-login-session.md` | 로그인 · 세션 |
| mediness `30-work.md` · `log.md` | Delivery 목록 |
| 코디 `reference/2026-11-26-reservation-request/linky-ext-reservation-request-guide.md` | §2 「`X-Api-Key` 필수」 · §12 「에이전시 페이지는 범위 밖」 |
| CENTURION_DAY `AGENTS.md` | 저장소 구조 · 웹 화면 규칙 |

---

## 확인 안 됨

- 「방문 전」 · 「방문했는데 수납 0」을 가를 `visit` 칸(`reservation_status` · 접수 단계 중 무엇) — 코드에서 정의를 찾지 않았다.
- KOS 에서 할인이 `purchase_item` 의 음수 줄로도 들어오는지(기타 상품 · 음수 `price_amount`) — 데이터 · HAR 를 보지 않았다(운영 DB 접속 금지).
- `customer.funnel_id`(DAY) 와 PoC `visitorFunnelName`(KOS 통계)의 값이 실제로 같은지 — 대조하지 않았다.
- 방문일 뒤 환불이 실제로 얼마나 생기는지(사용자 「환불 취소도 많아서」) — 데이터를 보지 않았다.
- `ExtRequestCustomer` 를 판정 조회에 그대로 쓸 때 E1 의 400 검사(이름 필수 · 식별값 하나 이상)가 그대로 적용되는지 — 스키마 파일 본문은 줄 단위로 보지 않았다(안내서 §4 근거만).

---

## 정할 것 (decision 단계 · 사용자 · 코디)

> 결정 표(_RESUME §2)에 이미 있는 것은 넣지 않았다. 「추천」은 근거가 있는 것만 한 줄씩 달았다.

**인증 · 입구**

- **R-1 토큰을 받는 범위** — 예약 요청 8경로(`add_routes`) + 에이전시 전용 새 경로만인가, ext 전부인가.
  - 추천: 8경로 + 새 경로만. `add_routes(app, partner)` 인자로 범위를 가를 수 있고(`ext_reservation_requests.py:42-44`), `partner()` 를 고치면 고객 정보 경로가 열린다(Q1 B).
- **R-2 토큰 모양** — 불투명 토큰 + DB 해시(지금 세션 방식 · `sessions.py:33-38`) vs 서명 JWT(`pyjwt` 있음).
  - access / refresh 수명 · 폐기(로그아웃) · 저장 표가 같이 정해진다.
- **R-3 토큰을 싣는 곳** — 헤더(Bearer)는 CSRF 가 필요 없다(`session.py:8-11`). 쿠키라면 이름 · CSRF · 직원 `day_session` 과 함께 실리는 문제가 따른다.
- **R-4 비밀번호 저장 방식** — DAY 에 해시 부품이 없다(argon2 · bcrypt 새 의존성 vs 표준 `hashlib.scrypt`). 로그인 실패 한도도 정해야 한다(Redis 한도 재사용 가능).
- **R-5 한도** — 에이전시 토큰이 병원 키 한도(`day:ext:key:{hospital}` 분당 60)를 같이 쓸지, 에이전시 단위로 따로 둘지. 검사 순서(401 → 429 → 400)를 토큰에도 같게 할지.

**판정 · 시간 표**

- **R-6 판정 조회 경로** — 모양(경로 · 본문 = `ExtRequestCustomer` 고객 칸 그대로?) · 응답 값 이름(`new` · `returning` · `ambiguous` = 지금 enum).
  - 추천: `same_customers` + `match_result` 만 부르고 `customerId` 는 받지 않는다(Q6 · 결정 「고객 정보 0」).
- **R-7 시간 표 경로** — `read_day` 의 집계 부분(`:458-483`)을 떼어 새 ext 경로로 낼 때의 모양(날짜 범위 · 그룹 목록 함께 줄지).
  - **미래 날짜를 읽기 전에 KOS 갱신(`refresh_date`)을 할지** — 하면 최신이지만 KOS 호출 · 502 갈래가 생기고, 안 하면 낡은 숫자가 나올 수 있다(Q7).

**에이전시 구분 · 유입**

- **R-8 스레드 ↔ 에이전시 연결 칸** — `reservation_request` 에 에이전시 FK 를 새로 둘지, `client` 를 쓸지.
  - 추천: FK. `client` 는 헤더 글자라 같은 병원 키로 위조할 수 있고(`ext.py:115-136`), E4 · E5 가 에이전시 단위로 거르는 근거가 될 수 없다(Q4).
- **R-9 에이전시 토큰일 때 E4 · E5 · E2 · E3 · E6 범위** — 그 에이전시 스레드만인가(결정 「목록 = 그 에이전시 요청 전부」). 지금은 `threads.load` 가 병원 단위(Q4)다.
- **R-10 본문 `funnelId`** — 에이전시 토큰이면 무시하고 고정값을 넣을지 / 고정값과 같은지만 검사할지 / 칸을 빼게 할지(지금 필수 · 안내서 §4).
- **R-11 고정 채널이 KOS 에서 닫힘 · 삭제될 때** — 지금 검사로는 400 이 나서 요청을 못 보낸다(`reservation_request_ext.py:145-154`). 에이전시 로그인을 막을지, 그대로 400 을 낼지.
- **R-12 `X-Day-Client` · 「누가」 값** — 에이전시 호출의 `client` 칸을 무엇으로 채울지(에이전시 코드? null?). 이 값에 따라 병원 화면 · 로그의 표시가 달라진다.
- **R-13 병원 화면 · 알림의 「링키」 고정 글자** — 에이전시 요청을 어떻게 보일지(`reservations_request_list.html:23` · `_partner` `:106` · 알림 제목 `:58-60`). 글자는 기획 몫(OQ-Q04 와 같은 처리).
- **R-14 댓글 글쓴이 = 계정 이름** — 지금은 본문 `authorName`(선택)을 쓴다(`:506`). 토큰일 때 서버가 계정 이름을 넣을지.

**금액(요청 목록) — 스펙 단계에서 PoC 와 숫자를 맞출 것**

- **R-15 귀속 범위** — 「요청으로 만든 예약의 그 방문」(결정) vs PoC D-04 「고객 최초 유입」. 두 숫자는 다르게 나온다(Q9 표). 병원과 맞출 숫자가 어느 쪽인지.
- **R-16 날짜 축** — 내원 일시(시안 기본) vs 결제 · 취소 시각(PoC D-06). 기간 조회 · 합계의 기준.
- **R-17 방문일 뒤 환불 · 취소를 받을 길** — 지금 동기화는 오늘만이다(`emr_sale_sync.py:9-10`). 에이전시 목록이 환불을 맞게 보이려면 받는 길이 있어야 한다.
  - 추천 근거: 사용자 「환불 취소도 많아서 계산 잘 해야해」(_RESUME §2 11-27). 선택지는 회차 추가 / 조회 때 갱신 / 백필 정기 실행이다. KOS 호출 비용은 「공개 API 비싸」(`sale_reads.py:3`) 원칙과 함께 본다.
- **R-18 선불카드 · 시술권** — 실결제에 선불카드 차감을 뺄지(DAY R49) / 품목으로 보일지(PoC D-07) · 시술권 차감 줄을 보일지.
- **R-19 할인 줄** — 이름 있는 할인 줄은 원천이 없다(Q10). 시안 「[할인] …」 줄을 빼고 금액 차이만 보일지, 할인 원천 조사를 따로 할지.
- **R-20 환불 · 취소 보이기** — 음수 줄(시안 v4 ⑤-10) vs 최종 결제만(PoC D-18 · 취소 · 전액 환불 품목은 숨기고 건수만). 품목 배지의 「환불」 vs 「취소」는 거래 ↔ 항목 연결이 없어 정확히 가를 수 없다(Q10).
- **R-21 엑셀** — DAY 에 xlsx 부품이 없다. 서버에서 만들지 / 화면(JS)에서 만들지 / 이번 범위에서 뺄지.

**문서**

- **R-22 SPEC-008 개정 vs 새 SPEC**(Q11 장단) · 로그인 · 토큰을 SPEC-001 에 둘지 새 SPEC 에 둘지.
- **R-23 링키 안내서 · 스웨거** — 인증이 「키 또는 토큰」으로 바뀐 것을 링키 쪽 문서에도 적을지. 에이전시 토큰은 링키와 상관이 없으니 스웨거에만 둘지도 함께 정한다.
