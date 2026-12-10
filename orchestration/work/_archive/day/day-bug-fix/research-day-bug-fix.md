# research — DAY dev 피드백 3건 원인 · 고칠 자리 (read-only)

- 코드 = CENTURION_DAY `62ae72a5`(origin/dev · #354 뒤) — 아래 `파일:줄` 은 전부 이 sha
- 스펙 = mediness `origin/main` `products/day/20-spec/`
- DB = dev(`day_dev` 스키마) SELECT 만 · 로그 = `day-vm` `docker logs`(dev api · listener · worker) · 시각은 KST

## 3줄 요약

1. **바운스** — 웹 셸은 짙은 남색(`.day-app` `--day-secondary`)인데 그 뒤 `html, body` 바탕이 흰색(medikit.css)이고, `html`/`body` 와 주 스크롤 상자 어디에도 `overscroll-behavior` 가 없다. 그래서 맥 Chrome 의 고무줄 스크롤이 안쪽 상자 끝에서 문서까지 이어지면 흰 바탕이 드러난다. 예약 현황만이 아니라 `.day-app` 셸을 쓰는 화면 전부가 같은 구조다. 앱(Flutter)은 physics 를 지정한 곳이 0곳이라 iOS 기본(Bouncing)이고, 튕기는 것은 목록 하나뿐이다(페이지 전체가 아님).
2. **예약 카드** — 지금은 `이름` / `국적 · 수납 필요` / `담당자` + 오른쪽 위 「초진」 모양이다. **「재진」이 없는 것은 스펙(R11 「재진은 표시 안 함」)대로이고 버그가 아니다.** 영어 이름은 조회 행(`Customer.name`)에는 있지만 카드 DTO 로 넘어오지 않는다. `is_new` 는 null(모름)을 false 로 접는다. 사용자가 말한 배치를 **그대로** 쓰는 부품은 웹 · 앱 어디에도 없다(가장 가까운 것 = 원내 현황 카드 `inhouse_card`).
3. **[수납하기] 없음** — 추가된 블랙필(수납필요)이 이미 산 「라라필」과 **같은 상품 옵션**이라, 미수 ⓑ 가 R54(「살아 있는 수납 건에 같은 옵션이 있으면 안 셈」) 규칙으로 0이 된다. 그 수납 건은 선불카드로 다 낸 상태라 ⓐ 도 0이다. 버튼은 `미수 > 0` 일 때만 나오고, 경고는 `payment_required` 플래그만 본다. 그래서 「경고는 뜨는데 금액 0 · 버튼 없음」이 동시에 나온다. 단계와는 관계없다. 「시술 전」은 DAY 가 강제 완료를 10:52:08 에 받기 **전**(10:51:14)에 모달을 그렸기 때문이다. 지금 DB 는 `done` 이다.

---

## 1번 — 스크롤 끝 바운스 · 흰 배경

### 1-1. 왜 흰 배경인가 (근거)

| 층 | 바탕 | 근거 |
|---|---|---|
| `html, body` | **흰색** `var(--ms-white)` | `backend/day/static/medikit.css:19` `html, body { margin: 0; background: var(--ms-white); … }` |
| DAY 가 `body` 에 더한 것 | 글자색만 — 바탕 · overscroll 없음 | `backend/day/styles/app.css:269-271` |
| `.day-app`(셸) | 짙은 남색 `--day-secondary: #000a14` · `height: 100vh` · `min-width 1280` · `min-height 720` | `app.css:333-338` · `app.css:44` · `app.css:125-126` |
| `.day-main` | 흰색 · `overflow: clip` · 둥근 모서리 | `app.css:383-390` |

- `overscroll-behavior` 는 `app.css` 에 4곳만 있다. 모두 좁은 상자이고 `html` · `body` · 주 스크롤 상자에는 없다 — `.day-res-cats__in`(x · `app.css:3954`) · `.cc-order-content`(`app.css:5476`) · `.day-settings-table-scroll`(inline · `app.css:11337`) · `.day-settings-modal__body`(`app.css:11474`) · `.day-res-side .day-hb-detail .day-res-req__list`(`app.css:12051`). `medikit.css` 에는 0곳(grep 0). `day.js` · `medikit.js` 에도 overscroll 처리가 없다(`day.js` 의 `wheel` 2건은 다른 용도).
- `app.css:1444` 주석 「끝이거나 스크롤이 없으면 판이 스크롤한다(개정 ⑬ — overscroll 기본 auto)」 — 판 카드 안쪽 스크롤이 끝나면 바깥으로 넘기는 체인을 **일부러** 켜 둔 자리다. 판(`.day-board`)에서 다시 바깥(문서)으로 넘어가는 것을 막는 설정은 없다.
- 그래서 안쪽 스크롤 상자가 끝에 닿으면 ① 그 상자 자신이 튕기고(→ sticky 머리 줄이 같이 튕김 = 「테이블 헤더가 튕김」) ② 남은 스크롤이 문서(루트)로 이어져 문서가 튕기면서 `.day-app` 밖의 흰 `html/body` 가 보인다.
- **확인 안 됨**: 사용자 창 크기에서 루트 문서가 실제로 스크롤 가능한지(`.day-app` `100vh` 에 `min-height 720` · `min-width 1280` 이라, 창이 그보다 작으면 body 가 스크롤된다). 맥 Chrome 이 스크롤할 수 없는 루트도 고무줄로 튕기는지는 실기 확인이 필요하다. 코드로는 「막는 설정이 없다」까지만 말할 수 있다.

### 1-2. 웹 화면별 스크롤 주체 (전수 — `app.css` 의 `overflow:auto|scroll` · `sticky` · `100vh/dvh` 선택자 전부를 화면에 대응)

| 화면(템플릿) | 셸 | 스크롤 주체 | 지금 overscroll | 바운스가 문서까지 가나(코드 근거) |
|---|---|---|---|---|
| 예약 현황 `/reservations`(`reservations.html` → `reservations_parts.html` board) | `.day-app` | `.day-res-scroll`(absolute inset 0 · `overflow:auto` · `app.css:3350-3354`), 머리 줄 `.day-res-col-head` sticky(`app.css:3380-3381`), 시간 칸 `.day-res-times` sticky(`app.css:3411-3412`) · 오른쪽 패널 `.day-res-notice__in`(`3818`) · `.day-res-in`(`4029`) · `.day-res-req__list`(`9089`) | 없음(`.day-res-cats__in` 가로만 contain · 원내 현황 상세 목록만 contain) | 감 — **사용자 제보 화면** |
| 예약 상세 · 등록 모달(`reservations_detail.html` · `reservations_book.html`) | 모달 | `.day-res-dt__left/right`(`7102` · `7112`) · `.day-res-dt__mbox`(`7293`) · `.day-res-bk__body`(`7912`) · `.day-res-who__list`(`8122`) · `.day-rs-order-list`(`11890`) | 없음 | 감(모달 안 끝 → 문서) |
| 시술 현황 `/board`(`board.html` → `board_main.html`) | `.day-app` | `.day-inbox`(`app.css:490-493`) · `.day-board`(`497-501`) · 카드 `.day-card__scroll`(`1445-1448` · 체인 일부러 켬) · 인박스 탭 sticky(`789-790`) · 호출 목록 `.day-call__list`(`2481`) · 차트 모달 `.day-chart__body`(`2160`) | 없음 | 감 |
| 원내 현황 `/hospital-board` | `.day-app` | `.day-board`(도면 `hospital_board_plan.html:10`) · `.day-res-in`(`hospital_board_side.html:25`) · 방 카드 `.day-card__scroll` | 상세 목록 하나만 contain(`12051`) | 감 |
| 고객 차트 `/customers…`(`customer_chart.html`) | `.day-app` · `100dvh`(`app.css:340-343`) | `.cc-list`(`4145`) · `.cc-side`(`4607`) · `.cc-scroll`(`4638`) · `.cc-filter-box`(`4838`) · `.cc-note-box`(`5367`) · `.cc-order-content`(`5475`) · `.cc-order-history ol`(`5518`) · `.cc-catalog-list`(`11012`) | `.cc-order-content` 만 contain | 감(나머지 상자) |
| 설정(시술실 · 직원) `room_settings.html` · `staff_settings.html` | `.day-app` · `100dvh`(`app.css:11196-11197`) | `.day-page`(`11204-11207` `overflow:auto`) · 표 가로(`11335-11337`) · 모달 본문(`11470-11474`) | 가로 표 · 모달만 | 감(`.day-page` 세로) |
| 키트 · 권한 없음(`kit.html` · `forbidden_page.html`) | `.day-app` | `.day-kit`(`2688-2691`) | 없음 | 감 |
| 로그인(`login.html` — `block body` 덮어씀) | 셸 없음 · `.day-login min-height:100vh`(`2888-2892`) | body(문서) | 없음 | 문서 자신이 튕김. 바탕이 흰색이면 차이가 안 보일 수 있다(확인 안 됨) |
| 약관(`public_page.html`) | 셸 없음 · `.day-legal min-height:100vh`(`3017-3020`) | body | 없음 | 위와 같음 |
| 문진 `/q`(`questionnaire.html`) | 셸 없음 · `.day-q` · `.day-q__shell min-height:100vh`(`8461-8474`) · 머리 · 바닥 sticky(`8556-8557` · `8979-8980`) | body | 없음 | 문서 자신(태블릿 · 폰 Safari 포함) |
| 에이전시 `/agency`(`agency.html`) | 셸 없음 · `.day-ag-app height:100dvh`(`9810-9811`) | `.day-ag-side`(`9877`) · `.day-ag-sum`(`9926`) · `.day-ag-form`(`9964`) · `.day-ag-tv`(`10135`) · 좁은 화면 `@media (width<=900px)`(`10763` · `10932`) | 없음 | 감 |

### 1-3. 앱(Flutter)

- `physics` 지정 = **1곳뿐**: `app/lib/ui/reservation_screen.dart:317` `NeverScrollableScrollPhysics`(안쪽 GridView). `ScrollConfiguration` · `ScrollBehavior` 덮어쓰기 0곳, WebView 0곳(grep 0) → 나머지 스크롤 위젯은 **플랫폼 기본**(iOS = `BouncingScrollPhysics` · Android = Clamping + stretch).
- 스크롤 위젯 전수(`ListView` · `SingleChildScrollView` · `GridView` · `RefreshIndicator` — 40곳 · 22파일): chat 7파일(`chat_list_screen.dart:136-138` RefreshIndicator+ListView 등) · `notify/notification_screen.dart:140-142` · `ui/board_rooms.dart:62 · 76` · `ui/board_screen.dart:144 · 228 · 242` · `ui/chart_photos.dart:35` · `ui/chart_sheet.dart:320` · `ui/display_flows.dart:266 · 282` · `ui/doctor_picker.dart:133 · 350 · 352 · 354` · `ui/interpret_widgets.dart:49 · 167 · 349` · `ui/login_screen.dart:62` · `ui/qr_screen.dart:173` · `ui/reservation_detail.dart:269 · 280 · 283 · 291` · `ui/reservation_screen.dart:224 · 314` · `ui/reservation_table.dart:347 · 356` · `ui/room_move.dart:163` · `ui/room_screen.dart:197 · 203` · `ui/scan_screen.dart:381 · 427` · `ui/shell.dart:536`.
- 예약 표(태블릿) `reservation_table.dart:345-362`: 가로 `SingleChildScrollView` 안에 `Column[_head, Expanded(세로 SingleChildScrollView)]`. **머리 줄은 세로 스크롤 밖**에 있어서 세로로 튕길 때 머리 줄은 그대로이고 몸통만 튕긴다. 가로로 튕길 때는 머리+몸통이 같이 움직인다. 튕긴 자리에 보이는 것은 Scaffold 바탕 `Ms.gray100`(`ui/theme.dart:131`)이다. Flutter 는 문서 전체가 튕기는 구조가 아니다.
- **확인 안 됨**: 앱에서 「흰 배경」이 보이는지(사용자 확인 대기). 코드로는 「목록 단위 iOS 기본 바운스 · 바탕 회색 100」까지다.

### 1-4. 고칠 자리 후보 · 영향 (결정 안 함)

| 후보 | 자리 | 영향 |
|---|---|---|
| A. 공통 한 곳 — 루트 고무줄을 끔 | `app.css` 의 `html[data-product="crm"]` / `body` 에 `overscroll-behavior` | 셸을 쓰는 화면 전부 + 로그인 · 문진 · 에이전시까지 한 번에 바뀜. 안쪽 상자 자신의 바운스(헤더가 튕김)는 남는다(루트로 이어지는 것만 막음) |
| B. 공통 — 바탕색만 맞춤 | `html`/`body` 바탕을 셸 색(`--day-secondary`)으로 | 튕김은 그대로, 흰색만 안 보임. 셸이 없는 화면(로그인 · 문진 · 약관 · 에이전시)은 바탕이 따로 필요 |
| C. 화면별 — 주 스크롤 상자에 `contain`/`none` | 위 표의 상자들(`.day-res-scroll` · `.day-board` · `.day-inbox` · `.cc-*` · 설정 `.day-page` · `.day-ag-*`) | 상자마다 따로 고쳐야 하고 빠지기 쉽다. `.day-card__scroll` 은 「판으로 넘김」(개정 ⑬)을 일부러 켠 자리라 같은 값을 주면 그 동작이 깨진다 |
| D. 앱 | `MaterialApp` `scrollBehavior` 하나(`app/lib/app.dart:315`) 또는 위젯별 `physics` | 앱 전체 스크롤 느낌이 바뀜. iOS 관례(바운스) 포기 여부 |

- 스펙에 없음: mediness `products/day/20-spec/` 에서 `overscroll` · `바운스` · `튕` grep 0.

---

## 2번 — 예약 카드 배치

### 2-1. 예약 카드가 쓰이는 표면 (전수)

| 표면 | 부품 | 근거 |
|---|---|---|
| 웹 예약 현황 표 | Jinja `card()` 매크로 | `backend/day/templates/partials/reservations_parts.html:73-97` · 호출 `:143` |
| 웹 — 옮기기 끌기 유령 카드 | 위 카드 DOM 복제 | `backend/day/static/day.js:4067-4073` |
| 웹 — 예약 등록 미리보기 카드 | `<template data-day-res-ghost>`(이름 · 초진만) | `backend/day/templates/reservations.html:34` · `day.js:4075-4080` |
| 앱 태블릿 예약 표 | `ResvCardView` | `app/lib/ui/reservation_table.dart:66-160` · 사용 `:498` |
| 앱 폰 예약 목록 | 같은 `ResvCardView`(`width == null`) | `app/lib/ui/reservation_screen.dart:236` |

웹 · 앱 다른 화면에서 이 카드 부품을 쓰는 곳은 없다(`card(` · `ResvCardView(` grep).

### 2-2. 지금 배치 (웹 · 앱 같음)

```
1줄  이름(= name_pronunciation or name)                    [초진]  ← 초진만 · 오른쪽 위
2줄  국적 · [수납 필요]
3줄  상담사/담당의 {이름|미정}   ← 상담 단계 = 상담사 · 시술 대기 · 진행 = 담당의 · 그 밖 줄 없음
```
- 웹: 이름 `reservations_parts.html:82` · 국적+수납 필요 `:83-86` · 담당자 `:88-90` · 초진 `:93`
- 앱: 이름 `reservation_table.dart:108-117`(1줄 말줄임) · 국적+수납 필요 Row `:119-127` · 담당자 `:128-129` · 초진 `:155`
- 이름 = `visit.name_pronunciation or visit.name` → 한국 발음 우선(`backend/day/policies/reservations.py:318`)

### 2-3. 표면 × 상태 (지금 그리는 것)

| 상태 \ 표면 | 웹 표 | 웹 유령 · 미리보기 | 앱 태블릿 | 앱 폰 |
|---|---|---|---|---|
| 직원 있음(상담 · 시술 단계) | 3줄 「상담사/담당의 이름」 | 복제면 같음 · 미리보기는 없음 | 같음 | 같음 |
| 직원 없음 / 다른 단계 | 3줄 없음(상담 · 시술 단계인데 이름 없으면 「미정」) | — | 같음 | 같음 |
| 수납필요 | 2줄 국적 뒤 「수납 필요」 | 복제면 같음 | 같음(`soft()` 빨강) | 같음 |
| 초진(`is_new = true`) | 오른쪽 위 「초진」 | 미리보기 = 새 고객이면 「초진」 | 같음 | 같음 |
| 재진(`false`) · 모름(null) | **아무것도 없음** | 없음 | 없음 | 없음 |
| 이름 김 | `.day-res-card__name` 글자 자름(`app.css:3586-3591` 부근 `overflow:hidden; text-overflow:ellipsis`) | 같음 | 1줄 말줄임 | 1줄 말줄임 |
| 취소 · 노쇼 · 귀가 | 흐림 · 배지 회색(스펙 006 L274-276) | — | 같음 | 같음 |

### 2-4. 「다른 시술 카드」 부품 — 사용자가 말한 배치를 그대로 쓰는 부품은 **없다**

| 후보 | 지금 배치 | 사용자 배치와 다른 점 |
|---|---|---|
| 원내 현황 카드 `inhouse_card`(`reservations_parts.html:247-278` · 예약 현황 오른쪽 「원내 현황」 탭 + 원내 현황 상세 `hospital_board_detail.html:18`) | 1줄 `이름 + 국적(sub)` · [수납 필요] · 단계 칩 · 분 / 2줄 영어 이름(`english_name != name` 일 때) / 3줄 예약시각 · 방 / 상담 · 금액 줄 | **가장 가까움**(이름+국적 한 줄 · 영어 이름 둘째 줄). 초진/재진 없음, 수납 필요가 1줄에 있음, 직원은 「상담」 kv 줄 |
| 원내 현황 도면 방 카드(`hospital_board_plan.html:38-46`) | `이름 국적` / 영어 이름 / [수납 필요] / 단계 · 분 / 직원 줄들 | 줄 순서 다르고 뱃지 없음 |
| 시술 현황 판 카드 고객 줄(`board_parts.html:141-147` `customer()`) | `이름 발음 [수납 필요]` / 성별 · 나이 · 국적 | 국적이 바이탈 줄 |
| 앱 `CustomerName`(`app/lib/ui/widgets.dart:535-550`) | `이름  발음`(2줄까지 넘김) | 이름+발음만 |

→ **정할 것**: 사용자가 가리킨 「다른 시술 카드」가 어느 화면의 카드인지 확인 필요(코드에서는 특정할 수 없음). 재사용한다면 웹은 `inhouse_card` 의 1·2줄 마크업 · 클래스(`.day-res-in-card__name` · `__sub` · `__full`), 앱은 표 카드 크기(폭 `resCardW` · 높이 = 예약 길이 비례)가 달라 `ResvCardView` 안에서 다시 짜야 한다.

### 2-5. 필요한 값 5개 — 지금 카드 데이터에 있나

카드 DTO = `ReservationCardData`(`backend/day/dtos/reservation.py:135-158`), 원료 행 = `ReservationVisitRowData`(`dtos/reservation.py:53-75`), 조회 = `queries/reservations.py:140-200`.

| 값 | 카드 DTO | 원료 행 · 조회 | 앱 모델 `ResvCard` |
|---|---|---|---|
| 국적 | `nationality`(이름으로 바꾼 글자 · 없으면 "") ✓ | `Customer.nationality` | `nationality` ✓(`app/lib/model/reservation.dart:81 · 112`) |
| 영어 이름 | **없음** | 원료 행 `name` = `Customer.name` 에 **이미 있음**(`queries/reservations.py:181`) · 카드는 `name_pronunciation or name` 하나로 합쳐 버림(`policies/reservations.py:318`) | 없음 |
| 담당 직원 | `staff{role, name}` ✓ — 단, 상담 단계 · 시술 대기 · 진행에서만(`card_staff` · 스펙 006 「담당자 한 줄」 표) | `info_counselor_name` · 원장 판정 | `staff` ✓ |
| 초진/재진 | `is_new: bool` — **null(모름)을 false 로 접음**(`policies/reservations.py:320` `visit.is_new is True`) | `Visit.is_new`(bool\|None · `dtos/reservation.py:63`) · KOS `visitor.isNew`(`emr/kos/mapper.py:618`) | `isNew: _v(m,'is_new') == true`(`model/reservation.dart:113`) — 같이 접음 |
| 수납필요 | `payment_due` ✓ = 취소 · 노쇼 아님 ∧ 살아 있는 작업 중 `payment_required` 하나라도(`policies/reservations.py:324` · `queries/reservations.py:140-144`) | — | `paymentDue` ✓ |

- 참고: 고객 단위 `customer.is_new` 도 따로 있다(`models/customer.py:126-127`, 시점이 다름). 홍길삼은 방문 `is_new` = 11-20 · 11-23 방문만 true, 나머지 false(DB).

### 2-6. 재진 뱃지가 안 보이는 원인

- **스펙대로다**: DAY-SPEC-006 L272 「초진 배지 = `visit.is_new = true`. `false` · null 은 아무것도 안 보인다(시안 「재진은 표시 안 함」 L371 · R11)」, L799 「초진만 배지(재진 표시 없음)」. 템플릿 `reservations_parts.html:93` · 앱 `reservation_table.dart:155` 모두 초진만 그린다.
- 재진을 그리려면 카드가 **재진(false)과 모름(null)을 구분**해야 하는데, 지금 DTO 가 둘을 false 로 합친다(위 2-5). 예약 상세는 이미 셋을 구분해 그린다(`reservations_detail.html:164` · 앱 `reservation_detail.dart:360-361`).

---

## 3번 — 귀가 대기에서 추가한 수납에 [수납하기] 없음

### 3-1. 원문 — dev DB(SELECT 만) · 방문 = 홍길삼(차트 573) 12-10 10:30 예약 · 방문 id `e8a1429f…`

방문: `flow_step = procedure_done`(귀가 대기) · `flow_step_at 10:25:10` · `reservation_status = received` · `is_new = false`.

`visit_task`(살아 있는 것 6줄):

| seq | kind | 상태 | 제목 / 옵션 | `payment_required` | 옵션 id | 시술권 | 생김 | 완료 |
|---|---|---|---|---|---|---|---|---|
| 1 | etc(방 배정) | done | — | f | — | — | 10:22:33 | 10:23:01 |
| 2 | procedure | done | 호박필 / 호박필 1회 | f | `b3ff2603` | 있음 | 10:23:07 | 10:24:30 |
| 3 | procedure | done | 블랙필 / **라라필** | f | **`5ede815a`** | 있음 | 10:23:07 | 10:24:30 |
| 4 · 5 | etc(방 배정) | done | — | f | — | — | 10:24:31 · 10:24:54 | 10:24:52 · 10:25:10 |
| **6** | procedure | **done** | 블랙필 / **라라필**(상품 「세라미크 명동점 12월 겨울이벤트」) | **t** | **`5ede815a`(seq 3 과 같음)** | **없음** | **10:25:29** | **10:52:08** |

`purchase` 1건(`74c4c08f…`) — `accepted` · `not_in_process` · 10:23:40 생성:

| 항목 | 옵션 id | 가격 | 살아 있음 |
|---|---|---|---|
| 호박필(겨울이벤트) | `12690bb8` | 108,900 | 지워짐 |
| 호박필 1회 | `b3ff2603` | 165,000 | ✓ |
| **라라필**(겨울이벤트) | **`5ede815a`** | 108,900 | ✓ |

`purchase_transaction` 1건 — **273,900 · `approved` · `prepaid_card`** · 10:24:16.

→ 「추가 수납」(seq 6)은 **귀가 대기(10:25:10) 19초 뒤 KOS 작업으로** 들어왔고(`payment_required = t`), **수납 건(purchase)은 새로 생기지 않았다.** KOS 의 「수납필요 라라필」이 DAY 에는 이 작업 한 줄로만 있다.

### 3-2. KOS 원문이 DAY 에 들어왔나 (로그 · 시각)

- 강제 완료: dev listener 분 요약 `events=updated:2`(10:51:15 ~ 10:52:15 구간 · 로그 10:52:15) → seq 6 `completed_at = 10:52:08` · `updated_at 10:52:08`. **DAY 에 도착했다.**
- 예약 상세 GET(`/reservations/visits/e8a1429f…`, dev api access log): 10:25:05 · 10:25:13 · 10:25:38 · 10:26:08 · **10:51:14** · **10:52:18**. 귀가 대기 POST `/board/visits/…/home` 10:25:11.
- worker 로그에는 이 방문 id 가 없다(0건). 동기화는 병원 단위 태스크(`sync_schedules_hospital`)로만 남는다.
- KOS 원문(응답 JSON) 스냅샷은 DAY 에 저장되지 않는다 — **「추가 수납하기」를 KOS 가 어떤 구조(새 구매 필요 · 같은 옵션 2회차)로 들고 있는지는 확인 안 됨.** 받아야 할 것: 이 방문의 KOS `schedule` 응답 중 `tasks[]`(seq 6 의 `paymentRequired` · `productOption` · `ticket`) 와 구매(`purchases[]`) 원문 1회 — 조회 전용 · 데모 키로, 코디 결정 뒤에(이번엔 KOS 로그인 안 함).

### 3-3. 코드 추적 — 「경고 O · 금액 0 · 버튼 X」가 동시에 나오는 이유

| 화면 칸 | 판정 | 이 방문 값 | 근거 |
|---|---|---|---|
| 경고 「수납되지 않은 금액이 있습니다」 | `warn = payment_required ∧ stage ∈ {procedure_done, completed}` · `payment_required` = 살아 있는 작업 중 플래그 하나라도 | seq 6 `t` ∧ 귀가 대기 → **켜짐** | `policies/reservation_treatments.py:37 · 272` · `services/reservation_detail_care.py:103-114` · `reservations_detail.html:328` |
| 상품 합계 | 살아 있는 항목 `base_price` 합 + `due_tasks_amount`(같은 옵션 제외) | 165,000 + 108,900 + 0 = **273,900** | `reservation_treatments.py:252-257` · `reservation_amounts.py:91-97` |
| 수납 완료(`received`) | 거래 합 중 **선불카드 제외**(R49) | 선불카드뿐 → **0** | `reservation_amounts.py:78-85` |
| 미수 ⓐ | 수납 건마다 max(0, 항목 합 − 거래 합(선불 포함)) | 273,900 − 273,900 → **0** | `reservation_amounts.py:86` |
| 미수 ⓑ | 수납필요 작업 중 **살아 있는 수납 건에 같은 옵션이 없는 것**만 (옵션가+VAT)×횟수 | seq 6 옵션 `5ede815a` 가 수납 건 항목에 있음 → **제외 → 0** | `reservation_amounts.py:42-49 · 71-77 · 87` (스펙 R54) |
| 총 수납 금액 | received + unpaid | **0** | `reservation_amounts.py:88` |
| [n원 수납] 버튼 | `show_payment = collection ≠ hidden ∧ ed.payment_button(오늘 ∧ 시술 대기~귀가 대기) ∧ (button == paying ∨ unpaid > 0)` 그리고 단계 ∈ 시술 대기 · 진행 · 귀가 대기 | unpaid 0 · paying 아님 → **없음** | `reservations_detail.html:352-353 · 399` · `policies/reservation_detail.py:78 · 87 · 142` · `reservation_treatments.py:258-263` |

→ **경고는 플래그(작업 줄)를 보고, 버튼 · 금액은 돈(수납 건 · 옵션)을 본다.** 같은 옵션 두 번째 회차를 새로 추가하면 R54 의 「같은 옵션이면 이미 낸 것」 가정이 틀린다. 그래서 플래그는 켜지는데 금액은 0이 된다. 이 방문은 선불카드로 결제해서 「총 수납 금액 · 수납 완료」도 0으로 보였다(R49 설계 — 수납 = 그날 실입금).

- 스펙 대조: 버튼 표 = DAY-SPEC-007 L408-415(「미수 > 0 → [{미수}원 수납]」 · 「미수 0 ∧ 결제총액 0 → 버튼 없음」) — **코드는 스펙대로**다. 문제는 미수 정의 R54(DAY-SPEC-006 L109 · L460 · L467 「살아 있는 수납 건(상태 무관)에 같은 상품 옵션이 있으면 ⓑ 에서 뺌 — 결제 뒤 `payment_required` 가 늦게 꺼질 때 다시 세지 않으려고」)가 「같은 옵션 추가 회차」를 구분하지 못하는 데 있다.
- **스펙 ↔ 코드 어긋남(별건)**: 경고 단계 — DAY-SPEC-007 L389 「`payment_required` 켜지면 경고 · 단계 무관 · 시안의 귀가 대기 · 귀가에서만 경고는 따르지 않는다(D31 → R42)」 ↔ 코드 `WARN_STAGES = {procedure_done, completed}`(주석 「사용자 『시안 그대로』 — R42 단계 무관은 따르지 않음」 · `reservation_treatments.py:37 · 270-272`, `55e60aa4` #280 부터). 어느 쪽이 최신 결정인지 **확인 안 됨**.

### 3-4. 두 번째 블랙필이 「시술 전」이었던 이유

- 모달 시술 목록 = 그 방문 작업 스냅샷(`queries/reservation_treatments.py:389-423` `snapshot_rows` → `policies/reservation_treatments.py:198-219`) · 상태 = `done` 이면 시술 후, 아니면 시작 여부로 시술 중/전(`reservation_treatments.py:97-100`). 같은 `visit_task` 행을 읽으므로 매칭 문제는 아니다.
- DAY 가 강제 완료를 받은 시각 = **10:52:08**, 그 앞의 모달 그리기 = **10:51:14**. 사용자가 본 화면이 10:51:14 판이라면 그때 DB 는 아직 「시작 안 함」이었고 「시술 전」이 맞다. 10:52:18 GET 판부터는 「시술 후」가 나와야 한다(지금 DB = `done`).
- **확인 안 됨**: 사용자 스크린샷이 어느 GET 판인지. KOS 에서 강제 완료를 누른 시각과 DAY 도착(10:52:08) 사이의 지연. 열려 있던 모달이 SSE 로 다시 그려졌는지(10:52:18 GET 이 SSE 다시 그림인지 사용자가 다시 연 것인지 access log 로는 구분 안 됨).
- 어느 경우든 **버튼이 없는 것과는 무관하다** — 버튼 · 금액 판정에 작업 `status` 가 들어가지 않는다(3-3 표).

### 3-5. 조합 표 — 단계 × 수납 추가 시점 × 시술 완료 경로 × 추가 수납의 옵션

금액 · 버튼 판정에 들어가는 것 = 단계(버튼 자리 · 경고) · 수납 건 항목의 옵션 · 거래 · `payment_required` 작업 줄. **시술 완료 경로(DAY 버튼 · KOS 강제)와 수납 추가 시점은 판정에 직접 들어가지 않는다** — 결과를 가르는 것은 「추가된 수납필요 줄의 옵션이 이 방문의 살아 있는 수납 건에 이미 있나」와 단계다.

| 단계 | 추가 수납 줄 옵션 | 경고 | 미수(unpaid) | 버튼 | 사용자 기대(「수납필요면 단계 무관 버튼」)와 |
|---|---|---|---|---|---|
| 상담 대기 · 상담 | 새 옵션 | ✗(WARN_STAGES 밖) | (옵션가+VAT)×횟수 > 0 | ✗(PAY_STAGES 밖) | **어긋남** |
| 상담 대기 · 상담 | 이미 산 옵션 | ✗ | 0 | ✗ | 어긋남 |
| 시술 대기 · 시술 중 | 새 옵션 | ✗ | > 0 | ✓ [n원 수납] | 맞음(경고만 없음 — 스펙 L389 과 어긋남) |
| 시술 대기 · 시술 중 | **이미 산 옵션** | ✗ | **0** | **✗** | **어긋남** |
| 귀가 대기 | 새 옵션 | ✓ | > 0 | ✓ | 맞음 |
| 귀가 대기 | **이미 산 옵션(이번 제보)** | ✓ | **0** | **✗** | **어긋남 — 이번 버그** |
| 귀가(completed) | 새 옵션 | ✓ | > 0 | ✗(PAY_STAGES 밖 · 스펙 표 「귀가 = —」) | 어긋남(스펙대로) |
| 귀가 | 이미 산 옵션 | ✓ | 0 | ✗ | 어긋남 |
| 아무 단계 | 결제 직후 KOS 가 플래그를 늦게 끔(R54 가 막으려던 경우) | 귀가 대기 · 귀가면 ✓ | 0 | ✗ | R54 의 의도된 동작 — 바꿀 때 같이 봐야 함 |

- 「이미 산 옵션」에는 두 경우가 섞여 있다: ① 같은 옵션 **추가 회차**(이번 — 시술권 없음 · 구매 항목 `count 1`) ② **결제 뒤 플래그가 늦게 꺼짐**(R54). 지금 코드는 둘 다 0으로 본다. 둘을 가를 원천 후보(구매 항목 `count` 대 그 옵션 작업 줄 수 · 작업의 `ticket_id` 유무 · 작업 생성 시각 대 구매 · 거래 시각)는 있지만, 어느 것이 KOS 의미와 맞는지는 **KOS 원문 확인 전엔 확인 안 됨**.

### 3-6. 웹 · 앱이 같은 판단을 쓰나

- 금액 · 경고: 같다 — 앱 상세는 서버 `payment.{unpaid, warn, paymentRequired}` 를 그대로 받는다(`backend/day/schemas/reservation_detail.py:375-386` · `app/lib/model/reservation.dart:417-447` · `app/lib/ui/reservation_detail.dart:549-590`).
- 수납 **버튼**: 앱에는 **없다**(`app/lib` 에서 「원 수납」 · 「KOS에서 수납 중」 · 수납 링크 grep 0). 웹만 `reservations_detail.html` 에서 그린다.
- 같은 값을 쓰는 다른 표면(이번 방문도 똑같이 어긋남): 예약 표 카드 「수납 필요」 = 플래그(`policies/reservations.py:324`) → 켜짐 · 원내 현황 카드 「수납 필요」 배지 = 플래그(`policies/reservation_inhouse.py:182`)인데 금액 칸 「수납 필요」 = `visit_amounts`(`reservation_inhouse.py:106`) → 0 · 원내 현황 도면 = `hospital_board.py:356` 플래그 · 시술 현황 판 · 앱 방 카드 = `paymentRequired` 플래그(`app/lib/ui/board_rooms.dart:312` · `room_screen.dart:246`). → **플래그 표면은 「수납 필요」, 금액 표면은 0** 으로 화면끼리 서로 다르다.
- 상담 결제 넘김(`reservations_checkout.html` · `services/consultation_checkout.py:368-`)은 상담 결제 기록이 있을 때만 그려지는 별도 경로다. 이번 방문에 그 기록이 있는지는 확인 안 함.

---

## 정할 것

1. **바운스 고칠 단위** — 공통 한 곳(`html`/`body` overscroll, 또는 바탕색) vs 화면별 상자. 안쪽 상자 자신의 바운스(헤더 튕김)까지 막을지 · `.day-card__scroll` 의 「판으로 넘김」(개정 ⑬)은 지킬지.
2. **앱 바운스** — 사용자 확인 결과에 따라 손댈지 · 손댄다면 앱 전체 `scrollBehavior` vs 예약 표만.
3. **「다른 시술 카드」가 어느 카드인지** — 코드에 같은 배치 부품이 없다. 가장 가까운 것 = 원내 현황 `inhouse_card`.
4. **예약 카드 스펙 개정** — R11(재진 표시 안 함)과 스펙 006 카드 배치(L270-276 · L799)를 바꾸는 결정이 필요. 재진 뱃지의 null(모름) 처리(안 그림 / 「재진」으로 봄) · 직원 줄을 어느 단계에서 보일지(지금 상담 · 시술 단계만) · 영어 이름 = `Customer.name` 그대로인지(내국인은 한글 이름 = 발음과 같을 수 있음 → `inhouse_card` 처럼 같으면 안 그림?).
5. **미수 R54 를 어떻게 고칠지** — 「같은 옵션 추가 회차」와 「결제 뒤 플래그 늦게 꺼짐」을 가를 원천(구매 항목 `count` 대 작업 줄 수 / 작업 `ticket_id` 유무 / 시각 비교 / KOS 가 주는 다른 칸). 먼저 KOS 원문(3-2)을 받을지.
6. **버튼을 무엇에 묶을지** — 사용자 기대 「수납필요가 떠 있으면 단계와 상관없이」 → 버튼 조건을 플래그(`payment_required`)로 할지, 금액(미수)으로 할지. 플래그면 [n원 수납] 금액 글자가 0원이 될 수 있다(글자 정하기 필요). 단계 조건(`PAY_STAGES` 시술 대기 ~ 귀가 대기 · 스펙 007 U-9 표)도 넓힐지(상담 단계 · 귀가 포함).
7. **경고 단계 조건** — 스펙 007 L389(단계 무관)와 코드 `WARN_STAGES`(귀가 대기 · 귀가만) 중 어느 쪽이 맞는지.
8. **앱 수납 버튼** — 앱 상세에는 버튼이 아예 없다. 이번 범위에 넣을지.
9. **선불카드 결제 표시** — 총 수납 금액 · 수납 완료가 0원으로 보이는 것은 R49(실입금) 설계대로다. 사용자가 이것도 문제로 보는지 한 줄 확인.

## 고칠 자리 (후보 · 결정 전)

**백**
- `backend/day/policies/reservation_amounts.py:42-88`(미수 ⓑ · R54 같은 옵션 제외)
- `backend/day/policies/reservation_treatments.py:37 · 239-276`(warn · button 판정)
- `backend/day/policies/reservation_detail.py:78 · 86-88 · 142`(`PAY_STAGES` · `payment_button`)
- `backend/day/queries/reservation_treatments.py:426-525`(`payment_rows` — 구매 항목 `count` · 작업 `ticket_id` 를 더 읽어야 하면)
- `backend/day/policies/reservation_inhouse.py:106 · 182`(원내 현황이 같은 금액 · 플래그를 쓰므로 같이 바뀜)
- 예약 카드: `backend/day/dtos/reservation.py:135-158`(영어 이름 · is_new 세 값) · `backend/day/policies/reservations.py:316-330` · `backend/day/queries/reservations.py:150-185` · `backend/day/schemas/reservation*.py`(앱 JSON 계약 — 카드 필드 추가 시)

**웹**
- `backend/day/styles/app.css` — `html[data-product="crm"]`/`body`(L29 · L269) 또는 1-2 표의 스크롤 상자 · 예약 카드 `.day-res-card*`(L3570 부근 ~ 3620)
- `backend/day/static/medikit.css:19`(키트 — 「고치지 않음」 파일 · `app.css` 머리 주석. 덮기는 `app.css` 에서)
- `backend/day/templates/partials/reservations_parts.html:73-97`(카드) · 재사용 후보 `:247-278`(`inhouse_card`)
- `backend/day/templates/reservations.html:34`(미리보기 유령 카드 틀)
- `backend/day/templates/partials/reservations_detail.html:326-345 · 351-363 · 396-401`(경고 · 금액 · 버튼)

**앱**
- `app/lib/ui/reservation_table.dart:66-160`(`ResvCardView`) · `:345-362`(예약 표 스크롤)
- `app/lib/model/reservation.dart:76-116`(`ResvCard` — 영어 이름 · isNew 세 값)
- `app/lib/ui/reservation_detail.dart:549-600`(수납 칸 · 버튼 없음)
- `app/lib/app.dart:315`(`MaterialApp` — 전체 scrollBehavior 를 바꾼다면)

---

### 조사 메모

- DB 는 SELECT 만 했다. 규칙 위반 1건: `product_option` 표를 컬럼 확인 없이 쳐서 `column "product_title" does not exist` ERROR 1줄이 dev DB 로그에 남았다(약 11:56 KST · dayadmin). 쓰기는 없음.
- 데이터를 고치지 않았고, KOS 에 로그인하지 않았고, 로컬 스택을 띄우지 않았다. DB 터널(`ssh -N day-db`)은 조사 중에만 열고 끝나서 닫았다.

---

## 2차 — KOS 원문

지시서 `research-2-kos-raw-instructions.md`(사용자 승인 2026-12-10 · 데모 키). 앞 절은 고치지 않았다.

### 호출 (각 1회 · 2026-12-10 약 12:0x KST)

| 호출 | 경로 | HTTP | 비고 |
|---|---|---|---|
| 토큰 | 공개 `open/authorization/commands/exchange-token`(데모 키 `KOS_API_tenent_dev` · 운영 호스트 open-api 의 DEMO 테넌트) | 200 | 토큰 교환 — 참고 레포 notes 가 허용한 유일한 commands |
| 스케줄 상세 | 공개 `/schedule/open/v1/queries/get-schedule-detail` `{scheduleId}` | 200 · 11.7KB | id = DAY `external_ref`(visit) |
| 내원객 수납 목록 | 공개 `/purchase/open/v1/queries/get-purchase-summaries-by-visitor-id` `{visitorId}` | 200 · 37.2KB · 수납 10건 | id = DAY `external_ref`(customer). 이 방문에 **새 구매가 생겼는지** 보려고 id 지정형(`get-purchase-summaries`) 대신 내원객 단위로 받음 |

- **「GET 만」 해석**: KOS 공개 API 는 조회도 `POST …/queries/…` 본문 방식이라 HTTP GET 이 없다. **`/queries/` 경로만** 불렀고 commands(쓰기)는 토큰 교환 말고는 부르지 않았다. 내부 API · 시스템 계정 sign-in 은 쓰지 않았다(기기 자리 차지 없음). 공개 API 라 브라우저 UA 는 싣지 않았다(참고 레포 notes 「공개 API 에는 싣지 않는다」).
- 원문은 스크래치패드(권한 600)에만 두었다가 리포트를 쓴 뒤 지웠다. 키 · 토큰 · 이름 · 연락처는 출력 · 기록하지 않았다. 아래 id 는 앞 8자리만 적었다.

### 2-1. 스케줄 상세 `tasks[]` — 원문 칸 (필요한 칸만)

작업 칸 이름: `anesthesiaType · assigneeMemo · assignees · calledDoctors · completedDateTimeUtc · doctorCallDateTime · doctorMemo · doctors · etceteraConfiguration · memo · order · paymentRequired · procedureConfiguration{productOptionConfiguration{optionId, optionTitle, productTitle, procedure, unit, …} · ticketConfiguration{ticketId, round{total, current}} · medicalServiceConfiguration{…}} · readyDateTimeUtc · room · roomAssignedDateTimeUtc · sequence · status · title · translsMap · type · urgencyLevel`

| seq | type | status | title / optionTitle | productTitle | `paymentRequired` | optionId | `ticketConfiguration` | 완료(UTC) |
|---|---|---|---|---|---|---|---|---|
| 2 | PROCEDURE | DONE | 호박필 / 호박필 1회 | (빈) | false | `6a8d94af` | `{ticketId 4bb012f6, round {total 1, current 1}}` | 01:24:30 |
| 3 | PROCEDURE | DONE | 블랙필 / 라라필 | (빈) | false | **`6b081a3a`** | `{ticketId 6d7c10e9, round {total 1, current 1}}` | 01:24:30 |
| **6** | PROCEDURE | **DONE** | 블랙필 / 라라필 | 세라미크 명동점 12월 겨울이벤트 | **true** | **`6b081a3a`(seq 3 과 같음)** | **`{}`(비어 있음 — 시술권 없음)** | **01:52:08** |
| 1 · 4 · 5 · 7 | ETCETERA(방 배정) | DONE · DONE · DONE · READY | — | — | false | — | — | — |

- 스케줄 `purchaseIds` = **1건**(`e4f33069`) · `purchases` = 빈 배열.
- 「추가 회차」를 **직접** 말해 주는 칸(예: `additional` · `isExtra` · 「추가 수납」 상태)은 **없다**. 이 줄을 다른 줄과 가르는 원문 차이는 ① `paymentRequired = true` ② `ticketConfiguration` 이 비어 있음(`ticketId` · `round` 없음) ③ `productTitle` 이 채워져 있음(산 줄 seq 2 · 3 은 빈 값) — 셋이다.
- seq 7(방 배정 READY)은 DAY DB 에서 **11:57:04 KST** 에 생겼고, 지금 방문 `flow_step = procedure_waiting` 이다. 1차 조사(귀가 대기) 뒤에 이 방문을 시술 대기로 되돌린 조작이 있었던 것으로 보인다(누가 했는지는 확인 안 됨). 아래 결론에는 영향이 없다.

### 2-2. 「추가 수납하기」가 KOS 에서 무엇으로 있나

- **새 구매(미수납 purchase)는 없다.** 이 내원객의 수납 10건 중 12-10 생성은 `e4f33069` 하나뿐이다(`ACCEPTED · NOT_IN_PROCESS` · 01:23:40 UTC · 마지막 갱신 01:24:16). `INITIALIZED · PENDING` 3건은 모두 12-04 생성이라 다른 방문 것이다.
- `e4f33069` 의 `pendingItems` · `refundingItems` · `revokingItems` · `priceAdjustments` = 모두 0건.
- 항목 2건(`items[].optionConfiguration`):

  | 항목 | optionId | title / productTitle | `count` | `compositions` | 가격 |
  |---|---|---|---|---|---|
  | `3d909b1b` | `6a8d94af` | 호박필 1회 / 호박필 | 1 | 0 | 165,000 |
  | `48c45752` | `6b081a3a` | 라라필 / 세라미크 명동점 12월 겨울이벤트 | **1** | 0 | 108,900 |

- 거래 1건: `APPROVED · PREPAID_CARD` · 273,900 · 01:24:16 UTC(DB 와 같음).
- → **KOS 의 「추가 수납하기」(수납이 필요한 시술이 남아 있습니다)는 작업 줄 `paymentRequired = true` 로만 있다.** KOS 화면은 이 플래그로 띄우는 것이다(새 구매 행은 아직 없음). DAY 사본(`visit_task.payment_required = t` · `ticket_id` 없음 · 구매 1건)은 KOS 원문과 **같다** — 동기화가 빠뜨린 것은 없다.
- 옵션 `6b081a3a`(라라필) 대비: **산 횟수 = 1**(`e4f33069` 항목 `count 1` — 같은 옵션은 12-08 `0189fac6` 에도 있지만 다른 방문 수납) · **이 스케줄의 같은 옵션 작업 줄 = 2**(seq 3 시술권 1/1 사용 · seq 6 시술권 없음).

### 2-3. 결론 — ① 「같은 옵션 추가 회차」 vs ② 「결제 뒤 플래그 늦게 꺼짐」을 KOS 원문으로 가를 수 있나

| 원문 칸 | ① 추가 회차(이번 · 관측함) | ② 결제 뒤 늦게 꺼짐(R54 가 막으려던 것) | 가르나 |
|---|---|---|---|
| 작업 `paymentRequired` | true | true(한 주기 늦게 false) | ✗ — 둘 다 true |
| 작업 `ticketConfiguration` | **비어 있음** | **확인 안 됨**(관측 못 함 — 결제가 시술권을 발행해 작업에 붙인 뒤 플래그가 꺼지는지, 플래그가 먼저 꺼지는지 모름) | △ |
| 같은 옵션 산 `count` 대 같은 옵션 작업 줄 수 | 1 < 2 | 결제가 끝났으면 산 수 ≥ 작업 수(그 결제에 이 줄이 들어 있으므로) | **○(계산상)** — 「이 방문 수납 건의 같은 옵션 `count` 합 < 같은 옵션 작업 줄 수(취소 제외)」면 남은 줄이 미수 |
| 수납 건 `pendingItems` · 새 `INITIALIZED` 구매 | 없음 | 결제 진행 중이면 있음(이미 `paying` 으로 잡음) | ✗ — ① 에서 비어 있어 근거가 안 됨 |
| 작업 `productTitle` 채워짐 | 채워짐 | 확인 안 됨 | ✗ — 의미 불명(우연일 수 있음) |

- **결론: 부분적으로 가른다.** 원문으로 확실히 쓸 수 있는 것은 **「같은 옵션 산 횟수(`items[].optionConfiguration.count` 합) 대 같은 옵션 작업 줄 수」** 비교다. 이번 방문은 1 대 2 로 「1회분이 아직 안 산 것」이 드러난다. DAY 에는 이 둘이 이미 있다(`purchase_item.count` · `visit_task.product_option_id`). 다만 지금 `payment_rows` 는 `count` 를 읽지 않는다(`queries/reservation_treatments.py:463-479`).
- `ticketConfiguration` 비어 있음(= DAY `visit_task.ticket_id IS NULL`)은 ① 의 강한 신호다. 하지만 ② 상태 원문을 보지 못해서 **② 에서도 비어 있을 수 있는지는 확인 안 됨**이다. 이것만으로 가르면 ② 에서 이중으로 셀 위험이 남는다.
- **남은 확인(사용자 · 코디 판단)**: ② 를 실물로 한 번 관측하기 — 데모에서 수납필요 줄을 KOS 로 결제한 직후 몇 초 안에 같은 조회를 한 번 더 해서 `paymentRequired` · `ticketConfiguration` 이 바뀌는 순서를 본다. KOS 쓰기(결제)가 필요해서 이번 범위 밖이다. 「정할 것」 5번에 더할 것.
- 「회차가 여러 줄 구성인 옵션」(`compositions` > 0 · R50 의 「횟수 = 같은 진료항목 줄 수 최댓값」)은 이번 원문에 없다(두 항목 모두 `compositions 0`). 그런 옵션에서 「작업 줄 수」를 회차로 바꾸는 규칙은 지금 `_due_tasks_unpaid` 와 같아야 한다 — 확인 안 됨(표본 없음).

### 2차 정할 것 (앞 「정할 것」 5에 더함)

5-a. 미수 ⓑ 의 제외 조건을 「같은 옵션이 수납 건에 있음」에서 「같은 옵션 산 `count` 합 ≥ 같은 옵션 작업 줄 수」로 바꿀지 · 바꾸면 R54 스펙(DAY-SPEC-006 L109 · L460 · L467) 개정.
5-b. `ticket_id IS NULL` 을 보조 조건으로 쓸지 — ② 실물 관측(KOS 결제 직후 재조회)을 먼저 할지.

### 조사 메모 (2차)

- DB: `external_ref` 는 컬럼 확인 뒤 SELECT(오류 없음). 터널은 열었다가 닫았다.
- KOS: 공개 API 조회 2건 + 토큰 교환 1건. 내부 API · sign-in · 쓰기 0건.
