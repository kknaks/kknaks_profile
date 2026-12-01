# research-1 — 예약 현황 · 예약 상세 · 문진 dev 실사용 피드백 17건 고칠 자리 전수조사

- 작업: `day-reservations-fix2` · researcher · task `task_eb26f86eeb28` · dispatch `ctx_ad71f47eb162` · 2026-11-30
- 피드백 목록 SoT = `orchestration/work/day-reservations-fix2/_RESUME.md` §2 (1 ~ 18 · **12 제외 — 조사하지 않음**)

## 0. 읽은 ref

| 원천 | ref | 비고 |
|---|---|---|
| 코드 CENTURION_DAY | `origin/dev` = **`7ed17b67c8ef513879872d9cdf3dea4acc5513b5`** | `git fetch origin dev` 뒤 · `7ed17b67` 과 같음(조건 「이상」 충족). `git archive origin/dev` 로 스크래치에 풀어 읽음 — canonical 체크아웃은 열지 않음 |
| 스펙 mediness | `origin/main` = **`b24430dd8e33d71bb679c70bec5b34fe22384615`** | 같은 방식(`git archive`) |
| dev DB | `psql service=day-dev` · 스키마 `day_dev` · `default_transaction_read_only=on` | SELECT 만. 개인정보는 옮기지 않음(id 앞 8자리 · 키 · 구조 · 양식 글자만) |
| KOS | **부르지 않음** | 필요한 것은 §「실물 확인 필요」 |

표기: 코드 경로는 모두 `origin/dev:` 기준(앞의 `backend/` 생략 안 함). 스펙 `006` = `products/day/20-spec/spec-006-reservation-board.md`(같은 식으로 000 · 002 · 007 · 008) · 줄 번호는 `b24430dd` 기준.

## 1. 건별 한 줄 요약

| # | 한 줄 | 코디 짐작 판정 |
|---|---|---|
| 1 | 행 단위 = `policies/reservation_layout.py:35` `ROW_MINUTES = 60` 하나 + 그 값을 가정한 **하드코딩 60 이 8곳**(웹 JS · 앱 · 템플릿 옛 조각 · 회색 「정시」 내림 2곳). /agency 는 `row_starts` 를 그대로 불러 자동으로 따라옴 | — |
| 2 | 「새 예약」 카드 자리 = `day.js:3349` `resFreeLane` 이 **5 자리 상한 · 아래 줄(`line`) 없이** 겹친 카드 오른쪽으로 계속 늘리고, 열 폭은 서버 카드만으로 **미리 셈**(`day.js:2446`) — 미리보기 카드를 셈에 안 넣음 | — |
| 3 | ① `kos/client.py:155` 가 KOS 본문에서 `className` 만 뽑음 · `EmrError` 규칙이 「응답 본문 금지」(`emr/base.py:64`) ② 겹침 검사 **없음**(입구 3 + 시간 옮기기 3) ③ 실패 reserve 3건은 `visit` 행이 아예 없음(만들기 전 id) | 코디 사실 맞음 |
| 4 | /q 국가번호 = **자유 글자 칸**(`day.js:9460` placeholder 「+」) · `phoneFormat` 은 이미 붙어 있으나 국가번호가 비거나 모르는 값이면 `default: return d` 로 `-` 없음 | — |
| 5 | ① 메신저 선택지는 dev 에서 `isSubText=false` → 아이디 칸이 안 나옴 ② 쪽 제목 = KOS 양식 `title` 그대로 ③ **모든 선택마다 `draw()` → `shell()` 이 `window.scrollTo(0, 0)`**(`day.js:9062`) ④ `toggle` 에 「없음」 배타 없음 | — |
| 6 | `risk_answers` 가 **평평한 키**(`allergy` …)만 봐서 실제 문진(`answers.answers[]`)에선 **늘 빈 목록**. 제외 글자에 「아니요」만 있고 dev 실제 글자는 **「아니오」** | 코디 짐작 맞음 |
| 7 | 판정 = `queries/reservation_treatments.py:53` 「그날 KST 창」 · 부르는 곳 3(상세 · 상담 대기 · 시술 대기) · [여권 스캔] 숨김 = `policies/reservation_detail.py:119` · 고객 차트 `identity_badge` 도 「오늘」 규칙 따로 | 코디 사실 맞음 |
| 8 | 방문마다 `seq` 순 **직렬 보내기**(`emr/outbox_delivery.py:205`) · [시술 대기]는 큐에 넣기 전 KOS **동기 읽기** 1번 · 자동 완료는 **다음 일정 회차(10초)** 가 따로 쌓음 · 화면은 그 버튼 쓰기 **전부 confirmed** 까지 잠김 | 코디 실측과 dev outbox 시각 일치 |
| 9 | 이전 방문 카드 = 4줄(담당 · 상담 · 시술 원장 **1명** · 받은 시술) · 취소 작업은 쿼리에서 뺌 · 접수 시각 · 수납 · 귀가 사유는 **싣지 않음** | — |
| 10 | 판매 동기화의 「바뀐 고객」 = 구매 변경 ∪ 오늘 작업 `ticketId` 변경 뿐(`services/emr_sale_sync.py:240`) — **귀가 · 작업 취소는 시술권 다시 읽기를 안 부름** | — |
| 11 | 꺼짐 조건 = `day.js:3618 resBookCheck`(이름 · 국적 · 연락처 또는 SNS · 예약일 · 시간) · 이유 표시 없음 · 국가번호 값이 숫자라 **미국 · 캐나다가 같은 `1`** | 코디 사실(국적 「선택」) 맞음 |
| 13 | `day-res-dt__ss2` = 회색 바탕 · 테두리 0(`styles/app.css:6204`) · 쓰는 곳 3 · DS `ui.btn('outline','ss')` 있음 | 코디 사실 맞음(QR 에 disabled 없음) |
| 14 | 지금은 바닥 줄 [시술만 진행] 을 켜야 「오늘」 체크가 풀림(`day.js:4196 resOnlySet`) — 요청은 순서가 거꾸로. 시안은 「제목 줄 오른쪽 체크」뿐 · **표 바로 아래 자리 없음** | — |
| 15 | 시술 목록 회차 = **지금 시술권 상태**로 셈(`policies/reservation_treatments.py:155`) · 작업은 **이번 방문만** 읽음(`queries/reservation_treatments.py:286`) · 취소 작업은 뺌. dev 스냅샷 칸 `ticket_round_*` · `option_title` · `title` 은 채워져 있고 `product_title` 만 빔 | 「다른 방문 작업을 집음」은 **예약 상세 코드에선 확인 안 됨**(아래 15-1) |
| 16 | 회차가 서버에서 **글자 하나 `"n/m"`**(`policies/reservation_treatments.py:106`)로 감 → 숫자만 파랗게 하려면 계약을 쪼개야 함 | — |
| 17 | 이전 방문 「시술」 = `doctors_of.setdefault` **첫 원장 1명** · 시스템 계정 **안 거름**(`queries/reservation_detail.py:172`). 거르는 규칙(`staff.is_system_account`)은 이미 있고 시술 현황 · 예약 표 담당의는 거름 | 코디 사실 맞음 |
| 18 | 웹 토스트 입구 **9곳**이 전부 `append`/`beforeend`(쌓임) · 앱 `ToastBus.show` 는 이미 한 장(갈아 끼움) | — |

---

## 2. 건별

### 1. 예약 현황 시간 행 1시간 → 30분

**지금 동작**
- 행 시작 목록 = `backend/day/policies/reservation_layout.py:127-135` `row_starts` — `ROW_MINUTES`(`:35` = 60)씩 · 이른 예약이면 `ROW_MINUTES` 씩 앞으로(ⓘ). 배치(`seat`) · `rows[].lines` 가 이 grid 위에서 돈다(`policies/reservations.py:343-347`).
- 그 값을 **가정한 60** 이 따로 박혀 있다:

| 자리 | 줄 | 무엇 |
|---|---|---|
| 웹 JS | `backend/day/static/day.js:2101` | 현재 시각 y 대체식 `(min - start) / 60 * --day-res-slot` |
| 웹 JS | `day.js:2256-2261` | `resRows` — rows 없을 때 60분 대체 행 · 줄 띠 높이 `(e - s) / 60 * hour` |
| 웹 JS | `day.js:2371` · `:2428` | `hour = --day-res-slot` · 띠 끝 대체 `s + 60` |
| 웹 CSS | `backend/day/styles/app.css:188` | `--day-res-slot: 140px`(1시간 행 기본 높이 · R46) · `:3336` 시간 칸 높이 |
| 템플릿 | `backend/day/templates/partials/reservations_parts.html:30` · `:112-113` | 옛 조각(rows 없음) `ROW = 60` |
| 서버 회색 | `backend/day/policies/reservations.py:158` · `:191` | 「지금 든 **정시**까지」 회색 `now_min // 60 * 60`(열 회색 · 시간 칸 회색) |
| 앱 | `app/lib/ui/reservation_table.dart:51` | `resHour = resSlot * 2`(1시간 = 30분 칸 70 × 2) |
| 앱 | `reservation_table.dart:193` · `:206` · `:210` · `:232` | `/ 60 * resHour` · 대체 행 `m += 60` |
| 앱 | `app/lib/model/reservation.dart:217` | rows 없을 때 `/ 60 ... * 60` |

- /agency: `backend/day/policies/agency_day.py:37-42` `rows()` 가 `row_starts` 를 **그대로** 부르고(스펙 008 고침 7 L54 「예약 현황과 같은 함수」), 화면 `day.js:7187-7188` 은 서버 rows 를 그대로 그림 → `ROW_MINUTES` 만 바꾸면 따라온다. 줄마다 수 `agency_day.py:59-75 counts` 도 grid 단위.
- 동행 판정은 이미 30분(`reservation_layout.py:36` `COMPANION_SLOT_MINUTES = 30` · R71) — 30분 행이 되면 배치 행과 같아짐.
- 끌기(옮기기) 단위 `day.js:2483 RES_SLOT_MIN = 30` · 빈 칸 누르기 = 그룹 간격(W-a) — 행과 무관.

**닿는 표면 전수**
- `grep -rn -E 'row_starts|gray_spans|ROW_MINUTES|\bROW\b' backend app (tests 제외)` → 위 표 + `policies/reservations.py:32,128,172,321,343,358` · `schemas/reservations.py:172,180` · `presentation/reservations.py:26,34` · `policies/agency_day.py:24,38,41,81`.
- `grep -rn -E '/ ?60|\* ?60' day.js` 중 예약 표 관련 = `:2101 · :2257-2261 · :2428`(나머지 593 · 1913 · 6434 · 7122 · 8889 는 시계 글자 · 예약 표 아님).
- 테스트: `grep -rnE 'ROW_MINUTES|row_starts' backend/tests app/test` = **16줄 / 3파일** — `tests/day/test_reservation_layout.py:65` 가 `(ROW_MINUTES, COMPANION_SLOT_MINUTES) == (60, 30)` 를 단언 · `test_agency_day_rules.py` · `test_agency_day_summary.py`. 그 밖 1시간을 가정하는 테스트(`60` 포함 grep): `tests/day/web/test_reservations_screen.py`(20줄) · `test_reservations_companion_screen.py`(4) · `app/test/ui/reservation_table_test.dart`(18) · `app/test/support/resv_fixtures.dart`(11) · `app/test/ui/reservation_ui_test.dart`(4).

**스펙 영향**
- 006 개정 ⑯ **보충 2 ②**(L63 「시간 행 = 병원 오픈 시각부터 1시간씩 · 30분 행을 바꿈」)를 뒤집음 → 앞 작업 결정 **R41**(`_archive/day/day-reservations-fix/_RESUME.md:51` 「행 = 오픈 시간 기준 1시간」) 뒤집음.
- 006 Functional Rule 15 ⓐ(L745 · 「1시간 행마다」) · ⓗ(기본 높이) · ⓘ(앞으로 늘림 단위) · ⓙ(정각 아닌 오픈) · U-1 세로 축(L190) · 용어 「시간칸」(L387) · 화면이 읽는 칸(L412) · 케이스 매트릭스 L616 · 617 · 626 · 627 · 631 · 632 ~ 635.
- 앞 작업 R45(행 넘는 카드 두 조각 — 30분 행이면 60분 카드가 늘 두 행에 걸침 · 규칙은 그대로 돌지만 조각 수가 늘어남) · **R46**(기본 높이 웹 140 · 앱 70×2) · **R47**(1시간씩 앞으로) · **R48**(정각 아닌 오픈 경계) 이 단위만 바뀜.
- 003 U-25(앱 표 — 006 Rule 15 를 따름) · 008 고침 7(같은 함수 — 문장은 「1시간」 글자가 있으면 같이 고침 · L52 · L54).
- U-3 회색 「지금 든 정시」(006 U-3 · `reservations.py:182` 독스트링) — 30분으로 바꿀지 정할 것.

**정할 것**
- 1-a 30분 행 기본 높이: 웹 `--day-res-slot` 140 → ? · 앱 `resHour` → ? (앞 판은 「30분 한 줄 · 한 줄 높이 70」 — 006 L190 취소선). 기본값 없음.
- 1-b 오픈 전 앞으로 늘리는 단위(R47) · 정각 아닌 오픈(예: 09:15) 행 경계(R48)를 30분으로 따를지.
- 1-c 회색 「지금 든 정시까지」(`reservations.py:158 · 191`)를 「지금 든 30분까지」로 바꿀지.
- 1-d 5장 규칙(R64)은 그대로인지 — 30분 행이면 한 행의 겹침 수가 줄어 아래 줄 접기가 덜 생김(규칙 자체는 바뀌지 않음).

**실물 확인 필요** — 없음(KOS 무관).

---

### 2. 예약 등록 중 「새 예약」 자리 카드가 열 밖으로 넘침

**지금 동작**
- 미리보기 = `backend/day/static/day.js:3368-3404` `resGhostAt` — 자리 `lane = resFreeLane(col, at, until, from, 0)`(`:3393`) · `left = padL + lane * (cardW + gap)`(`:3400`).
- `resFreeLane`(`day.js:3349-3361`) = 겹친 카드 중 가장 큰 `lane` + 1 — **상한 5 없음 · 아래 줄(`line`)로 접지 않음**. 5장이 차 있으면 `lane = 5` → 6번째 자리(열 폭 밖).
- 열 폭 = `day.js:2410-2451` 레이아웃 때 서버 카드의 `lane` 최댓값(`most`)으로 **한 번** 셈(`:2446-2450` 「자리 수 최댓값(최대 5) × 카드 폭 + … + 오른쪽 여백 70」) — 미리보기 카드를 붙인 뒤 다시 세지 않음 → 5장 미만이어도 `most` 보다 한 칸 오른쪽이면 [+] 여백(70)을 넘어 잘림.
- 같은 함수를 **옮기기(끌기) 미리보기**도 씀(`day.js:3544` `resGhostAt(d.sched, slot.group, slot.at, d.card)`).

**닿는 표면 전수**
- `grep -n -E 'resGhost|resFreeLane' day.js` → `:2659 · 2681 · 3349 · 3363-3404 · 3414-3439 · 3472-3473 · 3540-3551`(등록 창 미리보기 · 옮기기 · 창 자리 `resBookPlace :3409` · 스크롤 `resGhostShow :3424`).
- 템플릿 `backend/day/templates/reservations.html:31` `<template data-day-res-ghost>` · CSS `styles/app.css:3670 .day-res-card--ghost`.
- 앱: `grep -rn -E '새 예약|ghost' app/lib` = 0 (앱은 등록 없음).
- 테스트: `tests/architecture/test_screen_copy.py:186`(글자 「새 예약」) · `tests/day/web/test_reservations_screen.py:635` — 자리 셈 테스트 없음(JS).

**스펙 영향** — 007 RB-12(L136) · U-1 「표에 미리보기 카드」(L116) · 006 Rule 15 ⓑ(5 자리 · 6번째부터 아래 줄) · ⓔ(열 폭 = 자리 최댓값 최대 5) · U-10(오른쪽 여백). 결정 뒤집음 없음 — 「미리보기도 Rule 15 ⓑ · ⓔ 를 따른다」 한 줄 추가 정도.

**정할 것**
- 2-a 5장이 다 찬 시각에 미리보기를 「그 행 아래 줄(`line` 1)」로 놓을지(Rule 15 ⓑ 와 같게) — 피드백 기본값 「5장 규칙에 넣음」과 맞는 해석이 이것으로 보이나 결정은 아님.
- 2-b 미리보기가 생길 때 열 폭을 다시 셀지(열이 넓어졌다 좁아짐) vs 오른쪽 여백 안에서만.
- 2-c 옮기기 미리보기(`:3544`)에도 같이 적용할지.

**실물 확인 필요** — 없음.

---

### 3. 예약 등록 — KOS 400 본문 · 겹침 막기 · 실패 outbox 정리

**지금 동작**
- ① 오류 글자 = `backend/day/emr/kos/client.py:155-165` `_error_of` — 본문 JSON 의 `className`(없으면 `code`)만 60자 · 메시지 `"HTTP 400 InvalidRequestException"`. `emr/outbox_persistence.py:166-168` `_error_text` 가 그 글자를 `last_error` 에. **규칙으로 막혀 있음**: `emr/base.py:64-70` `EmrError` 독스트링 「메시지에 키 · 토큰 · **응답 본문**을 넣지 않는다 — HTTP 상태 · 오류 이름만」 · 레포 규약 `docs/development/backend-reliability.md:43` 「로그에는 … 본문을 넣지 않는다」.
- dev(읽기): 11-30 `failed` reserve 3건 `e1dbb436` · `0f5a633d` · `71bff8ad`(14:41:38 · :41 · :45) · `last_error = "HTTP 400 InvalidRequestException"` · attempts 1. 코디 사실과 같음.
- ② 겹침 검사 **없음** — `backend/day/services/reservation_book.py:203-273` 은 고객 · 그룹 · 존 확인 뒤 바로 `ReserveWriteData` → `queue_writes`. 같은 고객 · 겹치는 시간 조회가 없다.
- ③ 만들기 쓰기는 실패면 바로 `failed` + 같은 방문 뒤 쓰기 막힘(`emr/outbox_rules.py:53-59` · 자동 재전송 없음 — D9 · D22). 그 `visit_id` 는 KOS 확인 뒤 생기는 미리 정한 id 라(`reservation_book.py:258`) **dev `visit` 에 3건 모두 없음**(같은 고객의 11-30 방문은 `a1084517` completed · `159a731a` reserved 두 개뿐). 실패 행은 [다시 시도](`routers/reservation_detail.py:362-372` → `services/reservation_writes.py:319-383`)로만 다룸 · **접기 · 지우기 경로는 007 쪽에 없음**(008 스레드에만 `dismiss_failure` — `services/reservation_request_actions.py:455`).

**닿는 표면 전수**
- 예약을 **만드는** 입구 — `grep -rn 'ReserveWriteData(' backend/day` = 2 + ext 직접 호출 1:
  1. 등록 창 `services/reservation_book.py:250`
  2. 예약 요청 스레드 [예약 생성] `services/reservation_request_actions.py:322`(008 — 이미 예약 있어도 **막지 않음** = 008 L127 코디 결정 11-26 Q3 · OQ-Q05)
  3. ext 파트너 예약 `services/ext_delivery.py:325` → `emr/kos/ext_reads.py:323-356` `send_partner_booking`(outbox 거치지 않는 직접 `reserve`)
- 시간을 **옮기는** 입구(같은 고객 겹침이 생길 수 있음) — `grep -rn 'UpdateReservationWriteData(' backend/day` = 3: `services/reservation_writes.py:204`(옮기기) · `:250`(바꾸기) · `services/reservation_request_actions.py:392`(스레드 [예약 수정]).
- 오류 글자 경로 — `_error_of` 하나(`client.py:155`)가 **모든 KOS 호출**(open · internal · outside_tenant) 공통 → 바꾸면 시술 현황 · 문진 · 사진 · ext 쓰기의 `last_error` · 로그 · 토스트 사유도 같이 바뀜. `grep -rnE '_error_of|_error_text|InvalidRequestException' backend/tests` = **18줄 / 9파일**.
- `last_error` 를 읽는 곳: `services/kos_calls.py:98` · `policies/kos_calls.py:26` · `services/ext_delivery.py:77,107,129`(ext 는 다른 테이블 `models/ext.py:46` String(64)) — 화면에 글자를 그대로 내는 곳은 grep 상 없음.
- 실패 outbox 를 읽는 곳 — `grep -rn 'OutboxStatus.FAILED' backend/day` = 16줄(`reservation_writes.py:330,375` 다시 시도 · `reservation_request_reads.py:379` · `reservation_request_actions.py:478` · `board_room_assign.py:173` · `ext_writes.py:121` · `ext_delivery.py:141` · `policies/kos_calls.py:65` · emr 전이 8).

**스펙 영향**
- ① 000 `external_outbox.last_error`(L1086 · L1099 「cc: kos_op.last_error」) · 레포 규약 `backend-reliability.md:43` · `EmrError` 규칙과 부딪힘 — 「본문 전부」가 아니라 「`message` · `errorProperties` 키만」 같은 범위를 정해야 규약과 같이 섬.
- ② 007 U-1 저장(L213) · 경우 표 · W3 — 새 막기 줄 + 오류 코드(이름 제안 필요) · 글자(시안 · 스펙에 없으면 **비움** — 피드백 기본값). 008 Q3/OQ-Q05(「이미 예약 = 막지 않음」)와 **입구 2(스레드)에서 부딪힘** — 그 입구도 막을지 정할 것.
- ③ 007 S-9 · D9 · D22(실패 = 사람이 [다시 시도]) — 「정리」가 무엇인지(접기 경로 추가 vs dev 데이터 손 정리)에 따라 새 경로가 생김.

**정할 것**
- 3-a `last_error` 에 무엇을 남길지 — 본문 전체 / `message` · `errorProperties[].key·reason` 만 / 로그만. 규약(본문 금지)을 이 칸만 예외로 둘지.
- 3-b 겹침 판정: 같은 고객 ∧ 시간 겹침(부분 겹침 포함?) ∧ 열린 예약(취소 · 노쇼 · 귀가 제외?) · **다른 그룹도** 막는지(dev 3건은 같은 그룹). 판정 원천 = DAY 사본(`visit`)만 vs KOS 다시 읽기.
- 3-c 막는 입구 범위: 등록 창만 / + 옮기기 · 바꾸기 / + 스레드(008 Q3 뒤집음) / + ext 파트너.
- 3-d 「실패 outbox 정리」 뜻: (가) 화면에서 실패 reserve 를 접는 경로(007 에 새로) (나) dev 남은 3건 손 정리(코디 · DB 쓰기) (다) 둘 다. 조사로는 가를 수 없음.

**실물 확인 필요**
- 3-R1 dev 3건과 같은 조건(같은 고객 · 같은 시각 · 같은 그룹)의 `reserve` 400 **본문**(`message` · `errorProperties`) — 개인정보가 본문에 실리는지도 같이.
- 3-R2 다른 그룹 · 부분 겹침이면 KOS 가 받는지(받으면 DAY 막기만이 유일한 막기).

---

### 4. 문진 /q — 국가번호 셀렉트 · 휴대폰 자동 `-` · 숫자만

**지금 동작**
- 기본 정보 쪽 휴대폰 줄 = `backend/day/static/day.js:9450-9478` — 국가번호 = **자유 입력 칸**(`input(st.cc …)` · `inputmode numeric` · `placeholder "+"` `:9460`) · 번호 칸 = `phoneFormat(st.cc, st.phone)` 으로 그리고 값은 숫자만(`:9469 st.phone = phoneDigits(v)`) · 상자 `data-day-phone-box="[data-day-phone-dial]"`(`:9453`) 라 전역 입력 리스너(`day.js:2804-2818`)도 붙음.
- `phoneFormat`(`day.js:2752-2772`)은 국가번호 숫자가 `82 · 886 · 81 · 86 · 852 · 1 · 61` 일 때만 묶고 **그 밖(빈 값 포함)은 `default: return d`** → 국가번호가 비면 `-` 가 안 생김. 처음 값 = KOS prefill `obj(p.phone).countryCode`(`:9180`).
- 보낼 때 = `phone: { countryCode: st.cc.trim(), phoneNumber: st.phone.trim() }`(`:9363`) — 번호는 숫자만이지만 **국가번호는 손으로 친 「+82」 가 그대로** 갈 수 있음. 서버 `schemas/public_questionnaire.py:105` `countryCode` 기본 `""` · 빈 값 허용(OQ-D51).
- dev 표본: `questionnaire_history` 6건 중 `answers.phone.countryCode` 빈 값 **2건**(`1da104eb` read · `1e263291` web_submit).
- 등록 창 목록(SoT 후보) = `backend/day/policies/reservation_detail.py:20-43` `NATIONS`(10) · `DIALS`(10) → `services/reservation_detail.py:318-319` 로 등록 창에.

**닿는 표면 전수**
- `grep -rn -E '\bDIALS\b|\bNATIONS\b' backend app` = 9줄 — 예약 상세 `policies/reservation_detail.py:20,32,150` · `services/reservation_detail.py:318,319` · **/agency 따로 목록** `routers/agency.py:33-42`(국적 8 = KR · TW · JP · CN · HK · US · AU · CA / 국가번호 7 = 886 · 81 · 86 · 852 · 1(US 만) · 61 · 82 — 순서도 다름 · AR · CO 없음). 목록이 둘.
- `grep -n phoneFormat day.js` = 5줄(`:2752` 정의 · `:2787` 전역 · `:7289` /agency · `:9452,9468` /q).
- `countryCode` 쓰는 곳: `schemas/public_questionnaire.py:34,105,120` · `day.js:9180,9363` · `emr/kos/writes.py:332`(고객 만들기 기본 「82」) · `schemas/ext_reservation_request.py:149`(ext dial 1 ~ 4자리 숫자). 테스트 `grep -rn countryCode backend/tests app/test` = **9줄 / 7파일**.
- /q 화면 데이터 = `GET /api/public/questionnaire`(`templates/questionnaire.html:7` `data-day-q-api`) — 지금 응답에 국가번호 목록이 없음(목록을 내려면 그 응답 · `schemas/public_questionnaire.py` 계약이 늘어남).

**스펙 영향** — 007 고침 6 「고객 문진 웹」(§3) · 고침 9 §3(연락처 공용 phoneFormat — `day.js:9452` 주석) · **OQ-D51**(L965 「고객 웹 휴대폰 국가번호 빈 값」 — 피드백이 같이 닫음) · OQ-D50(L964 · 500 이중 제출 — 원인 후보가 OQ-D51 이라 같이 닿음) · 000 `questionnaire_history.answers` 꼴(바뀌지 않음).

**정할 것**
- 4-a 목록 SoT: 예약 상세 `DIALS`(10) 하나로 /q 에 내릴지(/agency 의 8개 목록 `routers/agency.py:33` 은 그대로 둘지 같이 합칠지).
- 4-b 셀렉트 처음 값: KOS prefill 국가번호 → 없으면 ? (빈 값 허용 vs 대한민국 82 vs 문진 언어로 추정 — 추정은 「실제 필드만」 원칙과 부딪힐 수 있음).
- 4-c 번호가 있는데 국가번호가 비면: 화면 필수 / 서버 400 / 둘 다(OQ-D51 후보 e2e-2 ⓒ). 글자가 필요하면 시안 · 스펙에 없으므로 비움.
- 4-d 목록에 없는 KOS prefill 국가번호(예: `65`)가 오면 셀렉트에 어떻게 둘지.

**실물 확인 필요**
- 4-R1 KOS `submit-visitor-questionnaire` 가 `countryCode` 「+82」(기호 포함) · 빈 값을 받는지 — OQ-D51/D50 의 500 원인 확정.

---

### 5. 문진 /q — SNS 아이디 칸 · 쪽 제목 `>>` · 위로 튐 · 「없음」 배타

**지금 동작**
- ① 선택지 아래 글 칸은 `a.isSubText && on` 일 때만(`day.js:9344-9350`). dev `web_submit` 행의 「사용 중인 메신저」(질문 id `7`) 선택지 「왓츠앱」 · 「없음」은 **`isSubText=false`** → 아이디 칸이 나올 길이 없음. 보낼 때 `subText` 도 `isSubText` 일 때만(`day.js:9238`).
- ② 쪽 제목 = `frame(label({ raw: pg.raw }, str(pg.raw.title)) …)`(`day.js:9528`) — KOS 양식 쪽 `title`(번역 `translsMap` 있으면 그것) 그대로. `>>` 가 든 실제 글자는 DB 에 없음(양식은 KOS 에서 그때 읽음 · `questionnaire_history` 에는 답만) → **확인 안 됨**(실물).
- ③ 선택 → `toggle` → `draw()`(`day.js:9340-9342`) → `frame` → `shell()`(`:9318`) → `root.replaceChildren(box); window.scrollTo(0, 0);`(`:9058-9063`). **선택할 때마다 맨 위로** — 코디 증상과 같은 원인. 글 칸 입력은 `syncNext` 만 해서(`:9273-9276`) 안 튐.
- ④ `toggle`(`day.js:9198-9207`) = 단일이면 하나 · 복수면 넣고 빼기만 — 배타 규칙 없음. 단일/복수 판정 = 선택지 전부 `inputType` 이 `…SELECT_BOX` 면 단일(`:9156-9158`).
- dev: 「없음」 선택지가 있는 질문 = `7`(메신저) · `17`(신체 내 금속장치) 관찰(모두 `CHECK_BOX`). 다른 복수 질문(11 · 12 · 13 · 14)의 「없음」 유무는 표본에 안 잡힘(양식 전체가 DB 에 없음 → 실물).

**닿는 표면 전수**
- /q 코드는 `day.js:9013-9600` 한 덩어리(`grep -n 'day-q' day.js`) · 템플릿 `templates/questionnaire.html`(13줄 · 틀만) · 서버 `services/questionnaire_public.py` · `schemas/public_questionnaire.py`(제출 계약). 앱에는 /q 없음(QR 만 — `app/lib/ui/qr_screen.dart`).
- 테스트: `tests/day/board/test_public_questionnaire.py`(서버 계약 · 양식 fixture `:37` 「없음」 · `:115` 쪽 제목 「건강」) · JS 동작 테스트 없음.

**스펙 영향** — 007 고침 6 「고객 문진 웹」 · D46 ①(INPUT_BOX 판정 — `memo` 유무) · 「양식 · 약관 글자 = KOS 응답 그대로」(`questionnaire.html:5` 주석 · 고침 6). ②는 「그대로」 규칙에 「`>>` 앞만」 예외를 더함. ④는 새 규칙.

**정할 것**
- 5-a 아이디 칸을 띄울 선택지 판정: 질문 id(`7`) / 질문 제목(「사용 중인 메신저」) / 선택지 글자 목록(왓츠앱 · 카카오톡 …) 중 무엇으로. 「없음」 고르면 안 띄움.
- 5-b 받은 아이디를 어디에: KOS 답 `subText`(그 선택지가 `isSubText=false` 라 KOS 가 받는지 실물) / DAY 만 / 고객 SNS(`customer.sns_account_id` — 고객 한 명에 SNS 칸이 하나라 여러 메신저면 안 맞음).
- 5-c `>>` 자르기를 쪽 제목만 / 질문 제목 · 선택지에도 / 번역 글자에도.
- 5-d 「없음」 판정: 선택지 `title` 이 정확히 「없음」(한국어 원문 · `day.js:9146` `title` 은 번역 전 원문) / 번역 글자 포함 / KOS 선택지 id. 「아니오」(단일 SELECT_BOX)는 단일이라 해당 없음.
- 5-e 「없음」을 고른 상태에서 다른 것을 누르면: 「없음」을 풀고 새것을 켬 / 새것을 막음(반대 방향도).

**실물 확인 필요**
- 5-R1 KOS 데모 양식(`get-visitor-questionnaire` 응답)의 쪽 · 질문 제목에 `>>` 가 들어간 실제 글자와 번역 칸.
- 5-R2 `isSubText=false` 선택지에 `subText` 를 실어 제출하면 KOS 가 저장하는지 / 400 인지.
- 5-R3 복수 선택 질문 중 「없음」 선택지가 있는 질문 전체 목록.

---

### 6. 예약 상세 건강정보 = 고객탭 「주의/불만」과 같은 함수 · 같은 뱃지

**지금 동작(두 갈래가 따로 돈다)**
- 고객탭 「주의/불만」 = `backend/day/services/customer_chart_context.py:16-28 RISK_LABELS` · `:96-111 risk_answers(answers)` — `answers.get("allergy")` 같은 **평평한 키**만 봄. 넘기는 값 = `services/customers.py:176` `details.survey.answers` = `questionnaire_history.answers` **최상위 객체**. dev 6건 모두 최상위 키 = `name, phone, gender, address, answers, agreements, dateOfBirth, addressDetail` → `allergy` 등 키가 없어 **늘 빈 목록**. 코디 짐작 맞음.
  - 제외 글자 집합(`:102-110`) = `"", no, false, none, 아니요, 없음, 해당 없음` — dev 실제 단일 답 글자는 **「아니오」**(질문 16 · 18) · 「없음」(7 · 17). 「아니오」 ≠ 「아니요」라 지금 함수를 고쳐 쓰면 「아니오」가 걸러지지 않음.
  - 뱃지 = `templates/partials/customer_chart.html:46-47` `<h2>주의/불만</h2>` + `ui.badge('warning','sm')` `{{ label }} · {{ value }}` · 같은 값 목록이 `customer_info.html:50`(`cc-info-risks`)에도.
- 예약 상세 건강정보 = `services/questionnaire_reads.py:81` → `policies/questionnaire.py:97-121 health_lines` — `answers.answers[]` 를 질문(`parentQuestionId` → 없으면 제목)마다 한 줄 `{question, answer}` · **모든 질문**(이메일 · 메신저 · 방문 유형 · 원하는 시술 · 예산 · 언어 · 통역 포함) · 「아니오/없음」도 그대로. 그림 = `templates/partials/reservations_display.html:113-120`(`{{ h.question }} {{ h.answer }}`) · 앱 = `app/lib/model/reservation.dart:507-516` → `app/lib/ui/reservation_detail.dart:335 · 355`.
- 「국적/통역」 줄 = `templates/partials/reservations_detail.html:109` 외국인이면 **늘 「{국적} / 통역필요」**(문진 답 안 봄) · 앱 `reservation_detail.dart:352`. 「연락처」 줄 = `rules.contact(…)` 휴대폰 → SNS(`services/reservation_detail.py:201-206`) — 문진 이메일 · 메신저 안 봄.

**dev `questionnaire_history.answers` 구조(표본 6건 · 값 본문 안 옮김)**

| 항목 | 관찰 |
|---|---|
| 최상위 | `name · phone{countryCode, phoneNumber} · gender · address · addressDetail · dateOfBirth · agreements[] · answers[]` (6/6) |
| `answers[]` 원소 — `web_submit` | `answerId · id · title · inputType · inputText · isSubText · subText · parentQuestionId · parentQuestionTitle · translsMap` |
| `answers[]` 원소 — `read`(KOS 에서 읽음) | `id · title · inputText · parentQuestionId · parentQuestionTitle` (`inputType` · `isSubText` · `translsMap` 없음 — D46 ①) |
| 질문 id | 숫자 글자 `"6"` ~ `"20"` — 표본 5건(서로 다른 고객 · 두 출처)에서 **id ↔ 제목 대응이 같음** |
| `parentQuestionTitle` | 한국어 원문(웹 제출도 `day.js:9235` `parentQuestionTitle: q.title` = 번역 전 원문) |
| 단일 답 글자 | 「예」 · 「아니오」(SELECT_BOX) · 복수 「없음」(CHECK_BOX) |

질문 id ↔ 제목(KOS 데모 지점 양식 글자 · 개인정보 아님): 6 이메일 · 7 사용 중인 메신저 (복수 선택 가능) · 8 방문 유형 · 9 원하시는 시술 (복수 선택 가능) · 10 대략적인 시술 예산 · **11 과거 시술력 (복수 선택 가능) · 12 질환 · 13 복용 약물 · 14 알레르기 · 15 임신 / 수유 중이신가요? · 16 켈로이드 체질이신가요? · 17 신체 내 금속장치 · 18 지혈 장애가 있으신가요?** · 19 사용 가능한 언어 · 20 상담 시 통역이 필요하신가요? — 피드백의 건강 항목 8개 = 11 ~ 18 과 제목이 맞음.

**닿는 표면 전수**
- `grep -rn -E 'risk_answers|RISK_LABELS' backend app` = **4줄**(정의 3 · 부름 1 `services/customers.py:176`) · `grep -rn -E '\brisks\b' templates` = `customer_info.html:50` · `customer_chart.html:47`.
- `grep -rn -E 'health_lines|questionnaire_reads\.' backend/day` = `services/questionnaire_reads.py:17,81` · `services/reservation_detail.py:171,182,192` · `services/emr_questionnaire_sync.py:7`(주석). 계약 `schemas/reservation_detail.py:182,234,263`(`HealthLine{question, answer}`).
- ext: `schemas/ext_visit.py:163-170` 「`items` = 직원 상세 `health.items` 와 같은 모양 · `needCount` = 직원 상세와 같은 규칙」인데 `services/ext_detail.py:156` 은 **늘 `state="none" · items=[]`** — 지금은 연결 안 됨(이번에 같이 할지 정할 것).
- 테스트: `risk_answers|RISK_LABELS|risks` = **0줄**(고객탭 함수 테스트 없음) · `health_lines|"health"` = 7줄 / 5파일.

**스펙 영향** — 007 U-3 건강정보(L234 「질문마다 한 줄 「{질문} {답}」」 · 「질문 글자 = 저장된 KOS 양식 글자 그대로」) · 줄 목록(L232 국적/통역 = 「외국인 = `{국적} / 통역필요`」 — 2026-11-26 spec-sync-2 를 뒤집음) · 연락처(L232 휴대폰 → SNS) · OQ-D32(한국어로 볼지) · OQ-D33(줄 모양) · **OQ-D52**(L966 옛 건강정보 — 기본값 「보임」 = 지금 동작 `questionnaire_reads.py:66`) · 고객 차트 쪽 스펙(「주의/불만」 정의 위치는 이번 조사에서 찾지 못함 — **확인 안 됨**) · 003 앱 상세(U-26 같은 글자).

**정할 것**
- 6-a 건강 항목 가르는 기준: 질문 id(`11`~`18`) / 질문 제목 / 둘 다. 근거: dev 에선 id 가 5건 모두 안정적이나 **데모 지점 양식 하나만 봤음** — 병원마다 양식 · id 가 다를 수 있음(실물 6-R1). 제목은 한국어 원문으로 저장되어(`day.js:9235`) 언어와 무관하게 같음.
- 6-b 「아니오/없음」 빼기 글자 목록(「아니오」 · 「아니요」 · 「없음」 · 「해당 없음」 …)과 복수 질문에서 「없음」만 고른 경우 = 줄 자체를 뺌(제안 해석) — 확인 필요.
- 6-c 「같은 뱃지」 글자 꼴: 지금 고객탭 = `{label} · {value}` 경고 뱃지. 예약 상세 건강정보 칸을 뱃지 목록으로 바꾸는지 · `label` = 질문 제목 그대로인지 짧은 이름(`RISK_LABELS` 식)인지.
- 6-d 연락처 줄에 이메일 · 메신저를 붙이는 꼴(KOS 고객 연락처 뒤에 덧붙임 / 비어 있을 때만) · 국적/통역 줄에 「사용 가능한 언어」 · 「통역 필요」 답을 붙이는 꼴 — **문구가 시안 · 스펙에 없음**(지어 넣지 않음 → 사용자). 「통역필요」 고정 글자를 문진 답으로 바꿀지.
- 6-e 고객탭 함수가 같은 원천(`answers.answers[]`)을 읽게 바꿀 때 「마지막 문진 1건」 기준이 고객탭(`queries/customers.py:448`)과 상세(`questionnaire_reads.last_of`)에서 같은지 — 코드상 둘 다 고객 단위 마지막 행(007 L236 「같은 원천」)이라 맞음, 결정 불필요로 보이나 확인.
- 6-f ext `health`(`ext_detail.py:156`)를 이번에 같은 함수로 채울지(이번 범위 밖으로 둘지).

**실물 확인 필요**
- 6-R1 다른 병원(또는 데모 지점의 다른 양식)에서 질문 id 체계가 같은지 — id 기준으로 갈 때만 필요.

---

### 7. 신분확인 = 고객 단위 · 미확인 외국인은 재진도 [여권 스캔]

**지금 동작**
- 판정 = `backend/day/queries/reservation_treatments.py:53-68` `identity_confirmed(customer_id, start, end)` — **그 방문 날짜 KST 창** 안 마지막 `identity_check.status == confirmed`(OQ-D20 · 007 L231 OQ-D27).
- [여권 스캔] 보임 = `policies/reservation_detail.py:116-120` `scan = can_detail ∧ today_open ∧ is_domestic is False ∧ not revisit_within_year ∧ not identity_confirmed`. `revisit_within_year` = `services/reservation_detail.py:163-166`(재진 ∧ 이전 방문 중 365일 안) — 재진 외국인은 **영원히 숨김**. 그런데 [상담 대기]/[시술 대기] 는 `reservation_care_writes.py:340` · `:447` 에서 같은 판정이 false 면 400 `reception_missing(identity)` → 재진 외국인은 막다른 길. 코디 사실 맞음.
- 참고: 시안 `20261124_예약현황_시연.html:2132` `recvMissOf` 는 「1년 안 재진 = 신분 확인 생략」으로 **빠진 칸에서도 뺐음** — 구현은 버튼만 숨기고 빠진 칸 검사는 남겨 둔 상태(앞 결정 D55 는 「보이는 조건 = 시안」만 가져옴).
- 쓰는 곳 = 내국인 체크 `services/reservation_care_writes.py:177-200`(체크 해제도 `unconfirmed` 행을 남김) · 앱 여권 스캔 저장 `services/passport_scan.py:390`(`confirmed` · `app_scan`/`app_manual`).
- 고객 차트는 **다른 규칙**: `services/customer_chart_context.py:55-75 identity_badge` — 오늘 확인 = 「confirmed」 · 오늘 초진 방문이 있으면 「required」 · 그 밖은 언제든 확인한 적 있으면 「confirmed」(반쯤 고객 단위) · 그림 `customer_chart.html:23-24` · `customer_info.html:22-25`.
- dev `identity_check`: 8행 / 고객 5명 — `confirmed·app_scan` 1 · `confirmed·manual` 5 · `unconfirmed·manual` 2.

**닿는 표면 전수**
- `grep -rn -E 'identity_confirmed|IdentityCheck\b|identity_check\b|identity_badge|identityConfirmed' backend/day app/lib` = 36줄:
  - 판정 1: `queries/reservation_treatments.py:53`
  - 부르는 곳 3: `services/reservation_detail_care.py:109`(상세 — 웹 · 앱 JSON 공통) · `reservation_care_writes.py:340`(상담 대기) · `:447`(시술 대기)
  - 버튼: `policies/reservation_detail.py:95,120` ← `services/reservation_detail.py:180,183` · 템플릿 `reservations_display.html:38`(`ed.scan`) · 상세 줄 `reservations_detail.html:110-119`(내국인 체크 · 「O」 · 「미확인」) · 앱 `app/lib/model/reservation.dart:464`(`passport_scan` 버튼 값) · `:474,490,523` · `app/lib/ui/reservation_detail.dart:319-322`
  - 쓰기 2: `reservation_care_writes.py:189` · `passport_scan.py:390`
  - 고객 차트: `customer_chart_context.py:55` · `services/customers.py:168` · `queries/customers.py:98,443-445` · `customer_chart.html:23-24` · `customer_info.html:22-25`
  - 웹 빠진 칸: `day.js:4168-4173` `resMissing`(DOM 의 체크 칸 / `[data-day-res-id-ok]`)
- `grep -rn revisit_within_year` = 정의 · 부름 3줄(`policies/reservation_detail.py:92,119` · `services/reservation_detail.py:180`) + 계산 `:163`.
- 테스트: `identity_confirmed|identity_badge|IdentityCheck` = 10줄 / 4파일 · `revisit_within_year` = 3줄 / 2파일.

**스펙 영향** — 007 U-3 L231(「신분 미확인 = 그 고객 · **그 방문 날짜(KST)** 마지막 `identity_check`」 · OQ-D27) · L231 「1년 안 재진 아님」 조건(D55 · 시안 `kept`) · L233 신분확인 줄(외국인 = 그 방문 날짜) · L340 [상담 대기] 빠진 칸 · 000 `identity_check` 정의 · 결정 D20 · D24(내국인 체크 = 오늘 ∧ 예약 · 접수 · DAY 기록) · OQ-D20(쿼리 독스트링).

**정할 것**
- 7-a 「내국인 체크 그대로」의 범위: (가) 체크 칸 · 보이는 조건만 그대로, 판정은 고객 단위로 같이 바뀜(한 번 체크면 다음 방문도 O) (나) 내국인은 지금처럼 그날 창 · 외국인만 고객 단위. 판정 함수가 하나라 갈라야 함.
- 7-b 고객 단위 「마지막 행」 규칙: 내국인 체크 해제가 `unconfirmed` 행을 남기므로(`:191`) 고객 단위면 해제 = 영구 해제. 「한 번이라도 confirmed」 vs 「마지막 행」.
- 7-c 고객 차트 `identity_badge`(「오늘 초진이면 확인 필요」)도 같은 판정으로 맞출지.
- 7-d [여권 스캔] 은 보이게 하되 「1년 안 재진 = 신분확인 생략」(시안 `recvMissOf`)은 안 가져오는 것이 맞는지(피드백 「미확인 외국인은 재진이어도 [여권 스캔]」 = 생략 없음으로 읽힘).

**실물 확인 필요** — 없음(DAY 전용 기록).

---

### 8. 단계 넘김(접수 · 상담 대기 · 시술 대기 · 귀가) 느림

**지금 동작 — 체인**
- 버튼 하나 = `event` 하나 + 쓰기 큐 행 여럿(`reservation_care_writes.py:92-121 _plan_all`). 뒤 쓰기는 앞 2xx 결과(새 작업 sequence)가 필요해서 `then` 으로 묶임:
  - [상담 대기] `reservation_care_writes.py:345-356` — W8 「방 배정」 만들기(`_room_assign` `:283`) → then( W10 단계 `CONSULTATION_WAITING` · W7 상담 기록 )
  - [시술 대기] `:457-501` — **큐 넣기 전 KOS 동기 읽기** `adapter.procedure_task_bodies(...)`(`:463` · 시술권 원문) → W8 방 배정 → then( W13 시술권 작업들(then( 오더 메모 · `PROCEDURE_WAITING` )) )
  - [귀가] `:568-626` — 작업 취소(`CancelRoomTasksWriteData`) → 단계 `completed`
- 보내기 = `emr/outbox_delivery.py:166-213 send_pending` — **방문마다 `seq` 순 하나씩**, 앞 쓰기가 안 보내지면 `break`(`:205-213`). `_send_one`(`:216-321`)이 POST 를 기다린 뒤 다음.
- 「방 배정」 만들기 2xx 뒤 = `services/emr_sync.py:380-404` 연쇄 → `_chain_room_assign`(`:460-530`): KOS 상세 다시 읽기(최대 `CHAIN_DETAIL_TRIES=3` × `0.5s` `:113-116`) → 새 sequence 로 follow 쓰기 만들고 같은 회차에 `send_pending(visit_id)` → 다시 상세로 확인.
- 확인 = `services/reservation_confirm.py:1-15` 보낸 즉시 `get-schedule-detail` 1초 간격(`common/config.py:161` · 상한 `:162` 6초) — 그 버튼 쓰기 **모두 confirmed** 면 SSE `write_confirmed`.
- 화면 = 웹 `day.js:2476-2478` 누른 버튼 잠금(`resWaits`) → `write_confirmed`(같은 writeId) 받고 풀고 다시 그림 · `kos_failed` 면 풂(`:2849-2857`). 앱은 단계 쓰기 없음(`app/lib/data/reservation_api.dart` 쓰기 = 띄우기 · 여권 · 기기 이름뿐).
- 「방 배정」 자동 완료 = **단계 버튼 체인 밖**: 일정 동기화 회차(`emr_sync.py:308` `board_room_assign.complete_isolated` · 규칙 41)가 시술 대기 이후 방문을 보고 쌓음 → 다음 보내기 회차 → 다음 일정 회차가 확인. 주기 `common/config.py:124` 일정 10초 · `:126` 보내기 10초.

**dev outbox 시각(11-30 · KST · `created_at` = 쌓인 때 · `updated_at` = confirmed 된 때)**

| 단계 | 방문 | seq · 쓰기 | 쌓임 | confirmed |
|---|---|---|---|---|
| 시술 대기 | `a1084517` | event `reservation.procedure_waiting` | 14:55:37.694 | |
| | | 3 add-flow-tasks(방 배정) | 37.694 | 38.686 |
| | | 4 change-tasks-room | 38.684 | 39.059 |
| | | 5 add-flow-tasks(시술권) | 38.684 | 40.441 |
| | | 6 change-tasks-room | 40.441 | 41.431 |
| | | 7 change-flow-step | 40.441 | **42.449**(누른 뒤 ≈ 4.8초) |
| 자동 완료 | | 8 change-tasks-assignees · 9 change-tasks-complete(event `room_assign.auto_complete`) | **47.106**(+4.7초 = 다음 일정 회차) | **14:56:07.144**(+20초) |
| 귀가 | `a1084517` | 10 cancel-flow-tasks · 11 change-flow-step | 14:57:38.368 | 11 → 40.137 · 10 → **47.124**(+8.8초) |
| 접수 | `c721a778` | 3 recept | 15:12:01.141 | 02.642 |
| 상담 대기 | `c721a778` | 4 add-flow-tasks | 15:12:07.334 | 08.289 |
| | | 5 change-tasks-room | 08.289 | 08.871 |
| | | 6 change-flow-step · 7 create-consultation | 08.289 | **10.331**(≈ 3.0초) |
| 귀가 | `d32f8d06` | 11 cancel-flow-tasks · 12 change-flow-step | 15:22:21.667 | 12 → 23.507 · 11 → 27.132(+5.5초) |
| 귀가(작업 취소 없음) | `1ca4a18b` · `8421b611` · `86d097c2` · `6d5ba163` | change-flow-step 1건 | — | 0.4 ~ 1.6초 |

코디 실측(시술 대기 ≈ 5초 · 자동 완료 ≈ 30초 · 상담 대기 ≈ 3초)과 같은 흐름. 귀가는 **작업 취소의 confirmed 가 늦어** `write_confirmed` 가 그만큼 늦음(작업 취소 확인이 즉시 다시 읽기에서 안 맞고 다음 일정 회차에서 맞는 것으로 보임 — **확인 안 됨**, 로그 대조 필요).

**닿는 표면 전수**
- 단계 버튼: `grep -rn -E 'procedure_waiting|consultation_waiting' backend/day/services backend/day/routers`(라우터 `routers/reservation_detail.py` 단계 경로 · 서비스 `reservation_care_writes.py`) · 테스트 `procedure_waiting|consultation_waiting` = **34줄 / 12파일**.
- 보내기 · 연쇄는 **시술 현황(002)과 공용**: `send_pending` 은 병원 큐 전체 · `_chain_room_assign` 은 시술 현황 「방 배정」 연쇄가 원형(`reservation_confirm.py:9-10`) → ① 동시 보내기는 시술 현황 쓰기 순서에도 닿음.
- 자동 완료: `services/board_room_assign.py:273 · 451` · `emr_sync.py:308` · `emr/outbox_delivery.py:249`(시스템 토큰) · 판 `queries/board.py:57,205`.
- 화면: 웹 `day.js:2476-2500 · 2834-2860` · 상세 템플릿 `data-day-res-lock`(여러 버튼) · `data-day-res-wait`(`reservations_detail.html:69`).

**스펙 영향** — 007 D53(보낸 즉시 다시 읽기 · L48) · D52(결과 전 잠김) · W8 ~ W15 순서 묶음 · S-x 실패 시나리오(L434) · 002 「KOS 쓰기」 · 규칙 22(`kos_failed`) · 규칙 28(방 배정 연쇄) · **규칙 41(자동 완료 · L1039 · L579 「다음 10초 동기화가 … 완료를 KOS 에 쓴다」)** — ③은 규칙 41 의 「다음 동기화」를 「체인에 바로」로 바꿈 · ②는 D52(결과 전 잠김)를 뒤집음(먼저 넘김 · 실패면 되돌림).

**정할 것**
- 8-a ① 동시로 보낼 묶음: 어떤 쓰기가 앞 결과(sequence)를 안 기다려도 되는지 목록 — 코드상 확실히 기다려야 하는 것 = 「방 배정」 만들기 → 그 작업 방 옮기기(새 sequence) · 시술권 작업 만들기 → 그 작업 방 옮기기. 단계 값 · 상담 기록 · 오더 메모가 독립인지는 KOS 순서 규칙 문제(실물 8-R1).
- 8-b ② 먼저 넘김의 「되돌림」 꼴: 실패 때 화면만 원래 단계로(토스트 + 다시 시도 — 지금 실패 흐름) vs DAY 사본도 되돌림. 「먼저 넘김」을 DAY 사본에 쓸지(지금은 KOS 확인 뒤에만 사본이 바뀜 — 000 원장 원칙 「KOS 먼저」와 부딪힘).
- 8-c ③ 자동 완료를 [시술 대기] 체인 끝(단계 `PROCEDURE_WAITING` confirmed 직후)에 붙일지 · 일정 회차의 `complete_isolated` 는 그대로 둘지(KOS 에서 시술 대기가 된 방문 몫).
- 8-d 귀가의 「작업 취소 확인 지연」도 이번 범위인지.

**실물 확인 필요**
- 8-R1 같은 일정에 `add-flow-tasks` · `change-flow-step` · `create-consultation` · `change-order-memo` 를 **동시에** 보내도 KOS 가 받는지 · 순서가 바뀌면 거절하는지(예: 시술 대기 단계가 작업보다 먼저 가면).
- 8-R2 `change-tasks-complete`(방 배정 완료)를 `PROCEDURE_WAITING` 2xx 직후(사본 반영 전) 보내도 되는지 · 시스템 토큰 그대로인지.
- 8-R3 `cancel-flow-tasks` 2xx 뒤 `get-schedule-detail` 에 취소가 바로 보이는지(귀가 지연 원인).

---

### 9. 이전 방문 카드 — 접수 시각 · 상담 · 시술 · 받은 시술 · 미진행 · 수납 · 귀가 사유

**지금 동작**
- 쿼리 = `backend/day/queries/reservation_detail.py:119-204 previous_visits` — 같은 고객 · 이번 시작보다 앞 · 취소 · 노쇼 뺌 · 최근 10건(`:32 PREVIOUS_LIMIT`). 싣는 값 = 담당자 · 상담사(상담 기록 첫 줄 → 상담 정보) · 상담 원장 · 시술 원장(**첫 1명** `:173`) · 받은 시술(작업 제목 · `is_room_assign` 뺌 · **`CANCELED` 뺌** `:154`).
- 조립 = `services/reservation_detail.py:229-238`(`date` · `assignee` · `counselor` · `consult_doctor` · `procedure_doctor` · `treatments`) · 웹 `templates/partials/reservations_detail.html:80-90`(4줄) · 앱 `app/lib/model/reservation.dart:382-398` · `app/lib/ui/reservation_detail.dart:517-541`.
- 있는데 안 싣는 칸: `visit.reception_at`(`models/visit.py:103`) · `visit.discharge_reason`(`:121`) · 방문 수납 = `policies/reservation_treatments.py:189 payment` + `queries/reservation_treatments.py:299 payment_rows`(이번 방문만 부르는 함수 — 이전 방문 10건에 쓰면 방문당 조회).

**닿는 표면 전수**
- `grep -rn 'previous_visits(' backend/day` = 정의 1 · 부름 1(`services/reservation_detail.py:160`). 계약 `schemas/reservation_detail.py`(이전 방문 칸) · 앱 모델 · 화면 위 줄.
- ext 이전 방문은 **다른 쿼리** `services/ext_detail.py:202-300 _previous`(`ExtPrevVisit` · `ExtPrevProcedure`) — 이번 피드백이 닿는지 정할 것.
- 테스트: `previous_visits|procedure_doctor` = 7줄 / 4파일.

**스펙 영향** — 007 U-6(L277-281 「펼친 몸 4줄」 · 「받은 시술 = 살아 있는 작업(취소 뺌)」 · 「원천이 비면 빈칸(문구 짓지 않음)」) · RD-12(L148) · D46 — 줄 추가 · 「취소 뺌」 뒤집음 · 17 과 같은 줄(「시술」).

**정할 것**
- 9-a 접수 시각 글자 꼴(`HH:MM` · 「접수」 붙임?) — 시안 · 스펙에 없음 → 사용자.
- 9-b 「미진행」 배지 글자 · 흐림 정도 — 지금 다른 곳 글자 「시술 미진행」(`customer_chart_context.py:116` `task_state`)이 있어 그것을 쓸지.
- 9-c 「수납」 줄 값: 그 방문 실입금(`payment` 의 수납 — DAY 금액 정의 「수납 = 그날 실입금 · 선불카드 · 시술권 차감 제외」) / 결제총액 / 「시술권」 표시(고객 차트 `visit_payment_value` 처럼). 0원이면 줄 숨김?
- 9-d 「상담만 / 시술만 하려다 귀가 / 결제만」을 카드로 가르는 방법 — 줄 유무로만 보이는지 · 따로 머리 배지가 있는지(문구 없음).
- 9-e ext 이전 방문(`ext_detail._previous`)도 맞출지.

**실물 확인 필요** — 없음(DAY 사본).

---

### 10. 귀가 · 작업 취소가 KOS 에서 확인되면 그 고객 시술권 바로 다시 읽기

**지금 동작**
- 판매 동기화(`services/emr_sale_sync.py` · 002 개정 ㉔)는 일정 회차 뒤 돈다. 시술권을 다시 받을 고객 = `_apply_purchases`(`:223-245`)의 `changed = result.changed_customers(구매 변경) | ticket_changed_customers(...)` → Redis 집합(`_queue_customers :200` · `pending_key :173`) → `_customer_pass`(`:248`)가 시술권 · 카드 다시 받음.
- `ticket_changed_customers`(`emr/sync_schedule_sales.py:132-160`) = 「**오늘 작업의 `ticketConfiguration.ticketId` 가 DAY `visit_task.ticket_id` 와 다른** 고객」만. 귀가 · 작업 취소는 작업의 `ticketId` 를 안 바꾸므로 **안 걸림** → KOS 에서 회차가 돌아와도 DAY `ticket.status` 는 다음 구매 변경 · 백필까지 낡음.
- 오늘 밖 고객 변경은 받지 않음(`emr_sale_sync.py:9-10` 주석 · 사용자 2026-11-19).
- dev: 테스트 고객 `11c1f6ab` 의 17:00 방문 `d32f8d06` 작업 4건 `canceled` 이 쓴 시술권(`1e1cb6f7` · `1b6a786f` · `203e80d3` · `2e58df27`)을 17:30 방문 `1ca4a18b` 가 **같은 id 로 다시 씀**(done) · 그 시술권 `ticket.status = used`.

**닿는 표면 전수**
- `grep -rn -E 'ticket_changed_customers|unresolved_tickets|_queue_customers' backend/day` = `emr_sale_sync.py:49,50,200,240,244,310` · `sync_schedule_sales.py:132,163`. 테스트 `ticket_changed_customers` = 3줄 / 1파일.
- 「확인되면」을 잡을 자리 후보: 쓰기 큐 확인(`emr/outbox.py` confirm · `services/reservation_confirm.py` `confirm_sent`) — 귀가(`change-flow-step completed`) · 작업 취소(`cancel-flow-tasks`) 확인 · 또는 일정 반영에서 단계가 `completed` 로 바뀐 방문(KOS 화면에서 귀가한 경우도 잡힘). 지금 `_queue_customers` 는 `emr_sale_sync` 안 private.

**스펙 영향** — 002 개정 ㉔(판매 동기화 「바뀐 고객」 정의) · 000 `ticket`(L1909) · 007 U-7 시술 목록 원천. 결정 뒤집음 없음 · 「바뀐 고객」 조건 추가.

**정할 것**
- 10-a 트리거: DAY 버튼 쓰기 확인만 / KOS 에서 단계가 `completed` 가 된 방문 전부(KOS 화면 귀가 포함) / 작업 `canceled` 로 바뀐 방문 전부.
- 10-b 다시 읽는 시점: 확인 즉시(그 회차 안) vs 다음 판매 회차(Redis 집합에 넣기만).

**실물 확인 필요**
- 10-R1 데모 지점에서 작업 취소 · 귀가 뒤 KOS 시술권 회차가 **복원되는지**(취소한 작업의 시술권이 `AVAILABLE` 로 돌아오는지 · 걸리는 시간).
- 10-R2 dev 처럼 「취소된 작업의 시술권을 다음 방문이 같은 id 로 다시 쓰는」 것이 KOS 정상 동작인지(KOS 가 같은 티켓을 재사용).

---

### 11. 예약 등록 — 국가번호 → 국적 채우기 · 꺼진 이유 표시

**지금 동작**
- 저장 버튼 = `backend/day/static/day.js:3618-3637 resBookCheck` — 새 고객이면 `이름 ∧ 국적 ∧ (연락처 ∨ SNS 아이디)` · 공통 `예약일 ∧ 시간` · 대기 중이면 꺼짐. 이유 글자 · 깜빡임 없음. 국적 = 「선택」 빈 값이 처음(`templates/partials/reservations_book.html:77-79`) — 코디 사실 맞음.
- 「`resMissing` 방식」 = 예약 상세의 다른 함수(`day.js:4165-4181` 빠진 칸 목록 · `:4183-4190` `title = "{빠진 칸} 남음"` · `aria-disabled` · 누르면 빠진 칸 깜빡 `:4248-4265`). 등록 창에는 아직 없음.
- 국가번호 셀렉트 값 = **국가번호 숫자**(`reservations_book.html:59-61` `dials.append((o.code …))` · `o.code` = `services/reservation_detail.py:319` `d`). `policies/reservation_detail.py:37-38` 에 **US · CA 가 모두 「1」** → 두 옵션 값이 같아 「1」로는 나라를 못 가름.

**닿는 표면 전수**
- `grep -n -E 'resBookCheck' day.js` = 정의 1 · 부름 6(`:2507 · 3668 · 3721 · 3727 · 3756 · 3965`). 테스트 `resMissing|resBookCheck` = 0줄(JS).
- 국적 · 국가번호 목록 = 4번과 같음(`DIALS`/`NATIONS` 9줄 · /agency 따로).
- 같은 구조 /agency 폼(`day.js:7494` `data-day-phone-box='[data-day-ag-val="f-dial"]'`) — 범위 밖이면 그대로.

**스펙 영향** — 007 U-1 RB-05(L131) · 저장(L213 「필수(고객 · 예약일 · 예약 시간)가 비면 꺼짐」 — 실제 코드는 국적 · 연락처/SNS 도 필수) · OQ-D07(목록 · 첫 줄 대한민국).

**정할 것**
- 11-a 「+1」을 골랐을 때 국적을 미국으로 / 캐나다로 / 안 채움. 셀렉트 값을 「국가 코드」로 바꿀지(값 = `US` · `CA` · 보낼 때 숫자) — 계약 · 저장 값이 바뀜.
- 11-b 「국적 비었을 때만 채움」에서 국적을 먼저 골랐다가 국가번호를 바꾸면 그대로 둠(제안 해석) — 확인.
- 11-c 꺼진 이유 표시 글자(상세처럼 `{칸} 남음` 툴팁 + 깜빡임을 그대로 쓸지) · 「연락처 또는 SNS」 하나 필수를 어떻게 이름 붙일지 — 문구 없음.

**실물 확인 필요** — 없음.

---

### 13. 예약 상세 보조 버튼(`day-res-dt__ss2`)이 꺼진 버튼처럼 보임

**지금 동작**
- `backend/day/styles/app.css:6204-6225` — `background: var(--ms-gray-200)` · `border: 0` · `color: --ms-gray-700` · 28px · `:disabled` 는 글자만 흐림. DS 테두리(outline) 없음 → 「꺼짐」처럼 보임. 빌드 산출 `static/day.css` 에도 같은 규칙(빌드 `styles/build.mjs`).
- [문진 QR] 은 disabled 가 아님 — `templates/partials/reservations_display.html:15` 에 disabled 없음(코디 사실 맞음) · [예약 변경] `reservations_detail.html:130` · [예약 취소] `:133` 은 `{% if wait %} disabled` 만.
- DS 버튼 = `templates/ui.html:33-35 btn(variant, size)` · 크기 `ss` = `ms-btn--ss`(28) · `s` = `ms-btn--s`(33) (`:21-22`).

**닿는 표면 전수** — `grep -rn 'day-res-dt__ss2' backend/day/templates backend/day/static/day.js` = **3줄**(위 3곳 · day.js 0) · 테스트 `tests/day/web/test_reservation_detail_screen.py:291` 이 `class="day-res-dt__ss2"` 를 단언(1줄). 앱 상세 버튼은 별도 위젯(범위 밖이면 그대로).

**스펙 영향** — 007 RD-02 · RD-04 버튼 모양(시안 정본 · 화면 규칙 `docs/development/medikit-htmx-design-guide.md`). 결정 번호 없음.

**정할 것** — 13-a outline 크기 `ss`(28 · 지금 높이와 같음) vs `s`(33) · 세 버튼 모두인지.

**실물 확인 필요** — 없음.

---

### 14. 재진 — 「오늘」 체크 하나라도 → 표 바로 아래 [시술만 진행] · 오더 메모

**지금 동작**
- 바닥 줄 [시술만 진행] 체크 = `templates/partials/reservations_detail.html:268-269`(`ed.procedure_only` · 초진이면 `data-day-res-only-new` → 확인 창 RP-05 `:294-296`).
- 「오늘」 체크 = `reservations_detail.html:198` `t.pickable and ed.today_check` 일 때 **`disabled` 로 그림** · `day.js:4196-4212 resOnlySet` 이 [시술만 진행]을 켜야 `c.disabled = false` · 끄면 체크 해제. 순서 = 「시술만 진행 → 오늘 체크」(요청과 반대).
- 오더 메모 = `reservations_detail.html:207-209`(표 아래 · `hidden`) · `day.js:4192-4195 resOrderShow` 가 「오늘」 ✓ 있으면 보임 · [시술 대기] 때 `order_memo` 를 같이 보냄 → `reservation_care_writes.py:477-481` `OrderMemoWriteData`(= `change-order-memo` · 빈 글 건너뜀 D56) — **「오더 메모는 [시술 대기] 때 같이」는 이미 그렇게 됨**.
- 켜면 상담사 숨김 = `day.js:4200-4201`(이미 그렇게 됨) · 빠진 칸 = `resMissing :4174-4177`(시술만이면 「시술권」 · 아니면 「상담사」).
- 남은 시술권 0 → `pickable` 줄 없음(`policies/reservation_treatments.py:164` `pickable = left > 0`) → 체크 칸이 안 생김 → 지금도 상담 흐름만 가능(서버 `reservation_care_writes.py:449-451` 「오늘」 없으면 400).
- 버튼 켜짐 = `policies/reservation_detail.py:122`(`procedure_only = write ∧ today_open`) · `:126`(`today_check`) — 재진/초진 구분 없음.
- 시안: `reference/2026-11-23-reservation/20261124_예약현황_시연.html:2192` 「[시술만 진행] = **제목 줄 오른쪽 체크**(접수 전만) → 켜면 '시술 정보'(시술권 · 관리실 · 오더 메모)」 · `:2132 recvMissOf`. **「표 바로 아래」 자리 · 글자는 시안에 없음**(같은 파일 1113 판 `:2133` 도 같음).

**닿는 표면 전수**
- `grep -rn -E 'data-day-res-only|procedure_only|today_check|data-day-res-today|data-day-res-order-new' backend/day` → 템플릿 `reservations_detail.html:198,207-209,264-269,294-296` · `reservations_dialogs.html`(`only_new_confirm`) · `day.js:2584 · 4161-4265` · `policies/reservation_detail.py:58,122,126` · `services/reservation_care_writes.py:428-501`. 테스트 `data-day-res-only|procedure_only` = 7줄 / 3파일. 앱 = 단계 쓰기 없음(해당 없음).

**스펙 영향** — 007 U-5(L258-274 「바닥 줄 `□시술만 진행 [상담사] [관리실]`」 · L263 「명시적으로 켬 · 켜면 「오늘」을 누를 수 있다」 · L274 B30) · U-7(L305 「누를 수 있을 때 = 오늘 ∧ 예약 · 접수 ∧ 시술만 진행 켬」) · U-9(L329 · L333-334) · 경계 표(L384 · L386) · S(L414) · **D41 · D50 · B29 · B30 · B37 · RP-05(L362)** — D41 「명시적으로 켬」 · B29 「켜야 ✓」 · B37 「바닥 줄」을 뒤집음.

**정할 것**
- 14-a 「오늘」 체크는 늘 켜 둠(재진 · 시술권 있을 때) → 하나라도 ✓ 면 표 아래 [시술만 진행] 나타남 — 이 해석 맞는지. ✓ 만 하고 [시술만 진행]을 안 켜면 ✓ 값은 버림(상담 흐름 · 지금 `resOnlySet(false)` 처럼 해제)인지 남김인지.
- 14-b 초진(`is_new = true`)에 시술권이 있는 경우: 같은 자리 · RP-05 확인 창 유지 / 초진은 [시술만 진행] 없음.
- 14-c 표 아래 [시술만 진행] 꼴(체크 · 토글 · 버튼)과 오더 메모 위치(그 아래) — 시안에 없어 사용자.
- 14-d 바닥 줄에서 빠진 뒤 「시술만 진행」 상태에서 바닥 줄에 남는 것 = [관리실] · [시술 대기] 그대로(제안 해석).

**실물 확인 필요** — 없음.

---

### 15. 시술 목록 = 방문 스냅샷

**지금 동작**
- 원천 = `queries/reservation_treatments.py:163-296 treatment_rows` — **그 고객 시술권 전부**(묶음 · 세트 · 회차 `ticket.status`) + 이번 방문 구매 항목 + **이번 방문 작업만**(`:286 visit_id == visit_id` · 방 배정 뺌 · 시술 종류만 · **`CANCELED` 뺌** `:290`).
- 판정 = `policies/reservation_treatments.py:111-170 treatment_lines` — 회차 `n/m` = `len(alive) - left, len(alive)`(`:155-163` · `alive` = 취소 아닌 티켓 · `left` = `AVAILABLE`) = **지금 시술권 상태**(모든 방문 공용). 오늘 작업은 `ticket_id` 로 자기 세트 줄에 붙임 · 없으면 같은 옵션 묶음.
- 그래서 끝난 방문 · 다른 날 방문을 열어도 회차는 「지금」 값이고, 이번 방문의 취소 작업은 목록에서 사라짐. 동기화 전 · 뒤에 시술권 상태가 바뀌면 같은 카드가 다르게 보임(코디 사실 「15:31:06 열기 vs 15:31:27 판매 동기화」와 맞음).

**15-1 코디 짐작 「화면이 시술권 → 작업으로 거꾸로 찾아 다른 방문 작업(취소)을 집음」 판정** — 예약 상세 시술 목록 코드에서는 **확인 안 됨(틀린 것으로 보임)**: 작업은 `visit_id` 로 이번 방문만 읽고(`:286`) 취소는 뺌(`:290`). `grep -rn 'VisitTask.ticket_id' backend/day` = 4줄 중 시술권 → 작업 조인은 고객 차트 `queries/customer_sales.py:420-436`(`DONE` 작업 ∧ `USED` 티켓만)뿐. 증상은 「시술권 상태가 방문들 사이에 공용이라 다른 방문(17:30)에서 쓴 결과가 17:00 화면 회차에 보이는 것」으로 설명됨. (코디가 본 화면이 예약 상세가 아니라면 다른 표면일 수 있음 — 확인 안 됨.)

**dev 스냅샷 칸(테스트 고객 `11c1f6ab` 시술 작업 24건)**

| 칸 | 관찰 |
|---|---|
| `ticket_id` | 24/24 있음 · 17:00(canceled) 4건과 17:30(done) 4건이 **같은 티켓 4개** |
| `ticket_round_current` · `ticket_round_total` | 24/24 있음 · 방문 순서대로 1/5 → 2/5(17:00 canceled · 17:30 done 둘 다 2) → 3/5 → 4/5 → 5/5 |
| `option_title` | 24/24 있음 · 대조 12건 모두 `ticket_bundle.title` 과 같음(= 「묶음 이름」 스냅샷이 이미 있음) |
| `title` | 대조 12건 모두 `ticket_set.title` 과 같음 |
| `product_title` | **24/24 null** — 채우는 매퍼 `emr/kos/mapper.py:347 · 361` 이 KOS `productTitle` 을 읽음 → 응답에 없거나 경로가 다름(실물) |

- 스펙 000 `visit_task.ticket_round_current · total`(L970 · 「시술권 회차 — 3 / 10」) · `ticket_id`(L976 「회차는 스냅샷 그대로」) · `product_title`(L2316 「그때 상품 이름」).

**닿는 표면 전수**
- `grep -rn -E 'treatment_lines\(|treatment_rows\(|\brounds\b' backend/day app/lib` = 13줄: 상세 `services/reservation_detail_care.py:86,118` · **[시술 대기] 검증 `services/reservation_care_writes.py:516-520`**(누를 수 있는 줄 = 남은 시술권 — 스냅샷으로 바꾸면 안 되는 자리) · 계약 `schemas/reservation_detail.py:99,291` · 웹 `reservations_detail.html:195` · 앱 `app/lib/model/reservation.dart:333-341` · `app/lib/ui/reservation_detail.dart:424-425`.
- 테스트 `treatment_lines|treatment_rows|"rounds"` = 12줄 / 3파일.
- 스냅샷 칸 채우는 곳: `emr/sync_tasks.py:348` · `emr/sync_tables.py:155` · `emr/kos/mapper.py:474`.

**스펙 영향** — 007 U-7(L283 ~ · 「KOS 시술권 카드 모양이 정본」 B33 · 회차 「n = 전체 − 남음」) · 000 `visit_task` 스냅샷 칸 정의(L956-976) · 피드백 「10-2 흡수」.

**정할 것**
- 15-a 「이 방문에 작업 있음」 판정에 **취소 작업**을 넣는지(취소만 남은 방문 = 스냅샷으로 그림 — 16 「취소 = 쓴 횟수 그대로」와 맞음).
- 15-b 스냅샷으로 그릴 때 묶음 머리 = `option_title`(dev 에서 묶음 이름과 같음) 로 되는지 · 「작업 만들 때 묶음 이름도 스냅샷에」는 이미 `option_title` 로 들어와 있어 새 칸이 필요 없는지(`product_title` 은 비어 있음).
- 15-c 예약 · 접수 단계(작업 없음)에서 지금처럼 「남은 시술권」을 그리고, [시술 대기] 를 누른 뒤 같은 화면이 스냅샷으로 바뀌는 경계(시술 대기 쓰기 확인 전 · 후) 표시.
- 15-d 스냅샷 방문에서 시술권에 없는 작업(구매 전 수납 필요 · `_unbought_groups`)은 지금처럼 묶음.

**실물 확인 필요**
- 15-R1 KOS 일정 작업 응답에 `productTitle` 이 있는지 · 어느 경로인지(`product_title` 24/24 null 원인).

---

### 16. 회차 표시 — 체크 안 함 `1/5` · 체크함 파란 `2` + `/5`

**지금 동작** — 서버가 `"n/m"` 글자 하나(`policies/reservation_treatments.py:106`) · 계약 `schemas/reservation_detail.py:99 rounds: str` · 웹 `reservations_detail.html:195` `{{ t.rounds }}회` · 앱 `reservation_detail.dart:424-425` `'${t.rounds}회'`(`reservation_copy` 아님 · 화면이 「회」 붙임 — `model/reservation.dart:333`). 「오늘」 ✓ 는 화면에서만(`day.js` 체크 · 서버 모름) → 체크에 따라 숫자가 바뀌려면 **화면이 쓴 횟수 · 전체를 따로 알아야** 함.

**닿는 표면 전수** — 15 와 같음(13줄 · 테스트 12줄 / 3파일). 앱은 「오늘」 체크가 없음(단계 쓰기 없음) → 앱은 「체크 안 함 / 끝난 방문 / 취소」 세 꼴만.

**스펙 영향** — 007 U-7 회차 글자(「n/m회」) · 계약(`rounds` 글자 → 숫자 둘로 쪼개면 계약 변경 · 앱 짝 003 U-26).

**정할 것**
- 16-a 계약: `rounds` 를 `{used, total}`(이름 제안) 둘로 · 웹 · 앱 둘 다 바꿈 vs 웹 템플릿에서만 쪼갬.
- 16-b 「회」 글자 유지 여부(`1/5회` → 예시 `1/5`).
- 16-c 끝난 방문 = 스냅샷 `ticket_round_current` 를 파란색으로 보일지(「그 방문 회차」) vs 검은 글자.

**실물 확인 필요** — 없음.

---

### 17. 원장 표시 — 이전 방문 「시술」 = 원장 전부 · 시스템 계정 뺌

**지금 동작**
- 이전 방문 「시술」 = `queries/reservation_detail.py:162-173` — `VisitTaskStaff.role == DOCTOR` 중 **방문당 첫 1명**(`doctors_of.setdefault`) · **시스템 계정 안 거름** · 이름 `staff_names :54-59`(거름 없음) · 그림 `reservations_detail.html:87` `~ " 원장"` · 앱 `app/lib/core/reservation_copy.dart:132 resPrevDoctor`. 시스템 계정 이름이 「시스템」(dev `staff f99fd0be` · `is_system_account = true` · 1건)이라 「시스템 원장」이 됨.
- 이미 있는 거르기 규칙 = `models/staff.py:59 is_system_account` — 시술 현황 · 예약 표 담당의는 `queries/board.py:438` `listed = is_active ∧ ¬is_system_account` → `policies/board_rules.py:135-137 kos_doctor` 가 거름 · 시스템 집도의 줄은 「간호관리」(`board_rules.py:520-528` · `templates/partials/board_parts.html:75,133` · 앱 `app/lib/core/copy.dart:109`). 상세 의사 지정 목록 `queries/reservation_detail.py:45` · 상담사 목록 `queries/reservation_treatments.py:80` 도 거름. 「직무 「시스템」」 같은 직무 태그 규칙은 grep 상 없음(`grep -rn '"시스템"' backend/day` = 0).

**닿는 표면 전수(원장 이름을 보이는 곳)**
- `grep -rn -E '" 원장"|~ " 원장"|원장\x27' templates · static · app/lib` = 9줄: `ui.html:290`(시술 현황 원장 변경 — 이미 거른 값) · `reservations_book.html:126`(의사 목록 — 거른 목록) · **`reservations_detail.html:81`(이전 방문 상담 원장 — 상담 기록 `doctor_id` · 안 거름)** · **`:87`(이전 방문 시술 원장 — 안 거름)** · `:164,170`(의사 지정 — 거른 목록) · `presentation/agency_text.py:103`(에이전시 직원 목록 — `services/agency_reads.py:141` 거름) · 앱 `reservation_copy.dart:100,132`.
- 그 밖 원장 이름: 고객 차트 `queries/customers.py:396-413`(작업 집도의 이름 · **안 거름**) · `:306 doctor_names` · 예약 표 카드 「담당의」(`reservations_parts.html:84` ← `policies/reservation_staff.py:41-58` ← `kos_doctor` · 거름).
- 테스트 `is_system_account|systemDoctor` = 59줄 / 24파일(대부분 시술 현황).

**스펙 영향** — 007 U-6(L279 「「시술」 = `{집도의} 원장`」 → 전부 · 중복 없이 · 시스템 뺌) · 002 개정 ㉒ E3(「간호관리」 — 시술 현황 글자 · 그대로) · 피드백 「KOS 집도의 칸에 시스템 계정 넣는 지금 동작은 그대로」(쓰기 `change-tasks-doctors` 무변경).

**정할 것**
- 17-a 시스템만 있는 방문(간호관리)의 「시술」 줄 값: 빈칸(「원천이 비면 빈칸 — 문구 짓지 않음」 U-6) / 「간호관리」(시술 현황 글자) — 피드백 「간호관리 = 원장 없음」은 빈칸으로 읽히나 결정 아님.
- 17-b 여러 원장 이어 붙이는 꼴(`A 원장, B 원장` — 「상담」 줄의 `, ` 와 같게?).
- 17-c 이전 방문 「상담」 원장(`consult_doctor`)과 고객 차트 원장 칸도 같은 거름을 넣을지(같은 「사람 화면」).

**실물 확인 필요** — 없음.

---

### 18. 같은 글자 토스트는 하나만

**지금 동작** — 웹 토스트 칸 `templates/base.html:80 #day-toasts` 에 들어오는 입구가 모두 **덧붙임**:

| 입구 | 줄 | 꼴 |
|---|---|---|
| 권한 403 조각 | `day.js:1385-1394` | `toasts.append(template…)` |
| 예약 쓰기 알림 | `day.js:2491-2500 resToast` | `append` |
| 공지 저장 | `day.js:4645-4657` | `append` |
| 예약 요청(스레드) | `day.js:6149-6160` | `box.append(h(…))` |
| SSE `kos_failed` (예약) | `templates/reservations.html:23` | `sse-swap` · `hx-swap="beforeend"` |
| SSE `kos_failed` (시술 현황) | `templates/board.html:22` | 같음 |
| 서버 조각 토스트 | `templates/ui.html:159-165` | `hx-swap-oob="beforeend:#day-toasts"` |
| SSE 토스트 확인 | `day.js:9612-9613` | 들어온 것 띄우기만 |
| 공용 띄우기 | `day.js:1867 showToasts` | 들어온 `[data-day-toast]` 마다 켬 · 2초 뒤 사라짐 |

- 고객 차트 `day.js:5102 ccToast` 는 `#cc-toasts` 를 `replaceChildren`(이미 한 장).
- 앱 = `app/lib/core/toast.dart:16-21 ToastBus.show` 가 지금 장 · 기다리는 장을 **갈아 끼움**(이미 한 장) · `showAll` 만 차례로.
- 서버 · SSE 입구(oob · sse-swap)는 JS 함수를 거치지 않고 DOM 에 바로 붙으므로 함수마다 막으면 빠짐 → 막을 자리는 `#day-toasts` 에 들어온 뒤(`showToasts` 등)여야 전부 덮음.

**닿는 표면 전수** — `grep -n -E 'getElementById\("day-toasts"\)' day.js` = 5줄(`:1390 · 2493 · 4650 · 6150 · 9613`) · 템플릿 `grep -rn '#day-toasts'` = `base.html:76,80` · `ui.html:159,165` · `reservations.html:14,23` · `board.html:4,15,22` · `kit_page.html:153`. 테스트 `day-toasts|data-day-toast` = 16줄 / 9파일.

**스펙 영향** — 002 규칙 22(실패 토스트) · 007 「공용 실패 토스트」(L434) · 화면 규칙(DS Notify) — 새 규칙 한 줄.

**정할 것**
- 18-a 「같은 글자」 = 보이는 글자 정확히 같음 / 같은 종류(예: 같은 `kos_failed` 사유).
- 18-b 같은 글자가 다시 오면: 앞 것을 그대로 두고 새것 버림 / 앞 것 사라지는 시간 다시 셈 / 앞 것을 지우고 새것.
- 18-c 「다시 시도」 단추가 달린 실패 토스트(쓰기마다 `write_id` 가 다름)도 글자만 같으면 하나로 합칠지 — 합치면 앞 쓰기의 [다시 시도]가 사라짐.

**실물 확인 필요** — 없음.

---

## 3. 정할 것 — 전체 모음(결정하지 않음)

| # | 정할 것 | 코디 기본값 · 부딪힘 |
|---|---|---|
| 1-a | 30분 행 기본 높이(웹 `--day-res-slot` 140 · 앱 `resHour`) | 기본값 없음. 앞 판 30분 한 줄 70(006 L190 취소선) |
| 1-b | 오픈 전 늘림 · 정각 아닌 오픈 경계를 30분 단위로(R47 · R48) | — |
| 1-c | 회색 「지금 든 정시」 → 30분 내림(`reservations.py:158,191`) | — |
| 1-d | 5장 규칙(R64) 그대로인지 확인 | — |
| 2-a | 5장 찬 시각 미리보기 = 아래 줄(`line` 1) | 기본값 「5장 규칙에 넣음」과 맞는 해석 |
| 2-b | 미리보기 때 열 폭 다시 셀지 | — |
| 2-c | 옮기기 미리보기도 같이 | — |
| 3-a | `last_error` 에 남길 범위(본문 · `message`/`errorProperties` 키) | 레포 규약 `backend-reliability.md:43` · `EmrError` 「본문 금지」와 부딪힘 |
| 3-b | 겹침 판정(부분 겹침 · 다른 그룹 · 닫힌 예약 · 원천) | 기본값 「보내기 전 막기」 |
| 3-c | 막는 입구(등록 · 옮기기 · 바꾸기 · 스레드 · ext 파트너) | 스레드는 008 Q3 · OQ-Q05(막지 않음)와 부딪힘 |
| 3-d | 「실패 outbox 정리」 = 화면 접기 경로 / dev 손 정리 / 둘 다 | — |
| 4-a | /q 국가번호 목록 SoT(`DIALS` 10 · /agency 8 따로) | 기본값 「등록 창 목록 그대로」 |
| 4-b | 셀렉트 처음 값(prefill 없을 때) | — |
| 4-c | 번호 있고 국가번호 빈 값 처리(OQ-D51) | 기본값 「OQ-D51 같이 닫음」 |
| 4-d | 목록 밖 prefill 국가번호 | — |
| 5-a | 아이디 칸 띄울 판정(질문 id · 제목 · 선택지 글자) | — |
| 5-b | 아이디 저장 자리(KOS `subText` · DAY · 고객 SNS) | KOS 수용 실물 5-R2 |
| 5-c | `>>` 자르기 범위 | 「양식 글자 그대로」 규칙에 예외 |
| 5-d | 「없음」 판정 기준 | — |
| 5-e | 「없음」 ↔ 다른 답 충돌 시 동작 | — |
| 6-a | 건강 항목 기준 = 질문 id / 제목 | dev 는 양식 하나만 관찰 |
| 6-b | 뺄 글자 목록 · 「없음」만 고른 질문 줄 빼기 | 지금 집합 「아니요」 ≠ 실제 「아니오」 |
| 6-c | 「같은 뱃지」 글자 꼴 · label 이름 | — |
| 6-d | 이메일 · 메신저 → 연락처 줄 · 언어 · 통역 → 국적/통역 줄 꼴 | 문구 없음 · 「통역필요」 고정(007 L232 spec-sync-2)을 뒤집음 |
| 6-e | 고객탭 · 상세 「마지막 문진」 기준 같은지 확인 | 코드상 같음 |
| 6-f | ext `health` 도 같이 | — |
| — | OQ-D52 옛 건강정보 | 기본값 「보임」 = 지금 동작 |
| 7-a | 「내국인 체크 그대로」 = 칸만 / 판정까지 그날 | 판정 함수 하나 |
| 7-b | 고객 단위 = 「한 번이라도 confirmed」 / 「마지막 행」 | 해제가 `unconfirmed` 행을 남김 |
| 7-c | 고객 차트 `identity_badge` 도 맞출지 | — |
| 7-d | 「1년 안 재진 = 신분확인 생략」(시안) 안 가져오는지 | — |
| 8-a | 동시로 보낼 쓰기 목록 | 실물 8-R1 |
| 8-b | 먼저 넘김 · 되돌림 꼴 · DAY 사본에 쓸지 | 기본값 「함」 · D52(결과 전 잠김) · KOS 먼저 원칙과 부딪힘 |
| 8-c | 자동 완료를 [시술 대기] 체인 끝에 · 일정 회차 몫은 그대로 | 002 규칙 41 「다음 동기화」를 바꿈 |
| 8-d | 귀가 작업 취소 확인 지연도 범위인지 | — |
| 9-a | 접수 시각 글자 꼴 | 문구 없음 |
| 9-b | 「미진행」 배지 글자 · 흐림 | 기존 글자 「시술 미진행」 있음 |
| 9-c | 「수납」 줄 값 정의 | DAY 금액 정의(수납 = 실입금) |
| 9-d | 상담만 / 시술만 / 결제만 카드 구분 표시 | — |
| 9-e | ext 이전 방문도 | — |
| 10-a | 시술권 다시 읽기 트리거(DAY 쓰기 확인 / KOS 단계 변경 전부) | — |
| 10-b | 즉시 vs 다음 판매 회차 | — |
| 11-a | 「+1」 → 국적 · 셀렉트 값을 국가 코드로 | US · CA 같은 「1」 |
| 11-b | 국적 먼저 고른 뒤 국가번호 바꾸면 그대로 | — |
| 11-c | 꺼진 이유 글자 · 「연락처 또는 SNS」 이름 | 문구 없음 |
| 13-a | outline 크기 `ss`(28) / `s`(33) | — |
| 14-a | 「오늘」 체크 늘 켬 → ✓ 시 [시술만 진행] · ✓ 만 하고 안 켜면 | 사용자 흐름(11-30) · D41 · B29 뒤집음 |
| 14-b | 초진 + 시술권: 자리 · RP-05 | — |
| 14-c | 표 아래 [시술만 진행] 꼴 · 오더 메모 위치 | 시안에 자리 없음 |
| 14-d | 시술만 진행 때 바닥 줄 남는 것 | — |
| 15-a | 「작업 있음」에 취소 작업 넣기 | 16 「취소 = 쓴 횟수 그대로」와 맞물림 |
| 15-b | 묶음 머리 = `option_title` 로 충분한지 | dev 12/12 묶음 이름과 같음 |
| 15-c | 작업 생기기 전 · 뒤 경계 표시 | — |
| 15-d | 시술권 없는 작업 묶음 | — |
| 16-a | `rounds` 계약 쪼개기(웹 · 앱) | — |
| 16-b | 「회」 글자 유지 | — |
| 16-c | 끝난 방문 회차 색 | — |
| 17-a | 시스템만 있는 방문 「시술」 값(빈칸 / 「간호관리」) | U-6 「원천 비면 빈칸」 |
| 17-b | 여러 원장 이어 붙이는 꼴 | — |
| 17-c | 상담 원장 · 고객 차트 원장도 거름 | — |
| 18-a | 「같은 글자」 정의 | — |
| 18-b | 다시 올 때 동작 | — |
| 18-c | [다시 시도] 달린 실패 토스트도 합칠지 | 합치면 앞 쓰기 다시 시도 사라짐 |

## 4. 실물 확인 필요 — 전체 모음(KOS 데모 지점)

| # | 확인할 것 | 왜 |
|---|---|---|
| 3-R1 | 같은 고객 · 같은 시각 · 같은 그룹 `reserve` 400 **본문**(`message` · `errorProperties`) · 본문에 개인정보 실리는지 | 3 ① 저장 범위 |
| 3-R2 | 다른 그룹 · 부분 겹침 `reserve` 를 KOS 가 받는지 | 3 ② 판정 범위 |
| 4-R1 | `submit-visitor-questionnaire` 가 `countryCode` 「+82」 · 빈 값을 받는지(500 원인) | 4 · OQ-D51 · OQ-D50 |
| 5-R1 | 양식 쪽 · 질문 제목의 `>>` 실제 글자 · 번역 칸 | 5 ② |
| 5-R2 | `isSubText=false` 선택지에 `subText` 실어 제출 → 저장 / 400 | 5 ① ② |
| 5-R3 | 「없음」 선택지가 있는 복수 질문 전체 목록 | 5 ④ |
| 6-R1 | 다른 양식(다른 병원)의 질문 id 체계 | 6-a id 기준일 때만 |
| 8-R1 | 같은 일정에 단계 · 작업 · 상담 · 오더 메모 쓰기를 **동시에** 보내도 되는지 · 순서 바뀌면 거절하는지 | 8 ① |
| 8-R2 | `change-tasks-complete`(방 배정)를 `PROCEDURE_WAITING` 2xx 직후 보내도 되는지 | 8 ③ |
| 8-R3 | `cancel-flow-tasks` 2xx 직후 `get-schedule-detail` 에 반영되는지 | 8 귀가 지연 |
| 10-R1 | 작업 취소 · 귀가 뒤 시술권 회차 복원 여부 · 걸리는 시간 | 10 |
| 10-R2 | 취소된 작업의 시술권을 다음 방문이 같은 id 로 다시 쓰는 것이 KOS 정상인지 | 10 · 15 |
| 15-R1 | 일정 작업 응답의 `productTitle` 유무 · 경로(`product_title` 24/24 null) | 15-b |

## 5. 확인 안 됨 · 주의

- 15-1 「다른 방문 작업을 집음」 — 예약 상세 코드에선 재현 경로 없음. 코디가 본 화면이 다른 표면이면 다시 봐야 함.
- 8 귀가 작업 취소 confirmed 지연 원인 — DB 시각만 봤고 로그 대조 안 함.
- 6 고객 차트 「주의/불만」 의 스펙 정의 위치 — 이번 grep 범위(000 · 002 · 006 · 007 · 008)에서 못 찾음.
- dev 문진 표본은 데모 지점 양식 하나(6건)뿐.
- JS 동작(2 · 4 · 5 · 11 · 14 · 18)은 코드를 읽어 판단했고 브라우저로 돌려 보지 않음.
