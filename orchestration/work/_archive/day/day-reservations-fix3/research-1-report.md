# research-1 — 예약 등록 · 예약 현황판 · 예약 상세 · 통역 언어: 고칠 자리 전수 조사

- 작성: day researcher · 2026-12-08
- 코드 기준: CENTURION_DAY `origin/dev` **`ec663a8b`**(아래 `dev:경로:줄` = 이 ref) · 기준판 비교 = `d3a54894`
- 스펙 기준: mediness `origin/main` **`45a2e7e3`** `products/day/20-spec/`(아래 `spec-00N:줄`)
- KOS 근거: `kknaks_profile/reference/2026-12-02-kos-har/`(HAR 은 키 · 상태 · 시각 차이만 봤다. 값 · 개인정보는 옮기지 않음)
- 결정 범위: `_RESUME.md` §2(R · B · D · T). 결정은 하지 않았고, 결정표와 다른 사실은 §14에 따로 모았다.
- DB 접속 · KOS 쓰기 · 체크아웃은 하지 않았다. 「확인 안 됨 — DB 필요」로 적은 곳이 있다.

---

## 0. 한눈 요약 — 결정표가 생각한 것과 다른 큰 사실 5개

1. **KOS 에는 「귀가희망시각」 칸이 이미 있고, DAY 도 그 값을 받아 쓰고 있다.** `visit.desired_discharge_at` 칸이 있고 KOS `reservation.desiredDischargeDateTimeUtc` 를 동기화로 채운다. KOS 예약 만들기(`reserve`)도 이 칸을 받는다(`예약등록.har` 200). → R3 「귀가희망시각 = DAY DB · KOS 안 보냄」을 같은 칸에 담으면 동기화가 덮는다(§2, §14-1).
2. **KOS 고객에는 `language` 칸이 있고, DAY `customer.language` 가 그 사본이다.** 고객 차트(12-08 dev)에서 이미 「고객 언어」로 보여 주고 고친다. 문진 언어도 이 값으로 고른다. 코드 셋도 T 표(`en · ja · zh · yue`)와 다르다(`zh-CN` · `zh-yue` …). → T 「통역 언어」와 별개의 두 번째 언어 칸이 생긴다(§10, §14-2).
3. **R1 의 「목록 간격 = 그룹 시간 단위」와 「지난 시각도 보임」은 웹에서 이미 그렇게 돌고 있다.** 실제로 바뀌는 건 「14:00 - 14:30」 → 「14:00」 글자뿐이다(§1, §14-3).
4. **B1 「지난 시간 · 지난 날짜에도 [+]」는 화면 하나로 끝나지 않는다.** 회색 면이 「운영 밖 · 쉬는 시간 · 휴무 · 지난 시간」을 **한 덩어리로 합친 값**이다(웹 · 앱 · 에이전시가 같이 씀). 또 **지난 날짜 방문은 서버가 모든 쓰기를 409로 막는다**(등록 · 변경 · 취소 · 접수). KOS 가 지난 시각 예약을 받는다는 근거는 「같은 날 5분 전」 2건뿐이다(§3, §14-4).
5. **D1 의 「[접수] 때 같이 보내는 쓰기 체인」은 없다.** [접수]는 KOS `recept` 하나만 보낸다. 예약 상태에서 고른 상담사 · 관리실은 화면에 남아 있다가 접수 상태의 [상담 대기]·[시술 대기]에서 보내진다(§5, §14-5).

---

## 1. Q1 (R1 예약 시간)

**답.** 「예약 시간」 콤보의 목록은 서버가 그룹마다 만든다. 간격은 `reservation_group.interval_minutes`(KOS `intervalMinutes`)다. 웹 등록 창은 지난 시각을 빼지 않는다. 지난 시각을 빼는 곳은 에이전시 · ext 두 곳뿐이다. 앱에는 예약 등록 화면이 없다.

**근거 · 고칠 자리 전수**

| 무엇 | 자리 |
|---|---|
| 시간 칸 만들기(운영 시작~끝 · 간격씩 · 끝 = 시작 + 간격) | `dev:backend/day/policies/reservation_detail.py:227-239` `slots()` |
| 그룹마다 칸 → `{"start", "label"}` · **구간 글자 `f"{s:%H:%M} - {e:%H:%M}"`** | `dev:backend/day/services/reservation_detail.py:305-326`(글자 = **:324**) |
| 콤보 그리기(옵션 = `그룹id|시작` · 고른 그룹 것만 보임) | `dev:backend/day/templates/partials/reservations_book.html:15-29` `pick(slot_group=true)` · `:113-117` |
| 그룹을 바꾸면 그 그룹 칸만 보이게 · 고른 값이 없으면 비움 | `dev:backend/day/static/day.js:4340-4365` `resBookSlots` · 부르는 곳 `:4378` |
| 간격 값의 원천 | DB `reservation_group.interval_minutes`(`dev:backend/day/models/room.py:125`) ← KOS `intervalMinutes`(`dev:backend/day/emr/kos/mapper.py:209`) |
| 지난 시각을 빼는 곳 (등록 창 아님) | 에이전시 시간표 `dev:backend/day/policies/agency_day.py:92`(`start <= now` 뺌) · ext 빈자리 `dev:backend/day/services/ext_availability.py:153` |
| 구간 글자를 기대하는 테스트 | `dev:backend/tests/day/web/test_reservation_book_screen.py:86`(`>10:30 - 11:00</span>`) · `dev:backend/tests/day/web/test_reservation_detail_screen.py:111-113`(가짜 값의 label) |
| 스펙 문장 | `spec-007:249` U-1 「예약 시간 = … 간격 칸 목록 `HH:MM - HH:MM`」 · `spec-007:173` RB-06 「예약 시간*(「HH:MM - HH:MM」 목록)」 |
| 비슷한 글자(R1 범위인지 확인 필요) | 현황판 [+] 툴팁 「{그룹} \| {시작} ~ {끝}」 `dev:day.js:4746` · `spec-006:351`(결정 글자) · 예약 상세 「예약 일시」 `{시작}-{끝}` `dev:reservations_detail.html:158`(U-4) |

**결정표와 다른 사실.** 「간격 = 그룹 시간 단위」와 「지난 시각도 목록에 보임」은 dev 웹에서 이미 그렇다(`_book_values` 에 지금 시각 거름이 없다). 사용자가 30분 그룹에서 30분 간격을 본 것인지, 다른 간격의 그룹에서 30분을 본 것인지는 **확인 안 됨 — DB 필요**(`reservation_group.interval_minutes` 값). 그룹을 고르기 전에는 시간 목록이 비어 있다(모든 옵션이 `hidden`). 사용자가 「간격이 안 맞다」고 본 원인일 수 있다.

---

## 2. Q2 (R3 희망시술 · 귀가희망시각 · 통역필요)

**답.**
- 지금 등록 폼은 `memo` 하나로 받는다. 칸 안내 글자가 「날짜 / 지점 / 희망 시술 / 통역 / 특이사항」이다(`dev:reservations_book.html:138`). 스펙도 「희망 시술 · 예산은 예약 메모에」로 정했다(D10 — `spec-007:253` · `:174` RB-08 뺌).
- 쓰기 경로: `POST /reservations` → `services/reservation_book.py:book()`(`:197-305`) → 쓰기 큐 `ReserveWriteData` → KOS `schedule/reservation/v2/commands/reserve`(`dev:backend/day/emr/kos/writes.py:356-383`). 몸통에 넣는 칸은 `visitorId · zoneId · occupiedResources · reservationAssignee · reservationMemo · funnel · counselor`다.
- **새 예약의 DAY `visit` 행은 KOS 확인 뒤에야 생긴다**(`reservation_book.py:266` 주석 「KOS 확인 뒤 그 id 로 `visit` 사본이 생긴다」). DAY 에만 둘 값을 등록할 때 바로 `visit` 에 쓸 수 없다. 확인 때까지 들고 있다가 붙여야 한다. 대행사 요청에는 같은 꼴의 선례가 있다(`dev:backend/day/services/reservation_request_settle.py:66-80` `_link_visit` — 확인 뒤 `visit_id` 를 붙임).
- 새 고객이면 `customer` 행도 KOS 확인 뒤 생긴다. 통역 값(T2 = 고객 FK)도 같은 문제가 있다.

**DAY 테이블에 이미 있는 비슷한 칸**

| 칸 | 타입 | 원천 | 자리 |
|---|---|---|---|
| `visit.desired_discharge_at` | timestamptz | **KOS `reservation.desiredDischargeDateTimeUtc` 동기화** | `dev:backend/day/models/visit.py:99` · 매핑 `dev:backend/day/emr/kos/mapper.py:595` · 동기화 칸 목록 `dev:backend/day/emr/sync_tables.py:226` · `spec-000:775` |
| `visit_requested_procedure` | 표(상품 옵션 단위) | KOS `reservation.requestedProcedures[].optionConfiguration` | `dev:models/visit.py:126-149` · `spec-000:791` · `:2602` |
| `visit.reservation_notes` | text | KOS `reservationMemo` | `dev:models/visit.py:90` |
| `reservation_request.desired_procedures` | **Text**(ext 는 `max_length=500`) | 대행사 요청 · DAY 에만 | `dev:backend/day/models/reservation_request.py:129` · `dev:backend/day/schemas/ext_reservation_request.py:206` |
| `reservation_request.interpreter_language` | **String(16)** · null = 통역 불필요 | 대행사 요청 · DAY 에만 | `dev:models/reservation_request.py:130` · 받는 값 `LANGUAGE = Literal["en","ja","zh","zh-Hant","th","vi","yue"]` `dev:schemas/ext_reservation_request.py:25` · `:207` |

자유 글 「희망시술」을 담을 방문 칸은 없다. `visit_requested_procedure` 는 상품 옵션 구조라 글을 담을 수 없다.

**KOS 예약 쓰기 몸통 — HAR 근거**

| HAR | 경로 | 상태 | 몸통 키(최상위) |
|---|---|---|---|
| `예약등록.har` | `…/v2/commands/reserve` | 200 | visitorId · zoneId · occupiedResources · reservationAssignee · consultationRequired · sedationRequired · counselor · funnel · **requestedProcedures**(옵션 구조 · 2건) · **desiredDischargeDateTimeUtc**(ISO 날짜+시각 글) |
| `예약.har`(2건) · `상담대기.har` · `상담대기2.har` | 같은 경로 | 200 | visitorId · zoneId · occupiedResources · reservationAssignee |
| `예약상세_수정.har` · `예약이동.har` | `…/v2/commands/update-reservation` | 200 | scheduleId · occupiedResources.items |
| `상담.har` | 같은 경로 | 200 | scheduleId · counselor |

- **「KOS 에 담을 칸이 없다」는 틀리다.** 귀가희망시각(`desiredDischargeDateTimeUtc`)과 희망시술(`requestedProcedures` — 상품 옵션 구조)은 KOS 예약 만들기가 받는다. 자유 글 희망시술 · 통역 칸은 HAR 에 없다.
- DAY 는 `desiredDischargeDateTimeUtc` 를 **일부러 막아 두었다**: `BANNED_TOP = {"doctor","counselor","desiredDischargeDateTimeUtc"}`(`dev:backend/day/emr/kos/writes.py:109`). 주석에는 이유가 `doctor` 의 「200 주고 버림」만 있다. 귀가희망시각을 막은 이유는 **확인 안 됨**.
- 대행사 요청은 지금 희망시술 · 통역을 **KOS 예약 메모에 합쳐 보낸다**(「희망 시술: … / 통역: 중국어 / 예약 메모: …」 — `dev:backend/day/policies/reservation_request.py:43-54` `merged_memo` · 부르는 곳 `dev:backend/day/services/reservation_request_actions.py:375` · 스펙 RQ28 `spec-008:217` · `:626`). R3 「셋 다 KOS 안 보냄」과 방향이 반대다(§13 정할 것).

**고칠 자리 전수(R3)**: 폼 `reservations_book.html:92-140`(예약 정보 묶음 · 칸 순서) · 등록 창 값 `services/reservation_detail.py:305-336 _book_values`(통역 목록 넘김) · `book_view :351-385` · `edit_view :387-` · 저장 `services/reservation_book.py:197-305` · 확인 뒤 반영 자리(새로 · `reservation_request_settle._link_visit` 꼴) · 모델 `models/visit.py`(+ 칸) · `models/customer.py`(+ FK) · migration(마지막 head = `0043_staff_languages` `dev:backend/migrations/versions/20261208_0043_staff_languages.py`) · 화면 테스트 `tests/day/web/test_reservation_book_screen.py` · 스펙 `spec-007` U-1(`:249-256`) · RB-08 · D10 · `spec-000` visit · customer.

---

## 3. Q3 (B1 지난 시간 · 지난 날짜 예약)

**답.** 지난 시간 · 지난 날짜를 막는 곳은 다섯 층에 있다. 지난 날짜는 「쓰기 전체 금지(D46)」로 묶여 있다.

| 층 | 무엇이 막나 | 자리 |
|---|---|---|
| 서버 회색 계산 | 오늘 = 운영 시작 ~ 지금 든 30분 칸까지 회색 · 지난 날 = 운영 끝까지 회색 · **운영 전 · 쉬는 시간 · 꺼진 요일 · 그룹 휴무와 한 덩어리로 합침**(`_merge`) | `dev:backend/day/policies/reservations.py:129-161` `gray_spans`(지난 시간 `:157-160`) · 왼쪽 시간 칸 `:173-194` `time_gray_spans` · `:197-199` |
| 서버 → 화면 켜짐 | `detail_editable = day >= today ∧ reservation.detail edit` → 표에 `data-day-res-bookable` · 우클릭 [예약 변경]·[예약 취소] | `dev:backend/day/services/reservations.py:114` · `dev:backend/day/templates/partials/reservations_parts.html:106-107` · `:77` |
| 웹 JS | 회색 면 위 = [+] 점선 없음 · 누름 없음(`resSlotAt` 이 회색이면 null) | `dev:day.js:3835-3872`(회색 판정 `:3859-3864`) · [+] `:4703-4708` · 누름 `:4446-4462` |
| 웹 JS — 등록 창 달력 | 지난 날 못 고름 · 이번 달 앞으로 못 넘김 | `dev:day.js:2423-2427` · `:2441-2445` |
| 서버 검증 | 등록 창 열기 · 등록 · 변경 = 지난 **날짜** 409 `reservation_past_date` · **같은 날 지난 시각은 서버가 안 막음** | 창 `dev:services/reservation_detail.py:359-362`(새) · `:396-397`(변경) · 등록 `dev:services/reservation_book.py:202-203` · 변경 `dev:services/reservation_writes.py:165-166` |
| 서버 검증 — 지난 날짜 방문의 **모든 쓰기** | 접수 · 취소 · 옮기기 · 의사 지정 등 `writable_visit` 을 거치는 쓰기 전부 409 | `dev:backend/day/services/reservation_write_base.py:364-365` |
| 화면 글자 · 테스트 | 회색 · bookable · past 기대 | `tests/day/test_reservation_rules.py`(10곳) · `tests/day/test_reservation_queries.py`(4) · `tests/day/web/test_reservations_screen.py`(4) · `tests/day/web/test_reservation_book_screen.py`(2) · `tests/day/board/test_reservation_writes_flow.py`(1) · `tests/day/test_agency_day_*`(2) · `tests/day/board/test_reservation_app_displays.py`(1) |
| 앱 | [+] 없음(읽기 전용). 회색은 서버 `graySpans` · `timeGraySpans` 를 그대로 그림 | `dev:app/lib/ui/reservation_screen.dart:3` · `dev:app/lib/ui/reservation_table.dart:397` · `:432` · 모델 `dev:app/lib/model/reservation.dart:52-59` · 계약 `dev:backend/day/schemas/reservations.py:34` · `:181` · `:189` |
| 같은 회색을 쓰는 다른 화면 | 에이전시 시간표가 `board.gray_spans`(지난 시간 포함)로 「닫힘」 줄을 판정 | `dev:backend/day/policies/agency_day.py:70-94` · day.js 에이전시 표 `:9109-9130` |
| 스펙 문장 | 「지난 날짜는 [+] 없음」 · 「회색 면 = 운영 전 · 지난 시간」 · 「예약일 = 지난 날 못 고름」 · D46 | `spec-006:221-226`(U-3) · `:352`(U-10) · `:668`(케이스) · `spec-007:249`(U-1 예약일 달력) · `spec-007:422-` 「단계 × 날짜 경계 표」 · `spec-003` U-25(`:652`) |

**KOS 가 지난 시각 예약을 받나**

- `상담대기.har` · `상담대기2.har` 의 `reserve` 는 시작 시각이 요청 시각보다 **5분 앞**이었고 **200** 이었다(정책 무시 플래그 없음). 같은 날 「지금 든 칸」 예약은 받는다는 근거다.
- 몇 시간 전 · **지난 날짜** 예약을 KOS 가 받는지는 **확인 안 됨**(HAR 없음 · 실물 쓰기 금지). 받더라도 DAY 서버가 지난 날짜 방문의 쓰기를 전부 막으므로(`reservation_write_base.py:364`) 그 예약은 취소 · 접수 · 변경을 할 수 없다.

---

## 4. Q4 (B2 카드 메뉴)

**답.**
- 메뉴 상자: `dev:backend/day/templates/partials/reservations_dialogs.html:62-69` `context_menu()`. 줄 = [예약 변경] · [예약 취소] · [동행 추가] + 빈 하위 상자 `[data-day-res-ctx-sub]`(`:68`).
- 「동행 추가」 팝오버(지금 옆에 뜨는 상자): 내용 = `dev:backend/day/templates/partials/reservations_ctx_companions.html:1-17`. 경로는 `GET /reservations/visits/{id}/companions`(`dev:backend/day/routers/reservation_detail.py:61` · `:261`)이고, 후보 원천은 모달 「동행」 줄과 같다(`dev:services/reservation_detail.py:260-300` `_companions`). 빈 목록 글자 「같은 시간 예약 없음」은 이미 있다(`ctx_companions.html:9`).
- JS: 열기 · 자리 · 닫기 = `dev:day.js:4135-4215`(하위 열기 `resCtxSubOpen :4149-4163` · 오른쪽에 붙임 / 넘치면 왼쪽 `resCtxSubPlace :4164-4169` · 호버로 열림 `:4181-4189` · 저장 뒤 닫고 표 다시 받기 `:4190-4198` · 누름 `:4466-4470`). CSS 자리 = `dev:backend/day/styles/app.css:7733-7742`(`.day-res-ctx__sub` 메뉴 오른쪽 + 4px).
- **회색 이유**: **진짜 `disabled`** 다(글자색만 다른 게 아님). 우클릭 때 카드의 `data-day-res-ctx-on` 에 없는 줄을 `b.disabled = true` 로 끈다(`dev:day.js:4206-4209`). 회색 글자는 `:disabled` CSS(`app.css:962-965` · `:7728-7731`)다. 켜는 조건(서버 → 템플릿, `reservations_parts.html:77`):
  - [예약 변경] · [예약 취소] = `detail_editable`(오늘 · 앞날 ∧ `reservation.detail` edit) **∧ 카드 상태 `reserved`**
  - [동행 추가] = `companion_editable`(오늘 · 앞날 ∧ `reservation.companion` edit) ∧ 취소 · 노쇼 아님
  - → 접수 뒤 카드 · 지난 날 카드 · 권한 없는 직무에서는 두 줄이 회색이다. 사용자 스크린샷이 어떤 카드였는지는 **확인 안 됨**.
- 테스트 · 스킬: `.agents/skills/verify-day-web/features/reservations.md:12`(RV-06 「우클릭의 `동행 추가` 하위 메뉴」). 하위 메뉴 HTML 을 기대하는 백엔드 테스트는 grep 에서 안 나왔다.
- 스펙: `spec-007:414-420` U-11 「동행 추가 = 메뉴 안 하위 메뉴(한 단계 더 · … 화면 오른쪽이 넘치면 왼쪽)」 · `spec-006:139` · `:335` · `:389`.

---

## 5. Q5 (D1 예약 상태 바닥 [상담사 선택] · [관리실 선택])

**답.**
- **바닥 버튼 조건**: `dev:reservations_detail.html:286-302`. `pick_open = ed.consult_pick or ed.consult_live` · `picks = pick_open or s not in ("reserved","reception")`. `consult_pick = write ∧ 지난 날 아님 ∧ stage ∈ (reserved, reception)`(`dev:backend/day/policies/reservation_detail.py:127`)이라, **예약 단계(오늘 · 앞날)에서 두 버튼이 보인다**.
- **[접수]의 KOS 쓰기 = `recept` 하나뿐**이다. `POST …/reception`(`dev:routers/reservation_detail.py:454-466` · 폼 값을 읽고 버림 `_form_or_empty`) → `dev:backend/day/services/reservation_care_writes.py:142-155` → `ReceptWriteData` 한 건(KOS `schedule/v1/commands/recept` — `emr/kos/writes.py:96`). 예약 상태의 [접수] 버튼에는 `hx-include` 가 없다(`reservations_detail.html:307`).
- 예약 상태에서 고른 상담사 · 관리실은 **화면에만 남는다**. 모달을 다시 그릴 때 되살리고(`dev:day.js:2921-2990` `resSnapshot` / `resKeep` · B16 · `spec-007:265`), 접수 상태의 [상담 대기]·[시술 대기]가 `hx-include` 로 보낸다(`reservations_detail.html:310-311` → `…/consultation-waiting` · `…/procedure-waiting`).
- **접수 상태 바닥에 같은 버튼이 이미 있는가** = 있다. 같은 `picks` 조건에 `reception` 이 들어 있고 `send_waiting`(오늘 ∧ 접수) 이면 [상담 대기]·[시술 대기]도 같이 나온다(`:288` · `:308-311`). 테스트 `tests/day/web/test_reservation_detail_stages_screen.py:127-146`(접수 바닥 = 상담사 선택 → 상담 대기 순서).

**예약 상태에서 빼면 바뀌는 곳 전수**

| 층 | 자리 |
|---|---|
| 템플릿 | `reservations_detail.html:287-288`(조건) · 주석 `:47-51` · `:286` 「예약 · 접수 = 고름」 |
| 서버 플래그(바꿀지 정할 것) | `policies/reservation_detail.py:69` · `:127` `consult_pick`(예약 · 접수 둘 다) |
| JS — 화면 값 되살리기 | `day.js:2921-2990`(예약 → 접수로 넘기는 값이 없어짐. 코드는 그대로 둬도 됨) |
| 테스트 기대값 | `tests/day/web/test_reservation_detail_screen.py:54`(가짜 값 예약 단계 `consult_pick: True`) · **`:345-346`**(예약 단계에서 「상담사 선택」·「관리실 선택」 보임) |
| 화면 글자 대조표 | `tests/architecture/test_screen_copy.py:431-432`(글자는 남으므로 그대로) |
| 스펙 | `spec-007:299-317` U-5(「언제 고치나 — **예약 · 접수 = 고름**」 `:313` · 「시술만 진행 … 예약 단계에서도」 `:305`) · `spec-007` 단계 × 날짜 경계 표(`:422-`) · 케이스 매트릭스 |
| 앱 | 영향 없음(바닥 줄 자체가 없음 — `spec-003:675`) |

참고: 예약 단계 · **앞날** 모달은 [접수] 버튼도 없다(`today` 일 때만). D1 뒤에는 앞날 예약 모달에 바닥 줄이 아예 없을 수 있다(`has_right` · `picks` · `procedure_only` 가 모두 거짓 — `:291-296`). 시안에서 볼 자리다.

---

## 6. Q6 (R2 · D3 「지정원장」)

같은 뜻 글자 전수(「담당의」는 뜻이 달라 따로 적었다).

| 화면 | 지금 글자 | 자리 |
|---|---|---|
| 웹 예약 등록 칸 이름 · 콤보 aria-label | 「지정 의사」 | `dev:reservations_book.html:131` · `:133` · 머리 주석 `:5` |
| 웹 예약 상세 줄 이름 | 「의사 지정」 | `dev:reservations_detail.html:184` |
| 웹 예약 상세 값 버튼 title | 「의사 지정 바꾸기」 | `dev:reservations_detail.html:188` |
| 웹 토스트 | 「의사 지정 · {값}」 | `dev:backend/day/routers/reservation_detail.py:112` |
| 앱 예약 상세 줄 이름 | 「의사 지정」 | `dev:app/lib/core/reservation_copy.dart:98`(`resDoctor`) · 쓰는 곳 `dev:app/lib/ui/reservation_detail.dart:398` |
| /agency 칸 이름 | 「지정 원장」(띄어 씀) | `dev:backend/day/presentation/agency_text.py:100` |
| 예약 요청 창 · 스레드 | 「원장/상담사」(같은 값 묶음 줄) | `dev:reservations_request_window.html:53` · `reservations_request_thread.html:28` · `agency_text.py:66` |
| 이전 방문 카드 | **「지정 의사」 류 글자 없음.** 줄 = 예약 담당 · 상담 · 시술 · 받은 시술 · 수납 · 귀가 사유 | `dev:reservations_detail.html:90-112` |
| 테스트 기대값 | 「지정 의사」 · 「의사 지정」 · 「의사 지정 ·」 · 「의사 지정 바꾸기」 | `tests/architecture/test_screen_copy.py:212` · `:267` · `:271` · `:299` · `tests/day/web/test_reservation_book_screen.py:209-210` · /agency 「지정 원장」 `tests/architecture/test_agency_screen_copy.py:22` |
| 스펙 | 「지정 의사」·「의사 지정」 | `spec-007:173` · `:252` · `:256` · `:290` · `spec-003:675`(「의사 지정 고르기」) · `spec-008` 에이전시 글자 목록 |
| 코드 주석 · docstring(사용자에게 안 보임) | 「지정 의사」·「의사 지정」 | `schemas/reservation_detail.py:73`(API 설명) · `dtos/emr_writes.py:158` · `:178` · `:223` · `policies/permissions.py:19` · `services/reservation_writes.py:101` 등 |

**뜻이 다른 「담당의」 — D3 대상인지 확인 필요**: 현황판 카드 「담당의 {이름}」(시술 대기 · 진행의 시술 담당 원장 — `dev:reservations_parts.html:89` · 앱 `reservation_copy.dart:43` · `reservation_table.dart:88`) · 고객 목록 필터 「담당의」(`customer.assigned_doctor_id` — `customer_filters.html:26`) · 시술 현황 「담당의 미정」(앱 `copy.dart:135`). 모두 「예약에 지정한 원장」이 아니다.

---

## 7. Q7 (D4 [문진 QR] · [여권 스캔])

**답.**
- 표시 조건: `dev:backend/day/policies/reservation_detail.py:104-134` `editable()`.
  - `qr = can_detail ∧ 오늘 ∧ stage ∈ (reserved, reception) ∧ not questionnaire_done`(`:123`)
  - `scan = can_detail ∧ 오늘 ∧ stage ∈ (reserved, reception) ∧ 외국인 ∧ 신분 미확인`(`:124`)
  - `questionnaire_done = 그 고객 마지막 문진 있음 ∧ 기간 안 지남`(`dev:services/reservation_detail.py:168-179` · `questionnaire_reads.last_of :37-53` · `expired :56-61` · 기간 env `day_questionnaire_valid_months = 6` `dev:backend/common/config.py:232`)
- **재진 · 6개월 경과 고객에게 지금 [문진 QR]이 뜨나 = 뜬다.** 초진 / 재진 조건이 없고, 6개월이 지나면 `questionnaire_done = False` 가 된다(F4 그대로). 문진이 한 번도 없는 재진(「작성 필요」)에도 뜬다. 단, **오늘 ∧ 예약 · 접수 단계**에서만이다.
- 지금 자리: 이름 줄 오른쪽 `display_buttons(d, ed)`(`dev:reservations_detail.html:120-123`) · 매크로 `dev:reservations_display.html:27-44` · 진행 줄 `display_progress`(`:55-93`, 이름 줄 바로 아래 `reservations_detail.html:125`).
- 옮길 줄: 신분확인 `reservations_detail.html:131-140` · 초진 문진 `:141`.
- 앱: 버튼 셋은 서버 `actions` 만 본다(`dev:backend/day/schemas/reservation_detail.py:349-353` `questionnaireQr = ed.qr` · `passportScan = ed.scan`) → `dev:app/lib/ui/display_flows.dart:25-45`(`DetailButtons`) · 자리 = 상세 머리 고객 상자 `dev:app/lib/ui/reservation_detail.dart:155` · `:243-251` · `:349`. 조건은 서버 하나라 함께 바뀐다. 앱 버튼 자리를 옮길지는 결정표에 없다(§13).
- 스펙: `spec-007:272` U-3 「[문진 QR] · [여권 스캔] … 보이는 조건」 · `:276-283` 고침 8 F4 표 · `spec-007:179` RD-02 · `spec-003:676`(U-26 버튼 자리 「RD-02」).

---

## 8. Q8 (D5 고객 정보 수정)

**답.**
- `dev:backend/day/services/customer_personal.py:42-85` `queue()` 가 보낼 수 있는 것은 셋이다.
  1. `passport`(봉함) = **여권 칸 7** — 성 · 이름(여권) · 여권번호 · **국적 · 생년월일 · 성별** · 만료일(`dev:backend/day/emr/normalized_identity.py:30-39` · 반영 `customer_personal.py:127-135`)
  2. `language` = KOS 고객 언어(`:66-68` · 반영 `:165-166`)
  3. `profile`(봉함) = `name` · `name_pronunciation` · `language` · `email` · 주소 3칸 · **휴대폰(국가번호 + 번호)** · SNS(`dev:backend/day/emr/kos/mapper_personal.py:8-57`)
  - KOS 경로 = `visitor/v2/commands/update-visitor-personal-information`(개인정보 키 전부 + 바뀐 칸 — `dev:backend/day/emr/kos/identity.py:33` · HAR `고객정보 수정.har` · `국적_언어_여권번호변경.har` 200 · 몸통 키 = id · name · phoneticName · dateOfBirth · gender · registrationNumber · foreignRegistrationNumber · passportNumber · passportSurname · passportGivenNames · address · nationality · language)
- **부르는 곳(웹 진입점 있음)**:
  - **고객 차트 「기본 정보」 편집**(12-08 dev `d1daab4c`) — `GET/POST /customers/{id}/chart/info`(`dev:backend/day/routers/customer_profiles.py:20` · `:59-160`) → `dev:backend/day/services/customer_profile.py:195-257 save()` → `customer_personal.queue(profile=…)`(`:241-251`). 고칠 칸 = 본명 · 한국어 발음 · 고객 언어 · 국가번호 · 휴대폰 · SNS · 이메일 · 주소(`dev:backend/day/templates/partials/customer_info_editor.html:42-62` · 한도 `customer_profile.py:36-48`). **생년월일 · 성별 · 국적은 이 편집에 없다.**
  - 여권 스캔(앱) `dev:backend/day/services/passport_scan.py:427` → `passport=`
  - ext 고객 언어 `dev:backend/day/services/ext_writes.py:230` → `language=`
- **D5 칸 ↔ 경로**

| D5 칸 | DAY 칸 | KOS 경로 | 있는 웹 입구 |
|---|---|---|---|
| 성명(여권) | **`customer.name`**(예약 상세 「성명(여권)」이 `customer.name` — `dev:services/reservation_detail.py:198-199`) | `profile.name` | 고객 차트 「본명」 |
| 연락처(국가번호 + 번호) | `phone_country_code` · `phone_number` | `profile` | 고객 차트(국가번호 = **글 칸** `customer_info_editor.html:50`) |
| 생년월일 / 성별 | `birth_date` · `gender` | **`passport`** 경로 | 없음 |
| 국적 | `nationality` | **`passport`** 경로 | 없음 |
| 통역 | (새 FK · T2) | KOS 안 보냄 | 없음 |

- 「성명(여권)」이라는 이름과 달리 KOS 여권 성 · 이름(`passport_surname` · `passport_given_names`)이 아니라 `name` 을 보여 준다. D5 가 어느 칸을 고치는지 정해야 한다(§13).
- **성명을 고치면 신분확인 · 여권 스캔 기록에 닿는 곳**: 신분확인은 「그 고객 마지막 `identity_check` 가 confirmed」만 본다(고객 단위 — `spec-007:837-` 고침 10 ⑦). 이름 · 국적을 바꿔도 기록을 다시 보지 않으므로 「O」가 그대로 남는다. 국적을 바꾸면 `is_domestic` 판정이 바뀌어 신분확인 체크(내국인) ↔ [여권 스캔](외국인)이 서로 바뀐다(`policies/reservation_detail.py:121` · `:124`). 여권 스캔 결과가 `apply_passport` 로 국적 · 생년월일 · 성별을 덮는다(`customer_personal.py:127-135`) — 나중 쓰기가 이긴다.
- **국가번호 · `phoneFormat` 부품**: `dev:backend/day/static/day.js:3240` `phoneFormat` · `:3275` · 등록 창 국가번호 콤보 + 입력 `dev:reservations_book.html:58-69`(`data-day-phone-box` · `data-day-phone` · 국가번호 → 국적 짝 `:60-65`) · 서버 정규화 `dev:backend/day/policies/phone.py` `normalize_phone`(고객 차트 저장이 씀 `customer_profile.py:145`) · 목록 `rules.DIALS` · `NATIONS`(`services/reservation_detail.py:330-333`) · 고객 문진 웹 `day.js:7819`.
- 스펙: `spec-007:267-284` U-3(새 동작) · `spec-000` §2.2.4 · §2.2.6 `visitor_personal`(쓰는 곳 목록에 「웹 예약 상세」 더함 — `spec-000:377` 줄이 ext 언어 예) · 고객 차트 편집은 스펙 근거 **확인 안 됨**(45a2e7e3 에서 grep 안 나옴 — dev 에만 있는 기능일 수 있음).

---

## 9. Q9 (D6 제출 시각)

「제출됨 · HH:MM」에는 원천이 둘이다.

| 글자 | 원천 | 만드는 곳 |
|---|---|---|
| 「초진 문진」 줄 「제출됨 · HH:MM」 | 그 고객 **마지막 문진** `submitted_at`(방문 무관) | 서버 `dev:backend/day/services/questionnaire_reads.py:74`(`"time": …%H:%M`) · 웹 `dev:reservations_display.html:95-100` · 앱 JSON `dev:schemas/reservation_detail.py:39-40`(`submittedAt` · `time`) · `:271-272` · 앱 `dev:app/lib/ui/reservation_detail.dart:325-330` · 글자 `dev:app/lib/core/reservation_copy.dart:83` |
| 진행 줄 「고객이 입력 중 · HH:MM」 · 「제출됨 · HH:MM」 | **오늘 띄운 요청**의 `opened_at` · `closed_at` | 서버 `dev:backend/day/services/displays.py:572-573`(`openedClock` · `closedClock` — 웹 전용) · 웹 `dev:reservations_display.html:68-69` · 앱 `dev:app/lib/ui/display_flows.dart:87-88`(앱이 ISO 로 `hm()`) · 글자 `reservation_copy.dart:156` · `:83` |

- 테스트 기대값: `tests/day/web/test_reservation_detail_display_screen.py:61`(「고객이 입력 중 · 10:03」) · `:89` · `:93` · `:98` · `:115` · `:122`(「제출됨 · 10:05」) · `tests/day/test_display_rules.py:309`(`"time": "10:00"`) · 앱 `app/test/ui/reservation_ui_test.dart:175` · `:190` · `app/test/model/reservation_model_test.dart:86-88` · 화면 글자 대조 `tests/architecture/test_screen_copy.py:304-305`.
- 스펙: `spec-007:281` F4 표(「오늘이 아닌 날 제출의 날짜 글자 = **OQ-D48**」) · `:997`(케이스) · `:1258`(OQ-D48 — 열린 채) · `spec-003:674` · `:677`(U-26 글자). → D6 이 OQ-D48 을 닫는다.
- 날짜 꼴: 결정표는 「2026.11.30 14:46」이다. 같은 꼴의 `dotted()`(`%Y.%m.%d` — `policies/reservation_detail.py:219-220`)가 이미 있다.

---

## 10. Q10 (T 통역 언어)

**지금 있는 언어 코드 셋 — 전부**

| 셋 | 코드 | 자리 | 뜻 |
|---|---|---|---|
| 대행사 요청 `interpreter_language` | en · ja · zh · zh-Hant · th · vi · yue(7) | `dev:schemas/ext_reservation_request.py:25` · 이름표 `dev:policies/reservation_request.py:22-30` · 에이전시 순서 `dev:presentation/agency_text.py:9-17` · `spec-008:623` · `:631-` | 통역 필요 언어 |
| 통역 기능 `APP_LANGS` | en · ja · zh · zh-Hant · th · vi · yue(7) | `dev:backend/day/policies/interpret/languages.py:19` · 앱 `dev:app/lib/interpret/langs.dart:14-23` | 실시간 통역 |
| 직원 `interpreting_languages`(`StaffLanguage`) | ja · en · zh · yue(4) — **PG enum `staff_language`** | `dev:backend/day/enums/staff.py:21-25` · `dev:models/staff.py:29` · `:70` · migration `0043_staff_languages` · 화면 이름 `presentation/staff_settings.py:43`(= `LANGUAGE_NAMES`) | 직원이 통역할 수 있는 언어(12-08 dev `1473c524`) |
| KOS 고객 언어 `customer.language` | KOS 값 그대로(`ko` 등) · 고객 차트 고르기 = ko · en · ja · **zh-CN** · **zh-yue** · es · th · ru · id · ms · vi · mn · uz · nl · de · pt · etc(17) | `dev:models/customer.py:62` · `dev:services/customer_profile.py:49-67 LANGUAGES` · 표시 이름 `dev:presentation/customer.py:26-40` · HAR `국적_언어_여권번호변경.har`(`language`) | 고객이 쓰는 언어(KOS) |
| 문진 언어 | ko · ja · zh-Hans · zh-Hant · en · id | `dev:backend/day/policies/questionnaire.py:19` · 고르기 `:106-113`(KOS `language` → 국적 → en) | 문진 양식 언어 |

- T1 네 언어(영어 · 일본어 · 중국어 · 광둥어) = **`en · ja · zh · yue`** 다. 대행사 요청 · `APP_LANGS` · `StaffLanguage` 셋 다 같은 코드다 → T2 「코드 = `interpreter_language` 와 맞춤」은 그대로 된다.
- KOS 고객 언어(`zh-CN` · `zh-yue`) · 문진 언어(`zh-Hans`)와는 코드가 다르다.
- **고객 모델**: `dev:backend/day/models/customer.py:33-106`(통역 칸 없음 · `language` = KOS 사본). **마지막 alembic head = `0043_staff_languages`**(`dev:backend/migrations/versions/20261208_0043_staff_languages.py` · 앞 = `0042_staff_away`).

**「통역필요」를 추정해 그리는 곳 — 전수**

| 자리 | 지금 |
|---|---|
| 웹 예약 상세 | `dev:reservations_detail.html:130`(외국인이면 `{국적} / 통역필요`) · `foreign` 판정 `:37` |
| 앱 예약 상세 | `dev:app/lib/ui/reservation_detail.dart:316-318` · `:354` · 글자 `reservation_copy.dart:73-74` |
| 테스트 기대값 | 웹 `tests/day/web/test_reservation_detail_screen.py:319-320`(「TW / 통역필요」) · 앱 `app/test/ui/reservation_ui_test.dart:132`(「미국 / 통역필요」) · 글자 대조 `tests/architecture/test_screen_copy.py:422` |
| 스펙 | `spec-007:273`(U-3 국적/통역 — 「외국인 = `{국적} / 통역필요`」) · `spec-003:673`(U-26) |

**추정이 아닌 통역 표시(저장값 기반)**: 예약 요청 창 「통역」 `reservations_request_window.html:54` · 목록 `<i>통역</i>` `reservations_request_list.html:24` · 서버 `services/reservation_request_reads.py:91-92` · `:196` · `:362` · 에이전시 화면 `day.js:8497-8502`.

**고객 차트 · 고객 목록의 통역 표시**: 「통역」 표시는 없다. 대신 **「고객 언어」(KOS `language`)** 가 있다 — 차트 머리 배지 `{국적}/{언어}`(`dev:customer_chart_header.html:28-29` · 비면 「언어 미확인」) · 기본 정보 「고객 언어」(`customer_info.html:50`) · 편집(`customer_info_editor.html:45`). 고객 목록(`customers.html`)에는 언어 · 통역 표시가 grep 에 안 나왔다.

---

## 11. Q11 (스펙 영향 — 결정별)

| 결정 | 문서 · 절 |
|---|---|
| R1 | `spec-007` U-1(`:249` 예약 시간 글자) · RB-06(`:173`) |
| R2 · D3 | `spec-007` U-1(`:252` 지정 의사) · RB-06(`:173`) · U-4(`:290` 의사 지정 · 알림 글자) · 바꾸기 모드(`:256`) · `spec-003` U-26(`:675`) · `spec-008` 에이전시 글자 목록(「지정 원장」 띄어쓰기) · 화면 글자 대조표 |
| R3 | `spec-007` U-1(새 칸 · `:253` 예약 메모 「희망 시술 · 예산도 여기에」 · D10 · RB-08 「뺌」 `:174` 뒤집힘) · §3 「KOS 쓰기 — 동작별」(`:763-` W2 몸통에 안 넣음) · `spec-000` visit(새 칸 — 기존 `desired_discharge_at` `:775` 과의 관계) · customer(통역 FK) · `spec-008` RQ28 메모 합치기와의 관계 |
| B1 | `spec-006` U-3(`:221-226` 회색 = 운영 전 · 지난 시간 한 덩어리) · U-10(`:352` 「지난 날짜는 [+] 없음」) · §3 화면이 읽는 칸 · 계약(`gray_spans` · `time_gray_spans`) · 케이스 매트릭스 `:668` · `spec-007` U-1(`:249` 지난 날 못 고름) · 단계 × 날짜 경계 표 · D46 · 케이스 매트릭스 · `spec-003` U-25(`:652` 앱 회색) · `spec-008`(에이전시 시간표가 같은 회색을 씀) |
| B2 | `spec-007` U-11(`:419` 하위 메뉴) · `spec-006` `:139` · `:335` · `:389`(동행 입구 설명) |
| D1 | `spec-007` U-5(`:313` 「예약 · 접수 = 고름」 · `:305`) · 단계 × 날짜 경계 표 · 케이스 매트릭스 |
| D4 | `spec-007` U-3(`:272`) · RD-02(`:179`) · 화면 구성 · `spec-003` U-26(`:676` 자리) |
| D5 | `spec-007` U-3(새 동작) · §3 API 계약(새 경로) · KOS 쓰기 동작별 · 케이스 매트릭스 · `spec-000` §2.2.4 · §2.2.6 `visitor_personal`(웹 예약 상세 입구 더함) · `spec-003` U-26(앱은 읽기 전용 — 버튼 없음 명시) |
| D6 | `spec-007` U-3 · F4 표(`:281`) · OQ-D48(`:1258` 닫음) · 케이스 `:997` · 고침 6 규칙 7(진행 줄 글자) · 앱 JSON 짝(`time` 칸) · `spec-003` U-26(`:674` · `:677`) |
| D7 · T1~T5 | `spec-000` 새 표(통역 언어) · customer(FK) · `spec-007` U-3(`:273` 국적/통역) · `spec-003` U-26(`:673`) · `spec-008` §3 「통역 언어 이름표」(`:631-` — 코드 원천을 새 표로 할지) · 직원 `interpreting_languages`(`spec-000` 45a2e7e3 에 grep 안 나옴 — 스펙 근거 **확인 안 됨**) |

---

## 12. Q12 (12-08 이후 변경 — 기준판 `d3a54894` ↔ `origin/dev` `ec663a8b`)

`git diff --stat d3a54894 origin/dev`(예약 화면 관련 템플릿 · 정책 · 서비스):

| 파일 | 바뀐 것 | 커밋 |
|---|---|---|
| `reservations_detail.html` (+15 −7) | ① 바닥 [관리실 ▴] 목록 = **공용 방 고르기(`partials/room_picker.html`)** — 구역 탭 · 줄 「{사용}/{정원}」 · 「사용 가능 / 사용 불가」(막지 않음) · 머리 「{구역} · 빈 방 n개」 없앰 ② 오른쪽 「수납 요청」 조각(`reservations_payment_requests.html`) 없앰 | `20bf1827`(#336 시술실 관리) · `c446bd65`(Charty 수납 묶음) |
| `room_picker.html` (+27 새) | 방 고르기 공용 매크로 | `20bf1827` |
| `reservations_parts.html` (+26 −14) | 오른쪽 패널 「원내 현황」 고객 카드 3벌(이름 \| 국적 · 경과 분 · 영문 성명 · 방 줄 · 「실장 · 원장」) | `20bf1827` |
| `services/reservation_detail.py` (−2) | 수납 요청 값 뺌 | `c446bd65` |
| `reservations_book.html` · `reservations_display.html` · `reservations_dialogs.html` · `reservations_ctx_companions.html` · `policies/reservation_detail.py` | **변경 없음** | — |

- 기준판 쪽 파일: `reference/2026-12-03-day-design/pages/status/reservation-board/`에 `res-detail-room.html`(옛 관리실 목록) · `res-detail-payreq-open.html`(dev 에서 없어진 수납 요청) · `reservations-here.html`(옛 원내 현황 카드)이 있다.
- **판단 재료**: 예약 등록 창 · 우클릭 · 상세 고객 칸 · 예약 정보 칸은 기준판과 dev 가 같다. 다른 곳은 상세 **바닥 관리실 목록**, **오른쪽 수납 요청**(dev 에서 없어짐), **원내 현황 카드** 셋이다. D1(바닥) · D4 · D5(고객 칸)를 그릴 때 이 셋만 dev 기준으로 맞추면 된다.

---

## 13. 정할 것 (결정표로 못 닫는 것만 · 추천 한 줄씩)

1. **귀가희망시각을 담을 칸** — 기존 `visit.desired_discharge_at`(KOS 동기화가 덮음) vs DAY 새 칸. → 추천: 「KOS 안 보냄」을 지키려면 **새 칸**으로(같은 칸이면 다음 동기화에 KOS 값(null)으로 덮인다).
2. **R3 값 · 통역을 새 예약에 붙이는 때** — `visit`(· 새 고객이면 `customer`)는 KOS 확인 뒤 생긴다. → 추천: 쓰기 기록(event payload)에 담았다가 확인 순간 붙인다(`reservation_request_settle._link_visit` 꼴). 확인 실패면 버린다.
3. **기존 고객에 통역을 등록 창에서 고를 때 반영 시점** — 바로 DAY 저장 vs 예약 확인 뒤. → 추천: DAY 전용 값이니 바로 저장한다(예약 실패와 무관).
4. **대행사 요청 경로의 희망시술 · 통역** — 지금은 KOS 메모에 합쳐 보낸다(RQ28). R3 이후에도 그대로 둘지, 확정할 때 새 DAY 칸 · 고객 통역 FK 에도 옮길지. → 추천: 메모 합치기는 그대로 두고, 확정할 때 새 칸에도 복사한다(같은 값이 상세에 보이게).
5. **KOS `language`(고객 언어)와 새 통역 언어의 관계** — 고객 차트에 「고객 언어」가 있고 문진 언어를 이 값으로 고른다. → 추천: 둘은 다른 칸으로 둔다(T2 그대로). D5 편집에서는 KOS `language` 를 건드리지 않는다. 화면 이름은 「통역」/「고객 언어」로 겹치지 않게.
6. **직원 `interpreting_languages`(PG enum 4)** — 새 언어 테이블과 맞출지. → 추천: 이번엔 그대로 둔다(코드 값이 같음). 언어를 늘릴 때 FK 로 옮기는 건 OQ 로 남긴다.
7. **새 언어 테이블 범위** — 병원별인지 공통인지(T1 「배포 불필요」). → 추천: 공통 표 + 시드 4행(대행사 7코드와 관계는 §13-8).
8. **대행사 `interpreterLanguage` 7코드 vs 새 표 4행** — ext 계약은 7개를 받는다. → 추천: ext 계약은 그대로 둔다. 새 표에 없는 코드(zh-Hant · th · vi)가 오면 고객 FK 는 비운다(T5 「추정 채움 안 함」과 같은 원칙).
9. **D5 「성명(여권)」이 고치는 칸** — `customer.name`(지금 표시값) vs KOS 여권 성 · 이름. → 추천: 지금 보이는 값 = `name` 을 고친다(`profile` 경로 · 고객 차트와 같음).
10. **D5 생년월일 · 성별 · 국적** — `passport` 경로(여권 스캔과 같은 봉함 경로)를 웹에서도 쓸지. → 추천: 쓴다(이미 확인 · 반영이 됨). 한 [저장]이 `profile` + `passport` 를 **한 쓰기 행**에 담는지는 SPEC 에서 정한다.
11. **D5 뒤 신분확인 「O」** — 이름 · 국적을 고쳐도 남는다. → 추천: 그대로 둔다(고객 단위 기록 · D5 「신분확인 안 고침」과 맞음).
12. **D5 권한 · 상태** — 「모든 상태에서 보임」이지만 지난 날 · 취소 · 노쇼에서도 KOS 쓰기를 허용할지(지금 상세 쓰기는 지난 날 409). → 추천: 고객 쓰기는 방문 날짜와 무관한 고객 단위 쓰기라 `reservation.detail` edit 만 본다(고객 차트 편집과 같은 조건 `customer_profile.can_edit`).
13. **B1 회색 나누기** — 「지난 시간」 회색과 「운영 밖 · 쉬는 시간 · 휴무」 회색을 계약에서 나눌지(웹 · 앱 · 에이전시가 같이 씀). → 추천: `gray_spans` 는 「닫힘」만으로 두고 `past_spans`(또는 `now_min` 으로 화면이 칠함)를 따로 싣는다. 에이전시는 지난 시각을 이미 따로 빼므로(`agency_day.py:92`) 영향 없음을 시험으로 막는다.
14. **B1 지난 날짜 예약 뒤의 쓰기** — 지난 날짜 방문은 서버가 모든 쓰기를 막는다(D46). 지난 날짜로 만든 예약을 바로 취소 · 접수할 수 있게 열지. → 추천: 「만들기」만 연다. 나머지(D46)는 그대로 두고 SPEC 에 명시한다. KOS 가 지난 날짜를 받는지 데모 실물 확인을 SPEC 앞에 한 번 한다.
15. **B1 등록 창 달력** — 지난 날 못 고름(`day.js:2441-2445`). [+]로 지난 날짜 창을 열면 달력도 열지. → 추천: 연다(B1 「지난 날짜도 같은 규칙」).
16. **B1 · 지난 날 우클릭 [예약 변경]·[예약 취소]** — 같은 `detail_editable` 를 쓴다. → 추천: [+]용 플래그를 따로 만들고 우클릭은 그대로 둔다.
17. **D4 · D6 앱** — 앱 상세도 버튼을 줄 오른쪽으로 옮길지, 날짜 + 시각 글자를 쓸지(D6 「웹 · 앱」은 명시, D4 는 없음). → 추천: D4 도 앱을 같이 옮긴다(앱 상세 = 「웹 모달 상자 순서」 `spec-003:673`).
18. **D6 진행 줄** — 「고객이 입력 중 · HH:MM」은 오늘 띄운 요청이라 날짜가 늘 오늘이다. 「같은 꼴」을 적용할지. → 추천: 결정표대로 날짜 + 시각(일관성).
19. **D3 「담당의」** — 현황판 카드 「담당의」 · 고객 필터 「담당의」는 뜻이 다르다. → 추천: D3 범위 밖(바꾸지 않음). 시안에서 한 줄로 확인한다.
20. **D3 띄어쓰기** — 「지정원장」(결정표) vs /agency 지금 「지정 원장」. → 추천: 결정표대로 「지정원장」으로 통일한다(/agency 포함).

---

## 14. 결정표 가정이 틀린 곳

1. **「KOS 예약 쓰기 칸 = 시간 · 그룹 · 원장 · `funnel` · `reservationMemo`」(코디 확인 사실)** — 실제 KOS `reserve` 는 `desiredDischargeDateTimeUtc` · `requestedProcedures` · `counselor` · `consultationRequired` · `sedationRequired` 도 받는다(`예약등록.har` 200). DAY 는 `desiredDischargeDateTimeUtc` 를 일부러 막아 두었다(`writes.py:109`). 그리고 `visit.desired_discharge_at` 이 이미 KOS 값으로 채워진다(`mapper.py:595` · `sync_tables.py:226`). → R3 「귀가희망시각 = DAY DB · KOS 안 보냄」은 가능하다. 다만 **기존 칸을 쓰면 동기화와 부딪친다**(§13-1).
2. **「KOS HAR 에 통역 칸 없음」** — 통역 칸은 없다(맞음). 그러나 KOS 고객에는 **`language`** 칸이 있고(`update-visitor-personal-information` 몸통), DAY `customer.language` 로 동기화 · 고객 차트에서 편집되며, 문진 언어를 고른다. 결정표에는 이 칸이 없다(§13-5).
3. **R1 「목록 간격 = 그룹 시간 단위」 · 「지난 시각도 목록에 보임」** — dev 웹에서 이미 그렇다(`reservation_detail.py:315` · `_book_values` 에 지금 시각 거름 없음). 바뀌는 것은 구간 글자뿐이다. 사용자가 본 「간격이 다름」의 원인은 **확인 안 됨 — DB 필요**(그룹 간격 값 · 그룹을 고르기 전 목록이 빈 것일 수 있음).
4. **B1 「배경만 달리해 지난 시간으로 보이게」** — 지금 「지난 시간」은 「운영 밖 · 쉬는 시간 · 휴무」와 **한 회색 덩어리**로 계약에 실린다(`policies/reservations.py:129-161` `_merge` · 앱 · 에이전시도 같이 씀). 배경만 바꾸는 일이 아니라 **계약 분리**가 필요하다. 또 「지난 날짜도 같은 규칙」은 D46(지난 날 = 쓰기 전부 409 · `reservation_write_base.py:364`)과 부딪친다(§13-13 · 14).
5. **D1 「[상담사 선택]·[관리실 선택]이 [접수] 때 같이 보내는 체인」(브리프 Q5 가정)** — [접수]는 KOS `recept` 하나만 보낸다. 고른 값은 화면에 남았다가 접수 상태의 [상담 대기]·[시술 대기]에서 보내진다. 예약 상태에서 빼도 **서버 쓰기는 바뀌지 않는다**(템플릿 조건 · 테스트 기대값 · 스펙 문장만 바뀐다).
6. **D3 「이전 방문 카드에도 이 말이 있다」** — 이전 방문 카드에는 「지정 의사」 류 글자가 없다(`reservations_detail.html:90-112`). /agency 는 이미 「지정 원장」(띄어 씀)이다.
7. **D4 「문진 QR 은 작성 필요 · 6개월 경과면 재진에도 보임」** — 지금도 그렇다(초진 조건 없음 · F4). 바뀌는 것은 **자리**뿐이다. 단, 오늘 ∧ 예약 · 접수 단계일 때만 보인다는 조건은 그대로다.
8. **D5 「KOS 쓰기 = 기존 `services/customer_personal.py`」** — 맞다. 다만 이름 · 연락처는 `profile` 경로, 생년월일 · 성별 · 국적은 `passport` 경로로 **두 경로**다. 웹 입구는 고객 차트에 이미 있다(이름 · 연락처만 · 12-08 dev `d1daab4c`).
9. **D6 원천(`questionnaire_reads.py:39` · `displays.py:571`)** — 줄 번호가 조금 다르다. 시각을 만드는 곳은 `questionnaire_reads.py:74`(초진 문진 줄)와 `displays.py:572-573`(진행 줄)이다. 앱은 진행 줄 시각을 서버 글자가 아니라 ISO 에서 직접 만든다(`display_flows.dart:87-88`).

---

## 15. 확인 안 됨 목록

- `reservation_group.interval_minutes` 실제 값 · 사용자가 본 그룹 — DB 필요
- KOS 가 몇 시간 전 · 지난 날짜 `reserve` 를 받는지 — HAR 없음(같은 날 5분 전 200 만 있음) · 실물 쓰기 금지
- DAY 가 `desiredDischargeDateTimeUtc` 를 막은(`BANNED_TOP`) 이유 — 주석 · 커밋에 근거 없음
- 사용자 스크린샷의 회색 우클릭 줄이 어떤 카드 · 날짜 · 권한이었는지
- 고객 차트 「기본 정보」 편집 · 직원 통역 언어의 스펙 근거 — `45a2e7e3` 스펙에 grep 안 나옴

무관한 기존 실패: 해당 없음(테스트를 돌리지 않음 — 조사 판).
