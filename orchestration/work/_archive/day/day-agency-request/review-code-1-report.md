# 리뷰 리포트 — day-agency-request / code (2026-11-28)

대상: 워크트리 `CENTURION_DAY/day-agency-request` 미커밋 변경 43개(수정 24 · 새 파일 19) · base `origin/dev` `7af15621`(merge-base 확인)
SSOT: Delivery #304 · SPEC-008 개정 ①(`881fb905`) · SPEC-000 개정 ⑤ · delivery-1 · contract-note-1 · be-1 · be-probe-1 · frontend-wp3

## 판정: **WARN**(FAIL 0)

SPEC 계약(A1 ~ A7 경로 · 칸 · 오류 코드 · 검사 순서, 토큰일 때 E1 ~ E8 차이, 한도 10000/500, migration 0033, Rule 10 ~ 14)과 코드는 한 곳(① `beforeVisit`)만 빼고 같다. 링키(키) 회귀는 찾지 못했다. 아래 WARN 은 SPEC 문장을 고치거나 결정이 필요한 곳 1건, 운영 안전 2건, 시험 빈칸과 화면 빈칸이다. 실물 e2e 로 넘어가는 것을 막지 않는다.

## 돌린 검사

| 명령 | 결과 |
|---|---|
| `scripts/test.sh -q`(격리 PG · Redis) — `test_agency_flow` · `test_agency_rules` · `web/test_agency_page` · `test_ext_contract` · `test_ext_reads` · `test_ext_writes` · `test_reservation_request_flow` · `test_reservation_request_rules` · `web/test_reservation_requests_screen` · `web/test_reservations_screen` · `web/test_public_pages` · `test_constraints` · `test_column_snapshot` · `test_models` · `tests/migrations`(up/down/base · head 하나 · `alembic check`) · `tests/architecture` 전체 | **787 passed · 0 failed**(126.6초) |
| `scripts/check.sh --static` | structure(759 소스) · ruff · mypy · taut-audit · taut-check **통과** · `frontend` 단계 = 이 워크트리에 `scripts/frontend/node_modules` 없음(`@tailwindcss/postcss`) → **못 돌림**(환경 · BE 보고와 같음). ESLint · Stylelint · Prettier · CSS 재현 검사는 이 리뷰에서 확인하지 못했다 → **PR 전 코디가 `check.sh` 전체를 돌려야 한다** |
| `git status` 전후 | 43개 그대로 · 리포 파일 안 건드림(`.local/checks/` 실행 기록만 생김 — git 무시 경로) |

## FAIL

없음.

## WARN

| # | 파일:줄 | 무엇이 | 근거 | 고칠 방향(제안) | 누구 |
|---|---|---|---|---|---|
| W1 | `backend/day/policies/agency_amounts.py:58-63` · `services/agency_reservations.py:119-120` | `beforeVisit` = 품목 없음 ∧ `reservation_status = reserved` 만. SPEC 은 「예약 있음 ∧ 취소 아님」이고, 케이스 매트릭스에 「예약 있음 · 방문했는데 수납 0 → 「방문 전」(구분 칸 없음 — OQ-Q35)」이 있다. 코드는 접수 · 완료 · 노쇼 + 품목 없음을 「—」로 그린다 → **SPEC 과 다름** | SPEC-008 Rule 12 넷째 점 · 케이스 매트릭스(에이전시) 「방문했는데 수납 0」 · 「노쇼」 · be-probe-1 OQ-Q35 | 코드는 그대로 두고 **SPEC 을 고친다**(추천). 「구분 칸 없음」이라는 전제가 틀렸다는 것을 실물 확인(WP-0 ①)이 보였다(`visit.reservation_status`). 노쇼 + 품목 없음 = 「—」도 SPEC 에 한 줄 적는다. SPEC 을 안 고칠 거면 정책 한 줄을 `reservation is not CANCELED` 로 되돌린다 | 코디 결정 → planner(SPEC) |
| W2 | `backend/migrations/versions/20261128_0033_agency.py:87-91` | downgrade 가 `reservation_request.agency_id` 를 **조건 없이 지운다**. 에이전시 스레드가 쌓인 뒤 되돌리면 그 스레드는 링키 스레드처럼 보이고, 이전 코드에는 에이전시 필터가 없어 **링키 키가 에이전시 고객 정보를 E4 · E5 로 읽는다**. Issue 「되돌리는 방법」은 「에이전시 스레드가 있으면 downgrade 전 멈추고 보고」라고 적었지만, 이를 막는 장치가 migration 에 없다 | Issue #304 「문제가 생겼을 때 되돌리는 방법」 · SPEC-008 「에이전시 토큰일 때 E1 ~ E8」(키는 에이전시 스레드를 보지 않음) · 선례 = `0031_reservation_request.py:85-95`(데이터를 세어 보고 `RuntimeError` 로 멈춤) · `test_alembic` 의 손실 downgrade 거부 시험(`0016`) | downgrade 첫 줄에서 `agency_id IS NOT NULL` 행을 세어 있으면 `RuntimeError`(0031 과 같은 꼴) · test_alembic 에 거부 1건. **코드만 revert** 하는 경우도 같은 노출이 생기므로 Issue 되돌리기 절에 「코드 revert 전 에이전시 스레드 0 확인 또는 닫기」를 적는다 | BE · 코디(Issue 문장) |
| W3 | `backend/day/services/agency_auth.py:90 · :106-108` | 로그인 잠김이 **읽고 → 비교하고 → INCR** 하는 순서라, 같은 아이디로 동시에 들어온 요청은 모두 「4회」를 읽고 비교까지 간다. 5회 상한이 동시 요청 수만큼 넓어진다(IP 버킷 분당 10도 같은 사전 조회 꼴이라 여러 IP 면 무력). 잠김 중 비교 안 함(W-6)은 지켜진다 | 레포 `AGENTS.md` 「공유 상태의 불변식은 사전 조회만으로 보호하지 않는다」 · `docs/development/backend-reliability.md` · SPEC-008 「실패 한도」 | 비교 **전에** `INCR`(+ 첫 회 `EXPIRE`)로 자리를 먼저 잡고 값이 5를 넘으면 429 → 성공하면 `DEL`. Lua 한 번이나 `INCR` 결과만 보는 꼴. DB 없는 단위 테스트 + 동시 6건 infra 1건 | BE |
| W4 | `backend/day/services/reservation_request_ext.py:424` · `backend/tests/day/test_agency_flow.py:239-243` | **링키 런타임 `funnelId` 필수는 그대로 지켜진다**(E1 · E2 `change` 모두 `_funnel_given` · 재생 · 404 보다 먼저 → 예전 스키마 400 과 같은 자리). 다만 시험은 **E1 키만** 있다 — E2 `change` 키 + `funnelId` 없음 = 400 시험이 없다. 문서만 「선택」으로 바뀐 것이 아니라 런타임 검사가 서비스로 옮겨 간 것이라, 이 줄이 빠지면 링키 계약이 조용히 깨진다 | SPEC-008 「에이전시 토큰일 때」 `funnelId` 줄(키 = 필수) · be-1 ③ | `test_ext_writes` 또는 `test_agency_flow` 에 E2 `change` 키 무 `funnelId` = 400 `invalid_request` 1건. 참고: E2 의 400 `message` 칸 이름이 예전 `body.change.funnelId`(판별 유니온 loc) → 지금 `body.funnelId` 로 바뀔 수 있다 — `code` 가 계약이라 회귀 아님 | BE |
| W5 | `backend/day/static/day.js:8193-8197` · `routers/agency.py:214` | 서버 400 중 `request_past_start` 만 칸 오류로 보이고, 나머지(전화번호 앞 0 · 생년월일 형식 · 길이 · 닫힌 채널 `funnelId` · 404 · 409 · 429)는 **화면에 아무것도 안 나온다**(버튼만 다시 켜짐). 화면 검사(`validate`)는 전화 · 생년월일 형식을 안 본다 → 직원이 「010-…」을 넣으면 보내기가 말없이 실패한다. SPEC 상 「비움」이라 계약 위반은 아님 | SPEC-008 §2 「에이전시 임시 글자 목록」 비움 줄 · U-A6 · AG-F3 | 결정 제안: 서버 400 `invalid_request` 에도 **이미 목록에 있는 AG-F3 머리 글 「보내지 못했어요 — 표시된 칸을 확인해 주세요」**를 띄운다(새 글자 아님). 칸 강조까지는 message 의 칸 이름으로 고를 수 있으나 그건 다음 판. 코디가 안 정하면 그대로 두고 e2e 에서 사용자에게 보인다 | 코디 결정 → FE |
| W6 | `backend/day/routers/agency.py:55-215` | 화면 글자 표 `TEXT`(150줄)가 router 에 있다 → `tests/architecture/test_screen_copy.py` 가 이 글자를 보지 않는다(`test_agency_page` 가 키 ⊂ 표 · day.js 한글 0 은 지킴). 계층 규칙상 「규칙 · DTO → 화면 표현」은 `presentation/` 몫이고, 선례 `/q` 도 `presentation/questionnaire_text.py` 다 | 레포 `AGENTS.md` 「저장소 구조」 presentation · FE ① | `presentation/agency_text.py` 로 옮기고(라우터는 import 만) screen_copy 가 그 표를 읽게 한다. 동작 변화 없음 · 같은 PR 에서 해도 작다 | FE |
| W7 | `backend/day/services/agency_reservations.py:149-168` | A5 · A6 이 **그 에이전시 스레드 전부 + 그 버전 전부**를 기간과 상관없이 읽은 뒤 파이썬에서 기간으로 거른다. 지금은 작지만 스레드가 쌓일수록 매 조회 비용이 선형으로 는다(쪽 · 상한 없음 SPEC 과 겹침) | 레포 `docs/development/backend-reliability.md`(묶음 조회) · SPEC-008 A5 「쪽 · 상한 없음」 | 다음 판 제안: 스레드를 SQL 에서 `coalesce(visit.reserved_start_at, 지금 값 버전 start)` 기간으로 먼저 거른다. 이번엔 막지 않음 | BE(다음 판) |

## 판정 축별 결과

| 축 | 결과 | 근거(파일:줄) |
|---|---|---|
| 1 링키 회귀 | **PASS** — 키 경로는 `partner()` 그대로 호출(`ext_agency.py:82-83`) · 401 글 · 코드 같음 · 키만 19경로는 `Depends(partner)` 그대로(`ext.py:140`) · 키 E4 = `agency_id IS NULL`(`reservation_request_ext_reads.py:59-67`) · 키 E2/E3/E5/E6 = `_owned` 404(`reservation_request_ext.py:75-82`) · 재생 키 ↔ 키 동작 그대로 · `model_dump` digest 같음(예전 재생 키 유효) · 한도 `KEY_LIMIT` 10000(`ext.py:109 · :134`). **`funnelId` 는 문서만 선택 · 런타임은 필수**(W4). 보이는 변화 2개(정보): 병원 목록 카드 — 예전엔 어떤 `X-Day-Client` 든 「링키」 고정 → 지금 `linky`/없음만 「링키」 · 다른 값은 빈칸(`reservations_request_list.html:25` · Rule 14 「지금 규칙」과 같음) · 댓글 글쓴이가 보낸 쪽 이름과 같으면 한 번만(`reservation_request_reads.py:106-113`) | 
| 2 에이전시 범위 | **PASS** — 토큰 = 해시 · 폐기 · 만료 · 삭제 · 에이전시 삭제 · 병원 비활성 한 쿼리(`agency_auth.py:140-162`) · 토큰으로 키만 경로 = `partner` 가 키 없음 401(시험 `test_agency_flow.py:334-354` — `/rooms` · `/clinics/{id}/staff` · `/clinic` · `/customers/lookup`) · 키로 A5~A7 = 키 검사 뒤 403(`ext_agency.py:94-96`) · 재생 = 같은 `agency_id` 만 · 다른 호출자 같은 키 409(`reservation_request_ext.py:363 · :545` · 시험 `:244-250`) · 잠김 중 비교 안 함(`agency_auth.py:90-91`) · 없는 아이디도 더미 해시로 같은 비용(`:51-54 · :105`) · scrypt n=2^14 r=8 p=1 · 솔트 16B · `compare_digest` · `to_thread`. 남은 것 = W3(동시성) |
| 3 정보 노출 | **PASS** — A3 응답 `result` 하나(`schemas/ext_agency.py:74-77`) · 본문 `customerId` 등 모르는 키 400(FORBID) · A7 = `staffId` · `name` · `roleTags` 만 · 재직 · 시스템 계정 아님 · 원장/상담사(`agency_reads.py:70-106` · 계약 시험 `test_ext_contract` 칸 집합) · E4/E5 토큰 `customerId` null(스레드 · 버전 둘 다) · A5 = 결제 수단 · 할인 · 환불 줄 없음 · `coalesce(adjusted, price)` · 취소 = 0 ∨ refunded ∨ 삭제 · 취소는 원래 `price_amount` 를 긋기용으로 · 선불카드 충전 뺌(`agency_amounts.py:16 · :39-55`) · 로그 = `partner=client_code` · 상태 · 코드만(`ext.py` 미들웨어) · 오류 message 에 값 없음(칸 이름만) · event_log payload = agency_id 만 · 시드 스크립트 = 비밀번호 표준입력 · 출력 = id 만. **참고(SPEC 이 허락한 노출)**: A5 ② 줄(스레드 없는 · 채널만 같은 예약)은 병원이 직접 등록한 고객의 DAY 사본 이름 · 발음 · 국적을 에이전시에 보인다(Rule 11 · AQ13) — 사용자 화면 확인 때 한 번 짚을 것 |
| 4 워커 미결 | 아래 처분 표 |
| 5 BE ↔ FE | **PASS** — 경로 A1 ~ A7 · E1 ~ E7 · 칸 이름(`totals.requests/confirmed/amount` · `visitAt` · `requestedAt` · `beforeVisit` · `items[].canceled/parts` · E5 `versions[].start/groupId/doctorStaffId/…` · `comments[].proposals/state/action/author`) · 오류 `error.code` · `sender`(contract-note-1 · `read_list` · `read_window` · 댓글 author) 일치. 401 = 어느 호출이든 토큰 버리고 로그인(`day.js:7093-7105`) · A2 는 결과와 상관없이 버림 · 엑셀 = Bearer fetch → Blob → `Content-Disposition` 이름(`day.js:8366-8390` · `runtime.file`) · 본문에 `funnelId` · `customerId` · `authorName` 안 보냄 · A3 본문 = 이름 + 식별값만 · 쿠키 omit |
| 6 migration 0033 | **PASS(+W2)** — `0032_questionnaire_customer` → `0033_agency` head 하나 · 살아 있는 행 부분 유일 4개(login_id · funnel_id · (hospital_id, client_code) · token_hash) · FK 셋 · 인덱스 (agency_id, updated_at) · `ix_agency_session_agency_id` · 모델과 `alembic check` 차이 0 · up/down/base 시험 통과. SPEC-000 「`funnel.hospital_id` = `hospital_id`」는 DB 가 아닌 넣기 서비스 검사(`agency_accounts.py:39-45`) — 관리 화면 없는 지금은 충분 |
| 7 A4 집계 떼기 | **PASS** — `read_day` 가 `hours.hour_counts`(같은 조건 · 같은 시간대 · 같은 그룹 순서)로 바뀜(`reservation_request_reads.py:476-478` · `queries/reservation_hours.py:34-53`) · E7 과 그룹 정렬 같음 · 예약 요청 화면 · flow 회귀 통과 |
| 8 조용히 통과 | 아래 「직원이 실물에서 만날 자리」 |
| 9 테스트 | 위 표 — 787 passed |

## 워커 미결 처분 제안

| 워커 · # | 내용 | SPEC 근거 | 판정 | 제안 |
|---|---|---|---|---|
| BE ① | `beforeVisit` = reserved 로 좁힘 | Rule 12 · 케이스 매트릭스 「방문했는데 수납 0」 | **WARN(SPEC 과 다름)** | W1 — 코드 유지 + SPEC 고침(추천) |
| BE ② | 기타 상품(`etcetera_product`) 넣음 | Rule 12 「기타 상품 = 넣음 (코디 기본값)」 · 케이스 매트릭스 | **PASS** — SPEC 대로. 브리프의 「`product_option` 만」이 SPEC 보다 좁았다 | 그대로 |
| BE ③ | 스웨거 `funnelId` 필수 → 선택 | 「에이전시 토큰일 때」 `funnelId` 줄 | **PASS** — 런타임 키 필수 그대로(`_funnel_given`) · 스웨거 설명에 「키 = 필수」 적음 | W4 시험 1건 보탬. 링키 안내서(AQ19 · 코디 레포)에 「스키마 표시만 선택 · 키는 필수」 한 줄을 한도 줄과 같이 |
| BE ④ | allowed 밖 `day/public.py` · `test_alembic` | AGENTS 「스크립트도 `day.public` 만」 · head 상수 | **PASS** — 둘 다 이 기능에 꼭 필요한 최소 변경 · public 은 DTO/id/글만 돌려줌 | 코디가 사후 허용 기록 |
| BE ⑤ | `ruff format` 이 FE 파일을 건드렸나 | — | **PASS** — FE Python 은 `public_pages.py`(include 2줄 · 문서 1줄 · 공백 변화 없음) · `agency.py`(새 파일) 뿐. day.js · 템플릿은 ruff 대상 아님 | 없음 |
| BE ⑥ | `last_used_at` 미기록 | SPEC-000 `agency_session.last_used_at`(필수 아님 · 「마지막 사용」) | **PASS** — 칸은 있음 · 채우라는 규칙 없음 · 읽기마다 쓰기를 안 만드는 판단 타당 | SPEC-000 에 「채우지 않음(다음 판)」 한 줄 또는 그대로 |
| FE ① | 글자를 `routers/agency.py` TEXT 에 | AGENTS presentation 층 · `/q` 선례 | **WARN** | W6 — `presentation/agency_text.py` 로 이동 + screen_copy |
| FE ② | 현황 주기 30초 | U-A2 「주기 = WORK · 분당 500 안」 | **PASS** — E4 1회/30초 + 바뀐 것만 E5 · 숨은 탭 5초 재확인 | 그대로(첫 로드 주의는 아래 실물 자리 ⑤) |
| FE ③ | 오류 글 비움 | §2 비움 줄 · OQ-Q04 | **PASS(계약)** · 화면 빈칸 | W5 — AG-F3 머리 글을 서버 400 에도 쓰는 결정 제안 |
| FE 보고 | 「`Cache-Control: no-store`」 | — | 정보 — `agency.py` 는 `Referrer-Policy` 만 직접 넣고 no-store 는 `web.render` 공통(`web.py:261 · :284`)에서 온다 | 없음 |

## 직원(에이전시 · 병원)이 실물에서 만날 자리 — 「조용히 통과하는 자리」

1. **FE 동작은 커밋된 시험이 거의 안 본다.** `test_agency_page.py` 는 렌더 · 글자 키 · 한글 0 만 보고, 상호작용 51건은 스크래치패드 jsdom + **흉내 ext 응답**으로만 확인됐다(frontend-wp3). 실제 A1 ~ A7 · E1 ~ E8 와 붙인 브라우저 실행은 아직 0회 → e2e(A7)에서 처음 만난다.
2. **전화 · 생년월일 형식 틀림 = 말없이 실패**(W5). 「010-1234-5678」 · 「1991/02/03」 · 국가번호 뒤 0 — 버튼만 다시 켜진다.
3. **실제 KOS 수납 값.** 전액 환불 = 항목 `adjusted_amount = 0` 은 HAR 한 건 근거(be-probe-1) · **여러 항목 구매의 전액 환불**은 확인 안 됨(그래서 `refunded` 도 취소로 봄 — 맞는 처리). 미수납(`initialized`) · 부분 환불 · 묶음 구성 시술 이름(`treatment_item_title`)이 데모 지점에서 실제로 차는지 e2e 수납 뒤 확인. 방문 뒤 환불이 DAY 에 늦게 오는 것은 범위 밖(AQ16).
4. **「방문 전」 vs 「—」**(W1): 접수했는데 수납 전이면 「—」로 보인다 — SPEC 문장과 달라 사용자 화면 확인 때 설명이 필요.
5. **첫 로드 E5 폭.** 요청 현황 첫 갱신은 「요청됨」 스레드마다 E5 를 한 번씩 부른다 — 에이전시 한도 분당 500 이 탭 · 직원 모두 공유라, 요청됨 스레드가 수백 개거나 탭이 여럿이면 429 → 글자 없이 빈 화면.
6. **12시간 만료 = 쓰던 폼이 사라짐.** 아무 호출 401 → 상태 전부 버리고 로그인(`drop()`) — 폼 입력 · 열린 상세가 없어진다(SPEC U-A1 대로).
7. **사무실 공용 IP.** 만료 뒤 동시에 나가는 호출(E7 · A7 · E4)의 401 과 로그인 오타는 ext 앱 **IP 버킷(인증 안 된 실패 분당 10)**에 든다. 같은 NAT 뒤 여러 직원이면 1분간 로그인까지 429 — 화면은 잠김과 같은 빈 띠.
8. **계정 잠김을 남이 걸 수 있다.** 아이디만 알면 5회 틀려 15분 잠근다(SPEC 기본값 그대로) — 데모 아이디를 공유할 때 주의.
9. **시간대.** 화면 · A4 · A5 기간 · 엑셀 시각은 모두 `hospital_zone`(KST) — 해외 에이전시 PC 시계와 무관하게 「지난 시각」 판정이 KST 기준이다(의도대로). 폼 날짜 고르기는 어제 ~ 2주 뒤만.
10. **A4 낡은 숫자.** 오늘 아닌 날은 KOS 를 안 불러 그날을 아무도 최신화하지 않았으면 낡은 숫자(SPEC 이 받아들임) — e2e 에서 병원 2열과 같은 날 같은 값인지 한 번 대조.
11. **A5 ② 줄 = 병원이 직접 등록한 고객 이름이 에이전시에 보임**(채널이 그 에이전시 채널이면 · SPEC 결정). 병원 운영자가 채널을 잘못 고르면 다른 고객이 에이전시 목록에 뜬다.
12. **되돌리기**(W2): 코드 revert 또는 downgrade 를 에이전시 스레드가 있는 상태에서 하면 링키가 그 스레드를 본다.
13. **스테이징 CSS · lint 미확인**: 이 리뷰는 `frontend` 검사(ESLint · Stylelint · Prettier · CSS 재현)를 돌리지 못했다 — 빌드된 `day.css` 가 소스와 맞는지 PR 전 확인.

## 참고(기존 부채 · 이번 변경 밖)

- A7 · 기존 `/clinics/{id}/staff` 모두 `external_ref` 가 직원 하나에 둘이면 줄이 두 번 나올 수 있다(유일키가 `external_id` 기준 · `ext_catalog.staff` 와 같은 꼴).
- 엑셀 `xml.sax.saxutils.escape` 는 XML 금지 제어문자를 거르지 않는다 — 이름에 제어문자가 들어오면 파일이 깨질 수 있다(드묾).
- `partner()` 는 병원 비활성 401 전에 `ext_authenticated=True` 를 세운다(예전 그대로).
