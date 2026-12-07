"""화면 · 상태 목록 — capture.py 가 읽는다.

id = pages/<id>.html. url · actions 의 {키} 는 targets.py 가 고른 id(방문 · 고객 · 요청).
actions: ("click", css[, n]) · ("point", css, fx, fy[, "right"]) 실제 마우스 · ("js", 식) · ("wait", css) · ("idle", 초)
auth: staff(기본) · none(새 브라우저 · 비로그인) · agency(새 브라우저 · 에이전시 로그인)
phase: natural(기본 · 날짜 그대로) · shifted(shift_days.py 뒤 · 시술 현황판)
"""

STATES: list[dict] = []


def S(id: str, url: str, screen: str, route: str, template: str, state: str, actions=(), **kw) -> None:
    STATES.append(dict(id=id, url=url, screen=screen, route=route, template=template, state=state,
                       actions=list(actions), **kw))


def by_text(sel: str, text: str) -> str:
    """보이는 글자로 고르는 JS 클릭."""
    return (f"(() => {{ const el = [...document.querySelectorAll({sel!r})].find(e => (e.innerText || '')"
            f".trim().startsWith({text!r})); if (!el) throw new Error('no ' + {text!r}); el.click(); }})()")


def type_into(sel: str, value: str) -> str:
    return (f"(() => {{ const el = document.querySelector({sel!r}); el.focus(); el.value = {value!r};"
            " el.dispatchEvent(new Event('input', {bubbles: true}));"
            " el.dispatchEvent(new KeyboardEvent('keyup', {bubbles: true})); })()")


# --- 로그인 · 공개 · 권한 ---------------------------------------------------------------------
S("login", "/login", "로그인", "GET /login", "login.html · partials/login_card.html", "기본", auth="none")
S("login-failed", "/login", "로그인", "POST /login", "login.html · partials/login_card.html",
  "잘못된 계정(오류)", [("js", "(() => { const f = document.querySelector('form[action=\"/login\"]');"
                         " f.email.value = 'nobody@example.com'; f.password.value = 'wrong-password'; f.submit(); })()"),
                       ("idle", 1.2)], auth="none")
S("login-expired", "/login?reason=session_expired", "로그인", "GET /login?reason=session_expired",
  "login.html", "세션 만료 안내", auth="none")
S("login-logged-out", "/login?reason=logged_out", "로그인", "GET /login?reason=logged_out",
  "login.html", "로그아웃 안내", auth="none")
S("privacy", "/privacy", "공개 안내", "GET /privacy", "public_page.html", "개인정보 처리 안내", auth="none")
S("support", "/support", "공개 안내", "GET /support", "public_page.html", "지원", auth="none")
S("questionnaire-no-token", "/q", "문진(고객)", "GET /q", "questionnaire.html", "토큰 없음", auth="none")

# --- 예약 현황 -------------------------------------------------------------------------------
R = "reservations.html · partials/reservations_main.html · reservations_parts.html"
S("reservations", "/reservations", "예약 현황", "GET /reservations · GET /reservations/requests", R + " · reservations_request_list.html", "오늘 · 공지/예약 탭(예약 요청 목록)")
S("reservations-busy", "/reservations?date={busy_date}", "예약 현황", "GET /reservations?date=", R,
  "예약 많은 날(지난 2주 중 최다)", scroll_top=False,
  actions=[("js", "document.querySelector('[data-day-res-scroll]')?.scrollTo(0, 0)")])
S("reservations-calendar", "/reservations", "예약 현황", "GET /reservations", R, "날짜 달력 팝오버",
  [("click", "[data-day-res-date-label]")])
S("reservations-filter", "/reservations", "예약 현황", "GET /reservations", R, "상태 필터 팝오버",
  [("click", "[data-day-res-filter-btn]")])
S("reservations-here", "/reservations", "예약 현황", "GET /reservations", R, "원내 현황 탭",
  [("click", "[data-day-tab=here]")])
S("reservations-notice-edit", "/reservations", "예약 현황", "GET /reservations", R, "공지 수정 중",
  [("click", "[data-day-res-notice-edit]")])
D = "partials/reservations_detail.html"
for step, label in (("reserved", "예약"), ("reception", "접수"), ("consultation_waiting", "상담 대기"),
                    ("consultation", "상담 진행"), ("procedure_waiting", "시술 대기"), ("procedure", "시술 진행"),
                    ("procedure_done", "시술 완료"), ("completed", "귀가 완료"), ("canceled", "예약 취소")):
    S(f"res-detail-{step.replace('_', '-')}", "/reservations?date={v_%s_date}" % step, "예약 상세(모달)",
      "GET /reservations/visits/{id}", D, f"단계 「{label}」",
      [("click", '[data-day-res-card="{v_%s}"]' % step), ("wait", "#reservation-detail[open]")])
OPEN_CONSULT = [("click", '[data-day-res-card="{v_consultation}"]'), ("wait", "#reservation-detail[open]")]
OPEN_RESERVED = [("click", '[data-day-res-card="{v_reserved}"]'), ("wait", "#reservation-detail[open]")]
S("res-detail-payreq-open", "/reservations?date={v_payreq_date}", "예약 상세(모달)", "GET /reservations/visits/{id}",
  D + " · reservations_payment_requests.html", "차티 수납 요청 펼침",
  [("click", '[data-day-res-card="{v_payreq}"]'), ("wait", "#reservation-detail[open]"),
   ("js", "document.querySelectorAll('#reservation-detail details').forEach(d => d.open = true)")])
S("res-detail-counselor", "/reservations?date={v_consultation_date}", "예약 상세(모달)",
  "GET /reservations/visits/{id}", D, "상담사 고르기 팝오버",
  OPEN_CONSULT + [("click", "[data-day-pop=reservation-detail-counselor]")])
S("res-detail-room", "/reservations?date={v_consultation_date}", "예약 상세(모달)",
  "GET /reservations/visits/{id}", D, "관리실 고르기 팝오버",
  OPEN_CONSULT + [("click", "[data-day-pop=reservation-detail-room]")])
S("res-detail-discharge", "/reservations?date={v_consultation_date}", "예약 상세(모달)",
  "GET /reservations/visits/{id}", D + " · reservations_dialogs.html", "귀가 처리 확인",
  OPEN_CONSULT + [("click", "#reservation-detail [data-day-open-dialog]:not([disabled])")])
S("res-detail-companion", "/reservations?date={v_reserved_date}", "예약 상세(모달)",
  "GET /reservations/visits/{id}", D, "동행 추가 편집",
  OPEN_RESERVED + [("click", "#reservation-detail [data-day-res-grp-edit]")])
S("res-detail-doctor", "/reservations?date={v_reserved_date}", "예약 상세(모달)",
  "GET /reservations/visits/{id}", D, "의사 지정 바꾸기",
  OPEN_RESERVED + [("click", "#reservation-detail [data-day-res-doc-edit]")])
S("res-detail-cancel", "/reservations?date={v_reserved_date}", "예약 상세(모달)",
  "GET /reservations/visits/{id}", D + " · reservations_dialogs.html", "예약 취소 확인",
  OPEN_RESERVED + [("click", "#reservation-detail [data-day-open-dialog=reservation-cancel]")])
S("res-detail-qr", "/reservations", "예약 상세(모달)",
  "GET /reservations/visits/{id}/display-targets", D + " · reservations_display.html · reservations_display_targets.html",
  "문진 QR 팝오버", [("click", '[data-day-res-card="{v_open_foreign}"]'), ("wait", "#reservation-detail[open]"),
                 ("click", "#reservation-detail [data-day-res-dp-open=questionnaire]")], phase="shifted")
S("res-detail-scan", "/reservations", "예약 상세(모달)",
  "GET /reservations/visits/{id}/display-targets", D + " · reservations_display.html", "여권 스캔 팝오버(외국인)",
  [("click", '[data-day-res-card="{v_open_foreign}"]'), ("wait", "#reservation-detail[open]"),
   ("click", "#reservation-detail [data-day-res-dp-open=scan]")], phase="shifted")
B = "partials/reservations_book.html"
S("res-book-edit", "/reservations?date={v_reserved_date}", "예약 등록/변경(창)", "GET /reservations/visits/{id}/edit",
  B, "예약 변경", OPEN_RESERVED + [("click", "#reservation-detail [data-day-res-book-open]"),
                                ("wait", "[data-day-res-book=edit]")])
S("res-book-new", "/reservations?date={v_future_date}", "예약 등록/변경(창)", "GET /reservations/book", B,
  "새 예약(빈 칸 누르기)", [("point", "[data-day-res-sched][data-day-res-bookable] [data-day-res-col]", 0.5, 0.04),
                       ("wait", "[data-day-res-book=new]")])
S("res-book-who", "/reservations?date={v_future_date}", "예약 등록/변경(창)", "GET /reservations/customers",
  B + " · reservations_book_who.html", "고객 검색 결과",
  [("point", "[data-day-res-sched][data-day-res-bookable] [data-day-res-col]", 0.5, 0.04),
   ("wait", "[data-day-res-book=new]"), ("js", type_into("[data-day-res-who-q]", "{cust_name_q}")), ("idle", 1.5)])
S("res-ctx", "/reservations?date={v_reserved_date}", "예약 현황", "GET /reservations",
  "partials/reservations_dialogs.html", "예약 카드 우클릭 메뉴",
  [("point", '[data-day-res-card="{v_reserved}"]', 0.5, 0.3, "right")])
S("res-ctx-companion", "/reservations?date={v_reserved_date}", "예약 현황",
  "GET /reservations/visits/{id}/companions", "partials/reservations_ctx_companions.html", "우클릭 → 동행 추가 하위 메뉴",
  [("point", '[data-day-res-card="{v_reserved}"]', 0.5, 0.3, "right"),
   ("click", "[data-day-res-ctx-do=companion]"), ("idle", 1)])
S("res-ctx-cancel", "/reservations?date={v_reserved_date}", "예약 현황", "GET /reservations",
  "partials/reservations_dialogs.html", "우클릭 → 예약 취소 확인",
  [("point", '[data-day-res-card="{v_reserved}"]', 0.5, 0.3, "right"), ("click", "[data-day-res-ctx-do=cancel]")])
Q = "partials/reservations_request_window.html · reservations_request_thread.html · reservations_request_day.html"
for st, label in (("requested", "요청됨"), ("confirmed", "확정"), ("canceled", "취소"), ("closed", "닫힘")):
    S(f"res-request-{st}", "/reservations?request={rq_%s}" % st, "예약 요청 스레드(창)",
      "GET /reservations/requests/{id} · GET /reservations/requests/{id}/day", Q, f"요청 상태 「{label}」", [("wait", "#reservation-request[open]")])

# --- 고객 -----------------------------------------------------------------------------------
C = "customers.html · partials/customers_list.html · customer_filters.html"
S("customers", "/customers", "고객 목록", "GET /customers", C, "기본(1쪽)")
S("customers-search", "/customers?kind=name&q={cust_name_q}", "고객 목록", "GET /customers?q=", C, "이름 검색 결과")
S("customers-empty", "/customers?kind=name&q=%EC%97%86%EB%8A%94%EC%9D%B4%EB%A6%84", "고객 목록", "GET /customers?q=",
  C, "검색 결과 없음")
S("customers-page2", "/customers?page=2", "고객 목록", "GET /customers?page=2", C, "2쪽")
CC = "customer_chart.html · partials/customer_chart.html · customer_summary.html"
S("chart-visit", "/customers/{cust}/chart", "고객 차트", "GET /customers/{id}/chart", CC + " · customer_history.html",
  "방문기록 탭")
S("chart-visit-all", "/customers/{cust_pay}/chart", "고객 차트", "GET /customers/{id}/chart",
  CC + " · customer_history.html", "방문기록 모두 펼침", [("click", "[data-cc-expand=visits]")])
S("chart-visit-search", "/customers/{cust_pay}/chart", "고객 차트", "GET /customers/{id}/chart/history",
  CC + " · customer_history.html", "방문기록 검색 결과(강조)",
  [("js", "(() => { const f = document.getElementById('cc-filters-visit');"
          " const q = document.querySelector('input[name=q][form=cc-filters-visit]') || f.querySelector('input[name=q]');"
          " q.value = '보톡스'; f.requestSubmit(); })()"), ("idle", 1.5)])
S("chart-visit-filter", "/customers/{cust}/chart", "고객 차트", "GET /customers/{id}/chart",
  CC + " · customer_calendar.html", "방문기록 필터 열림",
  [("click", "summary[aria-controls=cc-filter-box-visit]")])
S("chart-visit-memo", "/customers/{cust}/chart", "고객 차트", "GET /customers/{id}/chart/visits/{v}/memo/{kind}",
  CC + " · customer_visit_memo.html", "예약 메모 편집", [("click", "[data-cc-visit-memo-action]"), ("idle", 1)])
S("chart-memo-add", "/customers/{cust}/chart", "고객 차트", "GET /customers/{id}/chart · GET /customers/{id}/chart/memos",
  CC + " · customer_memos.html", "직원 메모 추가 폼", [("js", by_text("summary", "메모 추가"))])
S("chart-pay", "/customers/{cust_pay}/chart?tab=pay", "고객 차트", "GET /customers/{id}/chart?tab=pay · GET /customers/{id}/chart/payments",
  CC + " · customer_sales.html · customer_sale_groups.html · customer_holdings.html", "시술/결제 탭")
S("chart-pay-day", "/customers/{cust_pay}/chart?tab=pay", "고객 차트", "GET /customers/{id}/chart?tab=pay",
  CC + " · customer_sale_details.html · customer_sale_detail.html", "날짜별 거래 펼침",
  [("js", "document.querySelectorAll('summary[aria-controls^=cc-ledger-day]').forEach((s, i) => { if (i < 2) s.click(); })"),
   ("idle", 1)])
S("chart-pay-filter", "/customers/{cust_pay}/chart?tab=pay", "고객 차트", "GET /customers/{id}/chart?tab=pay",
  CC + " · customer_calendar.html", "시술/결제 필터 열림", [("click", "summary[aria-controls=cc-filter-box-pay]")])
S("chart-info", "/customers/{cust}/chart?tab=info", "고객 차트", "GET /customers/{id}/chart?tab=info",
  CC + " · customer_info.html · customer_consent.html", "고객 정보 탭")
S("chart-catalog-purchase", "/customers/{cust}/chart/catalog/purchase", "고객 차트", "GET /customers/{id}/chart/catalog/{mode}",
  CC + " · customer_catalog.html", "시술 상품 구매 고르기(mode=purchase)")
S("chart-catalog-charge", "/customers/{cust}/chart/catalog/charge", "고객 차트", "GET /customers/{id}/chart/catalog/{mode}",
  CC + " · customer_catalog_charge.html", "금액권 충전(mode=charge)")

# --- 에이전시 · 견본 -------------------------------------------------------------------------
S("agency-login", "/agency", "에이전시 요청", "GET /agency", "agency.html(+ day.js 화면)", "로그인 폼", auth="none")
S("agency-home", "/agency", "에이전시 요청", "GET /agency", "agency.html(+ day.js 화면)", "로그인 뒤 요청 목록",
  auth="agency")
S("kit", "/dev/kit", "컴포넌트 견본(dev)", "GET /dev/kit", "kit.html · partials/kit_page.html", "기본")
S("kit-modal", "/dev/kit", "컴포넌트 견본(dev)", "GET /dev/kit/modal/{kind}", "partials/kit_modal.html", "호출 모달",
  [("click", "[hx-get='/dev/kit/modal/call']"), ("idle", 1)])
S("kit-board", "/dev/kit/board", "시술 현황 견본(dev)", "GET /dev/kit/board", "board.html · partials/board_main.html",
  "견본 카드")

# --- 권한 없음 --------------------------------------------------------------------------------
S("forbidden", "/reservations", "권한 없음", "GET /reservations(보기 권한 없는 직무)",
  "forbidden.html · partials/forbidden_page.html", "예약 보기 권한 없음(격리 DB 에서 그 직무 권한 행을 지움)", auth="limited")

# --- 에이전시(로그인 뒤) -----------------------------------------------------------------------
S("agency-detail", "/agency", "에이전시 요청", "GET /agency", "agency.html(+ day.js 화면)", "요청 상세",
  [("js", "document.querySelector('aside[data-day-ag-scroll=side] button').click()"), ("idle", 1.2)], auth="agency")
S("agency-new", "/agency", "에이전시 요청", "GET /agency", "agency.html(+ day.js 화면)", "새 요청 작성",
  [("js", by_text("button", "새 요청")), ("idle", 1.2)], auth="agency")
S("agency-list", "/agency", "에이전시 요청", "GET /agency", "agency.html(+ day.js 화면)", "요청 목록 탭",
  [("js", by_text("button", "요청 목록")), ("idle", 1.2)], auth="agency")

# --- 시술 현황(판 — 날짜를 민 뒤) ---------------------------------------------------------------
BD = "board.html · partials/board_main.html · board_parts.html · board_regions.html"
SH = dict(phase="shifted")
S("board", "/board", "시술 현황", "GET /board", BD, "시술대기 순 · 확인 필요 탭", **SH)
S("board-inbox-call", "/board", "시술 현황", "GET /board", BD, "수락 대기 탭", [("click", "[data-day-tab=call]")], **SH)
S("board-inbox-done", "/board", "시술 현황", "GET /board", BD + " · board_done_list.html", "시술 완료 탭",
  [("click", "[data-day-tab=done]")], **SH)
S("board-done-search-empty", "/board", "시술 현황", "GET /board/search", BD + " · board_done_list.html",
  "시술 완료 검색 결과 없음", [("click", "[data-day-tab=done]"), ("js", type_into("#done-q", "없는이름")), ("idle", 1.5)], **SH)
S("board-room", "/board?sort=room", "시술 현황", "GET /board?sort=room", BD, "방별 순", **SH)
S("board-memo-open", "/board", "시술 현황", "GET /board", BD, "오더 메모 펼침", [("click", "[data-day-memo-toggle]")], **SH)
S("board-pop-room", "/board", "시술 현황", "GET /board", BD, "방 바꾸기 팝오버", [("click", "[data-day-pop^=room-]")], **SH)
S("board-pop-doctor", "/board", "시술 현황", "GET /board", BD, "원장 변경 팝오버", [("click", "[data-day-pop^=doctor-]")], **SH)
S("board-pop-call", "/board", "시술 현황", "GET /board", BD + " · board_action.html", "의사 호출 팝오버",
  [("click", "[data-day-pop^=call-]")], **SH)
S("board-pop-more", "/board", "시술 현황", "GET /board", BD, "시술 더보기 메뉴", [("click", "[data-day-pop^=more-]")], **SH)
BC = "partials/board_chart.html · board_chart_parts.html · board_chart_tab.html"
OPEN_CHART = [("click", '[data-day-card="{v_board}"] [data-day-row-get]'), ("wait", "dialog[open][id^=chart-view]")]
S("board-chart-assignee", "/board", "시술 차트(모달)", "GET /board/visits/{id}/chart", BC, "간호관리차트 탭",
  OPEN_CHART + [("click", "dialog[open] [data-day-tab=assignee]")], **SH)
S("board-chart-doctor", "/board", "시술 차트(모달)", "GET /board/visits/{id}/chart", BC, "의사차트 탭",
  OPEN_CHART + [("click", "dialog[open] [data-day-tab=doctor]")], **SH)
S("board-chart-photos", "/board", "시술 차트(모달)", "GET /board/visits/{id}/photos", BC + " · board_photos.html",
  "시술전후사진 탭(회색 자리표시 사진)",
  [("click", "[data-day-tab=done]"), ("click", 'button[data-day-row-get*="{v_photo}"]'),
   ("wait", "dialog[open][id^=chart-view]"),
   ("click", "dialog[open] [data-day-tab=photos]"), ("idle", 2)], **SH)
S("board-chart-customer", "/board", "고객 차트", "GET /board/visits/{id}/customer-chart", BC + " · customer_chart.html",
  "시술 차트에서 연 고객 차트", OPEN_CHART + [("click", "dialog[open] [data-cc-from-board]"), ("idle", 1.5)], **SH)
S("res-today-shifted", "/reservations", "예약 현황", "GET /reservations", R, "오늘(판 날짜) · 원내 현황 탭",
  [("click", "[data-day-tab=here]")], **SH)
KOS_FAILED = '{"type": "kos_failed", "eventId": "{event_id}", "visitId": "{v_board}", "action": null, "writeId": null}'
S("board-toast-kos-failed", "/board", "시술 현황", "GET /board/stream(SSE kos_failed)",
  BD + " · board_toast_kos_failed.html", "KOS 반영 실패 토스트", [("idle", 1.5), ("publish", KOS_FAILED)], **SH)
S("res-toast-kos-failed", "/reservations", "예약 현황", "GET /reservations/stream(SSE kos_failed)",
  R + " · reservations_toast_kos_failed.html", "예약 쓰기 실패 토스트", [("idle", 1.5), ("publish", KOS_FAILED)], **SH)
S("chart-memo-empty-toast", "/customers/{cust}/chart", "고객 차트", "POST /customers/{id}/chart/memos/{operation}",
  CC + " · customer_memo_error.html", "직원 메모 빈 값 저장(검증 토스트)",
  [("js", by_text("summary", "메모 추가")), ("js", "(() => { const f = document.querySelector('[data-cc-memo-form]');"
   " (f.querySelector('button[type=submit]') || [...f.querySelectorAll('button')].find(b => b.innerText.trim() === '저장')).click(); })()"),
   ("idle", 1.5)])
S("questionnaire", "/reservations", "문진(고객)", "GET /q?t=…", "questionnaire.html(+ day.js 화면)", "문진 링크 열기 — 첫 화면",
  [("click", '[data-day-res-card="{v_open_foreign}"]'), ("wait", "#reservation-detail[open]"),
   ("click", "#reservation-detail [data-day-res-dp-open=questionnaire]"),
   ("js", "window.open = (u) => { window.__opened = u; return null; }"),
   ("click", "[data-day-res-dp-link-act=open] button"), ("sleep", 2),
   ("js", "(() => { if (!window.__opened) throw new Error('no link'); location.href = window.__opened; })()"),
   ("sleep", 2), ("idle", 1.5)], **SH)
