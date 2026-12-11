# DAY 웹 화면 기준판 — 정적 HTML · 가짜 데이터

- 기준 코드: `CENTURION_DAY` **dev `d3a54894`** 의 실제 템플릿 · CSS · JS 로 렌더 (다시 그리지 않음 · 에셋은 바이트 그대로 — `assets/SHA256SUMS.json`).
- 뜬 날: 2026-12-03 20:49 KST · 화면 상태 85장 · 범위 = 웹만(Flutter 앱 제외).
- 데이터: dev DB(`day_dev`) 를 **읽기 전용으로** 떠서 격리 PostgreSQL 에 넣고, 사람을 가리키거나 자유 입력인 값을 **전부 가짜로** 바꾼 뒤(구조 · 길이 · 건수는 그대로) 실제 앱을 띄워 받은 화면이다. 시술명 · 상품명 · 금액 · 시각 · 상태 · 지점명 · 방 · 직무 같은 업무 사전 값은 그대로다. 사진 · 펜차트 · 첨부는 회색 자리표시 이미지.
- 시술 현황판 날짜: 판은 「오늘」만 그려서, `phase=shifted` 화면은 모든 시각 · 날짜 칸을 **8일** 민 뒤에 떴다(사진이 있는 최근 30일 중 시술 대기 · 진행 · 완료 방문과 호출이 가장 많은 날 → 오늘). 시:분과 칸 사이 관계는 그대로. `phase=natural` 화면은 날짜를 밀지 않았다.
- KOS 는 부르지 않았다(주소 env 없음 · 밖으로 나가는 HTTP 차단). 로그인은 실제 /login 폼 → DAY 인증 · 세션 · 권한 그대로, 외부 직원 인증 포트만 저장소의 검증용 double 방식으로 바꿨다. 쓰기 큐 발송 · KOS 문진 읽기도 저장소 테스트 double.

## 직원 스케줄 시안 v2 (2026-12-11)

- 정본 · 구현 인계: [STAFF-SCHEDULE.md](STAFF-SCHEDULE.md) — 관리 › 스케줄 조회 · 등록(잔디 · 팀 기안 버전 · 3방향 병합 · 확정 버전 · 상세) · 설정 › 근무 설정

## 해피콜 / 리마인드 시안 (2026-12-11)

- 정본 · 구현 인계: [HAPPYCALL.md](HAPPYCALL.md) — 관리 › 해피콜/리마인드 설정 · 고객 › 고객관리 목록(기간 요약 · 방문 상세 사이드)

## 보는 법

- `index.html` 을 브라우저로 연다(파일 그대로 · 서버 불필요 · 외부 네트워크 요청 0). 화면 사이 링크(왼쪽 레일 · 상단 탭 · 고객 행 · 정렬 등)는 `pages/` 의 대응 화면으로 바꿔 두었다(폴더를 넘나드는 상대 경로). 레일 「현황」은 예약 현황 첫 화면, 「고객」은 고객 목록 첫 화면으로 간다. 대응 화면이 없는 링크는 `href="#"` + `data-orig-href`.
- **HTMX 요청(hx-get · hx-post …) · SSE · fetch 는 정적 파일에서 동작하지 않는다** — 버튼을 눌러 새 조각을 받는 동작은 없고, 상태마다 열린 화면을 한 장씩 떠 두었다. 같은 문서 안에서 끝나는 동작(탭 · 팝오버 열고 닫기 등)은 day.js 그대로 동작할 수 있다.
- `assets/static-dialogs.js`(정적 보기용 · 디자인 무관): 캡처 때 열린 `<dialog open>` 을 다시 모달로 띄우고, 뜬 화면 파일(.html)을 가리키는 링크는 HTMX(`hx-get`) 가로채기 없이 그 파일로 이동시킨다(file:// 에선 요청이 안 되므로).
- 세션 값(CSRF 토큰 · 문진 링크 토큰)은 `static` 으로 비웠다. 고객 행 링크는 같은 종류의 대표 화면(chart-*)으로 이어진다.

## 폴더

```
README.md      이 문서 — 화면 전수표 · 다시 뜨는 법
index.html     전체 화면 목록 — 레일 순서(기존 DS 클래스만)
pages/<레일 폴더>/*.html   화면 · 상태별 한 장(아래 「레일 폴더」)
assets/        medikit.css · day.css · day.js · medikit.js · htmx · htmx-ext-sse · Pretendard · 라이선스 · placeholder-photo.png · static-dialogs.js
data/natural/*.json   가짜 fixture — 날짜 그대로 화면(natural)에 나온 행과 자식 행 + 설정 테이블 표본(§6)
data/shifted/*.json   가짜 fixture — 판 날짜로 민 화면(shifted)에 나온 행과 자식 행
tools/         다시 뜨는 스크립트(비밀값 0)
_check/        헤드리스 브라우저 스크린샷(정적 파일을 file:// 로 연 것) · 검사 결과
```

## 레일 폴더

`pages/` 는 사이드 레일 메뉴 기준이다 — 정본 = 코드 `backend/day/menu.py` 의 `RAIL`(폴더 이름 = 키) · 현황의 헤더 탭 = `TABS`(키의 `_` → `-`). 화면마다 폴더는 그 화면의 실제 `aria-current` 레일 · 헤더 탭으로 정했다(`tools/layout.py` · 결과 `pages/layout.json`). 레일 밖 화면은 `_no-rail/`. 화면이 없는 메뉴 폴더에는 README.md 한 줄만 있다.

```
pages/
  status/                현황 — 하위 폴더
    reservation-board/     현황 · 예약 현황 — 36장
    hospital-board/        현황 · 원내 현황 — 화면 없음(README 한 줄)
    procedure-board/       현황 · 시술 현황 — 15장
  reservation/           예약 — 화면 없음(README 한 줄)
  customer/              고객 — 17장
  procedure/             시술 — 화면 없음(README 한 줄)
  sales/                 매출 — 화면 없음(README 한 줄)
  settings/              설정 — 화면 없음(README 한 줄)
  manage/                관리 — 레일에 없는 새 메뉴 · 직원 스케줄 시안 v2(2026-12-11 · `schedule/` · 수정 14 마지막 판 · 가짜 데이터 · 인수 문서 = `STAFF-SCHEDULE.md`) · v1(2026-12-07 · `manage-schedule-*` 5장 · 참고만 · 실명 데이터 파일은 .gitignore) — `pages/manage/README.md`
  _no-rail/              레일 밖 — 하위 폴더
    auth/                  로그인 · 권한 없음 — 레일 밖(로그인 전 · 권한 없음 셸) — 5장
    public/                공개 안내 · 고객 문진 — 로그인 없이 여는 화면 — 4장
    agency/                에이전시 전용 셸(`/agency`, day.js 가 그리는 화면) — 5장
    kit/                   dev 컴포넌트 견본(`/dev/kit`) — 업무 화면 아님 — 3장
```

판정 메모 — 이름과 다르게 놓인 것: `reservations-here` · `res-today-shifted` 는 예약 현황 화면 오른쪽 패널의 「원내 현황」 탭이고 헤더 탭은 「예약 현황」이 현재(헤더 「원내 현황」은 링크 없는 메뉴) → `status/reservation-board`. `board-chart-customer`(시술 차트에서 연 고객 차트)는 레일 현황 · 헤더 「시술 현황」 그대로 → `status/procedure-board`. `kit*` 는 셸이 시술 현황을 흉내 내지만 dev 견본이라 `_no-rail/kit`.

## 1. 화면 · 상태 전수표

| 레일 | 화면 | 라우트 | 템플릿 | 상태 | 파일 | phase |
|---|---|---|---|---|---|---|
| `_no-rail/auth` | 로그인 | `GET /login` | login.html · partials/login_card.html | 기본 | [login](pages/_no-rail/auth/login.html) | natural |
| `_no-rail/auth` | 로그인 | `POST /login` | login.html · partials/login_card.html | 잘못된 계정(오류) | [login-failed](pages/_no-rail/auth/login-failed.html) | natural |
| `_no-rail/auth` | 로그인 | `GET /login?reason=session_expired` | login.html | 세션 만료 안내 | [login-expired](pages/_no-rail/auth/login-expired.html) | natural |
| `_no-rail/auth` | 로그인 | `GET /login?reason=logged_out` | login.html | 로그아웃 안내 | [login-logged-out](pages/_no-rail/auth/login-logged-out.html) | natural |
| `_no-rail/public` | 공개 안내 | `GET /privacy` | public_page.html | 개인정보 처리 안내 | [privacy](pages/_no-rail/public/privacy.html) | natural |
| `_no-rail/public` | 공개 안내 | `GET /support` | public_page.html | 지원 | [support](pages/_no-rail/public/support.html) | natural |
| `_no-rail/public` | 문진(고객) | `GET /q` | questionnaire.html | 토큰 없음 | [questionnaire-no-token](pages/_no-rail/public/questionnaire-no-token.html) | natural |
| `status/reservation-board` | 예약 현황 | `GET /reservations · GET /reservations/requests` | reservations.html · partials/reservations_main.html · reservations_parts.html · reservations_request_list.html | 오늘 · 공지/예약 탭(예약 요청 목록) | [reservations](pages/status/reservation-board/reservations.html) | natural |
| `status/reservation-board` | 예약 현황 | `GET /reservations?date=` | reservations.html · partials/reservations_main.html · reservations_parts.html | 예약 많은 날(지난 2주 중 최다) | [reservations-busy](pages/status/reservation-board/reservations-busy.html) | natural |
| `status/reservation-board` | 예약 현황 | `GET /reservations` | reservations.html · partials/reservations_main.html · reservations_parts.html | 날짜 달력 팝오버 | [reservations-calendar](pages/status/reservation-board/reservations-calendar.html) | natural |
| `status/reservation-board` | 예약 현황 | `GET /reservations` | reservations.html · partials/reservations_main.html · reservations_parts.html | 상태 필터 팝오버 | [reservations-filter](pages/status/reservation-board/reservations-filter.html) | natural |
| `status/reservation-board` | 예약 현황 | `GET /reservations` | reservations.html · partials/reservations_main.html · reservations_parts.html | 원내 현황 탭 | [reservations-here](pages/status/reservation-board/reservations-here.html) | natural |
| `status/reservation-board` | 예약 현황 | `GET /reservations` | reservations.html · partials/reservations_main.html · reservations_parts.html | 공지 수정 중 | [reservations-notice-edit](pages/status/reservation-board/reservations-notice-edit.html) | natural |
| `status/reservation-board` | 예약 상세(모달) | `GET /reservations/visits/{id}` | partials/reservations_detail.html | 단계 「예약」 | [res-detail-reserved](pages/status/reservation-board/res-detail-reserved.html) | natural |
| `status/reservation-board` | 예약 상세(모달) | `GET /reservations/visits/{id}` | partials/reservations_detail.html | 단계 「접수」 | [res-detail-reception](pages/status/reservation-board/res-detail-reception.html) | natural |
| `status/reservation-board` | 예약 상세(모달) | `GET /reservations/visits/{id}` | partials/reservations_detail.html | 단계 「상담 대기」 | [res-detail-consultation-waiting](pages/status/reservation-board/res-detail-consultation-waiting.html) | natural |
| `status/reservation-board` | 예약 상세(모달) | `GET /reservations/visits/{id}` | partials/reservations_detail.html | 단계 「상담 진행」 | [res-detail-consultation](pages/status/reservation-board/res-detail-consultation.html) | natural |
| `status/reservation-board` | 예약 상세(모달) | `GET /reservations/visits/{id}` | partials/reservations_detail.html | 단계 「시술 대기」 | [res-detail-procedure-waiting](pages/status/reservation-board/res-detail-procedure-waiting.html) | natural |
| `status/reservation-board` | 예약 상세(모달) | `GET /reservations/visits/{id}` | partials/reservations_detail.html | 단계 「시술 진행」 | [res-detail-procedure](pages/status/reservation-board/res-detail-procedure.html) | natural |
| `status/reservation-board` | 예약 상세(모달) | `GET /reservations/visits/{id}` | partials/reservations_detail.html | 단계 「시술 완료」 | [res-detail-procedure-done](pages/status/reservation-board/res-detail-procedure-done.html) | natural |
| `status/reservation-board` | 예약 상세(모달) | `GET /reservations/visits/{id}` | partials/reservations_detail.html | 단계 「귀가 완료」 | [res-detail-completed](pages/status/reservation-board/res-detail-completed.html) | natural |
| `status/reservation-board` | 예약 상세(모달) | `GET /reservations/visits/{id}` | partials/reservations_detail.html | 단계 「예약 취소」 | [res-detail-canceled](pages/status/reservation-board/res-detail-canceled.html) | natural |
| `status/reservation-board` | 예약 상세(모달) | `GET /reservations/visits/{id}` | partials/reservations_detail.html · reservations_payment_requests.html | 차티 수납 요청 펼침 | [res-detail-payreq-open](pages/status/reservation-board/res-detail-payreq-open.html) | natural |
| `status/reservation-board` | 예약 상세(모달) | `GET /reservations/visits/{id}` | partials/reservations_detail.html | 상담사 고르기 팝오버 | [res-detail-counselor](pages/status/reservation-board/res-detail-counselor.html) | natural |
| `status/reservation-board` | 예약 상세(모달) | `GET /reservations/visits/{id}` | partials/reservations_detail.html | 관리실 고르기 팝오버 | [res-detail-room](pages/status/reservation-board/res-detail-room.html) | natural |
| `status/reservation-board` | 예약 상세(모달) | `GET /reservations/visits/{id}` | partials/reservations_detail.html · reservations_dialogs.html | 귀가 처리 확인 | [res-detail-discharge](pages/status/reservation-board/res-detail-discharge.html) | natural |
| `status/reservation-board` | 예약 상세(모달) | `GET /reservations/visits/{id}` | partials/reservations_detail.html | 동행 추가 편집 | [res-detail-companion](pages/status/reservation-board/res-detail-companion.html) | natural |
| `status/reservation-board` | 예약 상세(모달) | `GET /reservations/visits/{id}` | partials/reservations_detail.html | 의사 지정 바꾸기 | [res-detail-doctor](pages/status/reservation-board/res-detail-doctor.html) | natural |
| `status/reservation-board` | 예약 상세(모달) | `GET /reservations/visits/{id}` | partials/reservations_detail.html · reservations_dialogs.html | 예약 취소 확인 | [res-detail-cancel](pages/status/reservation-board/res-detail-cancel.html) | natural |
| `status/reservation-board` | 예약 상세(모달) | `GET /reservations/visits/{id}/display-targets` | partials/reservations_detail.html · reservations_display.html · reservations_display_targets.html | 문진 QR 팝오버 | [res-detail-qr](pages/status/reservation-board/res-detail-qr.html) | shifted |
| `status/reservation-board` | 예약 상세(모달) | `GET /reservations/visits/{id}/display-targets` | partials/reservations_detail.html · reservations_display.html | 여권 스캔 팝오버(외국인) | [res-detail-scan](pages/status/reservation-board/res-detail-scan.html) | shifted |
| `status/reservation-board` | 예약 등록/변경(창) | `GET /reservations/visits/{id}/edit` | partials/reservations_book.html | 예약 변경 | [res-book-edit](pages/status/reservation-board/res-book-edit.html) | natural |
| `status/reservation-board` | 예약 등록/변경(창) | `GET /reservations/book` | partials/reservations_book.html | 새 예약(빈 칸 누르기) | [res-book-new](pages/status/reservation-board/res-book-new.html) | natural |
| `status/reservation-board` | 예약 등록/변경(창) | `GET /reservations/customers` | partials/reservations_book.html · reservations_book_who.html | 고객 검색 결과 | [res-book-who](pages/status/reservation-board/res-book-who.html) | natural |
| `status/reservation-board` | 예약 현황 | `GET /reservations` | partials/reservations_dialogs.html | 예약 카드 우클릭 메뉴 | [res-ctx](pages/status/reservation-board/res-ctx.html) | natural |
| `status/reservation-board` | 예약 현황 | `GET /reservations/visits/{id}/companions` | partials/reservations_ctx_companions.html | 우클릭 → 동행 추가 하위 메뉴 | [res-ctx-companion](pages/status/reservation-board/res-ctx-companion.html) | natural |
| `status/reservation-board` | 예약 현황 | `GET /reservations` | partials/reservations_dialogs.html | 우클릭 → 예약 취소 확인 | [res-ctx-cancel](pages/status/reservation-board/res-ctx-cancel.html) | natural |
| `status/reservation-board` | 예약 요청 스레드(창) | `GET /reservations/requests/{id} · GET /reservations/requests/{id}/day` | partials/reservations_request_window.html · reservations_request_thread.html · reservations_request_day.html | 요청 상태 「요청됨」 | [res-request-requested](pages/status/reservation-board/res-request-requested.html) | natural |
| `status/reservation-board` | 예약 요청 스레드(창) | `GET /reservations/requests/{id} · GET /reservations/requests/{id}/day` | partials/reservations_request_window.html · reservations_request_thread.html · reservations_request_day.html | 요청 상태 「확정」 | [res-request-confirmed](pages/status/reservation-board/res-request-confirmed.html) | natural |
| `status/reservation-board` | 예약 요청 스레드(창) | `GET /reservations/requests/{id} · GET /reservations/requests/{id}/day` | partials/reservations_request_window.html · reservations_request_thread.html · reservations_request_day.html | 요청 상태 「취소」 | [res-request-canceled](pages/status/reservation-board/res-request-canceled.html) | natural |
| `status/reservation-board` | 예약 요청 스레드(창) | `GET /reservations/requests/{id} · GET /reservations/requests/{id}/day` | partials/reservations_request_window.html · reservations_request_thread.html · reservations_request_day.html | 요청 상태 「닫힘」 | [res-request-closed](pages/status/reservation-board/res-request-closed.html) | natural |
| `customer` | 고객 목록 | `GET /customers` | customers.html · partials/customers_list.html · customer_filters.html | 기본(1쪽) | [customers](pages/customer/customers.html) | natural |
| `customer` | 고객 목록 | `GET /customers?q=` | customers.html · partials/customers_list.html · customer_filters.html | 이름 검색 결과 | [customers-search](pages/customer/customers-search.html) | natural |
| `customer` | 고객 목록 | `GET /customers?q=` | customers.html · partials/customers_list.html · customer_filters.html | 검색 결과 없음 | [customers-empty](pages/customer/customers-empty.html) | natural |
| `customer` | 고객 목록 | `GET /customers?page=2` | customers.html · partials/customers_list.html · customer_filters.html | 2쪽 | [customers-page2](pages/customer/customers-page2.html) | natural |
| `customer` | 고객 차트 | `GET /customers/{id}/chart` | customer_chart.html · partials/customer_chart.html · customer_summary.html · customer_history.html | 방문기록 탭 | [chart-visit](pages/customer/chart-visit.html) | natural |
| `customer` | 고객 차트 | `GET /customers/{id}/chart` | customer_chart.html · partials/customer_chart.html · customer_summary.html · customer_history.html | 방문기록 모두 펼침 | [chart-visit-all](pages/customer/chart-visit-all.html) | natural |
| `customer` | 고객 차트 | `GET /customers/{id}/chart/history` | customer_chart.html · partials/customer_chart.html · customer_summary.html · customer_history.html | 방문기록 검색 결과(강조) | [chart-visit-search](pages/customer/chart-visit-search.html) | natural |
| `customer` | 고객 차트 | `GET /customers/{id}/chart` | customer_chart.html · partials/customer_chart.html · customer_summary.html · customer_calendar.html | 방문기록 필터 열림 | [chart-visit-filter](pages/customer/chart-visit-filter.html) | natural |
| `customer` | 고객 차트 | `GET /customers/{id}/chart/visits/{v}/memo/{kind}` | customer_chart.html · partials/customer_chart.html · customer_summary.html · customer_visit_memo.html | 예약 메모 편집 | [chart-visit-memo](pages/customer/chart-visit-memo.html) | natural |
| `customer` | 고객 차트 | `GET /customers/{id}/chart · GET /customers/{id}/chart/memos` | customer_chart.html · partials/customer_chart.html · customer_summary.html · customer_memos.html | 직원 메모 추가 폼 | [chart-memo-add](pages/customer/chart-memo-add.html) | natural |
| `customer` | 고객 차트 | `GET /customers/{id}/chart?tab=pay · GET /customers/{id}/chart/payments` | customer_chart.html · partials/customer_chart.html · customer_summary.html · customer_sales.html · customer_sale_groups.html · customer_holdings.html | 시술/결제 탭 | [chart-pay](pages/customer/chart-pay.html) | natural |
| `customer` | 고객 차트 | `GET /customers/{id}/chart?tab=pay` | customer_chart.html · partials/customer_chart.html · customer_summary.html · customer_sale_details.html · customer_sale_detail.html | 날짜별 거래 펼침 | [chart-pay-day](pages/customer/chart-pay-day.html) | natural |
| `customer` | 고객 차트 | `GET /customers/{id}/chart?tab=pay` | customer_chart.html · partials/customer_chart.html · customer_summary.html · customer_calendar.html | 시술/결제 필터 열림 | [chart-pay-filter](pages/customer/chart-pay-filter.html) | natural |
| `customer` | 고객 차트 | `GET /customers/{id}/chart?tab=info` | customer_chart.html · partials/customer_chart.html · customer_summary.html · customer_info.html · customer_consent.html | 고객 정보 탭 | [chart-info](pages/customer/chart-info.html) | natural |
| `customer` | 고객 차트 | `GET /customers/{id}/chart/catalog/{mode}` | customer_chart.html · partials/customer_chart.html · customer_summary.html · customer_catalog.html | 시술 상품 구매 고르기(mode=purchase) | [chart-catalog-purchase](pages/customer/chart-catalog-purchase.html) | natural |
| `customer` | 고객 차트 | `GET /customers/{id}/chart/catalog/{mode}` | customer_chart.html · partials/customer_chart.html · customer_summary.html · customer_catalog_charge.html | 금액권 충전(mode=charge) | [chart-catalog-charge](pages/customer/chart-catalog-charge.html) | natural |
| `_no-rail/agency` | 에이전시 요청 | `GET /agency` | agency.html(+ day.js 화면) | 로그인 폼 | [agency-login](pages/_no-rail/agency/agency-login.html) | natural |
| `_no-rail/agency` | 에이전시 요청 | `GET /agency` | agency.html(+ day.js 화면) | 로그인 뒤 요청 목록 | [agency-home](pages/_no-rail/agency/agency-home.html) | natural |
| `_no-rail/kit` | 컴포넌트 견본(dev) | `GET /dev/kit` | kit.html · partials/kit_page.html | 기본 | [kit](pages/_no-rail/kit/kit.html) | natural |
| `_no-rail/kit` | 컴포넌트 견본(dev) | `GET /dev/kit/modal/{kind}` | partials/kit_modal.html | 호출 모달 | [kit-modal](pages/_no-rail/kit/kit-modal.html) | natural |
| `_no-rail/kit` | 시술 현황 견본(dev) | `GET /dev/kit/board` | board.html · partials/board_main.html | 견본 카드 | [kit-board](pages/_no-rail/kit/kit-board.html) | natural |
| `_no-rail/auth` | 권한 없음 | `GET /reservations(보기 권한 없는 직무)` | forbidden.html · partials/forbidden_page.html | 예약 보기 권한 없음(격리 DB 에서 그 직무 권한 행을 지움) | [forbidden](pages/_no-rail/auth/forbidden.html) | natural |
| `_no-rail/agency` | 에이전시 요청 | `GET /agency` | agency.html(+ day.js 화면) | 요청 상세 | [agency-detail](pages/_no-rail/agency/agency-detail.html) | natural |
| `_no-rail/agency` | 에이전시 요청 | `GET /agency` | agency.html(+ day.js 화면) | 새 요청 작성 | [agency-new](pages/_no-rail/agency/agency-new.html) | natural |
| `_no-rail/agency` | 에이전시 요청 | `GET /agency` | agency.html(+ day.js 화면) | 요청 목록 탭 | [agency-list](pages/_no-rail/agency/agency-list.html) | natural |
| `status/procedure-board` | 시술 현황 | `GET /board` | board.html · partials/board_main.html · board_parts.html · board_regions.html | 시술대기 순 · 확인 필요 탭 | [board](pages/status/procedure-board/board.html) | shifted |
| `status/procedure-board` | 시술 현황 | `GET /board` | board.html · partials/board_main.html · board_parts.html · board_regions.html | 수락 대기 탭 | [board-inbox-call](pages/status/procedure-board/board-inbox-call.html) | shifted |
| `status/procedure-board` | 시술 현황 | `GET /board` | board.html · partials/board_main.html · board_parts.html · board_regions.html · board_done_list.html | 시술 완료 탭 | [board-inbox-done](pages/status/procedure-board/board-inbox-done.html) | shifted |
| `status/procedure-board` | 시술 현황 | `GET /board/search` | board.html · partials/board_main.html · board_parts.html · board_regions.html · board_done_list.html | 시술 완료 검색 결과 없음 | [board-done-search-empty](pages/status/procedure-board/board-done-search-empty.html) | shifted |
| `status/procedure-board` | 시술 현황 | `GET /board?sort=room` | board.html · partials/board_main.html · board_parts.html · board_regions.html | 방별 순 | [board-room](pages/status/procedure-board/board-room.html) | shifted |
| `status/procedure-board` | 시술 현황 | `GET /board` | board.html · partials/board_main.html · board_parts.html · board_regions.html | 오더 메모 펼침 | [board-memo-open](pages/status/procedure-board/board-memo-open.html) | shifted |
| `status/procedure-board` | 시술 현황 | `GET /board` | board.html · partials/board_main.html · board_parts.html · board_regions.html | 방 바꾸기 팝오버 | [board-pop-room](pages/status/procedure-board/board-pop-room.html) | shifted |
| `status/procedure-board` | 시술 현황 | `GET /board` | board.html · partials/board_main.html · board_parts.html · board_regions.html | 원장 변경 팝오버 | [board-pop-doctor](pages/status/procedure-board/board-pop-doctor.html) | shifted |
| `status/procedure-board` | 시술 현황 | `GET /board` | board.html · partials/board_main.html · board_parts.html · board_regions.html · board_action.html | 의사 호출 팝오버 | [board-pop-call](pages/status/procedure-board/board-pop-call.html) | shifted |
| `status/procedure-board` | 시술 현황 | `GET /board` | board.html · partials/board_main.html · board_parts.html · board_regions.html | 시술 더보기 메뉴 | [board-pop-more](pages/status/procedure-board/board-pop-more.html) | shifted |
| `status/procedure-board` | 시술 차트(모달) | `GET /board/visits/{id}/chart` | partials/board_chart.html · board_chart_parts.html · board_chart_tab.html | 간호관리차트 탭 | [board-chart-assignee](pages/status/procedure-board/board-chart-assignee.html) | shifted |
| `status/procedure-board` | 시술 차트(모달) | `GET /board/visits/{id}/chart` | partials/board_chart.html · board_chart_parts.html · board_chart_tab.html | 의사차트 탭 | [board-chart-doctor](pages/status/procedure-board/board-chart-doctor.html) | shifted |
| `status/procedure-board` | 시술 차트(모달) | `GET /board/visits/{id}/photos` | partials/board_chart.html · board_chart_parts.html · board_chart_tab.html · board_photos.html | 시술전후사진 탭(회색 자리표시 사진) | [board-chart-photos](pages/status/procedure-board/board-chart-photos.html) | shifted |
| `status/procedure-board` | 고객 차트 | `GET /board/visits/{id}/customer-chart` | partials/board_chart.html · board_chart_parts.html · board_chart_tab.html · customer_chart.html | 시술 차트에서 연 고객 차트 | [board-chart-customer](pages/status/procedure-board/board-chart-customer.html) | shifted |
| `status/reservation-board` | 예약 현황 | `GET /reservations` | reservations.html · partials/reservations_main.html · reservations_parts.html | 오늘(판 날짜) · 원내 현황 탭 | [res-today-shifted](pages/status/reservation-board/res-today-shifted.html) | shifted |
| `status/procedure-board` | 시술 현황 | `GET /board/stream(SSE kos_failed)` | board.html · partials/board_main.html · board_parts.html · board_regions.html · board_toast_kos_failed.html | KOS 반영 실패 토스트 | [board-toast-kos-failed](pages/status/procedure-board/board-toast-kos-failed.html) | shifted |
| `status/reservation-board` | 예약 현황 | `GET /reservations/stream(SSE kos_failed)` | reservations.html · partials/reservations_main.html · reservations_parts.html · reservations_toast_kos_failed.html | 예약 쓰기 실패 토스트 | [res-toast-kos-failed](pages/status/reservation-board/res-toast-kos-failed.html) | shifted |
| `customer` | 고객 차트 | `POST /customers/{id}/chart/memos/{operation}` | customer_chart.html · partials/customer_chart.html · customer_summary.html · customer_memo_error.html | 직원 메모 빈 값 저장(검증 토스트) | [chart-memo-empty-toast](pages/customer/chart-memo-empty-toast.html) | natural |
| `_no-rail/public` | 문진(고객) | `GET /q?t=…` | questionnaire.html(+ day.js 화면) | 문진 링크 열기 — 첫 화면 | [questionnaire](pages/_no-rail/public/questionnaire.html) | shifted |

## 2. GET 화면 라우트 전수(`backend/day/routers/*.py`, api 제외 · ast 로 셈)

| 파일 | 경로 | 라우트가 직접 부르는 템플릿 | 뜬 화면 | 화면 없음 사유 |
|---|---|---|---|---|
| agency.py | `/agency` | agency.html | [agency-login](pages/_no-rail/agency/agency-login.html) [agency-home](pages/_no-rail/agency/agency-home.html) [agency-detail](pages/_no-rail/agency/agency-detail.html) [agency-new](pages/_no-rail/agency/agency-new.html) [agency-list](pages/_no-rail/agency/agency-list.html) |  |
| board.py | `/board` |  | [board](pages/status/procedure-board/board.html) [board-inbox-call](pages/status/procedure-board/board-inbox-call.html) [board-inbox-done](pages/status/procedure-board/board-inbox-done.html) [board-room](pages/status/procedure-board/board-room.html) [board-memo-open](pages/status/procedure-board/board-memo-open.html) [board-pop-room](pages/status/procedure-board/board-pop-room.html) … |  |
| board.py | `/board/search` | partials/board_done_list.html | [board-done-search-empty](pages/status/procedure-board/board-done-search-empty.html) |  |
| board.py | `/board/visits/{visit_id}/chart` | partials/board_chart.html | [board-chart-assignee](pages/status/procedure-board/board-chart-assignee.html) [board-chart-doctor](pages/status/procedure-board/board-chart-doctor.html) |  |
| board.py | `/board/stream` |  | [board-toast-kos-failed](pages/status/procedure-board/board-toast-kos-failed.html) |  |
| board_photos.py | `/board/visits/{visit_id}/photos` |  | [board-chart-photos](pages/status/procedure-board/board-chart-photos.html) |  |
| board_photos.py | `/board/visits/{visit_id}/photos/{photo_id}/file` |  |  | 사진 파일 응답 — 정적은 assets/placeholder-photo.png |
| customers.py | `/customers` | customers.html · partials/customers_list.html | [customers](pages/customer/customers.html) [customers-search](pages/customer/customers-search.html) [customers-empty](pages/customer/customers-empty.html) [customers-page2](pages/customer/customers-page2.html) |  |
| customers.py | `/customers/{customer_id}/chart` |  | [chart-visit](pages/customer/chart-visit.html) [chart-visit-all](pages/customer/chart-visit-all.html) [chart-visit-filter](pages/customer/chart-visit-filter.html) [chart-memo-add](pages/customer/chart-memo-add.html) [chart-pay](pages/customer/chart-pay.html) [chart-pay-day](pages/customer/chart-pay-day.html) … |  |
| customers.py | `/board/visits/{visit_id}/customer-chart` |  | [board-chart-customer](pages/status/procedure-board/board-chart-customer.html) |  |
| customers.py | `/customers/{customer_id}/chart/history` |  | [chart-visit-search](pages/customer/chart-visit-search.html) |  |
| customers.py | `/customers/{customer_id}/chart/payments` |  | [chart-pay](pages/customer/chart-pay.html) |  |
| customers.py | `/customers/{customer_id}/chart/catalog/{mode}` | partials/customer_catalog.html | [chart-catalog-purchase](pages/customer/chart-catalog-purchase.html) [chart-catalog-charge](pages/customer/chart-catalog-charge.html) |  |
| customers.py | `/customers/{customer_id}/chart/catalog/purchase/requests/{identifier}` |  |  | KOS 수납 등록 뒤 상태 확인 조각 — KOS 쓰기(금지)가 있어야 생긴다 |
| customers.py | `/customers/{customer_id}/chart/visits/{visit_id}/memo/{kind}` | partials/customer_visit_memo_reply.html | [chart-visit-memo](pages/customer/chart-visit-memo.html) |  |
| customers.py | `/customers/{customer_id}/chart/memos` |  | [chart-memo-add](pages/customer/chart-memo-add.html) |  |
| kit.py | `/dev/kit` |  | [kit](pages/_no-rail/kit/kit.html) |  |
| kit.py | `/dev/kit/modal/{kind}` | partials/kit_modal.html | [kit-modal](pages/_no-rail/kit/kit-modal.html) |  |
| kit_board.py | `/dev/kit/board` | board.html · partials/board_main.html | [kit-board](pages/_no-rail/kit/kit-board.html) |  |
| login.py | `/login` |  | [login](pages/_no-rail/auth/login.html) [login-expired](pages/_no-rail/auth/login-expired.html) [login-logged-out](pages/_no-rail/auth/login-logged-out.html) |  |
| login.py | `/` |  |  | 로그인 상태에 따라 /reservations 또는 /login 으로 보내는 redirect(화면 없음) |
| public_pages.py | `/privacy` |  | [privacy](pages/_no-rail/public/privacy.html) |  |
| public_pages.py | `/support` |  | [support](pages/_no-rail/public/support.html) |  |
| public_pages.py | `/q` | questionnaire.html | [questionnaire-no-token](pages/_no-rail/public/questionnaire-no-token.html) [questionnaire](pages/_no-rail/public/questionnaire.html) |  |
| reservation_detail.py | `/reservations/visits/{visit_id}` |  | [res-detail-reserved](pages/status/reservation-board/res-detail-reserved.html) [res-detail-reception](pages/status/reservation-board/res-detail-reception.html) [res-detail-consultation-waiting](pages/status/reservation-board/res-detail-consultation-waiting.html) [res-detail-consultation](pages/status/reservation-board/res-detail-consultation.html) [res-detail-procedure-waiting](pages/status/reservation-board/res-detail-procedure-waiting.html) [res-detail-procedure](pages/status/reservation-board/res-detail-procedure.html) … |  |
| reservation_detail.py | `/reservations/book` |  | [res-book-new](pages/status/reservation-board/res-book-new.html) |  |
| reservation_detail.py | `/reservations/visits/{visit_id}/edit` |  | [res-book-edit](pages/status/reservation-board/res-book-edit.html) |  |
| reservation_detail.py | `/reservations/visits/{visit_id}/companions` |  | [res-ctx-companion](pages/status/reservation-board/res-ctx-companion.html) |  |
| reservation_detail.py | `/reservations/customers` |  | [res-book-who](pages/status/reservation-board/res-book-who.html) |  |
| reservation_displays.py | `/reservations/visits/{visit_id}/display-targets` |  | [res-detail-qr](pages/status/reservation-board/res-detail-qr.html) [res-detail-scan](pages/status/reservation-board/res-detail-scan.html) |  |
| reservation_requests.py | `/reservations/requests` |  | [reservations](pages/status/reservation-board/reservations.html) |  |
| reservation_requests.py | `/reservations/requests/{request_id}` |  | [res-request-requested](pages/status/reservation-board/res-request-requested.html) [res-request-confirmed](pages/status/reservation-board/res-request-confirmed.html) [res-request-canceled](pages/status/reservation-board/res-request-canceled.html) [res-request-closed](pages/status/reservation-board/res-request-closed.html) |  |
| reservation_requests.py | `/reservations/requests/{request_id}/day` |  | [res-request-requested](pages/status/reservation-board/res-request-requested.html) [res-request-confirmed](pages/status/reservation-board/res-request-confirmed.html) [res-request-canceled](pages/status/reservation-board/res-request-canceled.html) [res-request-closed](pages/status/reservation-board/res-request-closed.html) |  |
| reservations.py | `/reservations` | partials/reservations_main.html · reservations.html | [reservations](pages/status/reservation-board/reservations.html) [reservations-busy](pages/status/reservation-board/reservations-busy.html) [reservations-calendar](pages/status/reservation-board/reservations-calendar.html) [reservations-filter](pages/status/reservation-board/reservations-filter.html) [reservations-here](pages/status/reservation-board/reservations-here.html) [reservations-notice-edit](pages/status/reservation-board/reservations-notice-edit.html) … |  |
| reservations_streams.py | `/reservations/stream` |  | [res-toast-kos-failed](pages/status/reservation-board/res-toast-kos-failed.html) |  |

## 3. 템플릿 전수(`templates/*.html` · `partials/*.html`)

| 템플릿 | 들어 있는 화면 | 비고 |
|---|---|---|
| `agency.html` | [agency-login](pages/_no-rail/agency/agency-login.html) [agency-home](pages/_no-rail/agency/agency-home.html) [agency-detail](pages/_no-rail/agency/agency-detail.html) [agency-new](pages/_no-rail/agency/agency-new.html) [agency-list](pages/_no-rail/agency/agency-list.html) |  |
| `base.html` |  | 공용 틀(모든 화면) |
| `board.html` | [kit-board](pages/_no-rail/kit/kit-board.html) [board](pages/status/procedure-board/board.html) [board-inbox-call](pages/status/procedure-board/board-inbox-call.html) [board-inbox-done](pages/status/procedure-board/board-inbox-done.html) [board-done-search-empty](pages/status/procedure-board/board-done-search-empty.html) … |  |
| `customer_chart.html` | [chart-visit](pages/customer/chart-visit.html) [chart-visit-all](pages/customer/chart-visit-all.html) [chart-visit-search](pages/customer/chart-visit-search.html) [chart-visit-filter](pages/customer/chart-visit-filter.html) [chart-visit-memo](pages/customer/chart-visit-memo.html) … |  |
| `customers.html` | [customers](pages/customer/customers.html) [customers-search](pages/customer/customers-search.html) [customers-empty](pages/customer/customers-empty.html) [customers-page2](pages/customer/customers-page2.html) |  |
| `forbidden.html` | [forbidden](pages/_no-rail/auth/forbidden.html) |  |
| `icons.html` |  | 아이콘 매크로(모든 화면에 인라인 SVG 로 들어 있음) |
| `kit.html` | [kit](pages/_no-rail/kit/kit.html) |  |
| `login.html` | [login](pages/_no-rail/auth/login.html) [login-failed](pages/_no-rail/auth/login-failed.html) [login-expired](pages/_no-rail/auth/login-expired.html) [login-logged-out](pages/_no-rail/auth/login-logged-out.html) |  |
| `partials/board_action.html` | [board-pop-call](pages/status/procedure-board/board-pop-call.html) |  |
| `partials/board_chart.html` | [board-chart-assignee](pages/status/procedure-board/board-chart-assignee.html) [board-chart-doctor](pages/status/procedure-board/board-chart-doctor.html) [board-chart-photos](pages/status/procedure-board/board-chart-photos.html) [board-chart-customer](pages/status/procedure-board/board-chart-customer.html) |  |
| `partials/board_chart_parts.html` | [board-chart-assignee](pages/status/procedure-board/board-chart-assignee.html) [board-chart-doctor](pages/status/procedure-board/board-chart-doctor.html) [board-chart-photos](pages/status/procedure-board/board-chart-photos.html) [board-chart-customer](pages/status/procedure-board/board-chart-customer.html) |  |
| `partials/board_chart_tab.html` | [board-chart-assignee](pages/status/procedure-board/board-chart-assignee.html) [board-chart-doctor](pages/status/procedure-board/board-chart-doctor.html) [board-chart-photos](pages/status/procedure-board/board-chart-photos.html) [board-chart-customer](pages/status/procedure-board/board-chart-customer.html) |  |
| `partials/board_done_list.html` | [board-inbox-done](pages/status/procedure-board/board-inbox-done.html) [board-done-search-empty](pages/status/procedure-board/board-done-search-empty.html) |  |
| `partials/board_main.html` | [kit-board](pages/_no-rail/kit/kit-board.html) [board](pages/status/procedure-board/board.html) [board-inbox-call](pages/status/procedure-board/board-inbox-call.html) [board-inbox-done](pages/status/procedure-board/board-inbox-done.html) [board-done-search-empty](pages/status/procedure-board/board-done-search-empty.html) … |  |
| `partials/board_parts.html` | [board](pages/status/procedure-board/board.html) [board-inbox-call](pages/status/procedure-board/board-inbox-call.html) [board-inbox-done](pages/status/procedure-board/board-inbox-done.html) [board-done-search-empty](pages/status/procedure-board/board-done-search-empty.html) [board-room](pages/status/procedure-board/board-room.html) … |  |
| `partials/board_photos.html` | [board-chart-photos](pages/status/procedure-board/board-chart-photos.html) |  |
| `partials/board_regions.html` | [board](pages/status/procedure-board/board.html) [board-inbox-call](pages/status/procedure-board/board-inbox-call.html) [board-inbox-done](pages/status/procedure-board/board-inbox-done.html) [board-done-search-empty](pages/status/procedure-board/board-done-search-empty.html) [board-room](pages/status/procedure-board/board-room.html) … |  |
| `partials/board_toast_error.html` |  | 조작 거절(4xx) 응답 토스트 — 업무 규칙에 막히는 쓰기를 해야 생긴다 |
| `partials/board_toast_kos_failed.html` | [board-toast-kos-failed](pages/status/procedure-board/board-toast-kos-failed.html) |  |
| `partials/customer_calendar.html` | [chart-visit-filter](pages/customer/chart-visit-filter.html) [chart-pay-filter](pages/customer/chart-pay-filter.html) |  |
| `partials/customer_catalog.html` | [chart-catalog-purchase](pages/customer/chart-catalog-purchase.html) |  |
| `partials/customer_catalog_charge.html` | [chart-catalog-charge](pages/customer/chart-catalog-charge.html) |  |
| `partials/customer_catalog_handoff.html` |  | 상품 선택 뒤 KOS 수납 넘김 — KOS 쓰기(금지)가 있어야 열린다 |
| `partials/customer_chart.html` | [chart-visit](pages/customer/chart-visit.html) [chart-visit-all](pages/customer/chart-visit-all.html) [chart-visit-search](pages/customer/chart-visit-search.html) [chart-visit-filter](pages/customer/chart-visit-filter.html) [chart-visit-memo](pages/customer/chart-visit-memo.html) … |  |
| `partials/customer_consent.html` | [chart-info](pages/customer/chart-info.html) |  |
| `partials/customer_filters.html` | [customers](pages/customer/customers.html) [customers-search](pages/customer/customers-search.html) [customers-empty](pages/customer/customers-empty.html) [customers-page2](pages/customer/customers-page2.html) |  |
| `partials/customer_history.html` | [chart-visit](pages/customer/chart-visit.html) [chart-visit-all](pages/customer/chart-visit-all.html) [chart-visit-search](pages/customer/chart-visit-search.html) |  |
| `partials/customer_holdings.html` | [chart-pay](pages/customer/chart-pay.html) |  |
| `partials/customer_info.html` | [chart-info](pages/customer/chart-info.html) |  |
| `partials/customer_memo_error.html` | [chart-memo-empty-toast](pages/customer/chart-memo-empty-toast.html) |  |
| `partials/customer_memo_reply.html` |  | 직원 메모 저장(POST) 응답 조각 — 저장 뒤 목록은 chart-memo-* 와 같다 |
| `partials/customer_memos.html` | [chart-memo-add](pages/customer/chart-memo-add.html) |  |
| `partials/customer_payment_overview.html` |  | 고객 차트 사이드바 수납 요약 — chart-* 에 들어 있음 |
| `partials/customer_payment_reply.html` |  | 수납 다시 확인(POST) 응답 — KOS 읽기(금지) |
| `partials/customer_sale_detail.html` | [chart-pay-day](pages/customer/chart-pay-day.html) |  |
| `partials/customer_sale_details.html` | [chart-pay-day](pages/customer/chart-pay-day.html) |  |
| `partials/customer_sale_groups.html` | [chart-pay](pages/customer/chart-pay.html) |  |
| `partials/customer_sales.html` | [chart-pay](pages/customer/chart-pay.html) |  |
| `partials/customer_summary.html` | [chart-visit](pages/customer/chart-visit.html) [chart-visit-all](pages/customer/chart-visit-all.html) [chart-visit-search](pages/customer/chart-visit-search.html) [chart-visit-filter](pages/customer/chart-visit-filter.html) [chart-visit-memo](pages/customer/chart-visit-memo.html) … |  |
| `partials/customer_visit_memo.html` | [chart-visit-memo](pages/customer/chart-visit-memo.html) |  |
| `partials/customer_visit_memo_reply.html` |  | 방문 메모 저장 응답 — 열린 편집은 chart-visit-memo |
| `partials/customers_list.html` | [customers](pages/customer/customers.html) [customers-search](pages/customer/customers-search.html) [customers-empty](pages/customer/customers-empty.html) [customers-page2](pages/customer/customers-page2.html) |  |
| `partials/forbidden_page.html` | [forbidden](pages/_no-rail/auth/forbidden.html) |  |
| `partials/kit_echo.html` |  | 견본 CSRF 되돌림(POST) |
| `partials/kit_modal.html` | [kit-modal](pages/_no-rail/kit/kit-modal.html) |  |
| `partials/kit_page.html` | [kit](pages/_no-rail/kit/kit.html) |  |
| `partials/login_card.html` | [login](pages/_no-rail/auth/login.html) [login-failed](pages/_no-rail/auth/login-failed.html) |  |
| `partials/reservations_book.html` | [res-book-edit](pages/status/reservation-board/res-book-edit.html) [res-book-new](pages/status/reservation-board/res-book-new.html) [res-book-who](pages/status/reservation-board/res-book-who.html) |  |
| `partials/reservations_book_dup.html` |  | 같은 고객 경고 — 등록 저장(POST)이 같은 고객을 찾을 때만 |
| `partials/reservations_book_who.html` | [res-book-who](pages/status/reservation-board/res-book-who.html) |  |
| `partials/reservations_checkout.html` |  | 다른 템플릿 안에서 그려짐(reservations_detail.html) |
| `partials/reservations_ctx_companions.html` | [res-ctx-companion](pages/status/reservation-board/res-ctx-companion.html) |  |
| `partials/reservations_detail.html` | [res-detail-reserved](pages/status/reservation-board/res-detail-reserved.html) [res-detail-reception](pages/status/reservation-board/res-detail-reception.html) [res-detail-consultation-waiting](pages/status/reservation-board/res-detail-consultation-waiting.html) [res-detail-consultation](pages/status/reservation-board/res-detail-consultation.html) [res-detail-procedure-waiting](pages/status/reservation-board/res-detail-procedure-waiting.html) … |  |
| `partials/reservations_dialogs.html` | [res-detail-discharge](pages/status/reservation-board/res-detail-discharge.html) [res-detail-cancel](pages/status/reservation-board/res-detail-cancel.html) [res-ctx](pages/status/reservation-board/res-ctx.html) [res-ctx-cancel](pages/status/reservation-board/res-ctx-cancel.html) |  |
| `partials/reservations_display.html` | [res-detail-qr](pages/status/reservation-board/res-detail-qr.html) [res-detail-scan](pages/status/reservation-board/res-detail-scan.html) |  |
| `partials/reservations_display_targets.html` | [res-detail-qr](pages/status/reservation-board/res-detail-qr.html) |  |
| `partials/reservations_main.html` | [reservations](pages/status/reservation-board/reservations.html) [reservations-busy](pages/status/reservation-board/reservations-busy.html) [reservations-calendar](pages/status/reservation-board/reservations-calendar.html) [reservations-filter](pages/status/reservation-board/reservations-filter.html) [reservations-here](pages/status/reservation-board/reservations-here.html) … |  |
| `partials/reservations_notice.html` |  | 공지 저장(PUT) 응답 조각 — 보기 상태는 reservations |
| `partials/reservations_parts.html` | [reservations](pages/status/reservation-board/reservations.html) [reservations-busy](pages/status/reservation-board/reservations-busy.html) [reservations-calendar](pages/status/reservation-board/reservations-calendar.html) [reservations-filter](pages/status/reservation-board/reservations-filter.html) [reservations-here](pages/status/reservation-board/reservations-here.html) … |  |
| `partials/reservations_payment_lines.html` |  | 다른 템플릿 안에서 그려짐(reservations_checkout.html, reservations_payment_requests.html) |
| `partials/reservations_payment_requests.html` | [res-detail-payreq-open](pages/status/reservation-board/res-detail-payreq-open.html) |  |
| `partials/reservations_request_day.html` | [res-request-requested](pages/status/reservation-board/res-request-requested.html) [res-request-confirmed](pages/status/reservation-board/res-request-confirmed.html) [res-request-canceled](pages/status/reservation-board/res-request-canceled.html) [res-request-closed](pages/status/reservation-board/res-request-closed.html) |  |
| `partials/reservations_request_list.html` | [reservations](pages/status/reservation-board/reservations.html) |  |
| `partials/reservations_request_parts.html` |  | 다른 템플릿 안에서 그려짐(reservations_request_list.html, reservations_request_thread.html, reservations_request_window.html) |
| `partials/reservations_request_thread.html` | [res-request-requested](pages/status/reservation-board/res-request-requested.html) [res-request-confirmed](pages/status/reservation-board/res-request-confirmed.html) [res-request-canceled](pages/status/reservation-board/res-request-canceled.html) [res-request-closed](pages/status/reservation-board/res-request-closed.html) |  |
| `partials/reservations_request_window.html` | [res-request-requested](pages/status/reservation-board/res-request-requested.html) [res-request-confirmed](pages/status/reservation-board/res-request-confirmed.html) [res-request-canceled](pages/status/reservation-board/res-request-canceled.html) [res-request-closed](pages/status/reservation-board/res-request-closed.html) |  |
| `partials/reservations_toast_kos_failed.html` | [res-toast-kos-failed](pages/status/reservation-board/res-toast-kos-failed.html) |  |
| `partials/toast_only.html` |  | 공용 오류 토스트(쓰기 거절 응답) |
| `public_page.html` | [privacy](pages/_no-rail/public/privacy.html) [support](pages/_no-rail/public/support.html) |  |
| `questionnaire.html` | [questionnaire-no-token](pages/_no-rail/public/questionnaire-no-token.html) [questionnaire](pages/_no-rail/public/questionnaire.html) |  |
| `reservations.html` | [reservations](pages/status/reservation-board/reservations.html) [reservations-busy](pages/status/reservation-board/reservations-busy.html) [reservations-calendar](pages/status/reservation-board/reservations-calendar.html) [reservations-filter](pages/status/reservation-board/reservations-filter.html) [reservations-here](pages/status/reservation-board/reservations-here.html) … |  |
| `ui.html` |  | 공용 매크로(모든 화면에 들어 있음) |

## 4. 범위 밖 · 주의

- **펜차트**: d3a54894 에 웹 템플릿이 없다(ext API `routers/api/ext_pen_chart.py` 만) — 뜰 화면 없음. 시술전후사진은 `board-chart-photos`.
- 원장 호출 · 수락 · 시술 시작 같은 **쓰기 뒤 화면**은 KOS 반영이 끼어 뜨지 않았다. 쓰기 큐 결과(실패 토스트)는 앱의 실제 신호 채널에 `kos_failed` 를 보내 열린 화면이 받은 그대로 떴다.
- `forbidden`: dev 데이터엔 예약 보기 권한이 없는 직무가 없어, 격리 DB 에서만 한 직무의 `reservation` 보기 권한 행을 지우고 그 직무 직원으로 로그인해 `/reservations` 를 열었다.
- 병원 선택 · 기기 선택 로그인 단계는 연결 병원이 하나뿐이라 생기지 않는다.
- 에이전시 화면은 day.js 가 그리는 화면이라 로그인 · 클릭 뒤의 DOM 을 떴다(`agency-*`).
- 이 폴더의 값은 전부 가짜다. 실값 누출 검사 결과는 `_check/check.json`.

## 5. 다시 뜨는 법

코드 워크트리(위 sha)에서 `uv sync --frozen` 뒤, dev DB 터널(`ssh -f -N day-db`)을 열고:

```sh
PGSERVICE=day-dev tools/run_all.sh <코드 워크트리> <임시 폴더>
```

순서: `dump_dev.sh`(읽기 전용 덤프 → 임시 폴더) → `serve.py`(격리 PostgreSQL · Redis · migration · 복원 → `anonymize.py` → 덤프 삭제 → 실제 앱 기동) → `capture.py --phase natural` → `export_data.py` → `export_settings.py` → `shift_days.py` → `capture.py --phase shifted` → `export_data.py` → 앱 · 컨테이너 정리 → `postprocess.py`(마지막에 `layout.py` 로 레일 폴더 · 경로 다시 쓰기) → `build_docs.py` → `shoot_static.py`(스크린샷) → `leak_values.py` + `check.py`(검사) → 실값 목록 삭제. 접속값은 libpq 서비스 · `~/.pgpass` 에서만 읽고, 이 폴더 · 스크립트에 비밀값은 없다.

## 6. 설정 시안용 data — 설정 테이블 표본(`data/natural/`)

레일 「설정」 시안용. `tools/export_settings.py` 가 dev DB 에서 **SELECT 만**(`default_transaction_read_only=on`)으로 `hospital.json` 의 병원 범위를 떠서 가짜로 바꾼다. 모델 정본 = CENTURION_DAY `origin/dev` `91e574ee`.

- 그대로 둔 값: 구역 · 방 · 그룹 · 규칙 · 분류 · 유입 · 동의서 종류 이름, 시간 · 정원 · 요일 · 정책 · 색.
- 가짜: 병원 전화 · 주소 · 사업자번호 · 대표자 · 로고/직인/지도 URL · 외부 id · 테넌트 · 병원 코드 · 자유 텍스트 · 파일 이름.
- 이미 있던 표(`hospital` · `zone` · `room` · `reservation_group`)는 기존 행 값을 바꾸지 않고 빠진 칸 · 빠진 행만 보탠다.
- 동기화 · 갱신 시각: 각 표 `updated_at` · `hospital.menu_synced_at` · `crm_connection.connected_at` · `external_ref.synced_at` · `external_ref.external_updated_at`.

| 표 | 행 | 비고 |
|---|---|---|
| `hospital` | 1 | 병원 정보 칸 17개 포함 · dev 에 값이 있는 칸은 `registered_name` · `nationality` · `nursing_institution_number` 뿐(나머지 null 그대로) · 빠졌던 `company_registration_number` 칸 보충 |
| `hospital_operation_timetable` | 7 | 요일별 운영 시간 |
| `hospital_day_off` | 0 | dev 에 행 없음 |
| `crm_connection` | 1 | `config` 는 SELECT 하지 않음 — 평문 `tenant_id` · `room_assign_etc_task_id` 만 가짜 · `tenant_info.hospitalCode` 가짜 |
| `zone` | 2 |  |
| `room` | 41 | 기존 28행(화면에 나온 방) 그대로 + 나머지 13행 보탬 |
| `reservation_group` | 13 |  |
| `reservation_group_capacity` | 14 | 그룹 × 구역 정원 |
| `reservation_group_timetable` | 91 | 그룹 × 요일 |
| `reservation_group_day_off` | 0 | dev 에 행 없음 |
| `reservation_rule` | 2 |  |
| `reservation_rule_component` | 4 |  |
| `reservation_rule_event` | 19 | `payload` 안 KOS id 가짜 |
| `customer_type` | 6 | 수가 유형 |
| `customer_category` | 7 | 고객 분류 |
| `funnel_category` | 0 | dev 에 행 없음 |
| `funnel` | 15 | 유입 채널 |
| `agreement_category` | 5 |  |
| `agreement_template` | 7 | 제목 앞 병원 표시 꼬리표 → `[샘플의원_본점]` · 파일 이름 가짜 · `file_key` · `sha256` 은 내보내지 않음(파일 = `assets/placeholder-photo.png` 자리표시) |
| `external_ref` | 99 | 위 설정 행들의 KOS 연결 — 외부 id · 번호 가짜 · `synced_at` = 동기화 시각 |

다시 뜨기: `ssh -f -N day-db` 뒤 `PGSERVICE=day-dev python3 tools/export_settings.py --out data/natural`(`run_all.sh` 의 natural 내보내기 뒤에도 돈다). 누출 검사(`leak_values.py`)는 연결 설정 JSON 값 · 동의서 파일 이름 · 제목 꼬리표까지 본다.
