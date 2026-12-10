/* DAY 화면 동작 — 프레임워크 없음 · eval 없음 · 인라인 스크립트 없음(CSP). 이벤트 위임 + data-* 만.
 * 모달 열기 · 닫기 · 목록 거르기 · 진행 표시줄은 medikit.js(centurion 키트)가 하고, 여기는 DAY 부품(ui.html)의 동작이다.
 *
 *   [data-tip]                          G3  떠 있는 툴팁 하나(카드가 넘침을 잘라서 fixed 로 옮긴다 · 0.1초 뒤)
 *   [data-day-pop="id"]                 G16 팝오버 · 메뉴 · 콤보 목록 · 의사 호출 창 열기 — 트리거 아래(공간 없으면 위) ·
 *                                       바깥 클릭 · Esc · [data-day-pop-close] 닫기 · 포커스 복귀
 *   [data-day-combo]                    콤보박스 — 옵션을 고르면 hidden input · 글자 · aria-selected
 *   [data-day-acc]                      G4  아코디언 — aria-expanded 토글(높이 전환은 CSS)
 *   [data-day-toast]                    토스트 — 들어오면 보이고 2초 뒤 사라진다
 *   [data-day-check-all="g"] · [data-day-check="g"]   G11 전체 선택 · 혼합(−) · 고를 것 없으면 꺼짐
 *   [data-day-actionbar="g"]            G14 g 에서 1개 이상 고르면 올라온다 · [data-day-count] 개수(내려가는 동안 그대로)
 *   [data-day-quick="g"] · [data-day-quick-count] · [data-day-quick-start]   「바로 시작 · N건」 — 고른 준비중 줄 수 · 0 이면 버튼 꺼짐
 *   [data-day-clear-checks="g"]         그 조작(호출 창 form · 바로 시작 버튼)이 성공하면 g 체크를 푼다
 *   body[data-day-notify="url"]         웹 원장 호출 OS 알림(SPEC-005 U-5) — url/stream 신호 → url 목록 → 안 본 행 Notification(늘 · E5)
 *   [data-day-tabs="g"] [data-day-tab]  G2  탭 · 세그먼트 — 고르기 · ←→ 키 · [data-day-tab-panel="g:값"]
 *   [data-day-since]                    G13 1초마다 경과 글자 · [data-day-late-at] 넘으면 is-late
 *   [data-day-sort] · [data-day-sort-item] · [data-day-sort-handle]   G9 끌어서 순서 · 화살표 키 → `day:sorted`
 *   [data-day-memo-toggle]              G10 메모 펼치기 · 접기(제자리 펼침)
 *   [data-day-clear]                    E25 입력 지우기 X(글자가 있을 때만 보인다)
 *   form[data-day-pick]                 의사 호출 창 — 고르면 「선택됨」 · 버튼 켜기
 *   [data-day-open-dialog="id"]         화면 안 <dialog> 열기(닫아도 지우지 않는다)
 *   [data-day-row-open="id"]            줄 아무 데나 누르면 그 dialog — 버튼 · 체크박스 · 링크는 제외(E41 → E55)
 *   [data-day-row-get="url"]            누르면 그 조각을 #modal-root 로 받는다(차트 작성 · 개정 ⑯ — 열 때마다 새 값) ·
 *                                       시술명 영역 + 그 안 이름 버튼(키보드)에 단다(개정 ㉒ E6 · 2026-11-17 영역 전체) ·
 *                                       영역 안 다른 버튼(원장 변경 등)을 누르면 열지 않는다
 *   dialog[data-day-chart]              차트 모달(U-14 · 개정 ㉘) — 자동 저장 없음 · [data-day-chart-save="form id"] = 그 탭 form 을
 *                                       `day:chart-save` 로 보낸다(바뀐 줄만 · 계약 K2) · 미저장이면 ✕ · Esc = 확인 창(E59) · 바깥 = 아무 일 없음 ·
 *                                       [data-day-chart-photos] = 사진 탭을 고를 때마다 `day:photos-load` · 보이는 동안 10초 `?tick=1`(C30)
 *   form[data-day-room]                 방 옮기기(E53) — 방을 고르면 [data-day-room-submit](「점유 이동」 · 「이동」)이 켜진다
 *   [data-day-flash]                    dialog 가 열릴 때 그 섹션 깜빡임(E55) · 여는 쪽 [data-day-flash-sec="제목"] 이면 그 섹션
 *   [X-Day-Error] 응답                  조작 오류(400 · 404 · 409) — htmx 가 4xx 를 끼우지 않으므로 끼우게(본문 = oob 토스트)
 *   [data-day-refresh]                  SSE 로 다시 받는 판 — 창 · 메뉴 · 끌기 중이면 미루고(창 · 메뉴가 닫히거나 끌기가 끝나면 바로),
 *                                       받을 때 화면 상태를 지킨다
 *   <template data-day-toast-on="403">  조작이 403 · 413 · 500(X-Day-Error 없음)이면 그 상태의 이 토스트를 #day-toasts 에
 *   [data-day-keep]                     다시 받아도 지킬 것: 체크 · 탭 · 접힘 · 메모 펼침 · 검색 글자 · 스크롤 · 고른 카드
 *   [data-day-goto="id"]                누르면 판의 [data-day-card="id"] 로 가서 고른다(인박스 ↔ 판) · 고른 것을 다시 누르면 풀린다
 *   [data-day-asset-v]                  끼운 조각의 정적 파일 판이 이 페이지(meta asset-version)와 다르면 새로 읽는다(옛 day.js 방지)
 *   input[data-day-search="id"]         #id 안 [data-day-search-item] 을 거르고 [data-day-search-mark] 에 찾은 글자 표시 · 0건이면 [data-day-search-empty]
 *   input[data-day-search-server="id"]  서버가 거른 목록(#id · hx-get) — 들어오면 [data-day-search-mark] 에 찾은 글자 표시 ·
 *                                       판을 다시 받아 목록이 원래대로 돌아오면 검색어로 다시 청한다(`day:research`)
 *   dialog [data-day-flash]             서버가 넣은 창(#modal-root)이 열릴 때 그 섹션 깜빡임(E55)
 *   #board-version[data-day-version]    가진 판의 판(GET /board 로 받은 값만) — board 신호(본문 = version)가 이 이하이거나
 *                                       자기 조작 응답의 version(X-Day-Version)과 같으면 다시 받지 않는다(F8 · 리뷰 v3 W1)
 *   조작 응답(X-Day-Action)             누른 카드 + 함께 맞출 자리만 OOB(판 전체 다시 그리기 없음 · F8) — 바뀌는 자리의
 *                                       화면 상태(체크 · 접힘 · 탭 · 스크롤)를 지킨다 · 검색 중이면 시술 완료 목록은 다시 청한다
 *   [data-day-room-view]                방별 순 방 칸(U-17) — 조작 응답(성공) 뒤 판 전체를 지금 탭으로 다시 받는다(칸이 바뀔 수 있어서)
 *   [data-tip-delay="ms"]               툴팁을 그만큼 올려 둔 뒤에만 · 누름 · 키 입력이면 바로 닫는다(예약 카드 0.3초 — SPEC-006 U-5)
 *   [data-day-res-go="-1|1|today"]      예약 현황 날짜 바꾸기 — GET /reservations?date=(poll 없음) · source = #reservation-main(hx-push-url)
 *   [data-day-res-cal] · [data-day-res-go-date] · [data-day-res-cal-step]   달력(그 달 칸 · 이전 달 · 다음 달 · 고르면 그날)
 *   [data-day-res-filter="키"]          상태 필터 — 화면 안 흐리게만(수는 서버 값) · 다시 받아도 · 날짜를 옮겨도 남는다
 *   [data-day-res-sched]                예약 표 자리(카드 · 회색 면 · 열 폭 · 현재 시각 선 1분마다 · 처음 세로 위치) · 스크롤 지킴
 *   [data-day-res-scroll-by] · [data-day-res-poll]   좌우 넘김(끝이면 숨김) · SSE reservation 신호 때 다시 받기 source(10초 시계 없음 ·
 *                                       끌기 · 팝오버 · 숨은 탭 · 날짜 요청 중이면 미뤘다가 풀리면 한 번)
 *   [data-day-res-sse]                  예약 현황 SSE reservation · write_settled · write_confirmed 받는 자리(끼우지 않고 day.js 가 처리)
 *   [data-day-res-card] · [data-day-res-ctx-on]   카드 누르기 = 예약 상세 · 우클릭 = 메뉴(켜짐 줄 = 서버 값) · 「예약 변경」 = 옮기기 모드(점선 끌기)
 *   [data-day-res-bookable]             빈 칸 누르기 = 예약 등록 창(지난 날 · 권한 없음이면 서버가 이 표시를 안 단다)
 *   [data-day-res-book] · [data-day-res-detail] · [data-day-res-wait]   등록 창 · 예약 상세 · 결과 기다리는 쓰기(day:res-queued → SSE 까지 잠금)
 *   [data-day-res-lock]                 결과 전까지 잠그는 쓰기 버튼(D52)
 *   [data-day-rq-open="id"] · [data-day-rq-card] · [data-day-rq-list]   예약 요청 목록 · 상세 창(DAY-SPEC-008) — SSE reservation_request 때 다시 받기 ·
 *                                       [data-day-rq-mode] · [data-day-rq-hour] · [data-day-rq-go] · [data-day-rq-unpick]   입력부 종류 · 2열 일시 고르기 · 날짜 · 칩 빼기
 *   [data-day-rq-open-on-load="id"]     ?request= 로 들어오면 그 창을 연다(웹 OS 알림 누르기)
 */
(() => {
  "use strict";

  if (document.documentElement.hasAttribute("data-day-mounted")) return;
  document.documentElement.setAttribute("data-day-mounted", "");

  // Native scheduling and I/O stay in this owner-aware boundary.
  function createDayRuntime(host) {
    const motionPreference = host.matchMedia(
      "(prefers-reduced-motion: reduce)",
    );
    const reducedMotion = () => motionPreference.matches;
    const timers = new Map();
    const resources = new Map();
    const alive = (owner) => owner && owner.isConnected !== false;
    const put = (store, owner, key, value) => {
      if (!store.has(owner)) store.set(owner, new Map());
      store.get(owner).set(key, value);
    };
    const remove = (store, owner, key, value) => {
      const group = store.get(owner);
      if (!group || group.get(key) !== value) return false;
      group.delete(key);
      if (!group.size) store.delete(owner);
      return true;
    };
    const cancel = (owner, key) => {
      const job = timers.get(owner)?.get(key);
      if (!job) return;
      remove(timers, owner, key, job);
      if (job.frame) host.cancelAnimationFrame(job.handle);
      else host.clearTimeout(job.handle);
    };
    const defer = (owner, key, callback, delay = 0) => {
      if (!alive(owner)) return;
      const deadline = host.Date.now() + delay;
      const pending = timers.get(owner)?.get(key);
      if (pending && !pending.frame) {
        pending.callback = callback;
        pending.deadline = deadline;
        return;
      }
      cancel(owner, key);
      const job = { callback, deadline, frame: false, handle: null };
      const fire = () => {
        if (!alive(owner)) return cancel(owner, key);
        const remaining = job.deadline - host.Date.now();
        if (remaining > 0) {
          job.handle = host.setTimeout(fire, remaining);
          return;
        }
        remove(timers, owner, key, job);
        job.callback();
      };
      put(timers, owner, key, job);
      job.handle = host.setTimeout(fire, delay);
    };
    const frame = (owner, key, callback) => {
      if (!alive(owner)) return;
      const pending = timers.get(owner)?.get(key);
      if (pending?.frame) {
        pending.callback = callback;
        return;
      }
      cancel(owner, key);
      const job = { callback, frame: true, handle: null };
      put(timers, owner, key, job);
      job.handle = host.requestAnimationFrame(() => {
        remove(timers, owner, key, job);
        if (alive(owner)) job.callback();
      });
    };
    const dispose = (owner, key) => {
      const value = resources.get(owner)?.get(key);
      if (value && remove(resources, owner, key, value)) value();
    };
    const own = (owner, key, close) => {
      dispose(owner, key);
      put(resources, owner, key, close);
      return () => {
        if (remove(resources, owner, key, close)) close();
      };
    };
    const listen = (owner, key, target, type, callback, options) => {
      if (!alive(owner)) return () => {};
      dispose(owner, key);
      target.addEventListener(type, callback, options);
      return own(owner, key, () =>
        target.removeEventListener(type, callback, options),
      );
    };
    const observe = (owner, key, target, callback, options) => {
      if (!alive(owner)) return () => {};
      dispose(owner, key);
      const observer = new host.MutationObserver(callback);
      observer.observe(target, options);
      return own(owner, key, () => observer.disconnect());
    };
    // 크기 관찰(ResizeObserver) — 주인이 지워지면(release) 끊는다 · 모르는 브라우저는 아무 일 없음
    const resize = (owner, key, target, callback) => {
      if (!alive(owner) || !host.ResizeObserver) return () => {};
      dispose(owner, key);
      const observer = new host.ResizeObserver(callback);
      observer.observe(target);
      return own(owner, key, () => observer.disconnect());
    };
    const source = (owner, key, url, handlers) => {
      if (!alive(owner)) return () => {};
      dispose(owner, key);
      const stream = new host.EventSource(url);
      let closed = false;
      let close;
      for (const [event, callback] of Object.entries(handlers)) {
        stream.addEventListener(event, (e) => {
          if (!closed && alive(owner)) callback(e);
          else close();
        });
      }
      close = own(owner, key, () => {
        closed = true;
        stream.close();
      });
      return close;
    };
    const motion = (owner, key, frames, options) => {
      dispose(owner, key);
      if (!alive(owner) || reducedMotion()) return Promise.resolve();
      const animation = owner.animate(frames, options);
      const cancel = () => animation.cancel();
      own(owner, key, cancel);
      const finished = () => {
        remove(resources, owner, key, cancel);
      };
      // cancel() rejects Animation.finished; every owned animation handles both paths.
      return animation.finished.then(finished, finished);
    };
    const read = async (owner, key, url, format, options = {}) => {
      if (
        (options.method || "GET").toUpperCase() !== "GET" ||
        options.body != null
      )
        throw new TypeError("DAY json is a read-only API");
      if (!alive(owner))
        throw new host.DOMException("Read cancelled", "AbortError");
      const controller = new host.AbortController();
      const close = () => controller.abort();
      own(owner, key, close);
      defer(owner, `${key}:timeout`, close, 15000);
      try {
        const response = await host.fetch(url, {
          ...options,
          signal: controller.signal,
        });
        if (!response.ok) throw new Error(String(response.status));
        const value = await response[format]();
        if (controller.signal.aborted || !alive(owner))
          throw new host.DOMException("Read cancelled", "AbortError");
        return value;
      } finally {
        if (remove(resources, owner, key, close))
          cancel(owner, `${key}:timeout`);
      }
    };
    // 쓰기도 되는 요청(고객 문진 공개 API) — 상태 · 본문(JSON 아니면 null)을 그대로 돌려준다
    const exchange = async (owner, key, url, options = {}) => {
      if (!alive(owner))
        throw new host.DOMException("Request cancelled", "AbortError");
      const controller = new host.AbortController();
      const close = () => controller.abort();
      own(owner, key, close);
      defer(owner, `${key}:timeout`, close, 30000);
      try {
        const response = await host.fetch(url, {
          ...options,
          signal: controller.signal,
        });
        let data = null;
        try {
          data = await response.json();
        } catch {
          data = null;
        }
        return { ok: response.ok, status: response.status, data };
      } finally {
        if (remove(resources, owner, key, close))
          cancel(owner, `${key}:timeout`);
      }
    };
    // 파일 받기(에이전시 엑셀 A6 · Bearer 헤더라 링크 이동이 아님) — 상태 · Blob(성공만) · Content-Disposition
    const file = async (owner, key, url, options = {}) => {
      if (!alive(owner))
        throw new host.DOMException("Request cancelled", "AbortError");
      const controller = new host.AbortController();
      const close = () => controller.abort();
      own(owner, key, close);
      defer(owner, `${key}:timeout`, close, 60000);
      try {
        const response = await host.fetch(url, {
          ...options,
          signal: controller.signal,
        });
        const blob = response.ok ? await response.blob() : null;
        return {
          ok: response.ok,
          status: response.status,
          blob,
          disposition: response.headers.get("Content-Disposition") || "",
        };
      } finally {
        if (remove(resources, owner, key, close))
          cancel(owner, `${key}:timeout`);
      }
    };
    const release = (owner) => {
      for (const key of [...(timers.get(owner)?.keys() || [])])
        cancel(owner, key);
      for (const key of [...(resources.get(owner)?.keys() || [])])
        dispose(owner, key);
    };
    return {
      defer,
      frame,
      cancel,
      listen,
      observe,
      resize,
      source,
      json: (owner, key, url, options) =>
        read(owner, key, url, "json", options),
      text: (owner, key, url, options) =>
        read(owner, key, url, "text", options),
      exchange,
      file,
      motion,
      reducedMotion,
      dispose,
      release,
    };
  }
  const runtime = createDayRuntime(window);
  const openedPayments = new Set();
  const paymentReturns = new Map();
  const paymentChecks = new Set();
  const PAYMENT_RETURN_WINDOW = 30 * 60 * 1000;
  const paymentView = ({ chart, visit }) =>
    chart
      ? document.querySelector(`[data-cc-url="${CSS.escape(chart)}"][open]`)
      : document.querySelector(
          `[data-day-res-detail="${CSS.escape(visit)}"][open]`,
        );
  const paymentToast = (owner, kind) => {
    const toast = owner?.querySelector(`template[data-day-payment-${kind}]`);
    const host = document.getElementById("day-toasts");
    if (toast instanceof HTMLTemplateElement && host) {
      host.append(toast.content.cloneNode(true));
      showToasts(host);
    }
  };
  const paymentControlKey = (control, path) =>
    path +
    "#" +
    (control.closest("[data-day-payment-entry]")?.dataset.dayPaymentEntry ||
      "");
  const syncPaymentChecks = (root) => {
    for (const button of root?.querySelectorAll("[data-day-payment-check]") ||
      []) {
      const path = button.dataset.dayPaymentCheck;
      button.hidden = !openedPayments.has(paymentControlKey(button, path));
      if (paymentChecks.has(path)) button.setAttribute("aria-busy", "true");
      else button.removeAttribute("aria-busy");
    }
  };
  const checkPayment = async (path, scope, manual) => {
    const owner = paymentView(scope);
    if (!owner || paymentChecks.has(path)) return;
    paymentReturns.delete(path);
    if (scope.holdings) {
      owner.dispatchEvent(new CustomEvent("day:holdings-returned"));
      return;
    }
    paymentChecks.add(path);
    syncPaymentChecks(owner);
    try {
      const reply = await runtime.exchange(document, path, path, {
        method: "POST",
        headers: JSON.parse(document.body.getAttribute("hx-headers") || "{}"),
      });
      if (reply.status !== 204) throw new Error("payment refresh failed");
      const active = paymentView(scope);
      if (active) {
        active.dispatchEvent(
          new CustomEvent("day:payment-refreshed", { detail: scope }),
        );
        if (manual) paymentToast(active, "checked");
      }
    } catch {
      if (manual) paymentToast(paymentView(scope), "error");
    } finally {
      paymentChecks.delete(path);
      syncPaymentChecks(owner);
      const active = paymentView(scope);
      if (active !== owner) syncPaymentChecks(active);
      const pending = paymentReturns.get(path);
      if (
        !document.hidden &&
        pending?.returned &&
        pending.expires >= Date.now()
      )
        void checkPayment(path, pending.scope, false);
    }
  };
  const paymentReturn = (activeChart = null) => {
    if (document.hidden) return;
    for (const [path, pending] of paymentReturns) {
      if (pending.expires < Date.now() || !paymentView(pending.scope))
        paymentReturns.delete(path);
      else if (
        activeChart &&
        (!pending.refreshOnInteraction ||
          paymentView(pending.scope) !== activeChart)
      )
        continue;
      else {
        pending.returned = true;
        void checkPayment(path, pending.scope, false);
      }
    }
  };
  const paymentAction = (event) => {
    const control = event.target.closest?.(
      "[data-day-payment-link], [data-day-payment-check], [data-day-holdings-link]",
    );
    const owner = control?.closest("[data-cc-url], [data-day-res-detail]");
    if (!owner || event.defaultPrevented) return;
    const scope = {
      chart: owner.dataset.ccUrl,
      visit:
        owner.dataset.dayResDetail ||
        control.closest("[data-day-payment-visit]")?.dataset.dayPaymentVisit,
    };
    const path = control.dataset.dayPaymentCheck;
    if (path) {
      if (control.hidden) return;
      event.preventDefault();
      void checkPayment(path, scope, true);
      return;
    }
    const link = control.dataset.dayPaymentLink;
    const holdings = control.dataset.dayHoldingsLink;
    if (link) {
      openedPayments.add(paymentControlKey(control, link));
      syncPaymentChecks(owner);
    }
    if (holdings) scope.holdings = true;
    const refresh = link || holdings;
    paymentReturns.delete(refresh);
    if (paymentReturns.size >= 8)
      paymentReturns.delete(paymentReturns.keys().next().value);
    paymentReturns.set(refresh, {
      scope,
      expires: Date.now() + PAYMENT_RETURN_WINDOW,
      returned: false,
      refreshOnInteraction:
        !!holdings &&
        event.button === 0 &&
        !event.metaKey &&
        !event.ctrlKey &&
        !event.shiftKey &&
        !event.altKey,
    });
  };
  document.addEventListener("click", paymentAction);
  document.addEventListener("htmx:afterSwap", (event) =>
    syncPaymentChecks(event.detail?.elt),
  );
  document.addEventListener("auxclick", (event) => {
    if (event.button === 1) paymentAction(event);
  });
  window.addEventListener("focus", () => paymentReturn());
  document.addEventListener("visibilitychange", () => paymentReturn());
  const holdingsReturnOnInteraction = (event) => {
    if (!paymentReturns.size) return;
    const chart = event.target.closest?.("[data-cc-chart][open]");
    if (chart) paymentReturn(chart);
  };
  // Embedded browser tabs may keep the document focused while another tab is shown.
  document.addEventListener("pointerover", holdingsReturnOnInteraction);
  document.addEventListener("keydown", holdingsReturnOnInteraction);

  function createRequestProgress(element) {
    const pending = new WeakSet();
    let count = 0;
    const sync = () => {
      const progress = element();
      const active = count > 0;
      if (progress && progress.classList.contains("is-active") !== active)
        progress.classList.toggle("is-active", active);
    };
    return {
      sync,
      start(xhr) {
        if (xhr && !pending.has(xhr)) {
          pending.add(xhr);
          count++;
        }
        sync();
      },
      end(xhr) {
        if (xhr && pending.delete(xhr)) count--;
        sync();
      },
    };
  }
  const requestProgress = createRequestProgress(() =>
    document.getElementById("ms-progress"),
  );
  // Medikit's presentation hooks also run for cancelled requests. Reconcile after
  // dispatch, and count accepted XHRs rather than assuming only one request exists.
  document.addEventListener("htmx:beforeRequest", () => {
    runtime.defer(document, "request-progress", requestProgress.sync);
  });
  document.addEventListener("htmx:beforeSend", (e) =>
    requestProgress.start(e.detail?.xhr),
  );
  document.addEventListener("htmx:afterRequest", (e) =>
    requestProgress.end(e.detail?.xhr),
  );

  const $el = (target) => (target instanceof Element ? target : null);
  const each = (root, selector, fn) =>
    root.querySelectorAll(selector).forEach(fn);
  const INTERACTIVE =
    "button, a, input, select, textarea, label, [role=button], [data-day-pop]";

  // ── G3 툴팁 ───────────────────────────────────────────────
  let tip = null;
  let tipOwner = null;
  const tipEl = () => {
    if (!tip) {
      tip = document.createElement("div");
      tip.className = "day-tip";
      tip.setAttribute("role", "tooltip");
      tip.id = "day-tip";
    }
    return tip;
  };
  const showTip = (owner) => {
    const text = owner.getAttribute("data-tip");
    if (!text) return;
    if (tipOwner) hideTip();
    tipOwner = owner;
    const el = tipEl();
    const layer = owner.closest("dialog[open]") || document.body;
    if (el.parentElement !== layer) layer.appendChild(el);
    el.textContent = text;
    el.classList.remove("is-on");
    const r = owner.getBoundingClientRect();
    const w = el.offsetWidth;
    const left = Math.min(
      Math.max(8, r.left + r.width / 2 - w / 2),
      window.innerWidth - w - 8,
    );
    el.style.left = `${left}px`;
    el.style.top = `${r.bottom + 10}px`;
    owner.setAttribute("aria-describedby", "day-tip");
    // data-tip-delay(ms) — 그만큼 올려 둔 뒤에만 보인다(예약 카드 0.3초 · SPEC-006 U-5)
    const delay = Number(owner.getAttribute("data-tip-delay") || "");
    if (delay > 0)
      runtime.defer(owner, "tooltip", () => el.classList.add("is-on"), delay);
    else runtime.frame(owner, "tooltip", () => el.classList.add("is-on"));
  };
  const hideTip = () => {
    if (tipOwner) runtime.cancel(tipOwner, "tooltip");
    tip?.classList.remove("is-on");
    tipOwner?.removeAttribute("aria-describedby");
    tipOwner = null;
  };
  document.addEventListener("pointerover", (e) => {
    const owner = $el(e.target)?.closest("[data-tip]");
    if (owner && owner !== tipOwner) showTip(owner);
    else if (!owner && tipOwner) hideTip();
  });
  document.addEventListener("focusin", (e) => {
    const owner = $el(e.target)?.closest("[data-tip]");
    if (owner) showTip(owner);
  });
  document.addEventListener("focusout", hideTip);
  document.addEventListener("scroll", hideTip, true);
  // 예약 카드 툴팁 — 마우스 누름 · 키 입력이면 바로 사라진다(SPEC-006 U-5 · 시안 L2847)
  ["pointerdown", "keydown"].forEach((type) =>
    document.addEventListener(
      type,
      () => {
        if (tipOwner?.hasAttribute("data-tip-delay")) hideTip();
      },
      true,
    ),
  );

  // ── G16 팝오버 ─────────────────────────────────────────────
  let openPop = null; // { pop, trigger }
  const closePop = (returnFocus) => {
    if (!openPop) return;
    const { pop, trigger } = openPop;
    pop.hidden = true;
    trigger.setAttribute("aria-expanded", "false");
    trigger.closest(".day-proc")?.classList.remove("is-menu");
    openPop = null;
    if (returnFocus) trigger.focus();
    flushRefresh();
    document.dispatchEvent(new CustomEvent("day:pop-closed")); // 미룬 모달 다시 받기(예약 상세 D45)
  };
  const placePop = (pop, trigger) => {
    // data-day-pop-anchor = 자리를 잴 바깥 상자(칸 안 작은 단추가 연 팝오버를 칸 왼쪽 끝 · 바로 아래에 — 고침 7 생년월일 달력)
    const anchorSel = trigger.getAttribute("data-day-pop-anchor");
    const r = (
      (anchorSel && trigger.closest(anchorSel)) ||
      trigger
    ).getBoundingClientRect();
    // 고침 21 A2 — 콤보 목록 폭 = 트리거 폭 이상 · 항목 글자 한 줄만큼(고정 폭 아님) · 화면 폭 안(양쪽 12) ·
    // 재기 전에 왼쪽을 0 으로(지난 자리 때문에 내용 폭이 줄어 재지지 않게)
    const combo = pop.matches(".day-combo__list");
    if (combo) {
      pop.style.width = "";
      pop.style.left = "0px";
      pop.style.minWidth = `${Math.min(r.width, window.innerWidth - 24)}px`;
      pop.style.maxWidth = `${window.innerWidth - 24}px`;
    }
    const w = pop.offsetWidth;
    // align=start(의사 호출 창) = 트리거 왼쪽에 맞추고 오른쪽이 넘치면 왼쪽으로 당긴다 · 기본(메뉴) = 오른쪽 끝에 맞춘다
    const start =
      pop.getAttribute("data-day-pop-align") === "start" ? r.left : r.right - w;
    const left = Math.min(Math.max(12, start), window.innerWidth - w - 12);
    // 아래 → 안 되면 위 → 둘 다 모자라면 넓은 쪽에 두고 화면 안으로 당긴다
    pop.classList.remove("is-up");
    let h = pop.offsetHeight;
    const below = r.bottom + 6;
    const fitsBelow = below + h <= window.innerHeight - 12;
    const fitsAbove = r.top - 6 - h >= 12;
    const roomBelow = window.innerHeight - r.bottom;
    const down = fitsBelow || (!fitsAbove && roomBelow >= r.top);
    // 위로 열림 = is-up(방 고르기: 사용 불가 → 사용 가능 → 구역 탭이 단추 쪽 · 목록이 내용 높이로 줄어 아래 끝이 단추에 붙음 —
    // hb-fix-3 ⑤ · 시안 v59) · 바뀐 높이로 다시 잰다
    if (!down) {
      pop.classList.add("is-up");
      h = pop.offsetHeight;
    }
    const top = down
      ? Math.max(12, Math.min(below, window.innerHeight - h - 12))
      : Math.max(12, r.top - 6 - h);
    // 콤보 목록 = 트리거 왼쪽 맞춤 그대로 · 넓어진 목록이 화면 오른쪽을 넘을 때만 왼쪽으로 당김
    pop.style.left = `${combo ? Math.max(12, Math.min(r.left, window.innerWidth - w - 12)) : left}px`;
    pop.style.top = `${top}px`;
    // 고침 21 A2 — 떠 있는 목록이 최대 폭에 닿아 말줄임된 항목 = title 로 전체 글자
    if (combo)
      pop.querySelectorAll(".day-combo__opt > span").forEach((span) => {
        if (span.scrollWidth > span.clientWidth) span.title = span.textContent;
      });
  };
  // 위로 열린 방 고르기(is-up) — 목록 처음 스크롤 = 맨 아래(단추 쪽 · 사용 가능 줄 · 구역 탭이 바로 보이게 — hb-fix-5 ①)
  const popScrollEnd = (pop) => {
    if (!pop.classList.contains("is-up")) return;
    each(pop, ".day-call__list, .day-res-dt__pk-l", (list) => {
      list.scrollTop = list.scrollHeight;
    });
  };
  // 열린 팝오버 안에서 구역 탭을 바꾸면 목록 길이가 바뀐다 — 자리를 다시 재서 아래 끝을 단추에 다시 붙인다(hb-fix-5 ②)
  const popOnTab = (e) => {
    if (
      !openPop ||
      !(e.target instanceof Node) ||
      !openPop.pop.contains(e.target)
    )
      return;
    placePop(openPop.pop, openPop.trigger);
    popScrollEnd(openPop.pop);
  };
  document.addEventListener("day:tab", popOnTab);
  const togglePop = (trigger) => {
    const pop = document.getElementById(trigger.getAttribute("data-day-pop"));
    if (!pop || pop.classList.contains("day-pop--static")) return;
    const same = openPop?.pop === pop;
    closePop(false);
    if (same) return;
    pop.hidden = false;
    fillPickProcs(pop);
    placePop(pop, trigger);
    popScrollEnd(pop);
    trigger.setAttribute("aria-expanded", "true");
    trigger.closest(".day-proc")?.classList.add("is-menu");
    openPop = { pop, trigger };
    (
      pop.querySelector(
        "[role=menuitem]:not(:disabled), [role=option][aria-selected=true], [role=option]:not(:disabled)",
      ) ||
      pop.querySelector(
        "form[data-day-pick] input[type=search], input[data-day-staff-q], input[data-day-pop-check]:not(:disabled)",
      ) ||
      (pop.hasAttribute("data-day-pop-focus") ? pop : null)
    )?.focus();
  };
  document.addEventListener("mousedown", (e) => {
    if (!openPop) return;
    const t = $el(e.target);
    if (t && (openPop.pop.contains(t) || openPop.trigger.contains(t))) return;
    closePop(false);
  });
  window.addEventListener("resize", () => closePop(false));
  // 판 · 인박스를 스크롤하면 팝오버가 버튼을 따라간다(fixed 라 그대로 두면 떨어져 뜬다 · 검수 W6)
  document.addEventListener(
    "scroll",
    (e) => {
      if (
        openPop &&
        !(e.target instanceof Node && openPop.pop.contains(e.target))
      )
        placePop(openPop.pop, openPop.trigger);
    },
    true,
  );
  // Tab 으로 팝오버 밖에 나가면 닫는다(검수 W6). 팝오버가 문서 끝이면 포커스가 브라우저로 나가 relatedTarget 이 없으므로
  // Tab 키 뒤 포커스 자리를 본다. 마우스로 바깥을 누른 것은 바깥 클릭 처리가 맡는다
  document.addEventListener("keydown", (e) => {
    if (
      e.key !== "Tab" ||
      !openPop ||
      !(e.target instanceof Node) ||
      !openPop.pop.contains(e.target)
    )
      return;
    runtime.defer(
      openPop.pop,
      "popover-focus",
      () => {
        if (
          openPop &&
          !openPop.pop.contains(document.activeElement) &&
          (openPop.pop.hasAttribute("data-day-pop-focus") ||
            !openPop.trigger.contains(document.activeElement))
        )
          closePop(false);
      },
      0,
    );
  });

  // 열린 팝오버 안 줄 이동(포커스만 — 메뉴 · 콤보 옵션 · 차트 담당자 목록의 보이는 줄)
  const moveInPop = (step) => {
    if (!openPop) return;
    const items = [
      ...openPop.pop.querySelectorAll(
        "[role=menuitem]:not(:disabled), [role=option]:not(:disabled), [data-day-staff-list] .day-opt:not([hidden]) > input, input[data-day-pop-check]:not(:disabled)",
      ),
    ];
    const i = items.indexOf(document.activeElement);
    items[(i + step + items.length) % items.length]?.focus();
  };

  // 콤보박스 — 옵션 고르기
  const pickOption = (opt) => {
    const combo = opt.closest("[data-day-combo]");
    if (!combo || opt.disabled) return;
    each(combo, "[role=option]", (o) =>
      o.setAttribute("aria-selected", String(o === opt)),
    );
    const input = combo.querySelector("input[type=hidden]");
    if (input) {
      input.value = opt.getAttribute("data-value") || "";
      input.dispatchEvent(new Event("change", { bubbles: true }));
    }
    const label = combo.querySelector("[data-day-combo-value]");
    if (label) {
      // 글자 = 첫 <span>(옆 배지 「비어 있음」 등은 빼고 · B15)
      label.textContent = (
        opt.querySelector("span")?.textContent || opt.textContent
      ).trim();
      label.classList.remove("is-placeholder");
    }
    closePop(true);
  };

  // ── G11 전체 선택 · G14 액션 바 ───────────────────────────────
  const lastCount = new WeakMap();
  const lastQuick = new WeakMap();
  const syncChecks = (group) => {
    const items = [
      ...document.querySelectorAll(`[data-day-check="${CSS.escape(group)}"]`),
    ].filter((i) => !i.disabled);
    const checked = items.filter((i) => i.checked);
    const picked = checked.length;
    // 「바로 시작 · N건」 — N = 고른 준비중 줄(data-day-quick)만 · 0 이면 꺼짐(U-3 · 개정 ㉑ F-3)
    const quick = checked.filter((i) =>
      i.hasAttribute("data-day-quick"),
    ).length;
    each(document, `[data-day-check-all="${CSS.escape(group)}"]`, (all) => {
      all.disabled = items.length === 0;
      all.checked = items.length > 0 && picked === items.length;
      all.indeterminate = picked > 0 && picked < items.length;
    });
    each(document, `[data-day-actionbar="${CSS.escape(group)}"]`, (bar) => {
      if (picked) {
        lastCount.set(bar, picked);
        lastQuick.set(bar, quick);
      }
      bar.classList.toggle("is-on", picked > 0);
      bar.inert = picked === 0;
      const shown = lastCount.get(bar) || 0; // 내려가는 동안 글자가 바뀌지 않게(시안 L1207-1209)
      each(bar, "[data-day-count]", (n) => (n.textContent = String(shown)));
      each(
        bar,
        "[data-day-quick-count]",
        (n) => (n.textContent = String(lastQuick.get(bar) || 0)),
      );
      each(bar, "[data-day-quick-start]", (b) => (b.disabled = quick === 0));
    });
  };

  // ── G13 실시간 경과 ─────────────────────────────────────────
  const pad = (n) => String(n).padStart(2, "0");
  const fmtElapsed = (ms, format) => {
    const s = Math.max(0, Math.floor(ms / 1000));
    if (format === "short")
      return s < 60 ? `${s}초` : `${Math.floor(s / 60)}분`;
    if (format === "clock") return `${pad(Math.floor(s / 60))}:${pad(s % 60)}`;
    if (format === "min") return String(Math.floor(s / 60));
    return `+${pad(Math.floor(s / 60))}:${pad(s % 60)}`;
  };
  function createSingleFlight(read, consume) {
    let running = null;
    let queued = false;
    let generation = 0;
    let stopped = false;
    const run = () => {
      if (stopped) return Promise.resolve();
      queued = true;
      if (running) return running;
      const current = generation;
      const cycle = (async () => {
        while (queued && !stopped && current === generation) {
          queued = false;
          try {
            const data = await read();
            if (!stopped && current === generation) consume(data);
          } catch {
            // A later server signal can retry a failed read; writes never use this queue.
          }
        }
      })();
      running = cycle;
      cycle.finally(() => {
        if (running !== cycle) return;
        running = null;
        if (queued && !stopped) run();
      });
      return cycle;
    };
    return {
      run,
      restart() {
        generation += 1;
        return run();
      },
      stop() {
        stopped = true;
        queued = false;
        generation += 1;
      },
    };
  }

  function createElapsedClock(host, scheduler, format) {
    const elements = new Map();
    const register = (root) => {
      const fresh = [];
      const add = (el) => {
        const since = host.Date.parse(el.getAttribute("data-day-since"));
        if (!Number.isFinite(since)) return elements.delete(el);
        const record = {
          el,
          since,
          format: el.getAttribute("data-day-format"),
          lateAt: host.Date.parse(el.getAttribute("data-day-late-at") || ""),
        };
        elements.set(el, record);
        fresh.push(record);
      };
      if (root.matches?.("[data-day-since]")) add(root);
      root.querySelectorAll("[data-day-since]").forEach(add);
      paint(fresh);
      arm();
    };
    const paint = (records = elements.values()) => {
      if (host.document.hidden) return;
      const now = host.Date.now();
      for (const record of records) {
        const { el, since, lateAt } = record;
        if (!el.isConnected) {
          elements.delete(el);
          continue;
        }
        const text = format(now - since, record.format);
        if (el.textContent !== text) el.textContent = text;
        if (Number.isFinite(lateAt)) {
          const late = now >= lateAt;
          if (el.classList.contains("is-late") !== late)
            el.classList.toggle("is-late", late);
          const badge = el.closest(".day-badge");
          if (badge && badge.classList.contains("day-badge--red") !== late)
            badge.classList.toggle("day-badge--red", late);
          if (badge && badge.classList.contains("day-badge--primary") === late)
            badge.classList.toggle("day-badge--primary", !late);
        }
      }
    };
    const arm = () => {
      if (host.document.hidden || !elements.size) return;
      // Registration never pushes an already scheduled clock into the future.
      if (armed) return;
      armed = true;
      scheduler.defer(
        host.document,
        "elapsed-clock",
        () => {
          armed = false;
          paint();
          arm();
        },
        1000,
      );
    };
    let armed = false;
    return {
      register,
      drop(el) {
        elements.delete(el);
      },
      pause() {
        scheduler.cancel(host.document, "elapsed-clock");
        armed = false;
      },
      resume() {
        paint();
        arm();
      },
    };
  }

  const elapsed = createElapsedClock(window, runtime, fmtElapsed);

  // ── G2 탭 ────────────────────────────────────────────────
  const selectTab = (tab, focus) => {
    const list = tab.closest("[data-day-tabs]");
    if (!list || tab.disabled) return;
    const group = list.getAttribute("data-day-tabs");
    const value = tab.getAttribute("data-day-tab");
    each(list, "[data-day-tab]", (t) => {
      const on = t === tab;
      t.setAttribute("aria-selected", String(on));
      t.tabIndex = on ? 0 : -1;
    });
    each(document, `[data-day-tab-panel^="${CSS.escape(group)}:"]`, (panel) => {
      panel.hidden =
        panel.getAttribute("data-day-tab-panel") !== `${group}:${value}`;
    });
    if (focus) tab.focus();
    list.dispatchEvent(
      new CustomEvent("day:tab", { bubbles: true, detail: { group, value } }),
    );
  };

  // ── 움직임(FLIP) — 시간 · 곡선은 CSS 토큰(--day-motion-* · --day-ease-out) ─────────────────
  const reduceMotion = () => runtime.reducedMotion();
  const motionMs = (name, fallback) => {
    const value = parseFloat(
      getComputedStyle(document.documentElement).getPropertyValue(
        `--day-motion-${name}`,
      ),
    );
    return Number.isFinite(value) ? value : fallback;
  };
  const easeOut = () =>
    getComputedStyle(document.documentElement)
      .getPropertyValue("--day-ease-out")
      .trim() || "ease-out";
  // 자리 열쇠 — 카드 = data-day-sort-item, 줄 = data-day-flip. 줄은 감싼 카드 기준 자리(카드와 같이 움직일 때 두 번 움직이지 않게)
  const flipKey = (el) =>
    el.getAttribute("data-day-flip") ||
    (el.hasAttribute("data-day-sort-item")
      ? `card:${el.getAttribute("data-day-sort-item")}`
      : null);
  const flipRect = (el) => {
    const r = el.getBoundingClientRect();
    const card = el.hasAttribute("data-day-sort-item")
      ? null
      : el.parentElement?.closest("[data-day-sort-item]");
    if (!card) return { left: r.left, top: r.top };
    const c = card.getBoundingClientRect();
    return { left: r.left - c.left, top: r.top - c.top };
  };
  const snapshotRects = (root, selector) => {
    const map = new Map();
    each(root, selector, (el) => {
      const key = flipKey(el);
      if (key) map.set(key, flipRect(el));
    });
    return map;
  };
  const playFlip = (root, before, selector, skip) => {
    if (reduceMotion() || !before.size) return;
    const options = { duration: motionMs("flip", 220), easing: easeOut() };
    const changes = [];
    each(root, selector, (el) => {
      if (el === skip) return;
      const a = before.get(flipKey(el));
      if (!a) {
        if (el.hasAttribute("data-day-flip"))
          changes.push({ el, frames: [{ opacity: 0 }, { opacity: 1 }] });
        return;
      }
      const b = flipRect(el);
      const dx = a.left - b.left;
      const dy = a.top - b.top;
      if (Math.abs(dx) >= 1 || Math.abs(dy) >= 1)
        changes.push({
          el,
          frames: [
            { transform: `translate(${dx}px, ${dy}px)` },
            { transform: "none" },
          ],
        });
    });
    // Finish all geometry reads before animation writes can invalidate layout.
    for (const { el, frames } of changes)
      runtime.motion(el, "flip", frames, options);
  };

  // ── G9 끌어서 순서(F19 — cc-prototype 처럼) ──────────────────────────
  // 끄는 카드는 손을 따라오고(translate) · 다른 카드 위로 가면 그 자리로 들어가 다른 카드가 비켜나며(FLIP) ·
  // 놓으면 제자리로 부드럽게 들어간다. 저장은 놓은 뒤 한 번(`day:sorted` → PUT /board/order). 끄는 동안 판 다시 받기는 미룬다(busy)
  let drag = null; // { list, item, offX, offY, tx, ty, lockUntil }
  const SORT_ITEMS = ":scope > [data-day-sort-item]";
  const emitOrder = (list) => {
    const order = [...list.querySelectorAll(SORT_ITEMS)].map((i) =>
      i.getAttribute("data-day-sort-item"),
    );
    list.dispatchEvent(
      new CustomEvent("day:sorted", {
        bubbles: true,
        detail: { group: list.getAttribute("data-day-sort"), order },
      }),
    );
  };
  const sortable = (item) => item && !item.hasAttribute("data-day-sort-locked");
  const follow = (d, x, y) => {
    const r = d.item.getBoundingClientRect();
    const slotLeft = r.left - d.tx;
    const slotTop = r.top - d.ty;
    d.tx = x - d.offX - slotLeft;
    d.ty = y - d.offY - slotTop;
    d.item.style.transform = `translate(${d.tx}px, ${d.ty}px)`;
  };
  const moveItem = (list, item, ref, skip) => {
    const before = snapshotRects(list, SORT_ITEMS);
    list.insertBefore(item, ref);
    playFlip(list, before, SORT_ITEMS, skip);
  };
  document.addEventListener("pointerdown", (e) => {
    const handle = $el(e.target)?.closest("[data-day-sort-handle]");
    const item = handle?.closest("[data-day-sort-item]");
    const list = item?.parentElement?.closest("[data-day-sort]");
    if (drag || !handle || !sortable(item) || !list || e.button !== 0) return;
    e.preventDefault();
    const r = item.getBoundingClientRect();
    drag = {
      list,
      item,
      offX: e.clientX - r.left,
      offY: e.clientY - r.top,
      tx: 0,
      ty: 0,
      lockUntil: 0,
      pointerId: e.pointerId,
    };
    item.classList.add("is-dragging");
    item.querySelector(".day-card")?.classList.add("is-dragging");
    document.documentElement.classList.add("is-day-dragging");
    handle.setPointerCapture?.(e.pointerId);
  });
  const moveDrag = (d, x, y) => {
    if (performance.now() >= d.lockUntil) {
      // Hit-test before moving the dragged card; follow() writes its transform.
      const over = document
        .elementsFromPoint(x, y)
        .map((n) => n.closest?.("[data-day-sort-item]"))
        .find(
          (n) =>
            n &&
            n !== d.item &&
            n.parentElement === d.item.parentElement &&
            sortable(n),
        );
      if (over) {
        const items = [...d.item.parentElement.children];
        const before = items.indexOf(over) < items.indexOf(d.item);
        moveItem(d.list, d.item, before ? over : over.nextSibling, d.item);
        d.lockUntil = performance.now() + motionMs("flip", 220);
      }
    }
    follow(d, x, y);
  };
  const flushDrag = (d) => {
    runtime.cancel(d.item, "drag-move");
    const next = d.next;
    d.next = null;
    if (next && d.item.isConnected && !d.settling) moveDrag(d, next.x, next.y);
  };
  document.addEventListener("pointermove", (e) => {
    if (!drag || drag.settling || e.pointerId !== drag.pointerId) return;
    const d = drag;
    d.next = { x: e.clientX, y: e.clientY };
    runtime.frame(d.item, "drag-move", () => flushDrag(d));
  });
  const endDrag = (e) => {
    if (!drag || drag.settling || (e && e.pointerId !== drag.pointerId)) return;
    const d = drag;
    flushDrag(d);
    d.settling = true;
    const done = () => {
      if (drag !== d) return;
      d.item.classList.remove("is-dragging");
      d.item.querySelector(".day-card")?.classList.remove("is-dragging");
      document.documentElement.classList.remove("is-day-dragging");
      drag = null;
      emitOrder(d.list);
      flushRefresh();
    };
    d.item.style.transform = "";
    if (reduceMotion() || (Math.abs(d.tx) < 1 && Math.abs(d.ty) < 1))
      return done();
    runtime
      .motion(
        d.item,
        "drag-settle",
        [
          { transform: `translate(${d.tx}px, ${d.ty}px)` },
          { transform: "none" },
        ],
        { duration: motionMs("settle", 200), easing: easeOut() },
      )
      .then(done);
  };
  document.addEventListener("pointerup", endDrag);
  document.addEventListener("pointercancel", endDrag);

  // ── 의사 호출 창 ────────────────────────────────────────────
  const syncPick = (form) => {
    const chosen = form.querySelector("input[name=pick]:checked");
    const target = form.querySelector("[data-day-pick-target]");
    const doctor = form.querySelector("[data-day-pick-doctor]");
    if (target)
      target.value = chosen ? (chosen.value === "all" ? "all" : "one") : "";
    if (doctor)
      doctor.value = chosen && chosen.value !== "all" ? chosen.value : "";
    const picked = form.querySelector("[data-day-picked]");
    const submit = form.querySelector("[data-day-pick-submit]");
    if (picked) {
      picked.replaceChildren();
      picked.classList.toggle("is-empty", !chosen);
      if (chosen) {
        const row = chosen.closest(".day-opt");
        const avatar = row?.querySelector(".day-avatar")?.cloneNode(true);
        const name = document.createElement("span");
        name.textContent =
          row?.querySelector("[data-day-pick-name]")?.textContent || "";
        if (avatar) picked.append(avatar);
        picked.append(name);
      } else {
        picked.textContent = picked.getAttribute("data-empty-text") || "";
      }
    }
    if (submit) {
      submit.disabled = !chosen;
      submit.textContent =
        submit.getAttribute(chosen ? "data-label" : "data-empty-label") ||
        submit.textContent;
    }
  };

  // 의사 호출 창 — 열 때 그 form 에 딸린 체크(카드의 준비중 시술)로 「호출할 시술 · N개」를 채운다
  const fillPickProcs = (dialog) => {
    const form = dialog.querySelector("form[data-day-pick]");
    const list = form?.querySelector("[data-day-pick-procs]");
    if (!form || !list) return;
    const picked = [...form.elements].filter(
      (el) =>
        el instanceof HTMLInputElement && el.type === "checkbox" && el.checked,
    );
    list.replaceChildren(
      ...picked.map((el) => {
        const li = document.createElement("li");
        li.className = "day-dots__item";
        li.textContent = el.getAttribute("data-day-title") || el.value;
        return li;
      }),
    );
    const count = form.querySelector("[data-day-pick-count]");
    if (count) count.textContent = String(picked.length);
  };

  // ── 판 다시 받기(SSE) — 미루기 · 화면 상태 지키기 ─────────────────────
  let refreshDeferred = false;
  // 미룬 다시 받기 — 창 · 메뉴 · 끌기가 다 끝났을 때 한 번(#231 검수 W3). closePop 이 먼저 정의돼 함수 선언으로 둔다
  function flushRefresh() {
    if (!refreshDeferred) return;
    runtime.defer(
      document,
      "board-refresh",
      () => {
        const root = document.querySelector("[data-day-refresh]");
        if (
          !refreshDeferred ||
          !root ||
          document.hidden ||
          busy(root) ||
          !window.htmx
        )
          return;
        refreshDeferred = false;
        window.htmx.trigger(root, "sse:board");
      },
      50,
    );
  }
  const busy = (root) =>
    Boolean(
      root.querySelector("dialog[open]") ||
        openPop ||
        drag ||
        document.querySelector("#modal-root dialog[open]"),
    );
  const captureFocus = (root) => {
    const el = document.activeElement;
    if (!(el instanceof HTMLElement) || !root.contains(el)) return null;
    let selector = el.id ? `#${CSS.escape(el.id)}` : null;
    if (!selector) {
      for (const name of [
        "data-day-keep",
        "data-day-row-get",
        "data-day-pop",
        "hx-post",
        "hx-put",
      ]) {
        const value = el.getAttribute(name);
        if (value !== null) {
          selector = `${el.tagName.toLowerCase()}[${name}="${CSS.escape(value)}"]`;
          break;
        }
      }
    }
    if (!selector && el.matches("input[data-day-check]"))
      selector = `input[data-day-check="${CSS.escape(el.getAttribute("data-day-check"))}"][value="${CSS.escape(el.value)}"]`;
    if (!selector && el.matches("[data-day-sort-handle]")) {
      const card = el.closest("[data-day-sort-item]");
      if (card)
        selector = `[data-day-sort-item="${CSS.escape(card.getAttribute("data-day-sort-item"))}"] [data-day-sort-handle]`;
    }
    const text = el.matches("input, textarea");
    return {
      selector,
      start: text ? el.selectionStart : null,
      end: text ? el.selectionEnd : null,
      direction: text ? el.selectionDirection : null,
    };
  };
  const restoreFocus = (root, state) => {
    if (!state) return;
    const active = document.activeElement;
    // Capture is at swap time; never reclaim focus from another live control.
    if (
      active &&
      active !== document.body &&
      active !== document.documentElement &&
      !root.contains(active)
    )
      return;
    const candidate = state.selector
      ? root.matches(state.selector)
        ? root
        : root.querySelector(state.selector)
      : null;
    const target =
      candidate && !candidate.disabled && candidate.getClientRects().length
        ? candidate
        : document.getElementById("day-page");
    target?.focus({ preventScroll: true });
    if (
      target === candidate &&
      Number.isInteger(state.start) &&
      Number.isInteger(state.end)
    )
      target.setSelectionRange(
        state.start,
        state.end,
        state.direction || "none",
      );
  };
  const keepState = (root) => {
    const state = {
      focus: captureFocus(root),
      checks: new Set(),
      tabs: {},
      acc: {},
      memo: new Set(),
      inputs: {},
      scroll: {},
      selected: null,
      need: new Set(),
      lists: {},
    };
    each(root, "input[type=checkbox][data-day-check]:checked", (b) =>
      state.checks.add(
        `${b.getAttribute("data-day-check")}|${b.name}=${b.value}`,
      ),
    );
    each(root, "[data-day-tabs]", (l) => {
      const on = l.querySelector("[data-day-tab][aria-selected=true]");
      if (on)
        state.tabs[l.getAttribute("data-day-tabs")] =
          on.getAttribute("data-day-tab");
    });
    each(
      root,
      "[data-day-acc][aria-controls]",
      (h) =>
        (state.acc[h.getAttribute("aria-controls")] =
          h.getAttribute("aria-expanded")),
    );
    each(root, ".day-memo.is-open[data-day-keep]", (m) =>
      state.memo.add(m.getAttribute("data-day-keep")),
    );
    each(
      root,
      "input[data-day-keep]",
      (i) => (state.inputs[i.getAttribute("data-day-keep")] = i.value),
    );
    each(
      root,
      "[data-day-keep-scroll]",
      (s) =>
        (state.scroll[s.getAttribute("data-day-keep-scroll")] = s.scrollTop),
    );
    state.selected =
      root
        .querySelector("[data-day-card].is-selected")
        ?.getAttribute("data-day-card") || null;
    each(root, "[data-day-need]", (c) =>
      state.need.add(c.getAttribute("data-day-need")),
    );
    // 서버가 거른 목록(U-13) — 검색어가 있으면 지금 거른 목록을 지킨다(다시 받은 판은 거르지 않은 원래 목록이라
    // 그대로 끼우면 다시 청한 응답이 올 때까지 원래 목록이 깜빡인다 · 리뷰 W3)
    each(root, "input[data-day-search-server]", (input) => {
      const id = input.getAttribute("data-day-search-server");
      const list = document.getElementById(id);
      if (input.value.trim() && list)
        state.lists[id] = [...list.childNodes].map((n) => n.cloneNode(true));
    });
    return state;
  };
  const restoreState = (root, state, first) => {
    each(root, "input[type=checkbox][data-day-check]", (b) => {
      if (!b.disabled)
        b.checked = state.checks.has(
          `${b.getAttribute("data-day-check")}|${b.name}=${b.value}`,
        );
    });
    Object.entries(state.tabs).forEach(([group, value]) => {
      const tab = root.querySelector(
        `[data-day-tabs="${CSS.escape(group)}"] [data-day-tab="${CSS.escape(value)}"]`,
      );
      if (tab) selectTab(tab, false);
    });
    Object.entries(state.acc).forEach(([id, expanded]) => {
      root
        .querySelector(`[data-day-acc][aria-controls="${CSS.escape(id)}"]`)
        ?.setAttribute("aria-expanded", expanded);
    });
    each(root, ".day-memo[data-day-keep]", (m) => {
      const open = state.memo.has(m.getAttribute("data-day-keep"));
      m.classList.toggle("is-open", open);
      const toggle = m.querySelector("[data-day-memo-toggle]");
      toggle?.setAttribute("aria-expanded", String(open));
      if (toggle) toggle.textContent = open ? "접기" : "펼치기";
      fitRoomMemo(m);
    });
    each(root, "input[data-day-keep]", (i) => {
      const value = state.inputs[i.getAttribute("data-day-keep")];
      if (value !== undefined) i.value = value;
    });
    each(root, "[data-day-keep-scroll]", (s) => {
      const top = state.scroll[s.getAttribute("data-day-keep-scroll")];
      if (top !== undefined) s.scrollTop = top;
    });
    if (state.selected) selectCard(root, state.selected, false);
    restoreFocus(root, state.focus);
    // 확인 필요가 새로 생긴 카드 — 빨강 깜빡임 2회(E18 「새로 늦음」 · 처음 그릴 때는 깜빡이지 않는다)
    if (!first)
      each(root, "[data-day-need]", (c) => {
        if (!state.need.has(c.getAttribute("data-day-need")))
          c.classList.add("is-flash-late");
      });
    each(root, "input[data-day-search]", runSearch);
    // 서버 검색(U-13) — 다시 받은 판의 목록은 거르지 않은 원래 목록이다. 검색어가 남아 있으면 거른 목록을 그대로 두고
    // 새 값으로 다시 청한다(응답이 오면 바뀐다)
    each(root, "input[data-day-search-server]", (input) => {
      if (!input.value.trim()) return;
      const id = input.getAttribute("data-day-search-server");
      const list = document.getElementById(id);
      if (list && state.lists[id]) list.replaceChildren(...state.lists[id]);
      if (window.htmx) window.htmx.trigger(input, "day:research");
    });
  };
  const kept = new WeakMap();
  const flips = new WeakMap();
  let clearOnOob = null; // 조작 응답이 지울 체크 묶음 접두어(「방문|」)
  // 조작 응답의 OOB 자리 — 안쪽만 바뀌므로 그 자리의 화면 상태를 지킨다(F8)
  document.addEventListener("htmx:oobBeforeSwap", (e) => {
    const target = e.detail?.target;
    if (
      !(target instanceof HTMLElement) ||
      !target.closest("[data-day-refresh]")
    )
      return;
    if (openPop && target.contains(openPop.pop)) closePop(false);
    const search = target.id
      ? document.querySelector(
          `input[data-day-search-server="${CSS.escape(target.id)}"]`,
        )
      : null;
    if (search instanceof HTMLInputElement && search.value.trim()) {
      // 검색 중 — 거르지 않은 목록을 끼우지 않고 새 값으로 다시 청한다(리뷰 W3 와 같은 이유)
      e.detail.shouldSwap = false;
      if (window.htmx) window.htmx.trigger(search, "day:research");
      return;
    }
    const state = keepState(target);
    if (clearOnOob)
      [...state.checks]
        .filter((k) => k.startsWith(clearOnOob))
        .forEach((k) => state.checks.delete(k));
    kept.set(target, state);
  });
  document.addEventListener("htmx:oobAfterSwap", (e) => {
    const target = e.detail?.target;
    if (!(target instanceof HTMLElement) || !kept.has(target)) return;
    restoreState(target, kept.get(target), false);
    kept.delete(target);
    if (target.hasAttribute("data-day-sort-item")) {
      // 바뀐 카드 — 이어 누른 클릭이 같은 자리에 새로 온 버튼을 누르지 않게 잠깐(F18)
      target.classList.add("is-day-settling");
      runtime.cancel(target, "settle");
      runtime.defer(
        target,
        "settle",
        () => target.classList.remove("is-day-settling"),
        motionMs("guard", 450),
      );
    }
  });
  const FLIP_SELECTOR = "[data-day-sort-item], [data-day-flip]";
  // 가진 판의 판(F8) — #board-version 은 판 전체(GET /board)를 받을 때만 오른다. 조작 응답은 누른 카드만 그리므로
  // 그 version 으로 「다른 카드까지 봤다」고 하지 않는다 — 그 version 과 **같은** 신호만 건너뛴다(리뷰 v3 W1).
  // 그보다 작은 다른 사람 변경 신호가 늦게 와도 그건 받는다.
  const haveVersion = () =>
    Number(
      document
        .getElementById("board-version")
        ?.getAttribute("data-day-version") || "0",
    );
  const ownVersions = new Set(); // 자기 조작 응답의 version — 같은 신호가 오면 한 번 건너뛰고 지운다
  let fetchingVersion = 0; // 보낸 판 다시 받기 중 가장 큰 신호 version — 방 칸 조작 응답이 같은 판을 또 받지 않게
  const rememberOwnVersion = (version) => {
    if (!Number.isFinite(version) || version <= 0) return;
    ownVersions.add(version);
    // This is only a redundant-fetch optimization; eviction safely falls back to GET.
    if (ownVersions.size > 256)
      ownVersions.delete(ownVersions.values().next().value);
  };
  // day-signal:start — board 신호 하나를 받을지(fetch) 건너뛸지(skip). 순수 함수(테스트가 node 로 돌린다)
  function signalDecision(version, have, own) {
    if (version === null || !Number.isFinite(version)) return "fetch"; // 본문 없음(10초) · 모름 — 늘 받는다
    if (own.has(version)) {
      own.delete(version);
      return "skip"; // 자기 조작이 낸 신호 — 그 카드는 응답으로 이미 그렸다
    }
    for (const v of [...own]) if (v <= have) own.delete(v); // 판 전체로 이미 덮인 것은 버린다
    return version <= have ? "skip" : "fetch";
  }
  // day-signal:end
  const signalVersion = (detail) => {
    const ev =
      detail?.requestConfig?.triggeringEvent || detail?.triggeringEvent;
    const data = ev?.detail?.data;
    return data === undefined || data === null || String(data).trim() === ""
      ? null
      : Number(data);
  };
  document.addEventListener("htmx:beforeRequest", (e) => {
    const elt = e.detail?.elt;
    if (!(elt instanceof HTMLElement) || !elt.hasAttribute("data-day-refresh"))
      return;
    if (
      signalDecision(signalVersion(e.detail), haveVersion(), ownVersions) ===
      "skip"
    ) {
      e.preventDefault();
      return;
    }
    if (document.hidden || busy(elt)) {
      refreshDeferred = true;
      e.preventDefault();
      return;
    }
    const version = signalVersion(e.detail);
    if (version !== null && version > fetchingVersion)
      fetchingVersion = version;
  });
  document.addEventListener("htmx:beforeSwap", (e) => {
    const xhr = e.detail?.xhr;
    // 조작 오류 — 본문은 oob 토스트 하나 · HX-Reswap: none 이라 판은 그대로
    if (xhr && xhr.status >= 400 && xhr.getResponseHeader("X-Day-Error")) {
      e.detail.shouldSwap = true;
      e.detail.isError = false;
    }
    // 조작 응답 — 본문은 OOB 뿐(HX-Reswap: none). 판 전체 상태를 다시 세우지 않고, 호출 · 재호출이 나갔으면
    // 그 카드의 체크를 풀도록 표시만 해 둔다(아래 OOB 에서 · F17)
    if (xhr && xhr.getResponseHeader("X-Day-Action")) {
      const own = Number(xhr.getResponseHeader("X-Day-Version") || "");
      rememberOwnVersion(own); // 자기 조작이 낸 신호는 건너뛴다(방 칸이어도 — 다시 받기는 아래 한 번)
      // 방별 순(방 칸 · U-17) — 조작으로 칸이 바뀔 수 있다(방 옮기기 · 귀가 대기 → 빈 방 · 점유 칸). 누른 카드 OOB 만으로는
      // 칸이 맞지 않으므로 판 전체를 지금 탭(hx-get 의 sort)으로 한 번 다시 받는다. 그 신호가 응답보다 먼저 와서
      // 이미 그 판(이상)을 받고 있거나 받았으면 또 받지 않는다. 창 · 메뉴가 열려 있으면 기존 미루기 그대로(flushRefresh)
      const covered =
        Number.isFinite(own) &&
        own > 0 &&
        Math.max(haveVersion(), fetchingVersion) >= own;
      // 구역 칩이 걸려 있으면(hb-fix-4 W1) 정렬 모드와 상관없이 — 다른 구역으로 옮긴 카드가 남지 않게
      if (
        document.querySelector("[data-day-room-view], [data-day-board-zone]") &&
        xhr.status < 300 &&
        !covered
      ) {
        refreshDeferred = true;
        flushRefresh();
      }
      const form = e.detail.requestConfig?.elt?.closest?.(
        "[data-day-clear-checks]",
      );
      clearOnOob =
        form && xhr.status < 300
          ? `${form.getAttribute("data-day-clear-checks")}|`
          : null;
      closePop(false);
      return;
    }
    const target = e.detail?.target;
    if (
      target instanceof HTMLElement &&
      target.hasAttribute("data-day-refresh") &&
      e.detail.shouldSwap !== false
    ) {
      closePop(false);
      const state = keepState(target);
      // 호출 · 재호출이 나가면 그 카드의 체크를 풀어 [의사 호출 · N건] 바가 내려간다(F17)
      const form = e.detail.requestConfig?.elt?.closest?.(
        "[data-day-clear-checks]",
      );
      if (form && xhr && xhr.status < 300) {
        const prefix = `${form.getAttribute("data-day-clear-checks")}|`;
        [...state.checks]
          .filter((k) => k.startsWith(prefix))
          .forEach((k) => state.checks.delete(k));
      }
      kept.set(target, state);
      flips.set(target, snapshotRects(target, FLIP_SELECTOR));
    }
  });
  document.addEventListener("htmx:afterSwap", (e) => {
    const target = e.detail?.target;
    if (target instanceof HTMLElement && kept.has(target)) {
      restoreState(target, kept.get(target), false);
      kept.delete(target);
      // 바뀐 줄 · 카드는 짧게 미끄러져 자리 잡고(F18), 그동안 더보기는 숨긴다 — 같은 자리 버튼이 바뀌며 이어 누른
      // 클릭 · hover 가 새 줄의 더보기를 열지 않게
      playFlip(target, flips.get(target) || new Map(), FLIP_SELECTOR);
      flips.delete(target);
      target.classList.add("is-day-settling");
      runtime.cancel(target, "settle");
      runtime.defer(
        target,
        "settle",
        () => target.classList.remove("is-day-settling"),
        motionMs("guard", 450),
      );
    }
  });
  // 창이 닫히면 미룬 판을 다시 받는다(메뉴 닫기 · 끌기 끝은 closePop · endDrag 가 부른다)
  document.addEventListener(
    "close",
    (e) => {
      if (e.target instanceof HTMLDialogElement) flushRefresh();
    },
    true,
  );
  // 조작이 403(권한 없음)인데 X-Day-Error 가 없으면 htmx 는 아무것도 안 끼운다 → 서버가 그려 둔 토스트를 띄운다
  document.addEventListener("htmx:responseError", (e) => {
    const xhr = e.detail?.xhr;
    if (!xhr || xhr.getResponseHeader("X-Day-Error")) return;
    const template = document.querySelector(
      `template[data-day-toast-on="${xhr.status}"]`,
    );
    const toasts = document.getElementById("day-toasts");
    if (template instanceof HTMLTemplateElement && toasts) {
      toasts.append(template.content.cloneNode(true));
      showToasts(toasts);
    }
  });

  // ── 카드 고르기(인박스 ↔ 판) ─────────────────────────────────────
  const clearCards = (root) =>
    each(root, "[data-day-card]", (c) =>
      c.classList.remove("is-selected", "is-dimmed"),
    );
  const selectCard = (root, id, scroll) => {
    const cards = [...root.querySelectorAll("[data-day-card]")];
    const hit = cards.filter((c) => c.getAttribute("data-day-card") === id);
    if (!hit.length) return;
    cards.forEach((c) => {
      const on = c.getAttribute("data-day-card") === id;
      c.classList.toggle("is-selected", on);
      c.classList.toggle("is-dimmed", !on);
    });
    if (scroll)
      hit.forEach((c) =>
        c.scrollIntoView({ block: "nearest", behavior: "smooth" }),
      );
  };

  // ── 찾기(시술 완료 탭 E25 · E26 · E27) ─────────────────────────────
  const markText = (el, query) => {
    const text = el.getAttribute("data-day-search-mark-text") ?? el.textContent;
    el.setAttribute("data-day-search-mark-text", text);
    el.replaceChildren();
    if (!query) return el.append(text);
    const lower = text.toLowerCase();
    let start = 0;
    let found;
    while ((found = lower.indexOf(query, start)) !== -1) {
      el.append(text.slice(start, found));
      const mark = document.createElement("mark");
      mark.className = "day-mark";
      mark.textContent = text.slice(found, found + query.length);
      el.append(mark);
      start = found + query.length;
    }
    el.append(text.slice(start));
  };
  const runSearch = (input) => {
    const list = document.getElementById(input.getAttribute("data-day-search"));
    if (!list) return;
    const query = input.value.trim().toLowerCase();
    let shown = 0;
    each(list, "[data-day-search-item]", (item) => {
      const hit =
        !query ||
        (item.getAttribute("data-day-search-item") || "")
          .toLowerCase()
          .includes(query);
      item.hidden = !hit;
      if (hit) shown += 1;
      each(item, "[data-day-search-mark]", (m) =>
        markText(m, hit ? query : ""),
      );
    });
    each(
      list,
      "[data-day-search-empty]",
      (empty) => (empty.hidden = shown > 0 || !query),
    );
  };
  // 서버가 거른 목록 — 찾은 글자 표시만(거르기는 서버)
  const markServerSearch = (root) => {
    each(document, "input[data-day-search-server]", (input) => {
      const list = document.getElementById(
        input.getAttribute("data-day-search-server"),
      );
      if (
        !list ||
        !(root === list || root.contains(list) || list.contains(root))
      )
        return;
      const query = input.value.trim().toLowerCase();
      each(list, "[data-day-search-mark]", (m) => markText(m, query));
    });
  };
  const flashSections = (root) => {
    each(root, "dialog [data-day-flash]", (sec) => {
      sec.removeAttribute("data-day-flash");
      sec.classList.add("is-flash");
    });
  };

  // Preserve the SSE expiry reason even after the browser has dropped the expired cookie.
  const boardSessionEnded = (event) => {
    if (
      !$el(event.target)?.closest("[data-day-session-end]") ||
      event.detail?.data !== "session_expired"
    )
      return;
    event.stopImmediatePropagation();
    window.location.assign("/login?reason=session_expired");
  };
  document.addEventListener("sse:session_expired", boardSessionEnded, true);

  // ── 차트 탭 저장(U-14 · 규칙 31 · 개정 ㉘ C2 · C5 · C17) ─────────────────────
  // 자동 저장 없음 — 칸을 나가거나 입력을 멈춰도 보내지 않는다. 탭 줄 [저장] 한 번 = 그 탭 form 요청 하나(계약 K2):
  // 바뀐 줄만 보낸다(안 바뀐 줄 칸은 그 순간만 disabled — htmx 가 값을 모을 때 빠진다). 응답(K3)이 form 을 통째로 바꾼다 —
  // 200 = 모두 저장된 값 · 409 chart_conflict = 저장 0 · 보냈던 줄은 「바뀐 줄」로 남는다(이어 붙인 글 · 다시 [저장]).
  // 미저장(어느 차트 탭이든 바뀐 줄)이면 ✕ · Escape = 확인 창(E59) · 바깥 누르기 = 아무 일 없음 · 탭 옮기기는 그대로.
  const CHART_ROW = "[data-day-chart-row]";
  const CHART_FORM = "form[data-day-chart-form]";
  const CHART_SENT = [
    "taskId",
    "body",
    "staffId",
    "baseLogId",
    "baseBody",
    "baseDoctorStaffId",
    "baseAssigneeStaffId",
  ]
    .map((name) => `[name=${name}]`)
    .join(", ");
  const chartKey = (row) =>
    `${row.closest(CHART_FORM)?.getAttribute("data-day-chart-form") ?? ""}:${row.querySelector("[name=taskId]")?.value ?? ""}`;
  const chartValue = (row) =>
    `${row.querySelector("[data-day-chart-staff]")?.value ?? ""}\u0000${row.querySelector("textarea[name=body]")?.value ?? ""}`;
  // 연 때 · 마지막 저장 때 값 — 409 로 다시 그려진 보낸 줄은 저장 전까지 늘 「바뀐 줄」(null)
  const chartBaseline = (row) => {
    if (row._dayChartSaved !== undefined) return;
    const pending = row.closest("dialog")?._dayChartPending;
    row._dayChartSaved = pending?.has(chartKey(row)) ? null : chartValue(row);
  };
  const chartDirty = (row) =>
    row._dayChartSaved === null || chartValue(row) !== row._dayChartSaved;
  const chartUnsaved = (dialog) =>
    [...dialog.querySelectorAll(CHART_ROW)].some(chartDirty);
  // [저장] 켜짐 = 그 탭에 바뀐 줄이 있고 보내는 중이 아님(E57 · OQ-81)
  const chartSync = (dialog) => {
    if (!dialog) return;
    each(dialog, "[data-day-chart-save]", (button) => {
      const form = document.getElementById(
        button.getAttribute("data-day-chart-save"),
      );
      button.disabled =
        !form ||
        !!form._dayChartBusy ||
        !!form._dayChartWait ||
        ![...form.querySelectorAll(CHART_ROW)].some(chartDirty);
    });
  };
  // 보내는 동안 그 탭 글 · 담당자 칸 잠금(C21-기본값 · 리뷰 W3) — 응답 조각이 form 을 통째로 바꾸므로
  // 그사이 친 글이 말없이 사라지지 않게. 실패 · 시간 초과(form 이 그대로)면 풀고 바뀐 줄은 그대로 남는다
  const chartLock = (form, on) => {
    each(form, "textarea[name=body]", (field) => (field.readOnly = on));
    each(form, "[data-day-staff-pick] .day-combo__trigger", (button) => {
      button.disabled = on;
    });
    form.toggleAttribute("aria-busy", on);
  };
  const chartSave = (form) => {
    if (!(form instanceof HTMLFormElement) || form._dayChartBusy) return;
    const rows = [...form.querySelectorAll(CHART_ROW)];
    const dirty = rows.filter(chartDirty);
    if (!dirty.length) return;
    const off = rows
      .filter((row) => !dirty.includes(row))
      .flatMap((row) => [...row.querySelectorAll(CHART_SENT)])
      .filter((field) => !field.disabled);
    form._dayChartBusy = true;
    form._dayChartSent = dirty.map(chartKey);
    // 보낸 값 — 반영 대기 뒤 확인되면 그사이 더 고치지 않은 탭만 다시 읽는다(H4)
    form._dayChartSentValues = new Map(
      dirty.map((row) => [chartKey(row), chartValue(row)]),
    );
    chartLock(form, true);
    chartSync(form.closest("dialog"));
    off.forEach((field) => (field.disabled = true));
    try {
      window.htmx?.trigger(form, "day:chart-save");
    } finally {
      off.forEach((field) => (field.disabled = false));
    }
  };
  const chartForm = (e) => {
    const form = e.detail?.requestConfig?.elt ?? e.detail?.elt;
    return form instanceof HTMLFormElement && form.matches(CHART_FORM)
      ? form
      : null;
  };
  // 응답 조각이 끼워지기 전에 — 409 chart_conflict 면 보낸 줄을 「바뀐 줄」로 남기고, 저장됨이면 그 탭 표시를 지운다
  document.addEventListener("htmx:beforeSwap", (e) => {
    const form = chartForm(e);
    const dialog = form?.closest("dialog");
    if (!dialog) return;
    const kind = form.getAttribute("data-day-chart-form");
    const pending = new Set(
      [...(dialog._dayChartPending ?? [])].filter(
        (key) => !key.startsWith(`${kind}:`),
      ),
    );
    const xhr = e.detail.xhr;
    const conflict =
      xhr?.status === 409 &&
      xhr.getResponseHeader("X-Day-Error") === "chart_conflict";
    // 그 밖 오류(HX-Reswap none — 토스트만)는 form 이 그대로라 표시도 그대로
    if (!xhr || (xhr.status >= 300 && !conflict)) return;
    if (conflict) (form._dayChartSent ?? []).forEach((key) => pending.add(key));
    dialog._dayChartPending = pending;
  });
  document.addEventListener("htmx:afterRequest", (e) => {
    const form = chartForm(e);
    if (!form) return;
    form._dayChartBusy = false;
    if (form.isConnected) chartLock(form, false);
    // 6초 안에 확인 안 됨(200 · HX-Reswap none — form 그대로): 보낸 줄은 「바뀐 줄」로 남고 「최근 저장」도 그대로(앱과 같음 · H4).
    // 결과(SSE write_settled)까지 그 탭 [저장]만 끈다 — 다시 보내면 반영 대기 409 라서
    const writeId = writeWaitId(e.detail?.xhr);
    if (writeId) {
      form._dayChartWait = writeId;
      writeWaits.set(writeId, { chart: form.id });
    }
    const dialog =
      form.closest("dialog") ||
      document.getElementById(form.id)?.closest("dialog");
    const fresh = document.getElementById(form.id);
    if (fresh) each(fresh, CHART_ROW, chartBaseline);
    chartSync(dialog);
  });
  const chartDiscardActions = new WeakMap();
  const chartAskClose = (dialog, onDiscard) => {
    const confirm = dialog.querySelector("dialog[data-day-chart-confirm]");
    if (confirm && !confirm.open) {
      chartDiscardActions.set(confirm, onDiscard);
      confirm.showModal();
    }
  };
  const chartGuarded = (dialog) =>
    dialog instanceof HTMLDialogElement &&
    dialog.matches("dialog[data-day-chart]") &&
    !dialog._dayChartDiscard &&
    chartUnsaved(dialog);
  // ✕ · 바깥 누르기(medikit.js 보다 먼저 — capture) · 확인 창의 「계속 쓰기」 · 「버리고 닫기」
  document.addEventListener(
    "click",
    (e) => {
      const t = $el(e.target);
      if (!t) return;
      const save = t.closest("[data-day-chart-save]");
      if (save)
        return chartSave(
          document.getElementById(save.getAttribute("data-day-chart-save")),
        );
      // 사진 삭제(C26) — ✕ = 확인 창만 · [삭제] = 기억한 ✕ 의 요청 · [취소] = 요청 없음
      const photoDelete = t.closest("[data-day-photo-delete]");
      if (photoDelete) {
        const confirm = photoDelete
          .closest("dialog[data-day-chart]")
          ?.querySelector("dialog[data-day-photo-confirm]");
        if (!confirm) return;
        confirm._dayPhotoTarget = photoDelete;
        if (!confirm.open) confirm.showModal();
        return;
      }
      const photoCancel = t.closest("[data-day-photo-cancel]");
      if (photoCancel) {
        const confirm = photoCancel.closest("dialog");
        if (confirm) confirm._dayPhotoTarget = null;
        return confirm?.close();
      }
      const photoConfirm = t.closest("[data-day-photo-confirm-delete]");
      if (photoConfirm) {
        const confirm = photoConfirm.closest("dialog");
        const target = confirm?._dayPhotoTarget;
        if (confirm) confirm._dayPhotoTarget = null;
        confirm?.close();
        if (target?.isConnected)
          window.htmx?.trigger(target, "day:photo-delete");
        return;
      }
      const keep = t.closest("[data-day-chart-keep]");
      if (keep) return keep.closest("dialog")?.close();
      const discard = t.closest("[data-day-chart-discard]");
      if (discard) {
        const confirm = discard.closest("dialog");
        const chart = confirm?.parentElement?.closest("dialog[data-day-chart]");
        const onDiscard = chartDiscardActions.get(confirm);
        chartDiscardActions.delete(confirm);
        confirm?.close();
        if (chart) {
          chart._dayChartDiscard = true;
          if (onDiscard) onDiscard();
          else chart.close();
        }
        return;
      }
      const closer = t.closest("[data-close-dialog]")?.closest("dialog");
      if (chartGuarded(closer)) {
        e.preventDefault();
        e.stopImmediatePropagation();
        return chartAskClose(closer);
      }
      if (t.matches("dialog[data-day-chart]") && chartGuarded(t)) {
        e.preventDefault();
        e.stopImmediatePropagation();
      }
    },
    true,
  );
  // Escape — 미저장이면 ✕ 와 같다(OQ-79 기본값). 담당자 목록이 열려 있으면 목록만 닫고(아래 keydown) · 확인 창이 열려 있으면 그 창만
  const chartEscape = (e) => {
    if (e.key !== "Escape" || openPop) return;
    const chart = document.querySelector(
      "#modal-root dialog[data-day-chart][open]",
    );
    // 안쪽 확인 창(E59 · 사진 삭제 C26)이 열려 있으면 Esc 는 그 창만 닫는다(브라우저 기본)
    if (!chart || chart.querySelector("dialog[open]")) return;
    if (!chartGuarded(chart)) return;
    e.preventDefault();
    chartAskClose(chart);
  };
  document.addEventListener("keydown", chartEscape, true);
  document.addEventListener(
    "cancel",
    (e) => {
      if (!chartGuarded(e.target)) return;
      e.preventDefault();
      chartAskClose(e.target);
    },
    true,
  );
  // 시술전후사진 탭(U-16 · C30) — 탭을 고를 때마다 목록 조각을 읽고(서버가 가져오기 작업을 넣고 3초 기다림 · 차트를 열 때는 안 읽음),
  // 탭이 보이는 동안 10초마다 `?tick=1`(작업만 넣고 기다리지 않음 — 결과는 다음 10초). 다른 탭 · 창 닫힘 · 브라우저 탭 숨김 = 멈춤 ·
  // 다시 보이면 바로 1회(W4). 10초 확인 · 5초 다시 읽기(`poll=1`)는 **사진 목록만** 바꾼다 — 올리기 form · 파일 칸은 그대로(F2 · W2).
  // 건너뜀 = 올리기 · 삭제 · 다시 시도 · 읽기 진행 중 · 파일 고르기 창 열림 · 삭제 확인 창 열림. 그 확인이 나간 뒤 쓰기(삭제 등)가
  // 시작 · 끝났으면 그 확인 응답은 버린다(지운 사진이 되살아나지 않게 · W7)
  const PHOTOS_TICK_MS = 10000;
  const photosBox = (chart) => chart?.querySelector("[data-day-chart-photos]");
  const photosShown = (box) =>
    !!box?.isConnected &&
    !document.hidden &&
    !!box.closest("dialog[data-day-chart]")?.open &&
    !box.closest("[data-day-tab-panel]")?.hidden;
  const photosBusy = (box) =>
    !!box._dayPhotoPicking ||
    box.matches(".htmx-request") ||
    !!box.querySelector(".htmx-request") ||
    !!box
      .closest("dialog[data-day-chart]")
      ?.querySelector("dialog[data-day-photo-confirm][open]");
  const photosCheck = (box) => {
    if (photosBusy(box)) return;
    box._dayPhotosTickSeq = box._dayPhotosSeq ?? 0;
    window.htmx?.ajax("GET", `${box.getAttribute("hx-get")}?tick=1`, {
      source: box,
      target: box,
    });
  };
  const photosTick = (box) => {
    runtime.defer(
      box,
      "photos-tick",
      () => {
        if (!photosShown(box)) return;
        photosCheck(box);
        photosTick(box);
      },
      PHOTOS_TICK_MS,
    );
  };
  document.addEventListener("day:tab", (e) => {
    const box = photosBox($el(e.target)?.closest("dialog[data-day-chart]"));
    if (!box) return;
    if (e.detail?.value !== "photos") return runtime.cancel(box, "photos-tick");
    if (!photosBusy(box)) window.htmx?.trigger(box, "day:photos-load");
    photosTick(box);
  });
  // 브라우저 탭이 다시 보이면 — 사진 탭이 보이는 창마다 바로 1회 확인하고 10초 확인을 다시 건다(W4)
  document.addEventListener("visibilitychange", () => {
    if (document.hidden) return;
    each(document, "dialog[data-day-chart][open]", (chart) => {
      const box = photosBox(chart);
      if (!photosShown(box)) return;
      photosCheck(box);
      photosTick(box);
    });
  });
  // 파일 고르기 창 — 파일 칸을 누르면 표시 · 고름(change) · 취소(cancel) · 창으로 포커스가 돌아오면 풀림(F2 · W2)
  const photosPickDone = (input) => {
    const box = input.closest("[data-day-chart-photos]");
    if (box) box._dayPhotoPicking = false;
  };
  document.addEventListener("click", (e) => {
    const input = $el(e.target)?.closest(
      "[data-day-photo-upload] input[type=file]",
    );
    const box = input?.closest("[data-day-chart-photos]");
    if (!box) return;
    box._dayPhotoPicking = true;
    window.addEventListener("focus", () => photosPickDone(input), {
      once: true,
    });
  });
  document.addEventListener("change", (e) => {
    const input = $el(e.target);
    if (input?.matches?.("[data-day-photo-upload] input[type=file]"))
      photosPickDone(input);
  });
  document.addEventListener(
    "cancel",
    (e) => {
      const input = $el(e.target);
      if (input?.matches?.("[data-day-photo-upload] input[type=file]"))
        photosPickDone(input);
    },
    true,
  );
  // 쓰기(올리기 · 삭제 · 다시 시도) 시작 · 끝마다 번호를 올린다 — 그 사이 나간 10초 확인 응답은 버린다(W7)
  const photosWrite = (e) => {
    const elt = e.detail?.elt;
    if (
      !(elt instanceof Element) ||
      elt.matches("[data-day-chart-photos], [data-day-photos-reread]")
    )
      return;
    const box = elt.closest("[data-day-chart-photos]");
    if (box) box._dayPhotosSeq = (box._dayPhotosSeq ?? 0) + 1;
  };
  document.addEventListener("htmx:beforeRequest", photosWrite);
  document.addEventListener("htmx:afterRequest", photosWrite);
  // 10초 확인 · 5초 다시 읽기 응답 = 묶음별 사진 목록([data-day-photo-list])만 바꾼다
  const photosListOnly = (e) => {
    const elt = e.detail?.requestConfig?.elt ?? e.detail?.elt;
    if (!(elt instanceof Element)) return;
    const tick =
      elt.matches("[data-day-chart-photos]") &&
      String(e.detail.requestConfig?.path ?? "").includes("tick=1");
    const reread = elt.matches("[data-day-photos-reread]");
    if (!tick && !reread) return;
    const box = elt.closest("[data-day-chart-photos]");
    e.detail.shouldSwap = false;
    if (!box || (e.detail.xhr?.status ?? 0) >= 300) return;
    if (tick && box._dayPhotosTickSeq !== (box._dayPhotosSeq ?? 0)) return;
    const fresh = new DOMParser().parseFromString(
      e.detail.xhr.responseText,
      "text/html",
    );
    each(box, "[data-day-photo-list]", (list) => {
      const next = fresh.querySelector(
        `[data-day-photo-list="${CSS.escape(list.getAttribute("data-day-photo-list"))}"]`,
      );
      if (!next) return;
      const node = document.importNode(next, true);
      list.replaceWith(node);
      window.htmx?.process(node);
    });
    if (writeWaits.size) writeLocks(); // 반영 대기 중이면 새 목록의 ✕ 도 잠근다
  };
  document.addEventListener("htmx:beforeSwap", photosListOnly);
  // 사진 조각을 못 받으면(5xx · 404 · 연결 · 시간 초과) 빈 칸 대신 실패 자리 — 탭을 다시 고르면 다시 읽는다.
  // 목록이 이미 있으면(다시 읽기 · 10초 확인 실패) 그 목록을 그대로 두고 실패 자리를 띄우지 않는다
  const photosLoaded = (e) => {
    const box = e.detail?.elt;
    if (!(box instanceof Element) || !box.matches("[data-day-chart-photos]"))
      return;
    const failed = box.parentElement?.querySelector("[data-day-photos-failed]");
    if (failed) failed.hidden = !!box.querySelector("[data-day-photos]");
  };
  document.addEventListener("htmx:afterRequest", photosLoaded);

  // ── 쓰기 반영 대기(DAY-SPEC-000 §2.2.5 · 레드팀 H4 · M6) ─────────────────────
  // 서버가 6초 안에 확인하지 못한 쓰기(pending · unknown)는 응답 머리 X-Day-Write-Status · X-Day-Write-Id(· X-Day-Write-Visit)를
  // 싣는다 — 누른 자리를 결과(SSE write_settled · 같은 writeId 또는 같은 방문)까지 잠그고, 오면 풀고 다시 읽는다. 글자는 짓지 않는다
  // (OQ-W-5 — 버튼 잠금만): 현황판 카드 = inert · aria-busy · 차트 탭 = 그 탭 [저장] 꺼짐 · 사진 탭 = 올리기 · 삭제 꺼짐.
  // 반영 대기 · 로그인 만료 · 막힘 거절(conflict · staff_login_required · blocked)은 토스트(서버 조각)와 함께 화면을 다시 읽는다
  const writeWaits = new Map(); // writeId(없으면 "visit:방문") → { visit?, chart?(form id), photos?(방문) }
  const WRITE_REREAD = new Set(["conflict", "staff_login_required", "blocked"]);
  const writeWaitId = (xhr) => {
    const status = xhr?.getResponseHeader?.("X-Day-Write-Status");
    if (!status || xhr.status >= 300) return null;
    const id = xhr.getResponseHeader("X-Day-Write-Id");
    const visit = xhr.getResponseHeader("X-Day-Write-Visit");
    return id || (visit ? `visit:${visit}` : null);
  };
  // 잠근 자리 = [data-day-write-lock] — 그 표시가 있는 것만 풀어 다른 잠금(htmx 요청 중 disabled 등)을 건드리지 않는다
  const writeLock = (el, on, fields) => {
    if (el.hasAttribute("data-day-write-lock") === on) return;
    el.toggleAttribute("data-day-write-lock", on);
    el.toggleAttribute("aria-busy", on);
    if (fields) each(el, fields, (f) => (f.disabled = on));
    else el.inert = on;
  };
  const writeLocks = () => {
    const waits = [...writeWaits.values()];
    const cards = new Set(waits.map((w) => w.visit).filter(Boolean));
    const photos = new Set(waits.map((w) => w.photos).filter(Boolean));
    each(document, "[data-day-write-lock]", (el) => {
      const box = el.matches("[data-day-chart-photos]");
      const visit = box ? el.id.slice(13) : el.id.slice(5);
      if (!(box ? photos : cards).has(visit))
        writeLock(el, false, box ? PHOTO_WRITES : null);
    });
    cards.forEach((v) => {
      const card = document.getElementById(`card-${v}`);
      if (card) writeLock(card, true, null);
    });
    photos.forEach((v) => {
      const box = document.getElementById(`chart-photos-${v}`);
      if (box) {
        box.removeAttribute("data-day-write-lock"); // 다시 그린 목록의 ✕ 에도 걸게
        writeLock(box, true, PHOTO_WRITES);
      }
    });
  };
  const PHOTO_WRITES =
    "[data-day-photo-upload] input[type=file], [data-day-photo-delete]";
  const writeAfterRequest = (e) => {
    const xhr = e.detail?.xhr;
    const elt = e.detail?.requestConfig?.elt ?? e.detail?.elt;
    const id = writeWaitId(xhr);
    if (id && elt instanceof Element) {
      const visit = xhr.getResponseHeader("X-Day-Write-Visit");
      const box = elt.closest("[data-day-chart-photos]");
      if (box && visit) writeWaits.set(id, { photos: visit });
      else if (xhr.getResponseHeader("X-Day-Action") && visit)
        writeWaits.set(id, { visit });
    }
    const code = xhr?.getResponseHeader?.("X-Day-Error");
    if (code && WRITE_REREAD.has(code) && elt instanceof Element) {
      const box = elt.closest("[data-day-chart-photos]");
      if (box) window.htmx?.trigger(box, "day:photos-load");
      else if (
        !elt.closest(CHART_FORM) &&
        document.querySelector("[data-day-refresh]")
      )
        window.htmx?.trigger(document.body, "day:board-refresh");
      else if (
        !elt.closest("[data-day-res-detail], [data-day-res-book]") &&
        document.querySelector("[data-day-res-poll]")
      )
        resRefresh(); // 예약 상세 · 등록 창은 resWriteRefused 가 다시 받는다
    }
    if (id || writeWaits.size) writeLocks();
  };
  document.addEventListener("htmx:afterRequest", writeAfterRequest);
  // 다시 그린 판 · 카드 · 사진 목록에도 잠금을 다시 건다(결과 전 board 신호 · 10초 확인이 옛 값으로 다시 그린다)
  const writeRelock = () => {
    if (writeWaits.size) writeLocks();
  };
  document.addEventListener("htmx:afterSwap", writeRelock);
  document.addEventListener("htmx:oobAfterSwap", writeRelock);
  // 확인됐고 보낸 뒤 더 고치지 않았으면 그 탭만 다시 읽는다(form · 「최근 저장」) — 더 고쳤으면 「바뀐 줄」 그대로(다음 [저장])
  const chartReread = async (form) => {
    const dialog = form.closest("dialog[data-day-chart]");
    const url = dialog?.getAttribute("data-day-chart-read");
    const sent = form._dayChartSentValues ?? new Map();
    const same = () =>
      [...form.querySelectorAll(CHART_ROW)]
        .filter(chartDirty)
        .every((row) => sent.get(chartKey(row)) === chartValue(row));
    if (!url || !same()) return;
    let html;
    try {
      html = await runtime.text(form, "chart-reread", url, {
        headers: { "HX-Request": "true" },
        credentials: "same-origin",
      });
    } catch {
      return; // 못 읽음 · 닫힘 — 「바뀐 줄」 그대로
    }
    if (
      !form.isConnected ||
      form._dayChartBusy ||
      form._dayChartWait ||
      !same()
    )
      return;
    const fresh = new DOMParser().parseFromString(html, "text/html");
    const kind = form.getAttribute("data-day-chart-form");
    for (const id of [
      form.id,
      form.id.replace(/^chart-form-/, "chart-saved-"),
    ]) {
      const next = fresh.getElementById(id);
      const old = document.getElementById(id);
      if (!next || !old) continue;
      const node = document.importNode(next, true);
      old.replaceWith(node);
      window.htmx?.process(node);
    }
    dialog._dayChartPending = new Set(
      [...(dialog._dayChartPending ?? [])].filter(
        (key) => !key.startsWith(`${kind}:`),
      ),
    );
    const now = document.getElementById(form.id);
    if (now) each(now, CHART_ROW, chartBaseline);
    chartSync(dialog);
  };
  const writeSettle = (writeId, visitId, ok) => {
    const keys = [writeId, visitId ? `visit:${visitId}` : ""].filter(
      (k) => k && writeWaits.has(k),
    );
    for (const key of keys) {
      const wait = writeWaits.get(key);
      writeWaits.delete(key);
      const form = wait.chart ? document.getElementById(wait.chart) : null;
      if (form) {
        form._dayChartWait = null;
        if (ok) chartReread(form);
        chartSync(form.closest("dialog"));
      }
      if (wait.photos) {
        const box = document.getElementById(`chart-photos-${wait.photos}`);
        if (box) window.htmx?.trigger(box, "day:photos-load");
      }
    }
    writeLocks();
  };
  // SSE write_settled{visitId, writeId, action, status} — 현황판 자리([data-day-board-sse])는 끼우지 않고 여기서 처리
  const writeSseMessage = (e) => {
    const elt = e.target;
    if (!(elt instanceof Element) || !elt.hasAttribute("data-day-board-sse"))
      return;
    e.preventDefault();
    if (e.detail?.type !== "write_settled") return;
    let data;
    try {
      data = JSON.parse(String(e.detail.data || ""));
    } catch {
      return;
    }
    if (
      !data?.writeId ||
      (data.status !== "confirmed" && data.status !== "failed")
    )
      return;
    writeSettle(
      String(data.writeId),
      data.visitId || null,
      data.status === "confirmed",
    );
  };
  document.addEventListener("htmx:sseBeforeMessage", writeSseMessage);

  // ── 입력 지우기 X ──────────────────────────────────────────
  const syncClear = (input) => {
    const clear = input.parentElement?.querySelector("[data-day-clear]");
    if (clear) clear.hidden = !input.value;
  };

  // ── 토스트 ────────────────────────────────────────────────
  // 토스트 자리 = popover(top layer · F1 · B25) — 모달(<dialog> showModal)이 열려 있으면 그 위로 다시 올린다(top layer 는 나중에 연 것이 위).
  // popover 를 모르는 브라우저는 지금처럼 fixed 자리
  const raiseToasts = () => {
    const toasts = document.getElementById("day-toasts");
    if (!toasts?.showPopover) return;
    try {
      if (!toasts.hasAttribute("popover"))
        toasts.setAttribute("popover", "manual");
      const open = toasts.matches(":popover-open");
      if (open && !document.querySelector("dialog[open]")) return;
      if (open) toasts.hidePopover();
      toasts.showPopover();
    } catch {
      // popover 를 모르는 브라우저 — fixed 자리 그대로
    }
  };
  // 고침 10 ⑱ — #day-toasts 에 보이는 글자가 같은 토스트는 한 장만: 들어온 뒤 판정(입구 무관) · 앞 장을 지우고 새 장이
  // 맨 앞(사라지는 시간 다시 셈). 실패 토스트의 [다시 시도]는 없앴다(DAY-SPEC-007 고침 11 ⑤) — 같은 규칙으로 합친다
  const toastDedupe = (toast) => {
    const box = toast.parentElement;
    if (box?.id !== "day-toasts") return;
    const text = toast.textContent.trim();
    for (const other of [...box.children])
      if (other !== toast && other.textContent.trim() === text) other.remove();
  };
  const showToasts = (root) => {
    if (
      root instanceof Element &&
      (root.matches("[data-day-toast]") ||
        root.querySelector("[data-day-toast]"))
    )
      raiseToasts();
    each(root, "[data-day-toast]", (toast) => {
      runtime.defer(document, "toast-raise", raiseToasts, 0);
      toast.removeAttribute("data-day-toast");
      toastDedupe(toast);
      runtime.frame(toast, "toast-enter", () => toast.classList.add("is-on"));
      runtime.defer(
        toast,
        "toast-hide",
        () => {
          toast.classList.remove("is-on");
          runtime.defer(toast, "toast-remove", () => toast.remove(), 250);
        },
        2000,
      );
    });
  };

  // ── 예약 현황(DAY-SPEC-006 · #269) ─────────────────────────────────────
  // 날짜 바꾸기(꺾쇠 · [오늘] · 달력) = GET /reservations?date=(poll 없음) → #reservation-main · 주소 줄 갱신(source =
  // #reservation-main 의 hx-push-url) · 10초 폴링(day.js 시계 하나 · source = [data-day-res-poll] · poll=1)은 팝오버가 열려
  // 있거나 탭이 숨으면 그 회차를 건너뛴다 ·
  // 자리(카드 · 회색 면 · 현재 시각 선 · 열 폭)는 data-* 로 놓는다(치수 = CSS 토큰 --day-res-*) · 고른 필터 · 스크롤은 다시 받아도 남는다
  const RES_MAIN = "#reservation-main";
  const resToken = (name, fallback) => {
    const v = parseFloat(
      getComputedStyle(document.documentElement).getPropertyValue(name),
    );
    return Number.isFinite(v) ? v : fallback;
  };
  const resNum = (el, name) => {
    const v = el.getAttribute(name);
    return v === null || v === "" ? null : Number(v);
  };
  const pad2 = (n) => String(n).padStart(2, "0");
  const resYmd = (d) =>
    `${d.getFullYear()}-${pad2(d.getMonth() + 1)}-${pad2(d.getDate())}`;
  const resDate = (value) => {
    const [y, m, d] = value.split("-").map(Number);
    return new Date(y, m - 1, d);
  };
  const resHm = (min) => `${pad2(Math.floor(min / 60))}:${pad2(min % 60)}`;

  // R58 공지 제자리 편집(계약 v3) — 「수정하기」 → 글 칸 + 글자 수(앞뒤 공백 자른 길이 · R62 ④) + [취소] · [저장].
  // 저장 = 폼의 hx-put → 200 이면 칸 조각이 바뀌어 끼워지고 HX-Trigger(day:notice-saved)로 알림 · 그 밖(4xx · 5xx · 연결)
  // 이면 글 · 편집 그대로 + 칸 안 실패 줄. 편집 중 10초 폴링은 이 칸을 덮지 않는다(resNoticeKeep) · 날짜를 옮기면 닫고 버린다
  const RES_NOTICE = "#reservation-notice";
  let resNoticeKeep = null; // 폴링이 #reservation-main 을 바꾸는 동안 지킬 편집 중 칸 {node, focus, start, end}
  const resNoticeEditing = (root) => {
    const form = root.querySelector(`${RES_NOTICE} [data-day-res-notice-form]`);
    return form && !form.hidden ? form : null;
  };
  const resNoticeCount = (form) => {
    const input = form.querySelector("[data-day-res-notice-input]");
    const count = form.querySelector("[data-day-res-notice-count]");
    if (!input || !count) return false;
    const max = resNum(count, "data-max") ?? 0;
    const n = input.value.trim().length;
    const over = n > max;
    count.textContent = `${n.toLocaleString("ko-KR")} / ${max.toLocaleString("ko-KR")}`;
    count.classList.toggle("is-over", over);
    const save = form.querySelector("[data-day-res-notice-save]");
    if (save) save.disabled = over;
    return over;
  };
  const resNoticeError = (form, on) => {
    const line = form.querySelector("[data-day-res-notice-error]");
    if (line && line.hidden === on) line.hidden = !on;
  };
  const resNoticeOpen = (section) => {
    const form = section?.querySelector("[data-day-res-notice-form]");
    const input = form?.querySelector("[data-day-res-notice-input]");
    if (!form || !input) return;
    form.hidden = false;
    section.classList.add("is-editing");
    resNoticeError(form, false);
    resNoticeCount(form);
    input.focus(); // autofocus · 글 끝에 커서
    input.setSelectionRange(input.value.length, input.value.length);
  };
  const resNoticeClose = (section) => {
    const form = section?.querySelector("[data-day-res-notice-form]");
    const input = form?.querySelector("[data-day-res-notice-input]");
    if (!form || !input) return;
    input.value = input.defaultValue; // 버림 — 화면에 그린 글로
    form.hidden = true;
    section.classList.remove("is-editing");
    resNoticeError(form, false);
    resNoticeCount(form);
  };
  let resFilter = ""; // 고른 상태 — 날짜를 옮겨도 남는다(U-6 · 시안 L2811)
  let resSide = "req"; // 고른 오른쪽 탭(R46 · 기본 공지 / 예약) — 폴링 · 날짜 이동 뒤에도 남는다
  let resInCat = "all"; // 고른 원내 현황 칩(R47) — 같은 이유로 남는다
  // 조각을 바꿔 끼워도 밀어 둔 자리 그대로(검수 2 W2-1 · W2-2 · 시안 catsX L1793). 숨은 탭에선 적지 않는다(늘 0 이라)
  let resInY = 0; // 원내 현황 목록 세로 위치
  let resCatsX = 0; // 칩 줄 가로 위치
  const resShown = (el) => !el.closest("[hidden]");
  let resScroll = null; // 다시 받을 때 지킬 스크롤 [left, top]
  const resLoaded = new WeakMap(); // 표 → 그린 시각(현재 시각 선을 1분마다 옮긴다 · U-4)

  // source = #reservation-main(조각을 바꿔도 남는다). 앞 요청이 떠 있을 때 누르면 htmx 가 이 요소 줄에 「마지막 것」을 남겨
  // 앞 응답 뒤 보낸다 — 조각 안 요소를 source 로 쓰면 그 요소가 바뀌며 줄에 남은 요청이 사라졌다(e2e E1 재현)
  const RES_NAV_TIMEOUT_MS = 15000; // 날짜 요청 상한(서버가 최신화를 최대 3초 기다린다 — E2)
  const RES_POLL_TIMEOUT_MS = 8000; // SSE 다시 받기 요청 상한 — 걸린 요청이 다음 신호를 막지 않게
  const resGo = (date) => {
    const main = document.querySelector(RES_MAIN);
    if (!main || !window.htmx) return;
    closePop(false);
    resNavDate = date || resTodayDate();
    const url = date
      ? `/reservations?date=${encodeURIComponent(date)}`
      : "/reservations";
    window.htmx.ajax("GET", url, {
      source: main,
      target: RES_MAIN, // 기본 swap = 안쪽 바꾸기(htmx defaultSwapStyle)
      timeout: RES_NAV_TIMEOUT_MS,
    });
  };
  // 날짜 연타(사용자 결정 6 · contract-v1-addendum 6) — 꺾쇠 · [오늘] · 달력을 이어 누르면 머리 날짜 글자만 바로 바꾸고,
  // 마지막으로 멈춘 날짜만 RES_GO_DELAY_MS 뒤 한 번 GET 한다(중간 날짜는 요청 · 최신화 없음). 늦추는 동안 폴링은 쉰다
  const RES_GO_DELAY_MS = 300; // 연타 늦춤 — 이 값 한 곳
  let resGoDate = null; // 늦추는 중인 날짜(null = 없음 · "" = 오늘)
  // 보낸 날짜 요청이 아직 화면에 안 들어온 날짜(null = 없음). 그동안 꺾쇠의 기준 · 머리 글자 = 이 날짜이고 폴링은 쉰다 —
  // 떠 있는 요청 뒤에 또 누르면 그 날짜에서 이어 가야 한다(e2e E1 재현: 화면 날짜에서 다시 세어 마지막 날짜가 틀렸다)
  let resNavDate = null;
  const resBox = () =>
    document.querySelector("[data-day-res-cal]:not([data-day-res-cal-rq])");
  const resCurrentDate = () => resBox()?.getAttribute("data-date") || "";
  const resTodayDate = () => resBox()?.getAttribute("data-today") || "";
  // 지금 보이는(또는 늦추는 중인) 날짜 — 꺾쇠의 기준
  const resShownDate = () =>
    resGoDate !== null
      ? resGoDate || resTodayDate()
      : resNavDate || resCurrentDate();
  const resShift = (base, step) => {
    const d = resDate(base);
    d.setDate(d.getDate() + step);
    return resYmd(d);
  };
  // 머리 날짜 글자 `YYYY-MM-DD (요)` — 요일 글자는 달력 머리(서버가 그린 일 ~ 토)에서 읽는다 · [오늘]은 오늘이면 꺼짐
  const resLabel = (value) => {
    const label = document.querySelector("[data-day-res-date-label]");
    const days = [...(resBox()?.querySelectorAll(".day-res-cal__wd") || [])]; // 표 머리 달력만(예약 요청 2열 달력 빼고)
    if (label && value && days.length === 7)
      label.textContent = `${value} (${days[resDate(value).getDay()].textContent})`;
    const today = document.querySelector('[data-day-res-go="today"]');
    if (today) today.disabled = value === resTodayDate();
  };
  const resPick = (date) => {
    resGoDate = date;
    if (resNoticeEditing(document))
      resNoticeClose(document.querySelector(RES_NOTICE)); // 날짜 이동 = 편집 닫고 버림
    closePop(false);
    resLabel(date || resTodayDate());
    runtime.defer(
      document,
      "res-go",
      () => {
        const target = resGoDate;
        resGoDate = null;
        if (target !== null) resGo(target);
      },
      RES_GO_DELAY_MS,
    );
  };

  // 고침 7 F6 생년월일 달력 — 머리 「YYYY년 MM월」 → 연도 목록(1900 ~ 올해 · 지금 값 근처로 스크롤) → 월 → 일.
  // data-view = day(달 칸) · year · month. 달 칸이 아니면 목록을 그리고 true
  const resCalPickView = (box, grid, y, m) => {
    const list = box.querySelector("[data-day-res-cal-pick]");
    if (!list) return false;
    const view = box.getAttribute("data-view") || "day";
    grid.hidden = view !== "day";
    list.hidden = view === "day";
    each(box, "[data-day-res-cal-step]", (b) => (b.hidden = view !== "day"));
    if (view === "day") return false;
    const now = new Date();
    list.replaceChildren();
    list.classList.toggle("is-year", view === "year");
    const items =
      view === "year"
        ? Array.from({ length: now.getFullYear() - 1899 }, (_, i) => 1900 + i)
        : Array.from({ length: 12 }, (_, i) => i);
    for (const v of items) {
      const b = document.createElement("button");
      b.type = "button";
      b.className = "day-res-cal__ym-o";
      if (view === "year") {
        b.setAttribute("data-day-res-cal-year", String(v));
        b.textContent = String(v);
        b.classList.toggle("is-on", v === y);
      } else {
        b.setAttribute("data-day-res-cal-month", String(v));
        b.textContent = `${v + 1}월`;
        b.classList.toggle("is-on", v === m);
        b.disabled =
          y > now.getFullYear() ||
          (y === now.getFullYear() && v > now.getMonth());
      }
      list.appendChild(b);
    }
    if (view === "year")
      list.querySelector(".is-on")?.scrollIntoView?.({ block: "center" });
    return true;
  };
  // 생년월일 칸 글(YYYY.MM.DD · YYYY-MM-DD · YYYYMMDD) → YYYY-MM-DD · 꼴이 아니면 빈 값
  const resBirthYmd = (text) => {
    const d = String(text || "").replace(/\D/g, "");
    if (d.length !== 8) return "";
    const at = new Date(+d.slice(0, 4), +d.slice(4, 6) - 1, +d.slice(6, 8));
    return Number.isNaN(at.getTime()) ||
      resYmd(at) !== `${d.slice(0, 4)}-${d.slice(4, 6)}-${d.slice(6, 8)}`
      ? ""
      : resYmd(at);
  };
  // 달력 열 때 = 칸에 친 값의 달(없으면 오늘 달) · 달 칸부터
  const resBirthOpen = (wrap) => {
    const box = wrap?.querySelector("[data-day-res-cal-birth]");
    const input = wrap?.querySelector("[data-day-res-birth-in]");
    if (!box || !input) return;
    const value = resBirthYmd(input.value);
    const d = resDate(value || resYmd(new Date()));
    box.setAttribute("data-date", value);
    box.setAttribute("data-y", String(d.getFullYear()));
    box.setAttribute("data-m", String(d.getMonth()));
    box.setAttribute("data-view", "day");
    resCalRender(box);
  };
  // 날을 고르면 칸 = 「YYYY.MM.DD」(손 입력과 같은 꼴 · 입력 · 바뀜 이벤트로 필수 검사 등이 따라감)
  const resBirthPick = (box, value) => {
    const input = box
      .closest("[data-day-res-birth]")
      ?.querySelector("[data-day-res-birth-in]");
    if (!input) return;
    input.value = value.replaceAll("-", ".");
    input.dispatchEvent(new Event("input", { bubbles: true }));
    input.dispatchEvent(new Event("change", { bubbles: true }));
    box.setAttribute("data-date", value);
    resCalRender(box);
    closePop(true);
  };
  // RV-08 달력 — 그 달 칸(일요일부터 · 앞뒤 달 칸은 흐림 · 오늘 · 고른 날)
  const resCalRender = (box) => {
    const y = Number(box.getAttribute("data-y"));
    const m = Number(box.getAttribute("data-m"));
    const picked = box.getAttribute("data-date");
    const today = box.getAttribute("data-today");
    const yEl = box.querySelector("[data-day-res-cal-y]");
    const mEl = box.querySelector("[data-day-res-cal-m]");
    if (yEl) yEl.textContent = String(y);
    if (mEl) mEl.textContent = String(m + 1);
    const grid = box.querySelector("[data-day-res-cal-days]");
    if (!grid) return;
    if (resCalPickView(box, grid, y, m)) return;
    // 등록 창 예약일 — 이번 달보다 앞 달로는 못 간다(시안 calHtml past=false)
    const prev = box.querySelector('[data-day-res-cal-step="-1"]');
    if (prev && box.hasAttribute("data-day-res-cal-book") && today) {
      const [ty, tm] = today.split("-").map(Number);
      prev.disabled = y * 12 + m <= ty * 12 + tm - 1;
    }
    each(grid, ".day-res-cal__day", (b) => b.remove());
    const first = new Date(y, m, 1);
    const days = new Date(y, m + 1, 0).getDate();
    const cells = Math.ceil((first.getDay() + days) / 7) * 7;
    for (let i = 0; i < cells; i += 1) {
      const d = new Date(y, m, 1 - first.getDay() + i);
      const value = resYmd(d);
      const b = document.createElement("button");
      b.type = "button";
      b.className = "day-res-cal__day";
      b.classList.toggle("is-out", d.getMonth() !== m);
      b.classList.toggle("is-today", value === today);
      b.classList.toggle("is-on", value === picked);
      // 등록 창 예약일(RB-06) = 지난 날 못 고름 · 고르면 창 값만(표 날짜는 resBookCal 이 따라 옮긴다)
      if (box.hasAttribute("data-day-res-cal-book")) {
        b.setAttribute("data-day-res-book-date", value);
        b.disabled = Boolean(today) && value < today;
      } else if (box.hasAttribute("data-day-res-cal-birth")) {
        // 고침 7 F6 생년월일 — 오늘 뒤는 못 고름
        b.setAttribute("data-day-res-birth-date", value);
        b.disabled = value > resYmd(new Date());
      } else if (box.hasAttribute("data-day-res-cal-rq"))
        b.setAttribute("data-day-rq-go", value); // 예약 요청 2열 — 표가 그날로(U-6)
      else b.setAttribute("data-day-res-go-date", value);
      b.textContent = String(d.getDate());
      grid.appendChild(b);
    }
  };

  // RV-17 좌우 넘김 — 처음이면 왼쪽 숨김 · 끝이면 오른쪽 숨김
  const resSyncScroll = (wrap) => {
    const board = wrap.closest(".day-res-board");
    if (!board) return;
    const prev = board.querySelector('[data-day-res-scroll-by="-1"]');
    const next = board.querySelector('[data-day-res-scroll-by="1"]');
    const atStart = wrap.scrollLeft <= 1;
    const atEnd = wrap.scrollLeft + wrap.clientWidth >= wrap.scrollWidth - 1;
    if (prev && prev.hidden !== atStart) prev.hidden = atStart;
    if (next && next.hidden !== atEnd) next.hidden = atEnd;
  };

  // RV-16 현재 시각 — 서버 now_min + 그린 뒤 지난 분(서버 조회 없음 · U-4)
  const resNow = (sched) => {
    const start = resNum(sched, "data-axis-start");
    const end = resNum(sched, "data-axis-end");
    const loaded = resLoaded.get(sched);
    if (start === null || end === null || loaded === undefined) return;
    const y =
      resY.get(sched) ||
      ((min) => ((min - start) / RES_ROW_MIN) * resToken("--day-res-slot", 70));
    const passed = Math.floor((Date.now() - loaded) / 60000);
    const line = sched.querySelector("[data-day-res-now-line]");
    const tag = sched.querySelector("[data-day-res-now-tag]");
    for (const el of [line, tag]) {
      if (!el) continue;
      const min = Math.min(end, resNum(el, "data-now-min") + passed);
      const top =
        el === line ? resToken("--day-res-head-h", 50) + y(min) : y(min);
      el.style.top = `${top}px`;
      if (el === tag) el.textContent = resHm(min);
    }
    // W-1 — 줄 접힌 행이면 그 행 모든 줄 띠를 가로지르는 선(각 띠 안 같은 분 위치 · 첫 줄 = 선 자신)
    if (line) {
      line
        .querySelectorAll(":scope > .day-res-part")
        .forEach((x) => x.remove());
      const rows = resRowsOf.get(sched) || [];
      const min = Math.min(end, resNum(line, "data-now-min") + passed);
      const r = rows.find((x) => min >= x.s && min < x.e);
      for (let k = 1; r && k < r.lines; k++) {
        const part = document.createElement("span");
        part.className = "day-res-part";
        part.setAttribute("aria-hidden", "true");
        Object.assign(part.style, {
          top: `${k * r.band}px`,
          left: "0",
          width: "100%",
          height: "1px",
        });
        line.append(part);
      }
    }
  };
  const resNowLoop = (sched) =>
    runtime.defer(
      sched,
      "res-now",
      () => {
        resNow(sched);
        resNowLoop(sched);
      },
      60000,
    );

  // RV-10 고른 상태 — 버튼 글자 · 파란 버튼 · 고른 상태가 아닌 카드는 흐림(U-6). 수는 서버 값 그대로
  const resApplyFilter = (root) => {
    const btn = root.querySelector("[data-day-res-filter-btn]");
    if (!btn) return;
    const row = resFilter
      ? root.querySelector(`[data-day-res-filter="${CSS.escape(resFilter)}"]`)
      : null;
    if (!row) resFilter = "";
    each(root, "[data-day-res-filter]", (r) =>
      r.classList.toggle(
        "is-on",
        r.getAttribute("data-day-res-filter") === resFilter,
      ),
    );
    btn.classList.toggle("is-on", Boolean(resFilter));
    const label = btn.querySelector("[data-day-res-filter-label]");
    if (label) {
      if (!label.hasAttribute("data-day-res-default"))
        label.setAttribute("data-day-res-default", label.textContent);
      label.textContent = row
        ? row.getAttribute("data-day-res-filter-name")
        : label.getAttribute("data-day-res-default");
    }
    const sched = root.querySelector("[data-day-res-sched]");
    if (!sched) return;
    sched.classList.toggle("is-filter", Boolean(resFilter));
    each(sched, "[data-day-res-card]", (c) =>
      c.classList.toggle(
        "is-match",
        Boolean(resFilter) && c.getAttribute("data-day-res-key") === resFilter,
      ),
    );
  };

  // R47 원내 현황 — 고른 칩(cat)이 아닌 카드는 숨기고, 서버 순번으로 줄 세운다(「전체」 = order_all · 다른 칩 = order_cat).
  // 대상 · 순번 판정은 서버(계약 v2) — 여기서 다시 세거나 비교 규칙을 만들지 않는다. 다 숨으면 빈 상태 글자
  const resApplyInhouse = (root) => {
    const list = root.querySelector("[data-day-res-in-list]");
    if (!list) return;
    const chips = [...root.querySelectorAll("[data-day-res-in-chip]")];
    if (!chips.some((c) => c.getAttribute("data-day-res-in-chip") === resInCat))
      resInCat = "all";
    chips.forEach((c) => {
      const on = c.getAttribute("data-day-res-in-chip") === resInCat;
      c.classList.toggle("is-on", on);
      c.setAttribute("aria-pressed", String(on));
    });
    const all = resInCat === "all";
    const key = all ? "data-day-res-in-order-all" : "data-day-res-in-order-cat";
    const cards = [...list.querySelectorAll("[data-day-res-in-card]")];
    cards
      .sort((a, b) => (resNum(a, key) ?? 0) - (resNum(b, key) ?? 0))
      .forEach((c) => {
        c.hidden = !all && c.getAttribute("data-day-res-in-cat") !== resInCat;
        list.append(c);
      });
    const empty = root.querySelector("[data-day-res-in-empty]");
    if (empty) empty.hidden = cards.some((c) => !c.hidden);
  };
  // 칩 줄 가로 스크롤(시안 syncCats L1791) — 더 볼 칩이 있는 쪽에만 꺾쇠 · 그쪽 끝 흐림. reveal = 고른 칩이 잘렸으면 보이게
  const resSyncCats = (row, reveal) => {
    const box = row.closest(".day-res-cats__box");
    if (!box) return;
    if (reveal) {
      const on = row.querySelector(".day-res-chip.is-on");
      if (on) {
        const l = on.offsetLeft - row.offsetLeft;
        const r = l + on.offsetWidth;
        const edge = resToken("--day-res-cats-arrow", 24);
        if (l < row.scrollLeft + edge) row.scrollLeft = l - edge - 4;
        else if (r > row.scrollLeft + row.clientWidth - edge)
          row.scrollLeft = r - row.clientWidth + edge + 4;
      }
    }
    if (resShown(row)) resCatsX = row.scrollLeft;
    const atStart = row.scrollLeft <= 1;
    const atEnd = row.scrollLeft + row.clientWidth >= row.scrollWidth - 1;
    row.style.setProperty(
      "--day-res-fl",
      atStart ? "0px" : "var(--day-res-cats-fade-l)",
    );
    row.style.setProperty(
      "--day-res-fr",
      atEnd ? "0px" : "var(--day-res-cats-fade-r)",
    );
    const prev = box.querySelector('[data-day-res-cats="-1"]');
    const next = box.querySelector('[data-day-res-cats="1"]');
    if (prev && prev.hidden !== atStart) prev.hidden = atStart;
    if (next && next.hidden !== atEnd) next.hidden = atEnd;
  };
  // 고른 탭을 되살린다 — 새 조각은 늘 기본 탭(공지 / 예약)으로 온다
  const resApplySide = (root) => {
    const tab = [
      ...root.querySelectorAll('[data-day-tabs="res-side"] [data-day-tab]'),
    ].find((t) => t.getAttribute("data-day-tab") === resSide);
    if (!tab) return;
    if (tab.getAttribute("aria-selected") !== "true") selectTab(tab, false);
  };

  // RV-11 ~ RV-27 자리(DAY-SPEC-006 Functional Rule 15 ⓐ ~ ⓙ · 개정 ⑰) — 배치 값(rows · lane · line · start_min · end_min · bands)은
  // 서버 값 그대로 · 여기서는 픽셀만(ⓗ 30분 행 기본 높이 = --day-res-slot 70). 세로 = 30분 행(행 높이 = lines × 줄 띠 높이 · 전 열
  // 공통) · 가로 = 줄 안 자리(lane) · 행 안 몇째 줄(line). 줄 띠 높이 = 행 길이(분) / 30 × 기본 높이(ⓙ 24:00 에서 잘린 마지막 행 =
  // 남은 분 비례). rows 가 없으면(옛 조각) 30분 한 줄씩. grow = 미리보기 카드가 든 행의 줄 수(ⓑ · ⓒ 개정 ⑰ — 화면 계산 예외)
  const RES_ROW_MIN = 30;
  const resRows = (sched, start, end, hour, grow = null) => {
    const rows = (sched.getAttribute("data-day-res-rows") || "")
      .split(",")
      .map((r) => r.split(":").map(Number))
      .filter((r) => r.length === 3 && r.every(Number.isFinite) && r[1] > r[0])
      .map(([s, e, lines]) => ({ s, e, lines: Math.max(1, lines) }));
    if (!rows.length)
      for (let m = start; m < end; m += RES_ROW_MIN)
        rows.push({ s: m, e: Math.min(end, m + RES_ROW_MIN), lines: 1 });
    if (grow) {
      const r = resRowAt(rows, grow.at);
      if (r) r.lines = Math.max(r.lines, grow.line + 1);
    }
    let top = 0;
    for (const r of rows) {
      r.top = top;
      r.band = ((r.e - r.s) / RES_ROW_MIN) * hour;
      r.h = r.lines * r.band;
      top += r.h;
    }
    return rows;
  };
  const resRowAt = (rows, min) =>
    rows.find((r) => min < r.e) || rows[rows.length - 1];
  // W-1 — 분 → y 매핑 하나(카드 · 띠 · 회색 면 · 현재 시각 선 · [+] · 누르기가 같은 식): 그 행 몇째 줄 띠(line) 안에서 분 비례 ·
  // 줄 띠 높이 = 행 분 / 30 × 기본 높이
  const resAt = (r, line, min) =>
    r.top + line * r.band + ((min - r.s) / (r.e - r.s)) * r.band;
  // 첫 줄 띠 기준 y(현재 시각 글자 · 처음 세로 위치 · 미리보기 보이기)
  const resYOf = (rows, start, end) => (min) => {
    const m = Math.min(end, Math.max(start, min));
    const last = rows[rows.length - 1];
    if (!last) return 0;
    if (m >= last.e) return resAt(last, 0, last.e);
    return resAt(resRowAt(rows, m), 0, m);
  };
  const resHeight = (rows) => {
    const last = rows[rows.length - 1];
    return last ? last.top + last.h : 0;
  };
  // Rule 15 ⓓ · ⓖ(F-2 / R45 고침) — 카드 · 띠 조각 [[top, bottom], …]. 첫 줄(line 0) = 지나는 행마다 그 행 첫 줄 띠 안 한 조각
  // (시작 행 = 시작 분 ~ 첫 줄 띠 끝에서 자름 · 다음 행 = 행 시작 ~ 끝 분) — 시작 행의 아래 줄 띠는 덮지 않아 겹침이 없다 ·
  // lines = 1 이면 두 조각이 붙어 한 장으로 보인다. 아래 줄(line ≥ 1) = 시작 행 그 줄 띠 안 · 행 끝에서 자름
  const resSpan = (rows, s, e, line) => {
    const end = Math.max(s, e);
    const first = resRowAt(rows, s);
    if (!first) return [];
    const hit =
      line > 0
        ? [first]
        : rows.filter((r) => r === first || (r.s >= first.e && r.s < end));
    return hit.map((r) => {
      const from = Math.max(s, r.s);
      return [
        resAt(r, line, from),
        resAt(r, line, Math.max(from, Math.min(end, r.e))),
      ];
    });
  };
  // 회색 면 조각 — 그 행 모든 줄 띠에 같은 분 구간(W-1)
  const resGrayPieces = (rows, gs, ge) =>
    rows.flatMap((r) => {
      const from = Math.max(gs, r.s);
      const to = Math.min(ge, r.e);
      if (to <= from) return [];
      return Array.from({ length: r.lines }, (_, k) => [
        resAt(r, k, from),
        resAt(r, k, to),
      ]);
    });
  // 조각을 한 요소로 — 첫 조각 = 요소 자신 · 나머지 = 안쪽 .day-res-part(누르기 · 우클릭 · 끌기 · 툴팁 = 한 요소 그대로).
  // inset = 위아래 여백(카드 사이) · pad = 바깥으로 넓힘(띠) — 둘 다 잘린 쪽에는 두지 않는다 · 잘린 쪽은 테두리 · 둥글기 없음
  const resPlace = (el, pieces, inset = 0, pad = 0, bar = false) => {
    el.querySelectorAll(":scope > .day-res-part").forEach((x) => x.remove());
    const n = pieces.length;
    for (const k of [
      "borderBottomWidth",
      "borderBottomLeftRadius",
      "borderBottomRightRadius",
    ])
      el.style[k] = "";
    if (!n) return;
    const box = pieces.map(([t, b], i) => [
      i === 0 ? t + inset - pad : t,
      i === n - 1 ? b - inset + pad : b,
    ]);
    const [top0, bottom0] = box[0];
    el.style.top = `${top0}px`;
    el.style.height = `${Math.max(0, bottom0 - top0)}px`;
    if (n < 2) return;
    const cs = getComputedStyle(el);
    const bt = parseFloat(cs.borderTopWidth) || 0;
    const bl = parseFloat(cs.borderLeftWidth) || 0;
    const br = parseFloat(cs.borderRightWidth) || 0;
    const [rl, rr] = [cs.borderTopLeftRadius, cs.borderTopRightRadius];
    el.style.borderBottomWidth = "0";
    el.style.borderBottomLeftRadius = "0";
    el.style.borderBottomRightRadius = "0";
    box.slice(1).forEach(([t, b], i) => {
      const last = i === n - 2;
      const part = document.createElement("span");
      part.className = "day-res-part";
      part.setAttribute("aria-hidden", "true");
      if (bar) {
        const line = document.createElement("span");
        line.className = "day-res-card__bar";
        part.append(line);
      }
      Object.assign(part.style, {
        top: `${t - top0 - bt}px`,
        left: `${-bl}px`,
        width: `calc(100% + ${bl + br}px)`,
        height: `${Math.max(0, b - t)}px`,
        borderTopWidth: "0",
        borderBottomWidth: last ? `${bt}px` : "0",
        borderRadius: last ? `0 0 ${rr} ${rl}` : "0",
      });
      el.append(part);
    });
  };
  const resY = new WeakMap(); // 표 → 시각 → 세로 자리(현재 시각 선이 1분마다 쓴다)
  const resRowsOf = new WeakMap(); // 표 → 시간 행(카드 상자 · 30분 칸)
  // 픽셀 배치 — ghost = 미리보기 카드 자리 { col, at, until, lane, line, el }(있으면 그 행 lines · 그 열 폭에 넣음 — 개정 ⑰ ②)
  const resGeom = (sched, ghost = null) => {
    const start = resNum(sched, "data-axis-start");
    const end = resNum(sched, "data-axis-end");
    if (start === null || end === null) return false;
    const hour = resToken("--day-res-slot", 70);
    const cardW = resToken("--day-res-card-w", 140);
    const gap = resToken("--day-res-card-gap", 4);
    const padL = resToken("--day-res-col-pad", 10);
    const padR = resToken("--day-res-col-pad-r", 70);
    const colMin = resToken("--day-res-col-min", 128);
    const cardTop = resToken("--day-res-card-top", 2);
    const pad = resToken("--day-res-band-pad", 2);
    const rows = resRows(sched, start, end, hour, ghost);
    const y = resYOf(rows, start, end);
    resY.set(sched, y);
    resRowsOf.set(sched, rows);
    // W-2 — 열 바탕 가로선 = 행 경계에만(줄 접힌 행 안에는 선 없음)
    sched.style.setProperty(
      "--day-res-row-lines",
      `linear-gradient(to bottom, ${rows
        .map(
          (r) =>
            `var(--ms-gray-200) ${r.top}px ${r.top + 1}px, transparent ${r.top + 1}px ${r.top + r.h}px`,
        )
        .join(", ")})`,
    );
    each(sched, ".day-res-time[data-day-res-start]", (t) => {
      const r = rows.find((x) => x.s === resNum(t, "data-day-res-start"));
      t.style.height = `${r ? r.h : 0}px`;
    });
    const widths = [];
    each(sched, "[data-day-res-col]", (col) => {
      col.style.height = `${resHeight(rows)}px`;
      // 닫힘 회색 · 오늘 지난 시간 면(past_spans — DAY-SPEC-006 개정 ㉑) = 같은 자리 놓기
      each(col, ".day-res-gray, .day-res-past", (g) =>
        resPlace(
          g,
          resGrayPieces(
            rows,
            resNum(g, "data-day-res-start") ?? start,
            resNum(g, "data-day-res-end") ?? start,
          ),
        ),
      );
      let most = 0;
      each(col, "[data-day-res-card]", (c) => {
        const s = Math.max(start, resNum(c, "data-day-res-start") ?? start);
        const e = resNum(c, "data-day-res-end") ?? s;
        const lane = resNum(c, "data-day-res-lane") || 0;
        const line = resNum(c, "data-day-res-line") || 0;
        // 높이 = 길이 그대로(넘치는 글자는 잘림 — OQ-R42) · 위아래 카드 여백만 뺀다 · 행을 넘으면 두 조각(F-2)
        resPlace(c, resSpan(rows, s, e, line), cardTop, 0, true);
        c.style.left = `${padL + lane * (cardW + gap)}px`;
        most = Math.max(most, lane + 1);
      });
      // R68 · U-9 띠 = 서버 bands 값(start_min ~ end_min · line · lane_from ~ lane_to — 멤버를 다 감싸는 상자 · 행을 넘으면 ⓖ)
      each(col, "[data-day-res-band]", (b) => {
        const group = b.getAttribute("data-day-res-band");
        const line = resNum(b, "data-day-res-line") || 0;
        const from = resNum(b, "data-day-res-lane-from") || 0;
        const to = Math.max(from, resNum(b, "data-day-res-lane-to") ?? from);
        const s = Math.max(start, resNum(b, "data-day-res-start") ?? start);
        const e = resNum(b, "data-day-res-end") ?? s + RES_ROW_MIN;
        const pieces = resSpan(rows, s, e, line);
        resPlace(b, pieces, cardTop, pad);
        const top = (pieces[0]?.[0] ?? 0) + cardTop;
        b.style.left = `${padL + from * (cardW + gap) - pad}px`;
        b.style.width = `${(to - from + 1) * (cardW + gap) - gap + 2 * pad}px`;
        // 동행 배지(시안 .rgrp-b) — 묶음 왼쪽 위 모서리
        const off = resToken("--day-res-band-b-off", 9);
        const badge = [...col.querySelectorAll("[data-day-res-band-b]")].find(
          (x) =>
            x.getAttribute("data-day-res-band-b") === group &&
            (resNum(x, "data-day-res-line") || 0) === line,
        );
        if (badge) {
          badge.style.top = `${top - pad - off}px`;
          badge.style.left = `${padL + from * (cardW + gap) - pad - off}px`;
        }
      });
      // 개정 ⑰ ② — 미리보기 카드(서버 값 없음)는 화면이 정한 자리 · 줄로 놓고 열 폭 셈에 넣는다
      if (ghost && ghost.col === col) {
        resPlace(
          ghost.el,
          resSpan(rows, ghost.at, ghost.until, ghost.line),
          cardTop,
          0,
          true,
        );
        ghost.el.style.left = `${padL + ghost.lane * (cardW + gap)}px`;
        most = Math.max(most, ghost.lane + 1);
      }
      // Rule 15 ⓔ · U-10 — 열 폭 = 자리 수 최댓값(최대 5) × 카드 폭 + 사이 + 왼쪽 여백 + 오른쪽 여백 70([+] 자리)
      const w = Math.max(
        colMin,
        padL + most * cardW + Math.max(0, most - 1) * gap + padR,
      );
      widths.push(`minmax(${w}px, 1fr)`);
    });
    if (widths.length)
      sched.style.setProperty("--day-res-cols", widths.join(" "));
    return true;
  };
  const resLayout = (sched) => {
    if (!resGeom(sched)) return;
    const open = resNum(sched, "data-open-min");
    const y = resY.get(sched);
    resLoaded.set(sched, Date.now());
    resNow(sched);
    resNowLoop(sched);
    const wrap = sched.closest("[data-day-res-scroll]");
    if (!wrap) return;
    if (resScroll) {
      [wrap.scrollLeft, wrap.scrollTop] = resScroll;
      resScroll = null;
    } else {
      // 처음 세로 위치 = 오늘이면 현재 시각 선(B34 · 위에서 1/3) · 다른 날 = 열들 중 가장 이른 운영 시작 줄(U-1 · OQ-R07)
      const line = sched.querySelector("[data-day-res-now-line]");
      const nowMin = line ? resNum(line, "data-now-min") : null;
      if (nowMin !== null && !line.hidden)
        wrap.scrollTop = Math.max(0, y(nowMin) - wrap.clientHeight / 3);
      else wrap.scrollTop = open === null ? 0 : y(open);
    }
    resSyncScroll(wrap);
  };

  // ── 예약 상세 · 등록 창 · 우클릭 · 옮기기(DAY-SPEC-007 1판 · D45 · D52) ─────────────────────────────
  // 카드 끌어 다른 카드에 놓아 묶기 · 띠 밖 풀기(R66 입구)는 없앴다(D45) — 끌기는 우클릭 「예약 변경」 옮기기 모드에서만.
  // 쓰기 응답 = 서버가 최대 6초 KOS 결과를 기다린 뒤(HX-Trigger day:res-queued{writeId, visitId, action, message, writeStatus}
  // — DAY-SPEC-000 §2.2.5). writeStatus confirmed = 바로 마무리(알림 · 다시 받기) · pending · unknown(「반영 중」) = 누른 버튼을
  // 결과 전까지 잠그고(resWaits), SSE write_settled(같은 writeId · status) · write_confirmed(전환 기간) 때 풀고 받아 둔 알림을
  // 띄운다 · kos_failed 토스트(data-day-res-failed) 때도 푼다. 6초 안 실패 = 오류 응답(X-Day-Error 토스트 · resWriteRefused).
  // 모달 · 창 문구는 서버가 정한 시안 글자만(이 파일은 글자를 짓지 않는다)
  const RES_DRAG_MIN = 4; // 이만큼 움직여야 끌기(px)
  // htmx · 입력 이벤트 쪽은 Element 생성자 없이(다른 화면 시험 환경 · 문서 밖 대상) — closest 가 있으면 요소로 본다
  const resEl = (x) => (x && typeof x.closest === "function" ? x : null);
  const RES_SLOT_MIN = 30; // 옮기기 놓을 자리 단위(분) · 간격 없는 열의 기본 칸 — [+] · 빈 칸 누르기는 그 열 그룹 간격(W-a)
  const RES_FLASH_MS = 1600; // 새 카드 반짝임(시안 focusCard)
  const resWaits = new Map(); // writeId → { visitId, action, message, book }
  const RES_STAGE_ACTIONS = new Set([
    "reception",
    "consultation_waiting",
    "procedure_waiting",
    "discharge",
  ]);
  let resDrag = null; // 옮기기 끌기 { card, sched, id, x, y, on, to, ghost }
  let resMoving = null; // 옮기기 모드 카드 id(점선)
  let resPollMissed = false; // 끄는 동안 · 막힌 동안 받은 reservation 신호
  let resFlash = null; // 확인 뒤 반짝일 카드 id(다음 조각에서)
  let resPvHide = false; // 이전 방문 기록 접음(창을 닫아도 유지 — 시안)
  const resToast = (message) => {
    const template = document.querySelector("template[data-day-res-toast]");
    const toasts = document.getElementById("day-toasts");
    if (!message || !(template instanceof HTMLTemplateElement) || !toasts)
      return;
    const toast = template.content.firstElementChild?.cloneNode(true);
    const text = toast?.querySelector("span");
    if (!toast || !text) return;
    text.textContent = String(message);
    toasts.append(toast);
    showToasts(toasts);
  };
  // 바로 KOS 로 가는 고르기(상담사 · 관리실 · hx-put)도 결과 전까지 끈다 — 서버가 반영 대기로 그릴 때(`live and wait`)와
  // 같은 모양 · 다시 누르면 409 라서(qa-1 「사용자가 실물에서 만날 자리」 3). 풀기는 결과 때 모달 다시 받기(resSettle)
  const resLock = (root, on) => {
    each(root, "[data-day-res-lock]", (b) => {
      if (on) b.disabled = true;
    });
    if (on)
      each(root, "[data-day-res-pk]", (pk) => {
        const trigger = pk.querySelector("button");
        if (trigger && pk.querySelector("input[hx-put]"))
          trigger.disabled = true;
      });
    if (!on) resBookCheck(root.closest?.("[data-day-res-book]") || root);
  };
  // B16 — 같은 예약 상세를 다시 받으면(SSE · 쓰기 확인) 화면에만 담아 둔 값(상담사 · 관리실 · 시술만 · 오늘 ✓ ·
  // 오더 메모 · 귀가 사유 글)을 다시 그린 뒤 되살린다. 바로 KOS 로 가는 칸(hx-put)은 서버 값이 맞으므로 두지 않는다
  let resKeep = null;
  const resSnapshot = (visitId) => {
    const dialog = document.querySelector(
      "#modal-root [data-day-res-detail][open]",
    );
    if (!dialog || dialog.getAttribute("data-day-res-detail") !== visitId)
      return null;
    const combos = {};
    each(dialog, "input[type=radio][data-day-res-val]:checked", (i) => {
      if (!i.hasAttribute("hx-put"))
        combos[`${i.getAttribute("data-day-res-val")}|${i.name}`] = i.value;
    });
    each(dialog, "input[type=hidden][data-day-res-val]", (i) => {
      if (!i.hasAttribute("hx-put") && i.value)
        combos[`${i.getAttribute("data-day-res-val")}|${i.name}`] = i.value;
    });
    const texts = {};
    each(
      document.getElementById("modal-root"),
      "textarea[data-day-res-val], textarea[data-day-res-why]",
      (t) => {
        if (t.value)
          texts[t.hasAttribute("data-day-res-why") ? "why" : t.name] = t.value;
      },
    );
    return {
      id: visitId,
      receipt: dialog.querySelector("select[name=purchase_id]")?.value,
      only: resOnlyOn(dialog),
      today: [...dialog.querySelectorAll("[data-day-res-today]:checked")].map(
        (c) => c.value,
      ),
      combos,
      texts,
    };
  };
  const resRestore = (dialog) => {
    const keep = resKeep;
    if (!keep || dialog.getAttribute("data-day-res-detail") !== keep.id) return;
    resKeep = null;
    const receipt = dialog.querySelector("select[name=purchase_id]");
    if (
      keep.receipt &&
      [...(receipt?.options || [])].some((o) => o.value === keep.receipt)
    )
      receipt.value = keep.receipt;
    Object.entries(keep.combos).forEach(([key, value]) => {
      const [scope, name] = key.split("|");
      const radio = dialog.querySelector(
        `input[type=radio][data-day-res-val="${CSS.escape(scope)}"][name="${CSS.escape(name)}"][value="${CSS.escape(value)}"]`,
      );
      if (radio) {
        if (
          radio.hasAttribute("hx-put") ||
          radio.closest("[data-day-res-pk]")?.querySelector("button")?.disabled
        )
          return;
        radio.checked = true;
        resRoomLabel(radio);
        return;
      }
      const input = dialog.querySelector(
        `input[type=hidden][data-day-res-val="${CSS.escape(scope)}"][name="${CSS.escape(name)}"]`,
      );
      const combo = input?.closest("[data-day-combo]");
      const opt = combo?.querySelector(
        `[role=option][data-value="${CSS.escape(value)}"]`,
      );
      if (!input || input.hasAttribute("hx-put") || !opt) return;
      if (combo.querySelector(".day-combo__trigger")?.disabled) return;
      input.value = value;
      each(combo, "[role=option]", (o) =>
        o.setAttribute("aria-selected", String(o === opt)),
      );
      const label = combo.querySelector("[data-day-combo-value]");
      if (label) {
        label.textContent = (
          opt.querySelector("span")?.textContent || opt.textContent
        ).trim();
        label.classList.remove("is-placeholder");
      }
    });
    // 보내는 중(반영 대기 · 꺼진 칸)에도 누른 「오늘」 ✓ · 이번 회차를 화면이 들고 있다가 확정 뒤 서버 값으로(고침 10 ⑮ · qa-1 F-2)
    const held = dialog.hasAttribute("data-day-res-wait");
    keep.today.forEach((v) => {
      const c = dialog.querySelector(
        `[data-day-res-today][value="${CSS.escape(v)}"]`,
      );
      if (c && (!c.disabled || held)) c.checked = true;
    });
    resOnlyBox(dialog);
    if (
      keep.only &&
      dialog.querySelector("[data-day-res-today]:checked") &&
      dialog.querySelector("[data-day-res-only]")
    )
      resOnlySet(dialog, true);
    each(
      document.getElementById("modal-root"),
      "textarea[data-day-res-val], textarea[data-day-res-why]",
      (t) => {
        const v =
          keep.texts[t.hasAttribute("data-day-res-why") ? "why" : t.name];
        if (v === undefined) return;
        t.value = v;
        t.dispatchEvent(new Event("input", { bubbles: true }));
      },
    );
    resOrderShow(dialog);
    resAssignCheck(dialog);
  };
  // B41 — 모달 다시 받기도 합친다: 받는 중에 온 요청(SSE · 쓰기 확인 여러 번) = 끝난 뒤 마지막 것 한 번
  const RES_BUSY_MAX_MS = 15000; // 응답이 끝내 안 와도 합치기가 멈춰 있지 않게
  let resDetailWant = null;
  let resDetailActive = null;
  const resDetailRun = () => {
    const root = document.getElementById("modal-root");
    const request = resDetailWant;
    if (!request || !root || !window.htmx || resDetailActive) return;
    // D45(DAY-SPEC-007 고침 8 · OQ-D45) — 모달 안 팝오버([문진 QR] · [여권 스캔])가 열려 있으면 다시 그리지 않고 미룬다 · 닫히면 그때 한 번
    if (openPop && root.contains(openPop.pop)) return;
    resDetailWant = null;
    const { visitId, refresh } = request;
    const dialog = refresh
      ? root.querySelector("dialog[data-day-res-detail][open]")
      : null;
    if (refresh && dialog?.getAttribute("data-day-res-detail") !== visitId)
      return;
    resDetailActive = request;
    resKeep = resSnapshot(visitId);
    const done = () => {
      if (resDetailActive !== request) return;
      resDetailActive = null;
      resDetailRun();
    };
    runtime.defer(document, "res-detail-free", done, RES_BUSY_MAX_MS);
    Promise.resolve(
      window.htmx.ajax(
        "GET",
        `/reservations/visits/${encodeURIComponent(visitId)}`,
        {
          source: dialog || root,
          target: "#modal-root",
        },
      ),
    ).then(done, done);
  };
  document.addEventListener("day:pop-closed", () =>
    runtime.defer(document, "res-detail-pop", resDetailRun, 0),
  );
  const resOpenDetail = (visitId) => {
    if (!visitId) return;
    resDetailWant = { visitId, refresh: false };
    resDetailRun();
  };
  // [고객 정보 수정] 칸을 연 채 기다리던 쓰기 결과가 오면 — 다시 받지 않으므로(W2) [저장] 잠김만 푼다(검수 N2)
  const resCustUnlock = (modal) => {
    const save = modal?.querySelector?.("[data-day-res-cust-save]");
    if (save && modal.querySelector("[data-day-res-cust-form]"))
      save.disabled = false;
  };
  const resRefreshDetail = (dialog) => {
    if (
      !dialog?.open ||
      !dialog.isConnected ||
      resDetailWant?.refresh === false ||
      // [고객 정보 수정] 칸을 연 동안은 다시 받지 않는다 — 입력이 사라지므로(검수 W2) · [저장] · [취소]가 모달을 다시 그린다
      dialog.querySelector?.("[data-day-res-cust-form]")
    )
      return;
    resDetailWant = {
      visitId: dialog.getAttribute("data-day-res-detail"),
      refresh: true,
    };
    resDetailRun();
  };
  document.addEventListener(
    "day:payment-refreshed",
    (event) => {
      if (event.target.matches?.("[data-day-res-detail]"))
        resRefreshDetail(event.target);
    },
    true,
  );
  document.addEventListener("htmx:beforeSwap", (e) => {
    const config = e.detail?.requestConfig;
    const dialog = config?.elt;
    // 자동 갱신을 시작한 상세가 닫혔거나 교체됐으면 그 응답을 끼우지 않는다.
    if (
      e.detail?.target?.id === "modal-root" &&
      config?.verb === "get" &&
      dialog?.matches?.("dialog[data-day-res-detail]") &&
      (!dialog.open || !dialog.isConnected)
    )
      e.detail.shouldSwap = false;
  });
  const resOpenBook = (url) => {
    const float = document.getElementById("reservation-float");
    if (!float || !window.htmx) return;
    document.querySelector("#modal-root dialog[open]")?.close();
    window.htmx.ajax("GET", url, {
      source: float,
      target: "#reservation-float",
    });
  };
  const resBookClose = () => {
    const float = document.getElementById("reservation-float");
    const book = float?.querySelector("[data-day-res-book]");
    const back = book?.getAttribute("data-day-res-book-visit");
    if (float) float.replaceChildren();
    resGhostOff();
    if (back) resOpenDetail(back); // 바꾸기 창 = 닫으면 그 예약 상세로(시안 L2513)
  };
  // 쓰기 결과(SSE) — 기다리던 창 · 모달의 잠금 풂 · 확인이면 알림 · 다시 받기
  const resSettle = (writeId, ok, visitId) => {
    rqSettle(writeId, ok, visitId); // 예약 요청 창 쓰기(DAY-SPEC-008)
    const wait = resWaits.get(writeId);
    resWaits.delete(writeId);
    const modal = document.querySelector("#modal-root [data-day-res-detail]");
    const float = document.querySelector(
      "#reservation-float [data-day-res-book]",
    );
    const mine = (el) =>
      el &&
      (el.getAttribute("data-day-res-wait") === writeId ||
        (wait?.book && el === float));
    if (ok && wait) resToast(wait.message);
    if (mine(float)) {
      float.removeAttribute("data-day-res-wait");
      if (ok) {
        const back = float.getAttribute("data-day-res-book-visit");
        document.getElementById("reservation-float")?.replaceChildren();
        resGhostOff();
        if (back) resOpenDetail(back);
        else if (visitId) resFlash = visitId; // 새 예약 — 다음 조각에서 그 카드로 스크롤 + 반짝임(RB-13)
      } else resLock(float, false);
    }
    const shown = modal?.getAttribute("data-day-res-detail");
    // 그 고객 개인정보 쓰기(반영 대기로 그린 [고객 정보 수정] 꺼짐 — 검수 W1) 결과도 모달을 다시 받는다
    const custWait = modal?.querySelector(
      `[data-day-res-cust-wait="${CSS.escape(String(writeId))}"]`,
    );
    if (modal && (mine(modal) || custWait || (visitId && shown === visitId))) {
      modal.removeAttribute("data-day-res-wait");
      resCustUnlock(modal);
      if (ok && wait?.action === "cancel") modal.closest("dialog")?.close();
      else resRefreshDetail(modal); // 모달 = 쓰기 결과 때 다시 그림(OQ-D03)
    }
    if (wait?.action === "move" && resMoving === wait.visitId) resMoving = null;
    // 고침 10 ⑧ ② — 확인 · 실패 둘 다 표를 다시 받는다(실패면 카드가 「보내는 중…」에서 앞 단계 모양으로 돌아옴)
    if (document.querySelector("[data-day-res-poll]")) resRefresh();
  };
  document.addEventListener("day:res-queued", (e) => {
    const d = e.detail || {};
    if (!d.writeId) return;
    const confirmed = d.writeStatus === "confirmed";
    const elt = resEl(e.target);
    const book = elt?.closest("[data-day-res-book]");
    resWaits.set(String(d.writeId), {
      visitId: d.visitId || null,
      action: d.action || "",
      message: d.message || "",
      book: Boolean(book),
    });
    const host =
      book || document.querySelector("#modal-root [data-day-res-detail]");
    if (
      host &&
      (book ||
        !d.visitId ||
        host.getAttribute("data-day-res-detail") === d.visitId)
    ) {
      host.setAttribute("data-day-res-wait", String(d.writeId));
      resLock(host, true);
      // 고침 10 ⑧ ② 먼저 넘김 — 단계 버튼은 결과 전에 모달 · 표 카드가 다음 단계 모양 + 「보내는 중…」
      // (서버가 반영 대기 pending · pending_action 으로 그림 — 둘 다 다시 받기 · 확인 · 실패는 지금 SSE 경로가 다시 그림)
      if (
        !confirmed &&
        !book &&
        d.visitId &&
        RES_STAGE_ACTIONS.has(String(d.action))
      ) {
        resOpenDetail(String(d.visitId));
        resRefresh();
      }
    }
    // 6초 안에 확인됨(연결 없는 병원 = 늘) — 다른 받는 곳(예약 요청 창 rqQueued)이 기다림을 등록한 뒤 마무리
    if (confirmed)
      runtime.defer(
        document,
        `res-confirmed:${d.writeId}`,
        () => resSettle(String(d.writeId), true, d.visitId || null),
        0,
      );
  });
  document.addEventListener("day:res-saved", (e) =>
    resToast(e.detail?.message),
  );
  // ── 연락처 번호 칸(DAY-SPEC-007 고침 9 §3 「연락처 입력 · 보내기 규칙」 · DAY-SPEC-008 고침 5) ──
  // 웹 연락처 칸 전부가 쓰는 한 곳. 칸 = 숫자만(다른 글자 무시) · 보이기 = 국가번호별 묶음에 `-` 자동
  // (친 데까지만 묶음) · 보낼 때 = 숫자만(앞 0 빼기는 서버 normalize_phone). 표에 없는 국가번호 = 숫자만.
  //   input[data-day-phone]   번호 칸 — 칠 때마다 다시 묶고 커서를 숫자 자리에 둔다
  //   [data-day-phone-box="sel"]  번호 칸 · 국가번호 칸을 묶는 상자 — sel = 국가번호 칸(없으면 [data-day-phone-dial])
  //   htmx 요청 = 그 폼 안 input[data-day-phone][name] 값을 숫자만으로 바꿔 보낸다
  const phoneDigits = (value) => String(value ?? "").replace(/\D/g, "");
  // 고정 묶음 — 마지막 칸은 남은 숫자 전부(친 데까지만)
  const phoneSplit = (digits, sizes) => {
    const out = [];
    let i = 0;
    for (let k = 0; k < sizes.length && i < digits.length; k++) {
      const last = k === sizes.length - 1;
      out.push(digits.slice(i, last ? undefined : i + sizes[k]));
      i = last ? digits.length : i + sizes[k];
    }
    return out.join("-");
  };
  // 한국 — 앞 칸(02 · 0xx · 2 · 그 밖 2자리) + 가운데 3 또는 4 + 끝 4
  const phoneKorea = (d) => {
    const head = d.startsWith("02")
      ? 2
      : d.startsWith("0")
        ? 3
        : d.startsWith("2")
          ? 1
          : 2;
    if (d.length <= head) return d;
    if (d.length <= head + 3) return `${d.slice(0, head)}-${d.slice(head)}`;
    const mid = d.length <= head + 7 ? 3 : 4;
    return `${d.slice(0, head)}-${d.slice(head, head + mid)}-${d.slice(head + mid, head + mid + 4)}${d.slice(head + mid + 4)}`;
  };
  const phoneFormat = (dial, value) => {
    const d = phoneDigits(value);
    const zero = d.startsWith("0");
    switch (phoneDigits(dial)) {
      case "82":
        return phoneKorea(d);
      case "886":
        return phoneSplit(d, zero ? [4, 3, 3] : [3, 3, 3]);
      case "81":
        return phoneSplit(d, zero ? [3, 4, 4] : [2, 4, 4]);
      case "86":
        return phoneSplit(d, [3, 4, 4]);
      case "852":
        return phoneSplit(d, [4, 4]);
      case "1":
        return phoneSplit(d, [3, 3, 4]);
      case "61":
        return phoneSplit(d, zero ? [4, 3, 3] : [3, 3, 3]);
      default:
        return d;
    }
  };
  const phoneDialOf = (input) => {
    const box = input.closest("[data-day-phone-box]");
    const sel =
      box?.getAttribute("data-day-phone-box") || "[data-day-phone-dial]";
    return box?.querySelector(sel)?.value || "";
  };
  const phoneApply = (input) => {
    const raw = input.value;
    const caret =
      typeof input.selectionStart === "number"
        ? input.selectionStart
        : raw.length;
    const before = phoneDigits(raw.slice(0, caret)).length;
    const out = phoneFormat(phoneDialOf(input), raw);
    if (out === raw) return;
    input.value = out;
    let pos = 0;
    for (let n = 0; pos < out.length && n < before; pos++)
      if (/\d/.test(out[pos])) n++;
    if (document.activeElement === input)
      try {
        input.setSelectionRange(pos, pos);
      } catch {
        /* 커서가 없는 칸 */
      }
  };
  // 고침 7 F4 — [고객 정보 수정] 칸을 열 때 연락처 처음 값도 국가번호 규칙으로 묶어 보인다(칠 때와 같은 phoneApply)
  const resCustPhoneInit = (root) =>
    each(root, "[data-day-res-cust-form] input[data-day-phone]", phoneApply);
  const phoneOfBox = (el) =>
    el
      ?.closest?.("[data-day-phone-box]")
      ?.querySelector("input[data-day-phone]");
  document.addEventListener("input", (e) => {
    const t = e.target;
    if (t?.matches?.("input[data-day-phone]")) phoneApply(t);
    else if (
      t?.matches?.("[data-day-phone-box] input, [data-day-phone-box] select")
    ) {
      const phone = phoneOfBox(t);
      if (phone && phone !== t) phoneApply(phone);
    }
  });
  // 국가번호를 바꾸면 다시 묶음(콤보 = 숨은 칸 change · select = change)
  document.addEventListener("change", (e) => {
    const phone = phoneOfBox(e.target);
    if (phone && phone !== e.target) phoneApply(phone);
  });
  document.addEventListener("htmx:configRequest", (e) => {
    const elt = e.detail?.elt;
    const params = e.detail?.parameters;
    if (!(elt instanceof Element) || !params) return;
    for (const i of elt.querySelectorAll("input[data-day-phone][name]"))
      params[i.name] = phoneDigits(i.value);
  });

  const resJson = (text) => {
    try {
      return JSON.parse(String(text || ""));
    } catch {
      return null;
    }
  };
  // 열린 상세가 다른 곳(다른 탭 · 다른 직원)의 반영 대기로 그려졌으면(data-day-res-wait · 이 화면 resWaits 에 없음) 그 쓰기가
  // 6초 안에 확인돼도 write_settled 가 오지 않는다 — 그 결과로 오는 reservation 신호 때 상세도 다시 받는다(잠금 풂 · 지금 값 ·
  // qa-1 「사용자가 실물에서 만날 자리」 2 — 409 뒤 다시 읽은 상세가 회색 · 옛 값으로 남던 것)
  const resWaitElsewhere = () => {
    const modal = document.querySelector(
      "#modal-root dialog[data-day-res-detail][open]",
    );
    const wait = modal?.getAttribute("data-day-res-wait");
    if (wait && !resWaits.has(wait)) resRefreshDetail(modal);
  };
  // SSE — [data-day-res-sse] 에 온 reservation · write_settled · write_confirmed 는 끼우지 않고 여기서 처리(htmx-ext-sse 의 swap 막음)
  document.addEventListener("htmx:sseBeforeMessage", (e) => {
    const elt = e.target;
    if (!resEl(elt) || !elt.hasAttribute("data-day-res-sse")) return;
    e.preventDefault();
    const msg = e.detail || {};
    if (msg.type === "reservation") {
      resWaitElsewhere();
      return resRefresh();
    }
    if (msg.type === "display") {
      // 고침 6 — 그 방문 띄우기 · 문진 · 여권 스캔이 바뀜 → 열린 모달이 그 방문이면 모달만 다시 받기
      const open = document.querySelector(
        "#modal-root [data-day-res-detail][open]",
      );
      const visit = String(msg.data || "");
      if (open && visit && open.getAttribute("data-day-res-detail") === visit)
        resRefreshDetail(open);
      return;
    }
    // write_settled{visitId, writeId, action, status} = 6초 뒤 끝난 쓰기(DAY-SPEC-000 §2.2.5) · write_confirmed = 옛 이름(전환 기간)
    if (msg.type === "write_settled" || msg.type === "write_confirmed") {
      const data = resJson(msg.data);
      const status =
        msg.type === "write_confirmed" ? "confirmed" : data?.status;
      if (!data?.writeId || (status !== "confirmed" && status !== "failed"))
        return;
      resSettle(
        String(data.writeId),
        status === "confirmed",
        data.visitId || null,
      );
    }
  });
  // kos_failed 토스트가 들어오면(sse-swap → #day-toasts) 그 쓰기의 잠금을 푼다 · 모달은 다시 그린다
  document.addEventListener("htmx:sseMessage", (e) => {
    if (e.detail?.type !== "kos_failed") return;
    runtime.defer(document, "res-failed", () => {
      each(
        document,
        "#day-toasts [data-day-res-failed]:not([data-day-res-seen])",
        (t) => {
          t.setAttribute("data-day-res-seen", "");
          resSettle(
            t.getAttribute("data-day-res-failed") || "",
            false,
            t.getAttribute("data-day-res-failed-visit"),
          );
        },
      );
    });
  });
  // 409 visit_stage_changed · conflict 등 · 500 — 모달 안 쓰기가 거절되면 최신 모달을 다시 받는다(케이스 매트릭스) · 잠금 풂.
  // 확인 창([귀가] · [예약 취소])은 상세 dialog 밖(#modal-root 안 형제)이라 열린 상세를 찾아 다시 받는다(qa-1 B1 · 화면 그대로 멈춤)
  const resWriteRefused = (e) => {
    const elt = e.detail?.elt;
    const xhr = e.detail?.xhr;
    if (
      !resEl(elt) ||
      !xhr ||
      xhr.status < 400 ||
      e.detail?.requestConfig?.verb === "get"
    )
      return;
    // 고객 정보 수정(고침 19 D5) 거절 = 수정 칸 그대로(다시 받지 않음 · 토스트는 공용 처리)
    if (elt.closest("[data-day-res-cust-form]")) return;
    const modal =
      elt.closest("[data-day-res-detail]") ||
      (elt.closest("#modal-root") &&
        document.querySelector("#modal-root dialog[data-day-res-detail]"));
    if (modal) return resRefreshDetail(modal);
    const book = elt.closest("[data-day-res-book]");
    if (book) resLock(book, false);
  };
  document.addEventListener("htmx:afterRequest", resWriteRefused);
  // 「신분증 확인」 = 모달을 다시 받는다 — 화면에만 담은 값(「오늘」 ✓ · 시술만 진행 · 오더 메모 · 상담사 · 관리실)은
  // 다시 그린 뒤 되살린다(B16 과 같은 길 · qa-1 F-3)
  document.addEventListener("htmx:beforeRequest", (e) => {
    const form = resEl(e.detail?.elt);
    if (!form?.matches("[data-day-res-id-form]")) return;
    const id = form
      .closest("[data-day-res-detail]")
      ?.getAttribute("data-day-res-detail");
    if (id) resKeep = resSnapshot(id);
  });

  // ── 예약 요청 스레드(DAY-SPEC-008 U-1 ~ U-9 · 시안 v15) ─────────────────────────────────────────
  // 목록 카드 · 알림 · 실패 토스트 [data-day-rq-open] = 상세 창(GET → #modal-root) · 열린 창 카드 = is-on(셋째 줄).
  // 창을 다시 받을 때(SSE reservation_request · 쓰기 거절 · 철회 · 접음) 쓰던 글 · 예약 메모 · 고른 칩 · 종류를 지킨다(U-1 · B16).
  // 변경 요청 = 2열 시간 머리 칸을 눌러 여러 개(다른 날도) · 다시 누르면 뺌 · 칩 × = 빼기(U-7) — 고른 값은 화면에만(보낼 때 proposals).
  // 버튼 판단(U-5)은 서버 값 그대로 — 여기는 잠금 · 결과(SSE) · 다시 받기만. 글자는 짓지 않는다(템플릿 · 서버 글자만)
  const RQ = "#reservation-request";
  const RQ_ROW_ABOVE = 40; // 요청 시간 줄 위로 남길 높이(시안 syncSum)
  let rqOpenId = null; // 열린(또는 여는 중인) 스레드 id
  let rqMode = "message"; // 입력부 종류 — message · change_request
  let rqPicks = []; // [{ at: "YYYY-MM-DDTHH:MM", label }]
  let rqKeep = null; // 다시 받기 전 화면 값
  let rqSent = false; // 방금 보낸 댓글 — 3열이 바뀌면 글 · 칩을 비운다
  const rqWaits = new Map(); // writeId → { requestId, date }
  const rqDialog = () => document.querySelector(`#modal-root ${RQ}`);
  const rqMarkCards = () =>
    each(document, "[data-day-rq-card]", (card) => {
      const on = card.getAttribute("data-day-rq-card") === rqOpenId;
      card.classList.toggle("is-on", on);
      card
        .querySelector("[data-day-rq-open]")
        ?.setAttribute("aria-expanded", String(on));
    });
  const rqSnapshot = () => {
    const dialog = rqDialog();
    if (!dialog) return null;
    const sum = dialog.querySelector("[data-day-rq-sum]");
    return {
      id: dialog.getAttribute("data-day-rq"),
      memo: dialog.querySelector("[data-day-rq-memo]")?.value ?? null,
      // 댓글을 보내는 중이면 쓴 글을 떠 두지 않는다 — 보낸 글이 다시 차오르지 않게(검수 W5)
      text: rqSent
        ? ""
        : dialog.querySelector("[data-day-rq-text]")?.value || "",
      date:
        dialog.querySelector("[data-day-rq-day]")?.getAttribute("data-date") ||
        "",
      sumTop: sum ? sum.scrollTop : null,
    };
  };
  const rqLoad = (id) => {
    const root = document.getElementById("modal-root");
    if (!id || !root || !window.htmx) return;
    const same = rqDialog()?.getAttribute("data-day-rq") === id;
    rqKeep = same ? rqSnapshot() : null;
    if (!same) {
      rqMode = "message";
      rqPicks = [];
      document.querySelector("#modal-root dialog[open]")?.close();
    }
    rqOpenId = id;
    rqMarkCards();
    window.htmx.ajax(
      "GET",
      `/reservations/requests/${encodeURIComponent(id)}`,
      {
        source: root,
        target: "#modal-root",
      },
    );
  };
  // 입력부 — 종류 · 제안 일시 칩 · 보내기 켜짐(변경 요청 = 일시 하나 이상 — 시안) · 2열 고르기 표시
  const rqSync = (dialog) => {
    if (!dialog) return;
    const crOk = !dialog.querySelector('[data-day-rq-mode="change_request"]')
      ?.disabled;
    if (rqMode === "change_request" && !crOk) rqMode = "message";
    const prop = rqMode === "change_request";
    each(dialog, "[data-day-rq-mode]", (b) => {
      const on = b.getAttribute("data-day-rq-mode") === rqMode;
      b.classList.toggle("is-on", on);
      b.setAttribute("aria-selected", String(on));
    });
    const type = dialog.querySelector("[data-day-rq-type]");
    if (type) type.value = rqMode;
    const pf = dialog.querySelector("[data-day-rq-pf]");
    if (pf) pf.hidden = !prop;
    const chips = dialog.querySelector("[data-day-rq-chips]");
    if (chips) {
      chips.replaceChildren();
      rqPicks.forEach((p, i) => {
        const chip = document.createElement("span");
        chip.className = "day-rq-chip";
        chip.append(p.label);
        const x = document.createElement("button");
        x.type = "button";
        x.setAttribute("aria-label", "빼기");
        x.setAttribute("data-day-rq-unpick", String(i));
        const icon = dialog.querySelector(".day-rq__x svg")?.cloneNode(true);
        if (icon) {
          icon.setAttribute("width", "12");
          icon.setAttribute("height", "12");
          x.append(icon);
        }
        const input = document.createElement("input");
        input.type = "hidden";
        input.name = "proposals";
        input.value = p.at;
        input.disabled = !prop;
        chip.append(x, input);
        chips.append(chip);
      });
    }
    const empty = dialog.querySelector("[data-day-rq-pf-empty]");
    if (empty) empty.hidden = rqPicks.length > 0;
    const send = dialog.querySelector("[data-day-rq-send]");
    const text = dialog.querySelector("[data-day-rq-text]");
    if (send && text && !text.disabled)
      send.disabled = prop && rqPicks.length === 0;
    const sum = dialog.querySelector("[data-day-rq-sum]");
    sum?.classList.toggle("is-pick", prop);
    each(dialog, "[data-day-rq-hour]", (th) => {
      const on =
        prop &&
        rqPicks.some((p) => p.at === th.getAttribute("data-day-rq-hour"));
      th.classList.toggle("is-on", on);
      th.setAttribute("aria-pressed", String(on));
      if (prop) th.setAttribute("tabindex", "0");
      else th.removeAttribute("tabindex");
    });
  };
  // 2열 — 처음(또는 날짜를 바꿀 때) 요청 시간 줄이 위에서 조금 아래로 · 다시 그리면 그 자리
  const rqSumScroll = (sum, top) => {
    if (!sum) return;
    if (top !== null && top !== undefined) {
      sum.scrollTop = top;
      return;
    }
    const row = sum.querySelector("[data-day-rq-req]");
    sum.scrollTop = row
      ? Math.max(
          0,
          row.getBoundingClientRect().top -
            sum.getBoundingClientRect().top +
            sum.scrollTop -
            RQ_ROW_ABOVE,
        )
      : 0;
  };
  const rqThreadEnd = (dialog) => {
    const tl = dialog?.querySelector("[data-day-rq-tl]");
    if (tl) tl.scrollTop = tl.scrollHeight; // 늘 맨 아래(최신 — 시안 syncTh)
  };
  const rqDay = (date) => {
    const dialog = rqDialog();
    const box = dialog?.querySelector("[data-day-rq-day]");
    if (!box || !date || !window.htmx) return;
    closePop(false);
    const id = box.getAttribute("data-day-rq-day");
    const pick = rqMode === "change_request" ? "&pick=1" : "";
    window.htmx.ajax(
      "GET",
      `/reservations/requests/${encodeURIComponent(id)}/day?date=${encodeURIComponent(date)}${pick}`,
      { source: box, target: "#reservation-request-day", swap: "outerHTML" },
    );
  };
  // 조각이 들어올 때(resInit) — 창 · 2열 · 3열 · 목록
  const rqInit = (root) => {
    if (
      root.querySelector?.("[data-day-rq-card]") ||
      root.matches?.("[data-day-rq-list]")
    )
      rqMarkCards();
    const dialog = root.matches?.(RQ) ? root : root.querySelector?.(RQ);
    if (dialog) {
      const keep = rqKeep;
      rqKeep = null;
      rqOpenId = dialog.getAttribute("data-day-rq");
      rqMarkCards();
      if (keep && keep.id === rqOpenId) {
        const memo = dialog.querySelector("[data-day-rq-memo]");
        if (memo && keep.memo !== null && !memo.readOnly)
          memo.value = keep.memo;
        const text = dialog.querySelector("[data-day-rq-text]");
        if (text && !text.disabled) text.value = keep.text;
      }
      if (dialog.hasAttribute("data-day-rq-wait"))
        each(dialog, "[data-day-rq-lock]", (b) => (b.disabled = true));
      rqSync(dialog);
      const day = dialog.querySelector("[data-day-rq-day]");
      const same = keep && keep.date === day?.getAttribute("data-date");
      runtime.frame(dialog, "rq-scroll", () => {
        rqSumScroll(
          dialog.querySelector("[data-day-rq-sum]"),
          same ? keep.sumTop : null,
        );
        rqThreadEnd(dialog);
      });
      if (keep && keep.date && !same) rqDay(keep.date); // 다른 날을 보던 중이면 그날 그대로
      return;
    }
    const day = root.matches?.("[data-day-rq-day]") ? root : null;
    if (day) {
      rqSync(rqDialog());
      runtime.frame(day, "rq-scroll", () =>
        rqSumScroll(day.querySelector("[data-day-rq-sum]"), null),
      );
    }
    const thread = root.matches?.("[data-day-rq-thread]") ? root : null;
    if (thread) {
      if (rqSent) {
        rqSent = false;
        rqMode = "message";
        rqPicks = [];
      }
      rqSync(rqDialog());
      rqThreadEnd(rqDialog());
    }
  };
  // 목록 다시 받기(SSE reservation_request) — 받는 중 신호 = 끝난 뒤 한 번
  let rqListBusy = false;
  let rqListAgain = false;
  const rqListDone = () => {
    rqListBusy = false;
    if (rqListAgain) {
      rqListAgain = false;
      rqListRefresh();
    }
  };
  function rqListRefresh() {
    const list = document.querySelector("[data-day-rq-list]");
    if (!list || !window.htmx) return;
    if (rqListBusy) {
      rqListAgain = true;
      return;
    }
    rqListBusy = true;
    runtime.defer(document, "rq-list-free", rqListDone, RES_BUSY_MAX_MS);
    Promise.resolve(
      window.htmx.ajax("GET", list.getAttribute("data-day-rq-list"), {
        source: list,
        target: "#reservation-requests",
        swap: "outerHTML",
      }),
    ).then(rqListDone, rqListDone);
  }
  // 쓰기 결과(resSettle 이 부른다) — 확인 = 창 닫음 · 그 날짜 표 · 카드 반짝임 / 실패 = 창 다시 받기(실패 줄)
  function rqSettle(writeId, ok, visitId) {
    const wait = rqWaits.get(writeId);
    if (!wait) return;
    rqWaits.delete(writeId);
    const dialog = rqDialog();
    const shown = dialog?.getAttribute("data-day-rq");
    if (!ok) {
      if (shown === wait.requestId) rqLoad(shown);
      return;
    }
    if (shown === wait.requestId) dialog.close();
    if (visitId) resFlash = visitId; // 다음 표 조각에서 그 카드로 스크롤 + 반짝임(SPEC-007 RB-13 · 시안 closeTo)
    if (wait.date && wait.date !== resShownDate()) resPick(wait.date);
  }
  const rqQueued = (e) => {
    const d = e.detail || {};
    const dialog = resEl(e.target)?.closest(RQ);
    if (!d.writeId || !dialog) return;
    rqWaits.set(String(d.writeId), {
      requestId: dialog.getAttribute("data-day-rq"),
      date: d.date || dialog.getAttribute("data-day-rq-date") || "",
    });
    dialog.setAttribute("data-day-rq-wait", String(d.writeId));
    each(dialog, "[data-day-rq-lock]", (b) => (b.disabled = true));
  };
  document.addEventListener("day:res-queued", rqQueued);
  const rqSseMessage = (e) => {
    const elt = e.target;
    if (!resEl(elt) || !elt.hasAttribute("data-day-res-sse")) return;
    if (e.detail?.type !== "reservation_request") return;
    rqListRefresh();
    const id = String(e.detail?.data || "");
    if (id && rqDialog()?.getAttribute("data-day-rq") === id) rqLoad(id);
  };
  document.addEventListener("htmx:sseBeforeMessage", rqSseMessage);
  // 창 안 쓰기 — 거절(4xx)이면 최신 창을 다시 받는다(쓰던 값 지킴) · 댓글을 보냈으면 3열이 바뀐 뒤 입력을 비운다
  const rqBeforeRequest = (e) => {
    const elt = resEl(e.detail?.elt);
    if (elt?.matches("[data-day-rq-form]")) {
      rqSent = true;
      return;
    }
    if (
      elt?.closest(RQ) &&
      elt.matches("[data-day-rq-withdraw], [data-day-rq-fold]")
    )
      rqKeep = rqSnapshot();
  };
  document.addEventListener("htmx:beforeRequest", rqBeforeRequest);
  const rqWriteRefused = (e) => {
    const elt = resEl(e.detail?.elt);
    const xhr = e.detail?.xhr;
    const dialog = elt?.closest(RQ);
    if (!dialog || !xhr || xhr.status < 400) return;
    rqSent = false;
    rqLoad(dialog.getAttribute("data-day-rq"));
  };
  document.addEventListener("htmx:afterRequest", rqWriteRefused);
  const rqClosed = (e) => {
    const dialog = $el(e.target);
    if (!dialog?.matches(RQ)) return;
    // 닫힘은 늦게 온다 — 그 사이 다른 스레드를 열었으면(rqLoad) 그 고르기를 지킨다
    if (dialog.getAttribute("data-day-rq") !== rqOpenId) return;
    rqOpenId = null;
    rqMode = "message";
    rqPicks = []; // 닫으면 쓰던 글 · 메모 · 칩은 버림(시안 back)
    rqMarkCards();
  };
  document.addEventListener("close", rqClosed, true);
  const rqClick = (e) => {
    const t = $el(e.target);
    if (!t) return;
    const open = t.closest("[data-day-rq-open]");
    if (open) return rqLoad(open.getAttribute("data-day-rq-open"));
    const dialog = t.closest(RQ);
    if (!dialog) return;
    const mode = t.closest("[data-day-rq-mode]");
    if (mode) {
      if (mode.disabled) return;
      const next = mode.getAttribute("data-day-rq-mode");
      if (next === rqMode) return;
      rqMode = next;
      rqSync(dialog);
      return;
    }
    const unpick = t.closest("[data-day-rq-unpick]");
    if (unpick) {
      rqPicks.splice(Number(unpick.getAttribute("data-day-rq-unpick")), 1);
      return rqSync(dialog);
    }
    const hour = t.closest("[data-day-rq-hour]");
    if (hour && rqMode === "change_request") {
      const at = hour.getAttribute("data-day-rq-hour");
      const i = rqPicks.findIndex((p) => p.at === at);
      if (i >= 0) rqPicks.splice(i, 1);
      else
        rqPicks = [
          ...rqPicks,
          { at, label: hour.getAttribute("data-day-rq-chip") || at },
        ].sort((a, b) => (a.at < b.at ? -1 : 1));
      return rqSync(dialog);
    }
    const go = t.closest("[data-day-rq-go]");
    if (go) return rqDay(go.getAttribute("data-day-rq-go"));
  };
  document.addEventListener("click", rqClick);
  const rqHourKey = (e) => {
    if (e.key !== "Enter" && e.key !== " ") return;
    const hour = $el(e.target)?.closest("[data-day-rq-hour][tabindex]");
    if (!hour) return;
    e.preventDefault();
    hour.click();
  };
  document.addEventListener("keydown", rqHourKey);
  // ?request={id}(웹 OS 알림 누르기 — SPEC-005 U-6) = 그 창을 한 번 열고 주소에서 뺀다(새로 고침에 다시 열지 않게)
  const rqOpenOnLoad = () => {
    const root = document.querySelector("[data-day-rq-open-on-load]");
    const id = root?.getAttribute("data-day-rq-open-on-load");
    if (!root || !id) return;
    root.removeAttribute("data-day-rq-open-on-load");
    const url = new URL(window.location.href);
    url.searchParams.delete("request");
    window.history.replaceState(window.history.state, "", url);
    rqLoad(id);
  };
  document.addEventListener("DOMContentLoaded", rqOpenOnLoad);
  document.addEventListener("htmx:load", rqOpenOnLoad);

  // SSE reservation — 보는 날짜 조각 다시 받기. 막히면(끌기 · 팝오버 · 숨은 탭 · 날짜 요청 중) 미뤘다가 풀릴 때 한 번
  const RES_RETRY_MS = 1000;
  // B41 — 표 다시 받기 합치기: 받는 중에 온 신호(여러 번이어도) = 끝난 뒤 한 번만
  let resPollBusy = false;
  let resPollAgain = false;
  function resRefresh() {
    resRefreshRun();
  }
  function resPollDone() {
    if (!resPollBusy) return;
    resPollBusy = false;
    if (resPollAgain) {
      resPollAgain = false;
      resRefresh();
    }
  }
  function resRefreshRun() {
    const poller = document.querySelector("[data-day-res-poll]");
    if (!poller || !window.htmx) return;
    if (resPollBusy) {
      resPollAgain = true;
      return;
    }
    if (
      resDrag ||
      openPop ||
      document.hidden ||
      resGoDate !== null ||
      resNavDate !== null
    ) {
      resPollMissed = true;
      runtime.defer(document, "res-refresh", resRefreshMissed, RES_RETRY_MS);
      return;
    }
    resPollMissed = false;
    // 보낸 뒤 resBeforeRequest 가 막았으면(그 사이 팝오버 등) resPollMissed 가 다시 켜진다 — 1초 뒤 한 번 더 본다
    runtime.defer(document, "res-refresh", resRefreshMissed, RES_RETRY_MS);
    resPollBusy = true;
    runtime.defer(document, "res-poll-free", resPollDone, RES_BUSY_MAX_MS);
    Promise.resolve(
      window.htmx.ajax("GET", poller.getAttribute("data-day-res-poll"), {
        source: poller,
        target: RES_MAIN,
        timeout: RES_POLL_TIMEOUT_MS,
      }),
    ).then(resPollDone, resPollDone);
  }
  function resRefreshMissed() {
    if (resPollMissed) resRefresh();
  }
  document.addEventListener("visibilitychange", resRefreshMissed);

  // 표 위치 → 분 · 열(놓을 자리 · 빈 칸) — 운영 시간 밖(회색 면) · 표 밖이면 null
  // unit = 칸 단위(분) — 0 이면 그 열 그룹 간격(W-a · [+] · 빈 칸 누르기 = 등록 창 「예약 시간」 칸과 같음 · 60분 그룹 = 정각) ·
  // 끌어 놓기(옮기기)는 RES_SLOT_MIN 그대로 · past = 오늘 지난 시간 면(.day-res-past)도 막음(옮기기 놓을 자리 — OQ-R52 ·
  // [+] · 빈 칸 누르기는 지난 시간 면 위도 빈 곳과 같음 — DAY-SPEC-006 개정 ㉑ U-10)
  const resSlotAt = (x, y, unit = 0, past = false) => {
    const col = (document.elementsFromPoint?.(x, y) || [])
      .map((n) => resEl(n)?.closest("[data-day-res-col]"))
      .find(Boolean);
    const sched = col?.closest("[data-day-res-sched]");
    const rows = sched && resRowsOf.get(sched);
    if (!col || !sched || !rows) return null;
    const end = resNum(sched, "data-axis-end");
    const top = y - col.getBoundingClientRect().top;
    // W-1 — y → 누른 줄 띠 안 분(카드와 같은 매핑) · 칸 = unit 이면 행 시작부터 unit 씩(옮기기 · 정각 아닌 오픈 경계 그대로 — Rule 15 ⓙ) ·
    // 그룹 간격이면 그 간격의 배수 시각(00:00 부터 — 등록 창 시간 칸)
    const row = rows.find((r) => top >= r.top && top < r.top + r.h);
    if (!row) return null;
    const line = Math.min(
      row.lines - 1,
      Math.floor((top - row.top) / row.band),
    );
    const min =
      row.s + ((top - row.top - line * row.band) / row.band) * (row.e - row.s);
    const step = unit || resInterval(col);
    const at = unit
      ? row.s + Math.floor((min - row.s) / step) * step
      : Math.floor(min / step) * step;
    if (at >= row.e || (end !== null && at >= end)) return null;
    const gray = [
      ...col.querySelectorAll(
        past ? ".day-res-gray, .day-res-past" : ".day-res-gray",
      ),
    ].some(
      (g) =>
        at >= resNum(g, "data-day-res-start") &&
        at < resNum(g, "data-day-res-end"),
    );
    return gray
      ? null
      : {
          col,
          sched,
          at,
          step,
          line,
          row,
          group: col.getAttribute("data-day-res-col"),
        };
  };
  // 열 간격(분 · interval_minutes — U-10 툴팁 끝 · 등록 길이) · 없으면 30분 칸
  const resInterval = (col) =>
    Math.max(1, resNum(col, "data-day-res-interval") || RES_SLOT_MIN);
  // 그 시간(s ~ e)에 겹친 카드들의 오른쪽 첫 빈 자리(U-10 — 「같은 시작 분」이 아니라 「겹친 카드」로 센다 · 자리는 서버 lane)
  const resFreeLane = (col, s, e, except = null, line = null) => {
    let lane = 0;
    each(col, "[data-day-res-card]", (c) => {
      if (c === except) return;
      if (line !== null && (resNum(c, "data-day-res-line") || 0) !== line)
        return;
      const cs = resNum(c, "data-day-res-start") ?? 0;
      const ce = resNum(c, "data-day-res-end") ?? cs;
      if (cs < e && s < ce)
        lane = Math.max(lane, (resNum(c, "data-day-res-lane") || 0) + 1);
    });
    return lane;
  };
  // 미리보기 카드 자리(DAY-SPEC-006 Rule 15 ⓑ · 개정 ⑰ ② — 서버 값이 없어 화면이 같은 규칙으로 셈) — 시작 행 첫 줄부터 그 시각에
  // 겹치는 카드가 없는 가장 앞 자리(0 ~ 4) · 5 자리가 다 차면 그 행 다음 줄에서 같은 방법. 첫 줄 카드는 행을 넘어 이어지고(ⓖ)
  // 아래 줄 카드는 시작 행 안에만 있다
  const RES_LANES = 5;
  const resGhostSeat = (rows, col, at, until, except) => {
    const row = resRowAt(rows, at);
    const cards = [];
    each(col, "[data-day-res-card]", (c) => {
      if (c === except) return;
      const cs = resNum(c, "data-day-res-start") ?? 0;
      cards.push({
        s: cs,
        e: resNum(c, "data-day-res-end") ?? cs,
        lane: resNum(c, "data-day-res-lane") || 0,
        line: resNum(c, "data-day-res-line") || 0,
        row: resRowAt(rows, cs),
      });
    });
    for (let line = 0; ; line += 1) {
      const used = new Set(
        cards
          .filter(
            (c) =>
              c.line === line &&
              c.s < until &&
              at < c.e &&
              (line === 0 || c.row === row),
          )
          .map((c) => c.lane),
      );
      for (let lane = 0; lane < RES_LANES; lane += 1)
        if (!used.has(lane)) return { lane, line };
    }
  };
  // 미리보기 카드(RB-12 등록 중 · RC-02 놓을 자리) — 자리 · 줄 = resGhostSeat · 그 행 lines · 열 폭을 다시 셈(ⓒ · ⓔ) ·
  // 미리보기가 사라지면 서버 값으로 다시 그림
  let resGhost = null;
  function resGhostOff() {
    const sched = resGhost?.closest?.("[data-day-res-sched]");
    resGhost?.remove();
    resGhost = null;
    if (sched) resGeom(sched);
    if (sched) resNow(sched);
  }
  const resGhostAt = (sched, group, at, from) => {
    resGhostOff();
    const col = sched?.querySelector(
      `[data-day-res-col="${CSS.escape(group)}"]`,
    );
    if (!col || !resRowsOf.get(sched)) return;
    const tpl = document.querySelector("template[data-day-res-ghost]");
    const ghost = from
      ? from.cloneNode(true)
      : tpl instanceof HTMLTemplateElement
        ? tpl.content.firstElementChild.cloneNode(true)
        : document.createElement("div");
    ghost.removeAttribute("data-day-res-card");
    ghost.classList.remove("is-moving", "is-dragging", "is-new", "is-sel");
    ghost.classList.add("day-res-card", "day-res-card--ghost");
    if (!from) {
      // 시안 bookGhost — 이름 = 고른 고객 / 새 고객 이름 / 찾던 글자 / 「새 예약」 · 새 고객이면 초진
      const label = ghost.querySelector("[data-day-res-ghost-name]");
      if (label) label.textContent = ghostInfo.name || "새 예약";
      const isNew = ghost.querySelector("[data-day-res-ghost-new]");
      if (isNew) isNew.hidden = !ghostInfo.isNew;
    }
    ghost.setAttribute("aria-hidden", "true");
    // 길이 = 그 그룹 간격(등록 · 옮기기 — DAY-SPEC-007 U-1) · 높이 규칙 = 카드와 같음(Rule 15 ⓓ · ⓖ) · 자리 · 줄 = Rule 15 ⓑ
    const until = Math.min(1440, at + resInterval(col));
    const seat = resGhostSeat(resRowsOf.get(sched), col, at, until, from);
    ghost.style.transform = "";
    col.append(ghost);
    resGhost = ghost;
    resGeom(sched, { col, at, until, ...seat, el: ghost });
    resNow(sched);
  };
  // 등록 창 미리보기 — 창의 날짜가 보는 날짜이고 시각 · 열이 골라져 있을 때만(바꾸기 모드는 없음)
  let ghostInfo = { name: "", isNew: false };
  // 창 자리(시안 placeFloat) — 세로 가운데 · 가로 가운데, 미리보기 카드를 덮으면 그 오른쪽 + 24(화면 안)
  const resBookPlace = (book) => {
    const box = book?.closest?.(".day-res-bk") || book;
    if (!box?.style) return;
    const w = box.offsetWidth;
    const h = box.offsetHeight;
    let left = (window.innerWidth - w) / 2;
    const ghost = resGhost?.getBoundingClientRect?.();
    if (ghost && resGhost.isConnected)
      left = Math.min(
        window.innerWidth - w - 16,
        Math.max(left, ghost.right + 24),
      );
    box.style.left = `${Math.max(16, left)}px`;
    box.style.top = `${Math.max(16, (window.innerHeight - h) / 2)}px`;
  };
  // 표가 미리보기 칸을 보여 줌(시안 showGhost — 열 머리 왼쪽 · 위에서 1/3)
  const resGhostShow = () => {
    const wrap = resGhost?.closest?.("[data-day-res-scroll]");
    const col = resGhost?.closest?.("[data-day-res-col]");
    if (!wrap || !col) return;
    wrap.scrollTo?.({
      top: Math.max(0, resGhost.offsetTop + 50 - wrap.clientHeight / 3),
      left: Math.max(0, col.offsetLeft - resToken("--day-res-time-w", 52) - 24),
      behavior: "auto",
    });
  };
  const resBookGhost = (book, show = false) => {
    if (!book) return;
    if (book.getAttribute("data-day-res-book") !== "new")
      return resBookPlace(book);
    resBookGhostIn(book);
    if (show) resGhostShow();
    resBookPlace(book);
  };
  const resBookGhostIn = (book) => {
    const newc = book.querySelector("[data-day-res-newc]");
    const isNew = Boolean(newc && !newc.hidden);
    const picked = book.querySelector("[data-day-res-who-card]:not([hidden])");
    const typed = isNew
      ? book.querySelector('[data-day-res-bk-in="name"]')?.value
      : book.querySelector("[data-day-res-who-q]")?.value;
    void typed;
    const pickedCard = picked?.querySelector(".day-res-bkc");
    ghostInfo = {
      name: (
        picked?.querySelector(".day-res-bkc__n small")?.textContent ||
        picked?.querySelector(".day-res-bkc__n b")?.textContent ||
        "새 예약"
      ).trim(),
      isNew:
        isNew ||
        !pickedCard ||
        pickedCard.getAttribute("data-day-res-visit") !== "re",
    };
    const v = (n) =>
      book.querySelector(`[data-day-res-bk-in="${n}"]`)?.value || "";
    const sched = document.querySelector("[data-day-res-sched]");
    const [hh, mm] = v("start").split(":").map(Number);
    if (
      !sched ||
      !v("group_id") ||
      !v("start") ||
      v("date") !== sched.getAttribute("data-date")
    )
      return resGhostOff();
    resGhostAt(sched, v("group_id"), hh * 60 + mm, null);
  };

  // 옮기기 모드(RC-02) — 점선 카드를 끌어 다른 칸에 놓으면 PUT …/schedule(시각 · 열) · 제자리 = 그대로(모드 유지)
  const resMoveMark = (root) => {
    document.body?.classList.toggle("day-res-moving", Boolean(resMoving)); // 시안 body.is-moving — 다른 카드는 손 모양 아님
    each(root, "[data-day-res-card]", (c) =>
      c.classList.toggle(
        "is-moving",
        c.getAttribute("data-day-res-card") === resMoving,
      ),
    );
  };
  const resMoveEnd = () => {
    resMoving = null;
    resMoveMark(document);
  };
  const resCtxSend = (kind, visitId, values = {}) => {
    const form = document.querySelector(`[data-day-res-ctx-form="${kind}"]`);
    if (!form || !window.htmx) return false;
    form.setAttribute("data-day-res-visit", visitId);
    for (const [name, value] of Object.entries(values)) {
      const input = form.querySelector(`input[name="${name}"]`);
      if (input) input.value = value;
    }
    window.htmx.trigger(form, "day:res-ctx");
    return true;
  };
  // 숨은 우클릭 폼 경로의 `_` = 그 방문 id(폼 하나로 모든 카드)
  document.addEventListener("htmx:configRequest", (e) => {
    const elt = e.detail?.elt;
    const id = resEl(elt) && elt.getAttribute("data-day-res-visit");
    if (id && elt.hasAttribute("data-day-res-ctx-form"))
      e.detail.path = e.detail.path.replace(
        "/visits/_/",
        `/visits/${encodeURIComponent(id)}/`,
      );
  });
  const resDragDown = (e) => {
    if (resDrag || e.button !== 0 || !resMoving) return;
    const card = resEl(e.target)?.closest("[data-day-res-card].is-moving");
    const sched = card?.closest("[data-day-res-sched]");
    if (!card || !sched) return;
    e.preventDefault();
    resDrag = {
      card,
      sched,
      id: e.pointerId,
      x: e.clientX,
      y: e.clientY,
      on: false,
      to: null,
    };
  };
  const resDragMove = (e) => {
    const d = resDrag;
    if (!d || e.pointerId !== d.id) return;
    if (!d.on) {
      if (Math.hypot(e.clientX - d.x, e.clientY - d.y) < RES_DRAG_MIN) return;
      d.on = true;
      d.card.classList.add("is-dragging");
      d.card.setPointerCapture?.(d.id);
    }
    e.preventDefault();
    const slot = resSlotAt(e.clientX, e.clientY, RES_SLOT_MIN, true); // 옮기기 = 30분 칸 그대로 · 지난 시간 면 막음
    if (!slot || slot.sched !== d.sched) {
      d.to = null;
      return resGhostOff();
    }
    if (d.to && d.to.group === slot.group && d.to.at === slot.at) return;
    d.to = slot;
    resGhostAt(d.sched, slot.group, slot.at, d.card);
  };
  const resDragUp = (e) => {
    const d = resDrag;
    if (!d || e.pointerId !== d.id) return;
    resDrag = null;
    d.card.classList.remove("is-dragging");
    resGhostOff();
    const col = d.card
      .closest("[data-day-res-col]")
      ?.getAttribute("data-day-res-col");
    const same =
      !d.to ||
      (d.to.group === col && d.to.at === resNum(d.card, "data-day-res-start"));
    if (d.on && e.type === "pointerup" && !same) {
      resCtxSend("move", d.card.getAttribute("data-day-res-card"), {
        start: resHm(d.to.at),
        group_id: d.to.group,
      });
    }
    if (resPollMissed) resRefresh();
  };
  document.addEventListener("pointerdown", resDragDown);
  document.addEventListener("pointermove", resDragMove);
  document.addEventListener("pointerup", resDragUp);
  document.addEventListener("pointercancel", resDragUp);

  // 우클릭 메뉴(RC-01) — 켜짐 줄 = 카드 data-day-res-ctx-on(서버 판정) · 포인터 자리 · 화면 끝이면 안쪽 · 밖 · 스크롤 · Esc = 닫힘
  let resCtxCard = null;
  // 고침 19 B2 — [동행 추가] = 같은 메뉴 상자 안 내용이 바뀜(세 줄 숨김 → 「‹ 동행 추가」 머리 + 그 카드 후보 조각
  // GET …/companions) · 머리 누름 = 세 줄 메뉴로(OQ-D84)
  const resCtxPane = (on) => {
    const menu = document.querySelector("[data-day-res-ctx]");
    if (!menu) return null;
    each(menu, "[data-day-res-ctx-do]", (b) => {
      b.hidden = on;
    });
    for (const sel of ["[data-day-res-ctx-back]", "[data-day-res-ctx-sep]"]) {
      const el = menu.querySelector(sel);
      if (el) el.hidden = !on;
    }
    return menu;
  };
  const resCtxSubOff = () => {
    const sub = document.querySelector("[data-day-res-ctx-sub]");
    if (sub) {
      sub.hidden = true;
      sub.replaceChildren();
    }
    resCtxPane(false);
  };
  const resCtxSubOpen = (row) => {
    const sub = document.querySelector("[data-day-res-ctx-sub]");
    const id = resCtxCard?.getAttribute("data-day-res-card");
    if (!sub || !id || row.disabled || !window.htmx) return;
    resCtxPane(true);
    sub.replaceChildren();
    window.htmx.ajax(
      "GET",
      `/reservations/visits/${encodeURIComponent(id)}/companions`,
      { source: sub, target: sub }, // 기본 바꾸기 = 안을 갈아 끼움
    );
  };
  // 내용이 바뀌어 길어지면 화면 안으로 다시 놓기
  const resCtxSubPlace = (sub) => {
    sub.hidden = false;
    const menu = sub.closest("[data-day-res-ctx]");
    if (!menu) return;
    const over = menu.getBoundingClientRect().bottom - (window.innerHeight - 8);
    if (over > 0) menu.style.top = `${Math.max(8, menu.offsetTop - over)}px`;
  };
  const resCtxClose = () => {
    const menu = document.querySelector("[data-day-res-ctx]");
    if (menu) menu.hidden = true;
    resCtxSubOff();
    resCtxCard = null;
  };
  document.addEventListener("htmx:afterSwap", (e) => {
    const sub = resEl(e.detail?.target);
    if (sub?.matches("[data-day-res-ctx-sub]") && resCtxCard)
      resCtxSubPlace(sub);
  });
  // 저장 뒤 = 메뉴 닫고 표 다시 받기(동행 띠) · 알림은 서버 day:res-saved 그대로
  const resCtxGrpSaved = (e) => {
    const form = resEl(e.detail?.elt);
    if (!form?.matches("[data-day-res-ctx-grp-form]") || !e.detail.successful)
      return;
    resCtxClose();
    resRefresh();
  };
  document.addEventListener("htmx:afterRequest", resCtxGrpSaved);
  document.addEventListener("contextmenu", (e) => {
    const card = resEl(e.target)?.closest("[data-day-res-card]");
    const menu = document.querySelector("[data-day-res-ctx]");
    if (!card || !menu || resDrag) return;
    e.preventDefault();
    closePop(false);
    resCtxSubOff(); // 늘 세 줄 메뉴로 연다
    resCtxCard = card;
    const on = (card.getAttribute("data-day-res-ctx-on") || "").split(" ");
    each(menu, "[data-day-res-ctx-do]", (b) => {
      b.disabled = !on.includes(b.getAttribute("data-day-res-ctx-do"));
    });
    menu.hidden = false;
    const w = menu.offsetWidth;
    const h = menu.offsetHeight;
    menu.style.left = `${Math.min(e.clientX, window.innerWidth - w - 8)}px`;
    menu.style.top = `${Math.min(e.clientY, window.innerHeight - h - 8)}px`;
  });
  document.addEventListener(
    "pointerdown",
    (e) => {
      if (!resEl(e.target)?.closest("[data-day-res-ctx]")) resCtxClose();
    },
    true,
  );
  document.addEventListener(
    "scroll",
    (e) => {
      if (resEl(e.target)?.matches?.("[data-day-res-scroll]")) resCtxClose();
    },
    true,
  );
  document.addEventListener("keydown", (e) => {
    if (e.key !== "Escape") return;
    if (resCtxCard) return resCtxClose();
    if (resMoving) resMoveEnd();
  });

  // 등록 창(U-1) — 필수 검사 · 고객 고르기 · 새 고객 · 날짜 · 시각 · 열 · 저장
  const resBookIn = (book, name) =>
    book.querySelector(`[data-day-res-bk-in="${name}"]`);
  // 고침 10 ⑪ — 빠진 필수 칸 [이름, 깜빡일 칸] · 이름 = 등록 창 칸 이름 그대로(상세 resMissing 방식)
  const resBookMissing = (book) => {
    const v = (n) => (resBookIn(book, n)?.value || "").trim();
    const fld = (n) => resBookIn(book, n)?.closest(".day-res-bk__fld");
    const newc = book.querySelector("[data-day-res-newc]");
    const isNew = newc && !newc.hidden;
    const miss = [];
    if (isNew) {
      if (!v("name")) miss.push(["이름", fld("name")]);
      if (!v("nationality")) miss.push(["국적", fld("nationality")]);
      if (!v("phone") && !v("sns_id"))
        miss.push(["연락처", fld("phone")], ["SNS", fld("sns_id")]);
    } else if (
      book.getAttribute("data-day-res-book") !== "edit" &&
      !v("customer_id")
    )
      miss.push(["고객", book.querySelector("[data-day-res-who-search]")]);
    if (!v("date")) miss.push(["예약일", fld("date")]);
    if (!v("start")) miss.push(["예약 시간", fld("start")]);
    return miss;
  };
  function resBookCheck(book) {
    if (!resEl(book) || !book.matches("[data-day-res-book]")) return;
    const save = book.querySelector("[data-day-res-book-save]");
    if (!save) return;
    const newc = book.querySelector("[data-day-res-newc]");
    const isNew = newc && !newc.hidden;
    save.textContent = isNew
      ? save.getAttribute("data-label-new")
      : save.getAttribute("data-label");
    // 결과 기다림 = 꺼짐(D52) · 빠진 칸 = 회색(aria-disabled) + 툴팁 「{빠진 칸} 남음」 · 누르면 빠진 칸 깜빡임
    save.disabled = book.hasAttribute("data-day-res-wait");
    const miss = resBookMissing(book).map(([k]) => k);
    save.setAttribute("aria-disabled", String(miss.length > 0));
    if (miss.length) save.title = `${miss.join(" · ")} 남음`;
    else save.removeAttribute("title");
  }
  // 국가번호를 고르면 국적이 비었을 때만 같은 나라로(번호 하나에 나라가 여럿이면 짝이 없어 안 채움)
  const resBookDialNation = (book) => {
    const box = book.querySelector("[data-day-res-dial-nation]");
    const nat = resBookIn(book, "nationality");
    if (!box || !nat || nat.value) return;
    let map;
    try {
      map = JSON.parse(box.getAttribute("data-day-res-dial-nation") || "{}");
    } catch {
      return;
    }
    const code = map[resBookIn(book, "dial")?.value || ""];
    const opt =
      code &&
      nat
        .closest("[data-day-combo]")
        ?.querySelector(`[role=option][data-value="${CSS.escape(code)}"]`);
    if (!opt) return;
    pickOption(opt);
  };
  const resWhoMode = (book, mode, text = "") => {
    const search = book.querySelector("[data-day-res-who-search]");
    const card = book.querySelector("[data-day-res-who-card]");
    const newc = book.querySelector("[data-day-res-newc]");
    const badge = book.querySelector("[data-day-res-bk-new-badge]");
    const undo = book.querySelector("[data-day-res-who-undo]");
    if (search) search.hidden = mode !== "search";
    if (card) card.hidden = mode !== "card";
    if (newc) {
      newc.hidden = mode !== "new";
      newc.disabled = mode !== "new";
    }
    if (badge) badge.hidden = mode !== "new";
    if (undo) undo.hidden = !(mode !== "card" && book.dataset.dayResPrev);
    if (mode === "new") {
      const name = resBookIn(book, "name");
      if (name) {
        name.value = text;
        resBookIn(book, "phone")?.focus();
      }
    }
    if (mode === "search") {
      const q = book.querySelector("[data-day-res-who-q]");
      if (q) {
        q.value = "";
        q.focus();
      }
      const list = book.querySelector("[data-day-res-who-list]");
      if (list) list.replaceChildren();
    }
    resBookCheck(book);
    resBookGhost(book);
  };
  const resPickCustomer = (book, opt) => {
    const id = resBookIn(book, "customer_id");
    const card = book.querySelector("[data-day-res-who-card]");
    const tpl = opt.querySelector("template[data-day-res-who-tpl]");
    if (!id || !card || !(tpl instanceof HTMLTemplateElement)) return;
    id.value = opt.getAttribute("data-day-res-who-pick") || "";
    card.replaceChildren(tpl.content.cloneNode(true));
    delete book.dataset.dayResPrev;
    resWhoMode(book, "card");
  };
  // 콤보 글자를 빈 값(자리 글)으로
  const resComboClear = (input) => {
    const label = input
      .closest("[data-day-combo]")
      ?.querySelector("[data-day-combo-value]");
    if (label) {
      label.textContent = label.getAttribute("data-placeholder") || "";
      label.classList.add("is-placeholder");
    }
  };
  // 예약 시간 · 귀가희망시각(고침 19 R3 — 같은 옵션) = 고른 열의 간격 칸만 · 열을 바꾸면 그 열 목록으로(고른 시각이 없으면 비움)
  const resBookSlots = (book) => {
    const group = resBookIn(book, "group_id")?.value || "";
    const start = resBookIn(book, "start");
    const slot = resBookIn(book, "slot");
    const leave = resBookIn(book, "discharge_at");
    let keep = false;
    let keepLeave = false;
    each(book, "[data-day-res-slot-group]", (o) => {
      const mine = o.getAttribute("data-day-res-slot-group") === group;
      o.hidden = !mine;
      const isLeave =
        leave &&
        o.closest("[data-day-combo]") === leave.closest("[data-day-combo]");
      const value = o.getAttribute("data-value");
      const on = isLeave
        ? mine && !!leave.value && value === leave.value
        : mine && value === `${group}|${start?.value || ""}`;
      o.setAttribute("aria-selected", String(on));
      if (on && isLeave) keepLeave = true;
      else if (on) keep = true;
    });
    if (!keep && start && slot) {
      start.value = "";
      slot.value = "";
      resComboClear(slot);
    }
    if (!keepLeave && leave) {
      leave.value = "";
      resComboClear(leave);
    }
  };
  // RB-11 [이 고객으로 예약] — 토큰을 실어 다시 보냄 · 통역 칸은 손대지 않음(통역 = 방문 칸 · 처음 값 「통역 불필요」 —
  // 고침 19 보충 2 E5 · 고침 1 F2 되돌림)
  const resDupPick = (book, dup) => {
    const token = resBookIn(book, "duplicate_token");
    const form = book.querySelector("[data-day-res-book-form]");
    if (!token || !form) return;
    token.value = dup.getAttribute("data-day-res-dup-pick") || "";
    book.querySelector("[data-day-res-dup-slot]")?.replaceChildren();
    form.requestSubmit();
  };
  document.addEventListener("change", (e) => {
    const input = e.target;
    const book = resEl(input)?.closest("[data-day-res-book]") || null;
    if (!book) return;
    const name = input.getAttribute("data-day-res-bk-in");
    if (name === "slot") {
      const [group, start] = (input.value || "|").split("|");
      const g = resBookIn(book, "group_id");
      const s = resBookIn(book, "start");
      if (s) s.value = start || "";
      if (g && group && g.value !== group) g.value = group;
    }
    if (name === "group_id") resBookSlots(book);
    if (name === "dial") resBookDialNation(book);
    resBookCheck(book);
    resBookGhost(book, ["slot", "group_id", "date"].includes(name));
  });
  const resBookInput = (e) => {
    const book = resEl(e.target)?.closest("[data-day-res-book]");
    if (!book) return;
    resBookCheck(book);
    resBookGhost(book); // 미리보기 카드 이름도 같이(시안)
  };
  document.addEventListener("input", resBookInput);
  // 저장 — 창은 그대로(잠김) · 결과는 SSE(검수 W-N6). 같은 고객 창의 [이 고객으로 예약] = 토큰을 실어 다시 보냄
  document.addEventListener("submit", (e) => {
    const form = e.target;
    const book = resEl(form)?.closest("[data-day-res-book]") || null;
    if (book && form.matches("[data-day-res-book-form]")) {
      const save = book.querySelector("[data-day-res-book-save]");
      if (save?.disabled || save?.getAttribute("aria-disabled") === "true")
        e.preventDefault();
    }
  });
  document.addEventListener("htmx:confirm", (e) => {
    const form = resEl(e.target);
    if (!form?.matches?.("[data-day-res-book-form]")) return;
    const save = form.querySelector("[data-day-res-book-save]");
    if (save?.getAttribute("aria-disabled") === "true") e.preventDefault();
  });
  document.addEventListener(
    "click",
    (e) => {
      const save = resEl(e.target)?.closest("[data-day-res-book-save]");
      if (!save || save.getAttribute("aria-disabled") !== "true") return;
      e.preventDefault();
      e.stopPropagation();
      const book = save.closest("[data-day-res-book]");
      for (const [, el] of book ? resBookMissing(book) : []) {
        if (!el) continue;
        el.classList.add("is-flash");
        runtime.defer(
          el,
          "res-flash-field",
          () => el.classList.remove("is-flash"),
          RES_FLASH_FIELD_MS,
        );
      }
    },
    true,
  );
  const resBookCal = (book, value) => {
    const date = resBookIn(book, "date");
    const label = book.querySelector("[data-day-res-bk-date-label]");
    if (!date || !label) return;
    date.value = value;
    label.firstChild &&
      (label.firstChild.textContent = value.replaceAll("-", "."));
    label.classList.remove("is-empty");
    const box = book.querySelector("[data-day-res-cal]");
    if (box) {
      box.setAttribute("data-date", value);
      resCalRender(box);
    }
    closePop(true);
    // 예약일을 바꾸면 보는 날짜도 따라간다(시안 · 미리보기 카드가 그 날짜 표에)
    if (resCurrentDate() !== value) resPick(value);
    resBookCheck(book);
    resBookGhost(book, true);
  };
  // 빈 칸 누르기(D4) — 그 열 · 그 시각 · 그 날짜로 등록 창 · 지난 날 · 운영 시간 밖 · 권한 없으면 안 열림(서버 data-day-res-bookable)
  const resSlotClick = (e) => {
    const t = resEl(e.target);
    if (!t || t.closest("[data-day-res-card], .day-res-band") || resMoving)
      return false;
    const sched = t.closest("[data-day-res-sched][data-day-res-bookable]");
    if (!sched || !t.closest("[data-day-res-col]")) return false;
    const slot = resSlotAt(e.clientX, e.clientY);
    if (!slot) return false;
    const q = new URLSearchParams({
      date: sched.getAttribute("data-date") || "",
      group_id: slot.group || "",
      start: resHm(slot.at),
    });
    resOpenBook(`/reservations/book?${q}`);
    return true;
  };
  // 모달 · 창 · 우클릭 누르기
  document.addEventListener("click", (e) => {
    const t = resEl(e.target);
    if (!t) return;
    if (t.closest("[data-day-res-ctx-sub-close]")) return resCtxClose();
    if (t.closest("[data-day-res-ctx-back]")) return resCtxSubOff(); // 「‹ 동행 추가」 = 세 줄 메뉴로(OQ-D84)
    const ctx = t.closest("[data-day-res-ctx-do]");
    if (ctx?.getAttribute("data-day-res-ctx-do") === "companion")
      return resCtxSubOpen(ctx); // 같은 상자 안 동행 목록(고침 19 B2)
    if (ctx) {
      const card = resCtxCard;
      resCtxClose();
      if (!card || ctx.disabled) return;
      const id = card.getAttribute("data-day-res-card");
      const kind = ctx.getAttribute("data-day-res-ctx-do");
      if (kind === "move") {
        resMoving = id;
        resMoveMark(document);
        return resToast("옮길 칸으로 끌어다 놓으세요");
      }
      if (kind === "cancel") {
        const dialog = document.getElementById("reservation-ctx-cancel");
        if (!(dialog instanceof HTMLDialogElement)) return;
        const name = dialog.querySelector("[data-day-res-ctx-name]");
        const time = dialog.querySelector("[data-day-res-ctx-time]");
        if (name)
          name.textContent =
            card.querySelector(".day-res-card__name")?.textContent || "";
        if (time)
          time.textContent = resHm(resNum(card, "data-day-res-start") || 0);
        dialog.setAttribute("data-day-res-visit", id);
        return dialog.showModal();
      }
      return;
    }
    const ok = t.closest("[data-day-res-ctx-cancel-ok]");
    if (ok) {
      const id = ok.closest("dialog")?.getAttribute("data-day-res-visit");
      return id && resCtxSend("cancel", id);
    }
    const card = t.closest("[data-day-res-card]");
    if (card && !card.classList.contains("day-res-card--ghost")) {
      if (resMoving) return; // 옮기기 모드 — 누르기는 끌기 몫
      return resOpenDetail(card.getAttribute("data-day-res-card"));
    }
    if (resMoving && !t.closest("[data-day-res-ctx]")) resMoveEnd(); // 다른 곳 누르기 = 모드 끝
    const open = t.closest("[data-day-res-open]");
    if (open) return resOpenDetail(open.getAttribute("data-day-res-open"));
    if (t.closest("[data-day-res-chart]")) return resToast("준비중입니다"); // D46 고객 차트 = 다음 스펙
    const bookOpen = t.closest("[data-day-res-book-open]");
    if (bookOpen && !bookOpen.disabled)
      return resOpenBook(bookOpen.getAttribute("data-day-res-book-open"));
    if (t.closest("[data-day-res-book-close]")) return resBookClose();
    // 이전 방문 기록 — 카드 하나씩 펼침 · 칸 접기(유지)
    const pvc = t.closest("[data-day-res-pvc-toggle]");
    if (pvc) {
      const item = pvc.closest("[data-day-res-pvc]");
      each(item?.parentElement || document, "[data-day-res-pvc]", (c) => {
        const on = c === item && !c.classList.contains("is-open");
        c.classList.toggle("is-open", on);
        c.querySelector("[data-day-res-pvc-toggle]")?.setAttribute(
          "aria-expanded",
          String(on),
        );
      });
      return;
    }
    const pvt = t.closest("[data-day-res-pv-toggle]");
    if (pvt) {
      resPvHide = !resPvHide;
      return resPvApply(pvt.closest("dialog"));
    }
    // 동행 — [수정] · 「+ 동행 추가」 = 체크 목록 · [취소] = 목록만 닫음
    const grpEdit = t.closest("[data-day-res-grp-edit]");
    if (grpEdit) return resGrpEdit(grpEdit.closest("[data-day-res-grp]"), true);
    const grpCancel = t.closest("[data-day-res-grp-cancel]");
    if (grpCancel)
      return resGrpEdit(grpCancel.closest("[data-day-res-grp]"), false);
    // 등록 창 고객
    const book = t.closest("[data-day-res-book]");
    if (book) {
      const pick = t.closest("[data-day-res-who-pick]");
      if (pick) return resPickCustomer(book, pick);
      const newc = t.closest("[data-day-res-who-new]");
      if (newc)
        return resWhoMode(
          book,
          "new",
          newc.getAttribute("data-day-res-who-new") || "",
        );
      if (t.closest("[data-day-res-who-recent]")) {
        const q = book.querySelector("[data-day-res-who-q]");
        if (q && window.htmx) {
          q.value = "";
          window.htmx.trigger(q, "day:res-who");
        }
        return;
      }
      if (t.closest("[data-day-res-who-change]")) {
        book.dataset.dayResPrev = resBookIn(book, "customer_id")?.value || "";
        const id = resBookIn(book, "customer_id");
        if (id) id.value = "";
        return resWhoMode(book, "search");
      }
      if (t.closest("[data-day-res-who-undo]")) {
        const id = resBookIn(book, "customer_id");
        if (id) id.value = book.dataset.dayResPrev || "";
        delete book.dataset.dayResPrev;
        return resWhoMode(book, "card");
      }
      if (t.closest("[data-day-res-newc-clear]"))
        return resWhoMode(book, "search");
      const day = t.closest("[data-day-res-book-date]");
      if (day && !day.disabled)
        return resBookCal(book, day.getAttribute("data-day-res-book-date"));
      if (t.closest("[data-day-res-dup-close]")) {
        book.querySelector("[data-day-res-dup-slot]")?.replaceChildren();
        return resLock(book, false);
      }
      const dup = t.closest("[data-day-res-dup-pick]");
      if (dup) return resDupPick(book, dup);
      return;
    }
    resSlotClick(e);
  });
  // 동행 체크 목록 — 다른 묶음 사람을 체크하면 그 묶음 전체가 같이(하나씩 끌 수 있음 — 시안 grp-pick)
  const resGrpEdit = (box, on) => {
    if (!box) return;
    const view = box.querySelector("[data-day-res-grp-view]");
    const form = box.querySelector("[data-day-res-grp-form]");
    if (!form) return;
    if (!on) form.reset();
    form.hidden = !on;
    if (view) view.hidden = on;
  };
  document.addEventListener("change", (e) => {
    const cb = e.target;
    if (!resEl(cb) || !cb.matches("[data-day-res-mate-group]")) return;
    const group = cb.getAttribute("data-day-res-mate-group");
    if (!group || !cb.checked) return;
    each(cb.form || document, "[data-day-res-mate-group]", (o) => {
      if (o.getAttribute("data-day-res-mate-group") === group) o.checked = true;
    });
  });
  const resPvApply = (dialog) => {
    if (!dialog?.classList.contains("has-pv")) return;
    dialog.classList.toggle("is-pvhide", resPvHide);
    const b = dialog.querySelector("[data-day-res-pv-toggle]");
    if (!b) return;
    b.setAttribute("aria-expanded", String(!resPvHide));
    b.setAttribute(
      "aria-label",
      resPvHide ? "이전 방문 기록 펼치기" : "이전 방문 기록 접기",
    );
    if (resPvHide) b.setAttribute("data-tip", "이전 방문 기록");
    else b.removeAttribute("data-tip");
  };
  // 모달 · 창이 들어올 때 — 접은 상태 · 우클릭 동행 추가 · 기다리는 쓰기 잠금 · 필수 검사
  const resDetailInit = (root) => {
    if (root.matches?.("[data-day-res-who-list]"))
      root.querySelector(".day-res-who__opt")?.classList.add("is-hi"); // 시안 hi = 0
    // 표를 다시 받으면 열린 등록 창의 미리보기 카드를 새 표에 다시 놓는다
    const openBook = document.querySelector(
      "#reservation-float [data-day-res-book]",
    );
    if (openBook && root.querySelector?.("[data-day-res-sched]"))
      resBookGhost(openBook);
    if (root.querySelector?.("[data-day-res-detail], [data-day-res-sched]"))
      runtime.defer(document, "res-sel", resSelMark, 0); // 모달이 열린 뒤(medikit showModal)
    each(root, "[data-day-res-detail]", (dialog) => {
      resPvApply(dialog);
      if (dialog.hasAttribute("data-day-res-wait")) resLock(dialog, true);
      resAssignCheck(dialog);
      resRestore(dialog);
    });
    each(root, "[data-day-res-book]", (book) => {
      resBookCheck(book);
      resBookGhost(book, true);
      if (
        book.getAttribute("data-day-res-book") === "new" &&
        !resBookIn(book, "customer_id")?.value
      )
        runtime.defer(
          book,
          "res-book-focus",
          () => book.querySelector("[data-day-res-who-q]")?.focus(),
          30,
        );
    });
    // 새 예약 확인 뒤 — 그 카드로 스크롤 + 반짝임(RB-13 · 시안 1.6초)
    if (resFlash) {
      const card = root.querySelector?.(
        `[data-day-res-card="${CSS.escape(resFlash)}"]`,
      );
      if (card) {
        resFlash = null;
        card.classList.add("is-new");
        card.scrollIntoView({
          block: "center",
          inline: "center",
          behavior: runtime.reducedMotion() ? "auto" : "smooth",
        });
        runtime.defer(
          card,
          "res-flash",
          () => card.classList.remove("is-new"),
          RES_FLASH_MS,
        );
      }
    }
    if (resMoving) resMoveMark(root);
  };
  // 고객 찾기 목록 — 처음엔 닫힘 · 글자를 쓰거나 돋보기(최근 고객)를 누를 때만 열림 · 바깥 누르면 닫힘(시안 openBook open:false · L2812 · B6)
  document.addEventListener("mousedown", (e) => {
    const t = resEl(e.target);
    each(document, "[data-day-res-who-search]", (box) => {
      if (t && box.contains(t)) return;
      box.querySelector("[data-day-res-who-list]")?.replaceChildren();
      box
        .querySelector("[data-day-res-who-q]")
        ?.setAttribute("aria-expanded", "false");
    });
  });

  // ── 시안 v9 대조 보강(1판 고침 2) ─────────────────────────────────────────
  // 빈 칸 [+](시안 .slot-hint · .col.has-hint) — 등록할 수 있는 표(data-day-res-bookable)의 열 빈 곳에 올리면 그 칸 카드 다음 자리에
  // 점선 칸 + [+] · 누르면 등록 창(resSlotClick). 카드 · 회색 면 · 표 밖 · 옮기기 모드면 없음
  let resHint = null;
  const resHintOff = () => {
    if (resHint && tipOwner === resHint) hideTip();
    resHint?.parentElement?.classList.remove("has-hint");
    resHint?.remove();
    resHint = null;
  };
  const resHintMove = (e) => {
    const t = resEl(e.target);
    const col =
      t && !t.closest("[data-day-res-card], .day-res-band, .day-res-gray")
        ? t.closest("[data-day-res-col]")
        : null;
    const sched = col?.closest("[data-day-res-sched][data-day-res-bookable]");
    const slot =
      sched && !resMoving && !resDrag ? resSlotAt(e.clientX, e.clientY) : null;
    if (!slot || slot.col !== col) return resHintOff();
    const tpl = document.querySelector("template[data-day-res-hint]");
    if (!(tpl instanceof HTMLTemplateElement)) return resHintOff();
    if (!resHint || resHint.parentElement !== col) {
      resHintOff();
      resHint = tpl.content.firstElementChild.cloneNode(true);
      col.append(resHint);
    }
    col.classList.add("has-hint");
    const cardW = resToken("--day-res-card-w", 140);
    const gap = resToken("--day-res-card-gap", 4);
    const padL = resToken("--day-res-col-pad", 10);
    const cardTop = resToken("--day-res-card-top", 2);
    // U-10 — 그 30분 칸 줄 · 자리 = 그 칸 시간에 겹친 카드들의 오른쪽 첫 빈 자리 · 폭 = 남은 폭과 카드 폭 중 작은 것(오른쪽 여백 70)
    // W-1 · W-a — 누른 줄 띠(slot.line) 안 그 칸(그룹 간격 · 행 안으로 자름) · 자리 셈도 그 줄 카드로
    const lane = resFreeLane(
      col,
      slot.at,
      slot.at + slot.step,
      null,
      slot.line,
    );
    const left = padL + lane * (cardW + gap);
    const top = resAt(slot.row, slot.line, Math.max(slot.row.s, slot.at));
    const bottom = resAt(
      slot.row,
      slot.line,
      Math.min(slot.row.e, slot.at + slot.step),
    );
    resHint.style.top = `${top + cardTop}px`;
    resHint.style.left = `${left}px`;
    resHint.style.height = `${Math.max(0, bottom - top - 2 * cardTop)}px`;
    resHint.style.width = `${Math.max(0, Math.min(cardW, col.clientWidth - left - gap))}px`;
    // 툴팁 「{그룹} | {시작} ~ {끝}」(끝 = 시작 + 그룹 간격 · 24:00 자름) — 카드 상태 툴팁과 같은 장치(data-tip · 0.3초)
    const tipText = `${col.getAttribute("data-day-res-col-title") || ""} | ${resHm(slot.at)} ~ ${resHm(Math.min(1440, slot.at + resInterval(col)))}`;
    if (tipOwner !== resHint || resHint.getAttribute("data-tip") !== tipText) {
      resHint.setAttribute("data-tip", tipText);
      resHint.setAttribute("data-tip-delay", "300");
      showTip(resHint);
    }
  };
  document.addEventListener("mousemove", resHintMove);
  // 2루프 L3(R47 뒤집음) — 오른쪽 「원내 현황」 카드 누르기 = 예약 표 그 방문 카드로: 표가 오늘이 아니면 오늘로 바꾼 뒤 ·
  // 가로 · 세로 가운데로 스크롤 + 잠깐 강조(선택 테두리 is-sel — 옮기기 점선 아님) · 상세는 안 엶 · 필터로 흐린 카드면 안 움직임(글자 없음)
  let resFocus = null;
  const resFocusCard = (id) => {
    const card = document.querySelector(
      `[data-day-res-sched] [data-day-res-card="${CSS.escape(id)}"]`,
    );
    const sched = card?.closest("[data-day-res-sched]");
    if (!card || !sched) return;
    if (
      sched.classList.contains("is-filter") &&
      !card.classList.contains("is-match")
    )
      return;
    card.classList.add("is-sel");
    card.scrollIntoView({
      block: "center",
      inline: "center",
      behavior: runtime.reducedMotion() ? "auto" : "smooth",
    });
    runtime.defer(card, "res-focus", resSelMark, RES_FLASH_MS); // 강조 끝 = 열린 상세 기준 테두리로 되돌림
  };
  document.addEventListener("click", (e) => {
    const box = resEl(e.target)?.closest("[data-day-res-in-card]");
    const id = box?.getAttribute("data-day-res-in-card");
    if (!id) return;
    const today = resTodayDate();
    if (!today || resShownDate() === today) return resFocusCard(id);
    resFocus = id; // 원내 현황 = 오늘 — 오늘 표가 들어오면 그 카드로(resInit)
    resPick(today);
  });
  // 열린 상세의 카드 = 테두리(시안 .rcard.is-sel) · 그 묶음 = 진한 테두리(시안 .rgrp.is-on)
  const resSelMark = () => {
    const open = document.querySelector(
      "#modal-root dialog[open][data-day-res-detail]",
    );
    const id = open?.getAttribute("data-day-res-detail") || "";
    let group = "";
    each(document, "[data-day-res-card]", (c) => {
      const on = Boolean(id) && c.getAttribute("data-day-res-card") === id;
      c.classList.toggle("is-sel", on);
      if (on) group = c.getAttribute("data-day-res-group") || "";
    });
    each(document, "[data-day-res-band]", (b) =>
      b.classList.toggle(
        "is-on",
        Boolean(group) && b.getAttribute("data-day-res-band") === group,
      ),
    );
  };
  document.addEventListener(
    "close",
    (e) => {
      if (resEl(e.target)?.matches?.("[data-day-res-detail]"))
        runtime.defer(document, "res-sel", resSelMark, 0);
    },
    true,
  );
  // 고객 찾기 목록 — ↑↓ 고르기 · Enter 확정 · Esc 목록만 닫기(시안 bk-q 키보드)
  const resWhoKey = (e) => {
    const q = resEl(e.target)?.closest?.("[data-day-res-who-q]");
    const list = q
      ?.closest("[data-day-res-who-search]")
      ?.querySelector("[data-day-res-who-list]");
    if (!q || !list) return;
    const opts = [...list.querySelectorAll(".day-res-who__opt")];
    if (!opts.length) return;
    const at = Math.max(
      0,
      opts.findIndex((o) => o.classList.contains("is-hi")),
    );
    if (e.key === "ArrowDown" || e.key === "ArrowUp") {
      e.preventDefault();
      const next =
        (at + (e.key === "ArrowDown" ? 1 : opts.length - 1)) % opts.length;
      opts.forEach((o, i) => o.classList.toggle("is-hi", i === next));
      opts[next].scrollIntoView?.({ block: "nearest" });
    } else if (e.key === "Enter") {
      e.preventDefault();
      opts[at].click();
    } else if (e.key === "Escape") {
      e.stopPropagation();
      list.replaceChildren();
    }
  };
  document.addEventListener("keydown", resWhoKey, true);

  // ── 예약 상세 2 ~ 4판(U-5 · U-7 · U-9 · U-10) ─────────────────────────────
  // 「시술만 진행」 = 제목 · 몸 · 아래 버튼 · 「오늘」 ✓ 를 바꾼다(화면에만 담음 · 닫으면 버림 — U-2) ·
  // [상담 대기] / [시술 대기] 빠진 칸 = 회색 · 누르면 빠진 칸 깜빡임 + 알림(시안 recvMissOf · D21 · D50)
  const RES_FLASH_FIELD_MS = 1200;
  const resDetailOf = (el) => resEl(el)?.closest?.("[data-day-res-detail]");
  // 칸 값 — 관리실(시술 현황 방 고르기 부품)은 고른 라디오 · 그 밖은 숨은 값 · 글 칸
  const resIn = (dialog, scope, name) => {
    const sel = `[data-day-res-val="${scope}"][name="${CSS.escape(name)}"]`;
    return (
      dialog.querySelector(`input[type=radio]${sel}:checked`) ||
      dialog.querySelector(`:not([type=radio])${sel}`)
    );
  };
  // 바닥 줄 고르기(B37) — 고르면 버튼 글자 = 「{머리} · {이름}」 · 목록 닫기(고른 줄 = :checked 바탕 — 고침 7 F10 room_picker 꼴)
  const resRoomLabel = (radio) => {
    const box = radio.closest("[data-day-res-pk]");
    const label = box?.querySelector("[data-day-res-pk-label]");
    if (!label) return;
    const name = (
      radio
        .closest("label")
        ?.querySelector(".day-res-dt__pk-n, [data-day-res-pk-name]")
        ?.textContent || ""
    ).trim();
    label.textContent = `${label.getAttribute("data-head") || ""} · ${name}`;
  };
  const resOnlyOn = (dialog) =>
    dialog
      .querySelector("[data-day-res-only-on]")
      ?.getAttribute("data-day-res-only-on") === "true";
  const resMissing = (dialog) => {
    const proc = resOnlyOn(dialog);
    const miss = [];
    const id = dialog.querySelector("[data-day-res-id]");
    // 외국인 = 체크 칸 없음 · 여권 스캔 저장이 남긴 확인이면 「O」([data-day-res-id-ok] · 고침 6 U1)
    const idOk = id
      ? id.checked
      : !!dialog.querySelector("[data-day-res-id-ok]");
    if (!idOk) miss.push(["신분확인", ".day-res-dt__kv.is-id"]);
    if (proc) {
      if (!dialog.querySelector("[data-day-res-today]:checked"))
        miss.push(["시술권", ".day-res-dt__ptbl"]);
    } else if (!resIn(dialog, "consult", "counselor_id")?.value)
      miss.push(["상담사", '[data-day-res-fs="counselor"]']);
    if (!resIn(dialog, "pick", "room_id")?.value)
      miss.push(["관리실", '[data-day-res-fs="room"]']);
    return miss;
  };
  const resAssignCheck = (dialog) => {
    if (!dialog) return;
    const miss = resMissing(dialog).map(([k]) => k);
    each(dialog, "[data-day-res-assign]", (b) => {
      b.setAttribute("aria-disabled", String(miss.length > 0));
      if (miss.length) b.title = `${miss.join(" · ")} 남음`;
      else b.removeAttribute("title");
    });
  };
  // 고침 10 ⑭ — 「오늘」 ✓ 먼저 → 하나라도 있으면 표 바로 아래 [시술만 진행] · 켜면 오더 메모 · ✓ 를 다 풀면 숨고 꺼짐
  // (⑯ 「오늘」 ✓ 줄의 회차 = 이번 회차 숫자 {쓴 + 1} 파랑)
  const resOrderShow = (dialog) => {
    const any = !!dialog.querySelector("[data-day-res-today]:checked");
    const box = dialog.querySelector("[data-day-res-order-new]");
    if (box) box.hidden = !(any && resOnlyOn(dialog));
    each(dialog, "[data-day-res-today]", (c) => {
      const em = c.closest("tr")?.querySelector("[data-day-res-round]");
      const n = em?.querySelector("[data-day-res-round-n]");
      if (!n) return;
      const used = resNum(em, "data-day-res-round") ?? 0;
      n.textContent = String(c.checked ? used + 1 : used);
      n.classList.toggle("is-today", c.checked);
    });
  };
  const resOnlyBox = (dialog) => {
    const box = dialog.querySelector("[data-day-res-only-box]");
    if (!box) return;
    const any = !!dialog.querySelector("[data-day-res-today]:checked");
    box.hidden = !any;
    if (!any && resOnlyOn(dialog)) resOnlySet(dialog, false);
  };
  const resOnlySet = (dialog, on) => {
    const bar = dialog?.querySelector("[data-day-res-only-on]");
    if (!bar) return;
    bar.setAttribute("data-day-res-only-on", String(on));
    const who = dialog.querySelector("[data-day-res-who-pick]");
    if (who) who.hidden = on; // 시술만 진행 = [상담사] 빠짐
    each(dialog, "[data-day-res-assign]", (b) => {
      b.hidden = (b.getAttribute("data-day-res-assign") === "proc") !== on;
    });
    const cb = dialog.querySelector("[data-day-res-only]");
    if (cb) cb.checked = on;
    resOrderShow(dialog);
    resAssignCheck(dialog);
  };
  document.addEventListener("change", (e) => {
    const t = resEl(e.target);
    const dialog = resDetailOf(t);
    if (!t || !dialog) return;
    if (t.matches("[data-day-res-only]")) {
      if (t.checked && t.hasAttribute("data-day-res-only-new")) {
        t.checked = false; // 초진 = 한 번 묻기(RP-05)
        const ask = document.getElementById("reservation-only-new");
        if (ask && typeof ask.showModal === "function") ask.showModal();
        return;
      }
      return resOnlySet(dialog, t.checked);
    }
    if (t.matches("[data-day-res-pk] input[type=radio]")) {
      resRoomLabel(t);
      closePop(true);
    }
    if (t.matches("[data-day-res-today]")) {
      resOnlyBox(dialog);
      resOrderShow(dialog);
    }
    if (
      t.matches("[data-day-res-val], [data-day-res-today], [data-day-res-id]")
    )
      resAssignCheck(dialog);
  });
  document.addEventListener(
    "click",
    (e) => {
      const t = resEl(e.target);
      if (!t) return;
      if (t.closest("[data-day-res-only-ok]"))
        return resOnlySet(
          document.querySelector("#modal-root [data-day-res-detail]"),
          true,
        );
      const assign = t.closest("[data-day-res-assign]");
      if (assign && assign.getAttribute("aria-disabled") === "true") {
        e.preventDefault();
        e.stopPropagation();
        const dialog = resDetailOf(assign);
        const miss = dialog ? resMissing(dialog) : [];
        miss.forEach(([, sel]) => {
          const el = dialog.querySelector(sel);
          if (!el) return;
          el.classList.add("is-flash");
          runtime.defer(
            el,
            "res-flash-field",
            () => el.classList.remove("is-flash"),
            RES_FLASH_FIELD_MS,
          );
        });
        dialog
          ?.querySelector(
            miss.find(([k]) => k !== "신분확인")?.[1] || ".day-res-dt__kv",
          )
          ?.scrollIntoView?.({ behavior: "smooth", block: "nearest" });
        return resToast(`${miss.map(([k]) => k).join(" · ")} 먼저 해 주세요`);
      }
      const edit = t.closest("[data-day-res-order-edit]");
      const cancel = t.closest("[data-day-res-order-cancel]");
      const box = (edit || cancel)?.closest("[data-day-res-order]");
      if (box) {
        const form = box.querySelector("[data-day-res-order-form]");
        const view = box.querySelector("[data-day-res-order-view]");
        if (form) form.hidden = Boolean(cancel);
        if (view) view.hidden = Boolean(edit);
        if (edit) edit.hidden = true;
        if (cancel) {
          const btn = box.querySelector("[data-day-res-order-edit]");
          if (btn) btn.hidden = false;
          const ta = form?.querySelector("textarea");
          if (ta) ta.value = ta.defaultValue;
        } else form?.querySelector("textarea")?.focus();
      }
    },
    true,
  );
  // B20 — 바로 KOS 로 가는 칸(상담사 · 관리실 · hx-put)이 거절되면(4xx · 5xx) 모달을 서버 값으로 다시 받는다 ·
  // 오류 글자는 공용 처리(X-Day-Error 토스트 · 403 토스트)
  // X-Day-Error 응답은 공용 처리가 isError 를 끄므로 htmx:afterOnLoad 에서 상태 숫자로 본다
  document.addEventListener("htmx:afterOnLoad", (e) => {
    const elt = e.detail?.elt;
    if (
      (e.detail?.xhr?.status || 0) < 400 ||
      !elt ||
      typeof elt.matches !== "function" ||
      !elt.matches("input[data-day-res-val][hx-put]")
    )
      return;
    const dialog = resDetailOf(elt);
    if (dialog) resRefreshDetail(dialog);
  });
  // RP-01 귀가 사유 — 비면 [귀가] 꺼짐(시안 home-ok)
  document.addEventListener("input", (e) => {
    const t = resEl(e.target);
    if (!t?.matches("[data-day-res-why]")) return;
    const ok = t.closest("form")?.querySelector("[data-day-res-home-ok]");
    if (ok) ok.disabled = !t.value.trim();
  });
  // Esc — 같은 고객 창 → 닫기 · 그 밖(팝오버 · 목록이 닫혀 있으면) 등록 창 닫기(시안 — 입력 중 Esc = 창 닫음)
  document.addEventListener("keydown", (e) => {
    if (e.key !== "Escape" || openPop) return;
    const book = document.querySelector(
      "#reservation-float [data-day-res-book]",
    );
    if (!book) return;
    const dup = book.querySelector("[data-day-res-dup-slot]");
    if (dup?.firstElementChild) {
      dup.replaceChildren();
      return resLock(book, false);
    }
    resBookClose();
  });
  const resInit = (root) => {
    if (!(root instanceof Element || root instanceof Document)) return;
    each(root, "[data-day-res-cal]", (box) => {
      const d = resDate(box.getAttribute("data-date") || resYmd(new Date()));
      box.setAttribute("data-y", String(d.getFullYear()));
      box.setAttribute("data-m", String(d.getMonth()));
      resCalRender(box);
    });
    each(root, "[data-day-res-sched]", resLayout);
    if (root.querySelector("[data-day-res-filter-btn]")) resApplyFilter(root);
    // 2루프 L3 — 원내 현황 카드로 오늘로 넘어온 뒤 그 카드로(배치 · 필터 뒤)
    if (resFocus && root.querySelector("[data-day-res-sched]")) {
      const id = resFocus;
      resFocus = null;
      resFocusCard(id);
    }
    if (root.querySelector("[data-day-res-poll]")) {
      // 기다리던 날짜가 들어왔으면 끝 · 앞 요청 조각이 먼저 들어왔으면 머리 글자는 기다리는 날짜 그대로
      if (resNavDate === resCurrentDate()) resNavDate = null;
      else if (resNavDate !== null) resLabel(resNavDate);
    }
    // 오른쪽 패널 — 폴링 시계를 잡은 뒤(여기서 무엇이 나도 시계는 이미 돈다)
    const fresh = resNoticeKeep && root.querySelector(RES_NOTICE);
    if (fresh) {
      // 편집 중 폴링 — 새 칸 대신 편집하던 칸(쓴 글 · 커서 · 떠 있는 저장 요청)을 그대로 되돌려 놓는다
      const keep = resNoticeKeep;
      resNoticeKeep = null;
      fresh.replaceWith(keep.node);
      window.htmx?.process(keep.node); // 바꿔 끼울 때 htmx 가 지운 폼 연결을 다시
      const input = keep.node.querySelector("[data-day-res-notice-input]");
      if (keep.focus && input) {
        input.focus({ preventScroll: true });
        input.setSelectionRange(keep.start, keep.end);
      }
    }
    resApplySide(root);
    resApplyInhouse(root);
    resDetailInit(root);
    resCustPhoneInit(root);
    rqInit(root);
    each(root, "[data-day-res-in]", (list) => (list.scrollTop = resInY));
    each(root, "[data-day-res-cats-in]", (row) => {
      row.scrollLeft = resCatsX;
      resSyncCats(row, false);
    });
  };

  document.addEventListener("click", (e) => {
    const t = $el(e.target);
    if (!t) return;
    const go = t.closest("[data-day-res-go]");
    if (go) {
      if (go.disabled) return;
      const step = go.getAttribute("data-day-res-go");
      if (step === "today") return resPick("");
      const base = resShownDate();
      return base && resPick(resShift(base, Number(step)));
    }
    const day = t.closest("[data-day-res-go-date]");
    if (day) return resPick(day.getAttribute("data-day-res-go-date"));
    // 고침 7 F6 생년월일 달력 — 머리 → 연도 → 월 → 일
    const calBox = t.closest("[data-day-res-cal-birth]");
    if (calBox) {
      if (t.closest("[data-day-res-cal-ym]")) {
        calBox.setAttribute("data-view", "year");
        return resCalRender(calBox);
      }
      const year = t.closest("[data-day-res-cal-year]");
      if (year) {
        calBox.setAttribute(
          "data-y",
          year.getAttribute("data-day-res-cal-year"),
        );
        calBox.setAttribute("data-view", "month");
        return resCalRender(calBox);
      }
      const mon = t.closest("[data-day-res-cal-month]");
      if (mon && !mon.disabled) {
        calBox.setAttribute(
          "data-m",
          mon.getAttribute("data-day-res-cal-month"),
        );
        calBox.setAttribute("data-view", "day");
        return resCalRender(calBox);
      }
      const day = t.closest("[data-day-res-birth-date]");
      if (day && !day.disabled)
        return resBirthPick(
          calBox,
          day.getAttribute("data-day-res-birth-date"),
        );
    }
    const birthOpen = t.closest("[data-day-res-birth-open]");
    if (birthOpen) resBirthOpen(birthOpen.closest("[data-day-res-birth]"));
    const month = t.closest("[data-day-res-cal-step]");
    if (month) {
      const box = month.closest("[data-day-res-cal]");
      if (!box) return;
      const at = new Date(
        Number(box.getAttribute("data-y")),
        Number(box.getAttribute("data-m")) +
          Number(month.getAttribute("data-day-res-cal-step")),
        1,
      );
      box.setAttribute("data-y", String(at.getFullYear()));
      box.setAttribute("data-m", String(at.getMonth()));
      return resCalRender(box);
    }
    const edit = t.closest("[data-day-res-notice-edit]");
    if (edit) return resNoticeOpen(edit.closest(RES_NOTICE));
    const cancel = t.closest("[data-day-res-notice-cancel]");
    if (cancel) return resNoticeClose(cancel.closest(RES_NOTICE));
    const retry = t.closest("[data-day-res-notice-retry]");
    if (retry) {
      // 다시 시도 = 같은 저장 다시(쓴 글 그대로)
      const form = retry.closest("[data-day-res-notice-form]");
      if (form && window.htmx) window.htmx.trigger(form, "submit");
      return;
    }
    const chip = t.closest("[data-day-res-in-chip]");
    if (chip) {
      resInCat = chip.getAttribute("data-day-res-in-chip") || "all";
      resApplyInhouse(document);
      const row = chip.closest("[data-day-res-cats-in]");
      return row && resSyncCats(row, true);
    }
    const cats = t.closest("[data-day-res-cats]");
    if (cats) {
      // 한 화면의 2/3 씩(시안 L2804)
      const row = cats
        .closest(".day-res-cats__box")
        ?.querySelector("[data-day-res-cats-in]");
      if (!row) return;
      return row.scrollBy({
        left:
          Number(cats.getAttribute("data-day-res-cats")) *
          row.clientWidth *
          0.66,
        behavior: runtime.reducedMotion() ? "auto" : "smooth",
      });
    }
    const pick = t.closest("[data-day-res-filter]");
    if (pick) {
      resFilter = pick.getAttribute("data-day-res-filter") || "";
      return resApplyFilter(document);
    }
    const by = t.closest("[data-day-res-scroll-by]");
    if (by) {
      const wrap = by
        .closest(".day-res-board")
        ?.querySelector("[data-day-res-scroll]");
      if (!wrap) return;
      // 보이는 폭(시간 칸 뺀) × 0.8 만큼(시안 L2759)
      const step = (wrap.clientWidth - resToken("--day-res-time-w", 52)) * 0.8;
      wrap.scrollBy({
        left: Number(by.getAttribute("data-day-res-scroll-by")) * step,
        behavior: runtime.reducedMotion() ? "auto" : "smooth",
      });
    }
  });
  document.addEventListener(
    "scroll",
    (e) => {
      const wrap = $el(e.target);
      if (wrap?.matches("[data-day-res-scroll]")) resSyncScroll(wrap);
      if (wrap?.matches("[data-day-res-cats-in]")) resSyncCats(wrap, false);
      if (wrap?.matches("[data-day-res-in]") && resShown(wrap))
        resInY = wrap.scrollTop;
    },
    true,
  );
  window.addEventListener("resize", () => {
    each(document, "[data-day-res-scroll]", resSyncScroll);
    each(document, "[data-day-res-cats-in]", (row) => resSyncCats(row, false));
  });
  // 고른 탭 기억(R46) — 원내 현황 칩 줄은 탭이 보일 때에야 폭이 생기므로 그때 꺾쇠를 다시 맞춘다
  document.addEventListener("day:tab", (e) => {
    if (e.detail?.group !== "res-side") return;
    // 탭을 바꾸면 목록은 맨 위부터(시안 L2808 side.scrollTop = 0) · 칩 줄은 밀어 둔 자리.
    // 새 조각에 고른 탭을 되살릴 때(resApplySide)도 이 이벤트가 오므로 실제로 바뀔 때만 맨 위로
    if (resSide !== e.detail.value) {
      resInY = 0;
      each(document, "[data-day-res-in]", (list) => (list.scrollTop = 0));
    }
    resSide = e.detail.value;
    each(document, "[data-day-res-cats-in]", (row) => {
      row.scrollLeft = resCatsX;
      resSyncCats(row, false);
    });
  });
  // 칩 줄 — 세로 휠을 가로로(시안 L1802 · 넘칠 때만)
  document.addEventListener(
    "wheel",
    (e) => {
      const row = $el(e.target)?.closest("[data-day-res-cats-in]");
      if (!row || row.scrollWidth <= row.clientWidth) return;
      if (Math.abs(e.deltaX) > Math.abs(e.deltaY)) return;
      e.preventDefault();
      row.scrollLeft += e.deltaY;
    },
    { passive: false },
  );
  // 폴링 · 날짜 바꾸기 순서(검수 W-1) — 둘은 다른 요소에서 같은 #reservation-main 으로 간다. 늦게 온 옛 응답이
  // 새 날짜 조각을 덮으면 주소 줄(새 날짜)과 화면(옛 날짜)이 갈리고 덮은 조각의 폴링이 옛 날짜만 다시 읽는다.
  // 그래서 「마지막 날짜 바꾸기가 이긴다」: 날짜 바꾸기마다 세대를 올리고, 그보다 앞 세대 응답은 끼우지 않으며,
  // 날짜 바꾸기가 떠 있는 동안의 폴링은 보내지 않는다(옛 날짜 요소가 보낸 것이므로). hx-sync 대신 직접 두는 이유 =
  // 요청이 둘 다 떠도 브라우저 응답 순서와 무관하게 판정이 한 함수라 DOM 없이 시험할 수 있다(tests/res-order.test.mjs)
  // 날짜 요청 대기 표시는 staleMs(기본 20초 — 날짜 요청 상한 15초보다 길게)가 지나면 스스로 풀린다 — 응답 · afterRequest 를 못 받아도 폴링이 영영 막히지 않게(e2e E1)
  function createResOrder(now = () => Date.now(), staleMs = 20000) {
    let current = 0;
    let navPending = 0;
    let navAt = 0;
    return {
      request(kind) {
        if (kind === "nav") {
          current += 1;
          navPending = current;
          navAt = now();
          return current;
        }
        if (navPending && now() - navAt > staleMs) navPending = 0;
        return navPending ? null : current;
      },
      accept: (token) => token === current,
      settle(token) {
        if (token === navPending) navPending = 0;
      },
    };
  }
  const resOrder = createResOrder();
  const resTokens = new WeakMap(); // xhr → 세대
  const resBeforeRequest = (e) => {
    const elt = e.detail?.elt;
    if (!(elt instanceof HTMLElement)) return;
    const poll = elt.hasAttribute("data-day-res-poll");
    // 동행 묶기 · 풀기(계약 v4)도 #reservation-main 을 바꾸므로 날짜 바꾸기와 같은 세대 — 떠 있는 동안 폴링 없음 · 앞 폴링 응답은 버림
    if (!poll && elt.id !== "reservation-main") return;
    if (
      poll &&
      (resDrag ||
        openPop ||
        document.hidden ||
        resGoDate !== null ||
        resNavDate !== null)
    ) {
      // 끄는 동안 · 팝오버 · 숨은 탭 · 날짜 요청 중 — 이 신호는 미루고 풀리면 한 번(SSE 는 다음 회차가 없다 ·
      // 다시 보내기는 resRefresh 의 1초 재확인 · 탭 보임 · 놓기)
      resPollMissed = true;
      return e.preventDefault();
    }
    const token = resOrder.request(poll ? "poll" : "nav");
    if (token === null) return e.preventDefault();
    if (e.detail.xhr) resTokens.set(e.detail.xhr, token);
  };
  const resBeforeSwap = (e) => {
    const target = e.detail?.target;
    if (!(target instanceof HTMLElement) || !target.matches(RES_MAIN)) return;
    const token = e.detail.xhr ? resTokens.get(e.detail.xhr) : undefined;
    if (token !== undefined) {
      const fresh = resOrder.accept(token);
      resOrder.settle(token); // afterRequest 가 오지 않아도 날짜 바꾸기 대기가 남지 않게
      if (!fresh) {
        e.detail.shouldSwap = false;
        return;
      }
    }
    const by = e.detail.requestConfig?.elt; // 보낸 요소(beforeSwap 의 elt 는 끼울 자리)
    if (
      resDrag &&
      by instanceof HTMLElement &&
      by.hasAttribute("data-day-res-poll")
    ) {
      // 끌기 전에 떠난 폴링 응답 — 끄는 카드를 바꿔 끼우지 않는다(놓으면 다시 받는다)
      resPollMissed = true;
      e.detail.shouldSwap = false;
      return;
    }
    const form =
      by instanceof HTMLElement && by.hasAttribute("data-day-res-poll")
        ? resNoticeEditing(target)
        : null;
    const input = form?.querySelector("[data-day-res-notice-input]");
    resNoticeKeep =
      form && input
        ? {
            node: form.closest(RES_NOTICE),
            focus: document.activeElement === input,
            start: input.selectionStart,
            end: input.selectionEnd,
          }
        : null;
    const wrap = target.querySelector("[data-day-res-scroll]");
    resScroll = wrap ? [wrap.scrollLeft, wrap.scrollTop] : null;
  };
  const resAfterRequest = (e) => {
    const token = e.detail?.xhr ? resTokens.get(e.detail.xhr) : undefined;
    if (token !== undefined) resOrder.settle(token);
    // 날짜 요청이 실패 · 중단 · 시간 초과로 끝나면(끼움 없음) 기다리던 날짜를 놓는다 — 폴링이 다시 돈다
    const elt = e.detail?.elt;
    if (
      elt instanceof HTMLElement &&
      elt.id === "reservation-main" &&
      !e.detail.successful
    ) {
      resNavDate = null;
      resLabel(resCurrentDate());
    }
  };
  document.addEventListener("htmx:beforeRequest", resBeforeRequest);
  document.addEventListener("htmx:beforeSwap", resBeforeSwap);
  document.addEventListener("htmx:afterRequest", resAfterRequest);

  // 공지 저장 요청 — 2,000 넘으면 안 보냄 · 실패(4xx · 5xx · 연결 · 시간 초과)는 아무것도 끼우지 않고 칸 안 실패 줄
  const resNoticeForm = (e) => {
    const elt = e.detail?.requestConfig?.elt ?? e.detail?.elt; // 보낸 폼
    return elt instanceof HTMLElement &&
      elt.matches("[data-day-res-notice-form]")
      ? elt
      : null;
  };
  const resNoticeFailed = (e) => {
    const status = e.detail?.xhr?.status ?? 0;
    return status === 0 || status >= 400 || Boolean(e.detail?.failed);
  };
  const resNoticeBeforeRequest = (e) => {
    const form = resNoticeForm(e);
    if (!form) return;
    if (resNoticeCount(form)) return e.preventDefault();
    resNoticeError(form, false);
  };
  const resNoticeBeforeSwap = (e) => {
    // X-Day-Error 응답을 끼우는 공통 규칙(위)보다 뒤 — 공지 칸에는 오류 본문을 끼우지 않는다
    if (resNoticeForm(e) && resNoticeFailed(e)) e.detail.shouldSwap = false;
  };
  const resNoticeAfterRequest = (e) => {
    const form = resNoticeForm(e);
    if (!form || !resNoticeFailed(e)) return;
    resNoticeError(form, true);
    resNoticeCount(form);
  };
  document.addEventListener("htmx:beforeRequest", resNoticeBeforeRequest);
  document.addEventListener("htmx:beforeSwap", resNoticeBeforeSwap);
  document.addEventListener("htmx:afterRequest", resNoticeAfterRequest);
  const resNoticeInput = (e) => {
    const input = $el(e.target);
    if (!input?.matches("[data-day-res-notice-input]")) return;
    const form = input.closest("[data-day-res-notice-form]");
    if (form) resNoticeCount(form);
  };
  document.addEventListener("input", resNoticeInput);
  // 저장 성공 알림 — 글자 = 서버 HX-Trigger 값(「공지를 저장했어요」 · R58) · 틀 = 패널의 <template>
  document.addEventListener("day:notice-saved", (e) => {
    const template = document.querySelector(
      "template[data-day-res-notice-toast]",
    );
    const toasts = document.getElementById("day-toasts");
    if (!(template instanceof HTMLTemplateElement) || !toasts) return;
    const toast = template.content.firstElementChild?.cloneNode(true);
    const text = toast?.querySelector("span");
    if (!toast || !text) return;
    text.textContent = String(e.detail?.message ?? "");
    toasts.append(toast);
    showToasts(toasts);
  });

  // ── 조각이 들어올 때 · 처음 ─────────────────────────────────
  // ── G10 메모 「펼치기」 — 내용이 접힌 높이(--day-memo-max-h)를 넘을 때만 보인다(화면에 보이는 높이 · review-code-3 W2).
  // 펼친 메모(is-open — 다시 그릴 때 복원 포함)는 잴 수 없으므로 「접기」를 그대로 보인다
  // 방별 순 칸 안 ③ 카드(U-17 · 검수 r4 L4) — 메모를 펼치면 카드(그 줄)가 **메모가 늘어난 만큼만** 늘어난다.
  // 시술 목록은 계속 카드 안 스크롤(스크롤 칸 contain: size) — 늘어난 높이 = 펼친 내용 − 접힌 높이(--day-memo-max-h)를
  // 카드의 --day-memo-extra 로(CSS 가 칸 기본 높이에 더한다). 접으면 지운다. 시술대기 순 카드는 손대지 않는다
  // 늘어난 높이는 메모 상자의 **지금 보이는 높이**로 잰다(검수 r5 L5) — 펼치고 접는 동안 · 창 폭 · 글자 크기가 바뀌면
  // 상자 크기 관찰(runtime.resize)이 다시 재서 카드가 메모와 같이 늘고 준다(아래가 먼저 비어 보이지 않게).
  // 펼침이 끝난 뒤(transitionend) · 창 크기(fitMemos)에도 다시 잰다 — 크기 관찰을 모르는 브라우저의 마지막 값
  const watchedMemos = new WeakSet();
  function fitRoomMemo(m) {
    const card = m.closest(".day-room-col .day-card--room");
    if (!card) return;
    const box = m.querySelector(".day-memo__box");
    const folded = parseFloat(
      getComputedStyle(m).getPropertyValue("--day-memo-max-h"),
    );
    if (box && !watchedMemos.has(box)) {
      watchedMemos.add(box);
      runtime.resize(box, "memo-fit", box, () =>
        runtime.frame(m, "memo-fit", () => fitRoomMemo(m)),
      );
    }
    const shown = box ? box.getBoundingClientRect().height : 0;
    const extra = Number.isFinite(folded)
      ? Math.max(0, Math.ceil(shown - folded))
      : 0;
    if (extra > 0) card.style.setProperty("--day-memo-extra", `${extra}px`);
    else card.style.removeProperty("--day-memo-extra");
  }
  document.addEventListener("transitionend", (e) => {
    const box = e.target;
    if (!(box instanceof Element) || !box.matches(".day-memo__box")) return;
    const m = box.closest(".day-memo");
    if (m) fitRoomMemo(m);
  });
  const fitMemos = (root) => {
    const changes = [];
    each(root, ".day-memo", (m) => {
      fitRoomMemo(m);
      const toggle = m.querySelector("[data-day-memo-toggle]");
      const box = m.querySelector(".day-memo__box");
      if (!toggle || !box) return;
      const hidden = !(
        m.classList.contains("is-open") ||
        box.scrollHeight > box.clientHeight + 1
      );
      changes.push({ toggle, hidden });
    });
    for (const { toggle, hidden } of changes)
      if (toggle.hidden !== hidden) toggle.hidden = hidden;
  };
  window.addEventListener("resize", () => {
    if (!document.hidden)
      runtime.frame(document, "memo-resize", () => fitMemos(document));
  });

  let chartOpener = null;
  const bindChartFocus = (root) => {
    if (!(root instanceof Element) || root.id !== "modal-root") return;
    const dialog = root.querySelector("dialog[data-day-chart]");
    if (!dialog) return;
    const opener = chartOpener;
    runtime.listen(
      dialog,
      "chart-focus",
      dialog,
      "close",
      () => {
        runtime.release(dialog);
        each(dialog, "*", (el) => runtime.release(el));
        const usable =
          opener?.isConnected &&
          !opener.disabled &&
          opener.getClientRects().length > 0;
        const target = usable ? opener : document.getElementById("day-page");
        target?.focus({ preventScroll: true });
      },
      { once: true },
    );
  };

  const init = (root) => {
    bindChartFocus(root);
    fitMemos(root);
    each(root, "input[data-indeterminate]", (box) => {
      box.indeterminate = true;
      box.removeAttribute("data-indeterminate");
    });
    const groups = new Set();
    each(
      root,
      "[data-day-check], [data-day-check-all], [data-day-actionbar]",
      (el) => {
        groups.add(
          el.getAttribute("data-day-check") ||
            el.getAttribute("data-day-check-all") ||
            el.getAttribute("data-day-actionbar"),
        );
      },
    );
    groups.forEach((g) => g && syncChecks(g));
    each(root, "form[data-day-pick]", syncPick);
    each(root, "input[data-day-clearable]", syncClear);
    showToasts(root);
    each(root, "input[data-day-search]", runSearch);
    markServerSearch(root);
    if (root instanceof Element && root.id === "modal-root")
      flashSections(root);
    if (root instanceof Element && root.matches(CHART_ROW)) chartBaseline(root);
    each(root, CHART_ROW, chartBaseline);
    each(root, "dialog[data-day-chart]", chartSync);
    elapsed.register(root);
    resInit(root);
  };

  document.addEventListener("click", (e) => {
    const t = $el(e.target);
    if (!t) return;
    // 고른 카드 밖(문서 어디든 · 다른 카드 포함)을 누르면 고르기가 풀린다(W9 · 개정 ⑳). 팝오버 · 창 안은 그대로.
    // 다른 카드의 버튼 · 팝오버 트리거는 아래에서 그대로 동작한다(여기서는 고르기만 푼다). 인박스 카드(data-day-goto)는
    // 아래 고르기가 맡는다. 다시 그릴 때 복원(keepState)은 DOM 의 is-selected 를 읽으므로 푼 고르기는 되살아나지 않는다
    if (
      !t.closest(
        "[data-day-card].is-selected, [data-day-goto], .day-pop, dialog, #modal-root",
      )
    )
      clearCards(document);

    // 차트 담당자 목록 — 이미 고른 사람을 다시 누르면(change 없음) 저장 없이 닫는다. 줄(label)을 누른 때만 본다 —
    // 라벨이 라디오에 보내는 두 번째 click(target = input)은 이미 checked 로 바뀐 뒤라 보지 않는다
    const staffRow = t.closest("[data-day-staff-list] .day-opt");
    if (
      staffRow &&
      !(t instanceof HTMLInputElement) &&
      staffRow.querySelector("input")?.checked &&
      openPop
    )
      return closePop(true);

    const opt = t.closest("[data-day-combo] [role=option]");
    if (opt) return pickOption(opt);

    const popTrigger = t.closest("[data-day-pop]");
    if (popTrigger && popTrigger.closest(".is-day-settling .day-proc")) return; // 같은 이유 — 줄의 더보기 · [수락]
    if (popTrigger) {
      e.preventDefault();
      return togglePop(popTrigger);
    }
    if (
      openPop &&
      t.closest("[role=menuitem], [data-day-pop-close]") &&
      openPop.pop.contains(t)
    )
      closePop(true);

    // 고르기(인박스 ↔ 판) — 고른 카드를 다시 누르면 풀린다(F12). 판 카드는 빈 곳을 누를 때만(버튼 · 체크 · 줄 제외)
    const goto = t.closest("[data-day-goto]");
    const boardCard =
      !goto && !t.closest(INTERACTIVE + ", .day-proc, .day-pop, dialog")
        ? t.closest(".day-card--room[data-day-card].is-selected")
        : null;
    if (
      (goto && !t.closest("button:not([data-day-goto]), a, input")) ||
      boardCard
    ) {
      const root =
        (goto || boardCard).closest("[data-day-refresh]") || document;
      const id = goto
        ? goto.getAttribute("data-day-goto")
        : boardCard.getAttribute("data-day-card");
      const already = root.querySelector(
        `[data-day-card="${CSS.escape(id)}"].is-selected`,
      );
      if (already) clearCards(root);
      else selectCard(root, id, true);
    }

    const searchClear = t.closest("[data-day-search-clear]");
    if (searchClear) {
      const input = document.getElementById(
        searchClear.getAttribute("data-day-search-clear"),
      );
      if (input instanceof HTMLInputElement) {
        input.value = "";
        input.dispatchEvent(new Event("input", { bubbles: true }));
      }
    }

    const acc = t.closest("[data-day-acc]");
    if (acc)
      acc.setAttribute(
        "aria-expanded",
        String(acc.getAttribute("aria-expanded") !== "true"),
      );

    const tab = t.closest("[data-day-tabs] [data-day-tab]");
    if (tab) selectTab(tab, false);

    const memo = t.closest("[data-day-memo-toggle]");
    if (memo) {
      const box = memo.closest(".day-memo");
      const open = !box?.classList.contains("is-open");
      box?.classList.toggle("is-open", open);
      memo.setAttribute("aria-expanded", String(open));
      memo.textContent = open ? "접기" : "펼치기"; // 보이는 글자 = 이름(E1)
      if (box) fitRoomMemo(box);
    }

    const clear = t.closest("[data-day-clear]");
    if (clear) {
      const input = clear.parentElement?.querySelector("input");
      if (input) {
        input.value = "";
        input.dispatchEvent(new Event("input", { bubbles: true }));
        input.focus();
      }
    }

    // 시술명 영역 → 서버 조각(차트 작성 · 개정 ⑯ · 개정 ㉒ E6 · 2026-11-17 영역 전체) — 판을 다시 받은 직후는 아래와 같은 이유로 열지 않는다(F18).
    // 영역 안의 다른 버튼(원장 변경 — 팝오버라 위에서 이미 끝나지만 · 앞으로 붙을 버튼)은 그 버튼 몫
    const rowGet = !t.closest(".is-day-settling")
      ? t.closest("[data-day-row-get]")
      : null;
    const inner = rowGet ? t.closest(INTERACTIVE) : null;
    const innerOwn =
      inner &&
      inner !== rowGet &&
      rowGet.contains(inner) &&
      !inner.hasAttribute("data-day-row-get");
    if (rowGet && !innerOwn && window.htmx) {
      chartOpener = rowGet.matches("button")
        ? rowGet
        : rowGet.querySelector("button[data-day-row-get]");
      window.htmx.trigger(rowGet, "day:open-chart"); // 기본 = 안쪽 바꾸기
      return;
    }

    const opener = t.closest("[data-day-open-dialog]");
    // 판을 다시 받은 직후(is-day-settling)엔 줄을 눌러 차트를 열지 않는다 — [종료] 를 이어 누른 클릭이 그 자리로 온 완료 줄을 여는 것(F18)
    const rowOpener =
      !opener && !t.closest(INTERACTIVE) && !t.closest(".is-day-settling")
        ? t.closest("[data-day-row-open]")
        : null;
    const target =
      opener?.getAttribute("data-day-open-dialog") ||
      rowOpener?.getAttribute("data-day-row-open");
    const dialog = target ? document.getElementById(target) : null;
    if (dialog instanceof HTMLDialogElement) {
      if (!dialog.dataset.dayBackdrop) {
        dialog.dataset.dayBackdrop = "1";
        runtime.listen(
          dialog,
          "backdrop",
          dialog,
          "click",
          (ev) => ev.target === dialog && dialog.close(),
        );
      }
      fillPickProcs(dialog);
      dialog.showModal();
      const only =
        opener?.getAttribute("data-day-flash-sec") ||
        rowOpener?.getAttribute("data-day-flash-sec");
      const secs = only
        ? [...dialog.querySelectorAll("[data-day-sec]")].filter(
            (s) => s.getAttribute("data-day-sec") === only,
          )
        : [...dialog.querySelectorAll("[data-day-flash]")];
      secs.forEach((sec) => {
        sec.classList.remove("is-flash");
        void sec.offsetWidth;
        sec.classList.add("is-flash");
      });
    }
  });

  document.addEventListener("change", (e) => {
    const field = $el(e.target);
    // 차트 담당자 = 고르기 목록(ui.staff_picker · 줄마다 다른 라디오 이름) — 고르면 그 줄 숨은 staffId 칸(계약 K2)과
    // 닫힌 칸 글자(직군 + 이름)를 바꾸고 닫는다. 저장하지 않는다(개정 ㉘ — [저장] 켜짐만 맞춘다)
    if (
      field instanceof HTMLInputElement &&
      field.type === "radio" &&
      field.closest(CHART_ROW) &&
      field.closest("[data-day-staff-pick]")
    ) {
      const staff = field
        .closest(CHART_ROW)
        .querySelector("[data-day-chart-staff]");
      if (staff) staff.value = field.value;
      const pick = field.closest("[data-day-staff-pick]");
      const value = pick?.querySelector("[data-day-staff-value]");
      const row = field.closest(".day-opt");
      const name = row?.querySelector("[data-day-pick-name]");
      const job = row?.querySelector("[data-day-pick-job]");
      if (value && name) {
        // 닫힌 칸 = 이름 뒤 직군(수정 3) — 직군 글자는 칸 모양(.day-opt__job)으로
        const tag = job
          ? Object.assign(document.createElement("span"), {
              className: "day-opt__job",
              textContent: job.textContent,
            })
          : null;
        value.replaceChildren(name.textContent, ...(tag ? [tag] : []));
      }
      if (pick && openPop && pick.contains(openPop.pop)) closePop(true);
      return chartSync(field.closest("dialog"));
    }
    const box = field;
    if (!(box instanceof HTMLInputElement)) return;
    const room = box.closest("form[data-day-room]");
    if (room && box.name === "roomId")
      each(room, "[data-day-room-submit]", (b) => (b.disabled = !box.checked));
    if (box.matches("[data-day-check-all]")) {
      const group = box.getAttribute("data-day-check-all");
      each(document, `[data-day-check="${CSS.escape(group)}"]`, (i) => {
        if (!i.disabled) i.checked = box.checked;
      });
      syncChecks(group);
    } else if (box.matches("[data-day-check]")) {
      syncChecks(box.getAttribute("data-day-check"));
    }
    const form = box.closest("form[data-day-pick]");
    if (form && box.name === "pick") syncPick(form);
  });

  document.addEventListener("input", (e) => {
    const input = $el(e.target);
    // 차트 글 칸 — 저장하지 않는다(개정 ㉘) · [저장] 켜짐만 맞춘다
    if (input instanceof HTMLTextAreaElement && input.closest(CHART_ROW))
      chartSync(input.closest("dialog"));
    if (
      input instanceof HTMLInputElement &&
      input.hasAttribute("data-day-clearable")
    )
      syncClear(input);
    if (
      input instanceof HTMLInputElement &&
      input.hasAttribute("data-day-search")
    )
      runSearch(input);
  });

  document.addEventListener("keydown", (e) => {
    const t = $el(e.target);
    if (e.key === "Escape" && openPop) {
      e.preventDefault();
      return closePop(true);
    }
    // 탭 · 세그먼트 ←→
    const tab = t?.closest("[data-day-tabs] [data-day-tab]");
    if (tab && (e.key === "ArrowLeft" || e.key === "ArrowRight")) {
      const tabs = [
        ...tab
          .closest("[data-day-tabs]")
          .querySelectorAll("[data-day-tab]:not(:disabled)"),
      ];
      const next =
        tabs[
          (tabs.indexOf(tab) +
            (e.key === "ArrowRight" ? 1 : -1) +
            tabs.length) %
            tabs.length
        ];
      e.preventDefault();
      // 인박스 탭을 바꾸면 고르기가 풀린다(W9) — 사람이 바꿀 때만. selectTab 안에서 풀면 OOB 로 탭 줄을 다시 그릴 때
      // (restoreState → selectTab) 고른 카드까지 풀린다
      if (next.closest('[data-day-tabs="inbox"]')) clearCards(document);
      return selectTab(next, true);
    }
    // 차트 담당자 목록(라디오) — 브라우저 기본 라디오 키(←→↑↓ = 옆 줄 고르기 → 바로 저장 · 의사차트면 KOS 쓰기)를 막는다
    // (리뷰 W1). ←→ = ↑↓ 와 같은 줄 이동(포커스만) · Enter · Space = 고르기 · 이미 고른 사람이면 저장 없이 닫기
    if (t instanceof HTMLInputElement && t.closest("[data-day-staff-list]")) {
      if (e.key === "Enter" || e.key === " ") {
        e.preventDefault();
        if (t.checked) return closePop(true);
        return t.click();
      }
      if (e.key === "ArrowLeft" || e.key === "ArrowRight") {
        e.preventDefault();
        return moveInPop(e.key === "ArrowRight" ? 1 : -1);
      }
    }
    // 닫힌 콤보박스 트리거에서 ↑↓ = 목록 열기(고른 줄에 포커스)
    const comboTrigger = t?.closest(".day-combo__trigger[data-day-pop]"); // 콤보 · 차트 담당자 칸
    if (
      comboTrigger &&
      !openPop &&
      !comboTrigger.disabled &&
      (e.key === "ArrowDown" || e.key === "ArrowUp")
    ) {
      e.preventDefault();
      return togglePop(comboTrigger);
    }
    // 메뉴 · 목록 ↑↓
    if (openPop && (e.key === "ArrowDown" || e.key === "ArrowUp")) {
      e.preventDefault();
      return moveInPop(e.key === "ArrowDown" ? 1 : -1);
    }
    // 끌어서 순서 — 손잡이에서 화살표 키
    const handle = t?.closest("[data-day-sort-handle]");
    if (
      handle &&
      ["ArrowLeft", "ArrowUp", "ArrowRight", "ArrowDown"].includes(e.key)
    ) {
      const item = handle.closest("[data-day-sort-item]");
      const list = item?.parentElement?.closest("[data-day-sort]");
      if (!sortable(item) || !list) return;
      e.preventDefault();
      const back = e.key === "ArrowLeft" || e.key === "ArrowUp";
      const sibling = back
        ? item.previousElementSibling
        : item.nextElementSibling;
      if (!sibling || !sortable(sibling)) return;
      moveItem(list, item, back ? sibling : sibling.nextSibling);
      handle.focus();
      emitOrder(list);
    }
  });

  // ── 웹 원장 호출 OS 알림(DAY-SPEC-005 U-5 · 개정 2026-11-17 F-4) ──────────────────────
  // body[data-day-notify="/api/notifications"] — 로그인 뒤 화면(base.html)만. 서버 변경 없음(OQ-N11 ㉠):
  // 스트림 `notification` 신호마다 오늘 목록을 받아 아직 안 본(seen) 원장 호출 행(kind doctor_call)을 OS 알림으로 —
  // unread 합으로 거르지 않는다(다른 기기의 읽음과 새 호출이 겹쳐 합이 그대로여도 놓치지 않게 · review-code-1 W2 ②).
  // · 늘 띄운다 — 탭이 앞이든 뒤든 · 다른 모니터든(OQ-N9 닫음 · 2차 개정 E5) · 권한은 첫 클릭 때 묻고 거절이면 아무것도 안 함(OQ-N8)
  // · 제목 · 본문 = 행의 title · body 그대로 · tag = 행 id(탭 여러 개면 겹쳐 하나 · OQ-N12)
  // · 누르면 탭을 앞으로 + /board · 읽음 처리 안 함(OQ-N10)
  // · (다시) 붙을 때마다 그때 목록을 「본 것」으로 — 끊긴 동안 생긴 것은 띄우지 않는다(OQ-N13). 그 첫 목록을 못 받았으면
  //   다음 신호 때 받은 목록도 「본 것」으로만 채운다(오늘 것을 한꺼번에 쏟아내지 않게 · review-code-1 W2 ①)
  // 판 스트림(/board/stream · htmx sse)과 따로 붙는다 — 서로 건드리지 않는다
  // · 호출 취소(doctor_call_cancel · SPEC-005 2026-11-20 개정)도 띄우고, 이 탭이 띄운 그 호출(target.callId)의
  //   원장 호출 OS 알림을 닫는다(tag = 원래 행 id · 다른 탭 · 닫힌 탭 것은 못 닫음)
  // ── Customer chart ─────────────────────────────────────────
  const cc = (el) => el?.closest("[data-cc-chart]");
  const ccChart = () => document.querySelector("[data-cc-chart]");
  let ccOpener = null;
  let ccFromBoard = "";
  let ccCurrent = null;
  let ccHistoryUrl = "";
  const ccSaleDayStates = new WeakMap();
  const ccPaymentDigests = new WeakMap();
  const ccPaymentSwaps = new WeakMap();
  const CC_PAYMENT_INTERVAL = 30000;

  const ccToast = (root, key) => {
    const template = root.querySelector(`template[data-cc-copy-${key}]`);
    const host = root.querySelector("#cc-toasts");
    if (template instanceof HTMLTemplateElement && host) {
      host.replaceChildren(template.content.cloneNode(true));
      showToasts(host);
    }
  };
  const ccScrollShadow = (panel) => {
    if (panel.hidden) return;
    cc(panel)
      .querySelector("[data-cc-tabbar]")
      .classList.toggle("cc-scrolled", panel.scrollTop > 0);
  };
  const ccDismissPop = (detail) => {
    if (openPop && detail.contains(openPop.trigger)) closePop(false);
    detail.open = false;
    const calendar = detail.querySelector("[data-cc-date-fields]");
    if (calendar) calendar.open = false;
  };
  const ccCloseMemoMenu = (root) => {
    const trigger = openPop?.trigger;
    if (trigger?.matches("[data-cc-memo-menu]") && root.contains(trigger))
      closePop(false);
  };
  const ccTab = (root, key, focus = false) => {
    const previous = root.querySelector('[role="tabpanel"]:not([hidden])');
    ccCloseMemoMenu(root);
    root.querySelectorAll("[data-cc-pop][open]").forEach(ccDismissPop);
    root.querySelectorAll('[role="tab"][data-cc-tab]').forEach((item) => {
      const selected = item.dataset.ccTab === key;
      item.setAttribute("aria-selected", String(selected));
      item.tabIndex = selected ? 0 : -1;
      const panel = root.querySelector(
        `#${item.getAttribute("aria-controls")}`,
      );
      panel.hidden = !selected;
      if (!selected) panel.classList.remove("cc-tab-in");
      else {
        ccScrollShadow(panel);
        if (panel !== previous) {
          panel.classList.add("cc-tab-in");
          runtime.defer(
            panel,
            "cc-tab-in",
            () => panel.classList.remove("cc-tab-in"),
            180,
          );
        }
        if (focus) item.focus({ preventScroll: true });
      }
    });
    const payTools = root.querySelector("[data-cc-pay-tools]");
    if (payTools) payTools.hidden = key !== "pay";
    root.querySelector("[data-cc-visit-tools]").hidden = key !== "visit";
  };
  const ccDisclosureRuns = new WeakMap();
  const ccDisclosureDuration = (open) => (open ? 200 : 160);
  const ccExpanded = (control) =>
    control.getAttribute("aria-expanded") === "true";
  const ccRunDisclosure = (
    body,
    open,
    { detail, duration = ccDisclosureDuration(open), instant, finished } = {},
  ) => {
    const visible = !body.hidden && (!detail || detail.open);
    const initial = visible ? body.getBoundingClientRect().height : 0;
    const opacity = visible ? getComputedStyle(body).opacity : 0;
    const run = {};
    ccDisclosureRuns.set(body, run);
    runtime.dispose(body, "cc-disclosure");
    if (open) {
      if (detail) detail.open = true;
      else body.hidden = false;
    }
    body.inert = !open;
    const settle = () => {
      if (ccDisclosureRuns.get(body) !== run) return;
      ccDisclosureRuns.delete(body);
      body.classList.remove("cc-disclosure-moving");
      if (!open) {
        if (detail) detail.open = false;
        else body.hidden = true;
      }
      finished?.();
    };
    const final = open ? body.getBoundingClientRect().height : 0;
    if (instant || runtime.reducedMotion() || initial === final) {
      settle();
      return;
    }
    body.classList.add("cc-disclosure-moving");
    runtime
      .motion(
        body,
        "cc-disclosure",
        [
          { height: `${initial}px`, opacity },
          { height: `${final}px`, opacity: Number(open) },
        ],
        { duration, easing: "cubic-bezier(.2,.8,.2,1)" },
      )
      .then(settle);
  };
  const ccRevealVisit = (row) => {
    const panel = row.closest(".cc-scroll");
    if (!panel || panel.hidden || !row.isConnected) return;
    const gap =
      row.getBoundingClientRect().top - panel.getBoundingClientRect().top - 12;
    if (gap >= 0 && gap < 24) return;
    panel.scrollTo({
      top: panel.scrollTop + gap,
      behavior: runtime.reducedMotion() ? "instant" : "smooth",
    });
  };
  const ccSetDetails = (detail, open, instant = false) => {
    const summary = detail.querySelector("summary");
    const body = detail.querySelector("[data-cc-disclosure-body]");
    if (ccExpanded(summary) === open && !instant) return;
    if (!open && body.contains(document.activeElement))
      summary.focus({ preventScroll: true });
    summary.setAttribute("aria-expanded", String(open));
    ccRunDisclosure(body, open, {
      detail,
      instant,
    });
  };
  const ccSetMemoDisclosure = (button, open, instant = false) => {
    const body = document.getElementById(button.getAttribute("aria-controls"));
    if (!open && body.contains(document.activeElement))
      button.focus({ preventScroll: true });
    button.setAttribute("aria-expanded", String(open));
    ccRunDisclosure(body, open, { instant });
  };
  const ccPhotoViewers = new WeakMap();
  const ccShowPhoto = (dialog, index) => {
    const state = ccPhotoViewers.get(dialog);
    const photo = state?.photos[index];
    if (!photo) return;
    state.index = index;
    const image = dialog.querySelector("[data-cc-photo-image]");
    image.alt = photo.label;
    image.src = photo.url;
    dialog.querySelector("[data-cc-photo-original]").href = photo.url;
    dialog.querySelector("[data-cc-photo-caption]").textContent = [
      photo.label,
      photo.detail,
    ]
      .filter(Boolean)
      .join(" · ");
    dialog.querySelector("[data-cc-photo-position]").textContent =
      `${index + 1} / ${state.photos.length}`;
    dialog.querySelector('[data-cc-photo-step="-1"]').disabled = index === 0;
    dialog.querySelector('[data-cc-photo-step="1"]').disabled =
      index === state.photos.length - 1;
  };
  const ccOpenPhotoViewer = (root, button) => {
    const dialog = root.querySelector("[data-cc-photo-viewer]");
    const photos = [
      ...button
        .closest("[data-cc-visit-photos]")
        .querySelectorAll("[data-cc-photo-pick]:checked"),
    ].map((input) => ({
      url: input.value,
      label: input.getAttribute("aria-label"),
      detail: input.closest("label").title,
    }));
    if (!dialog || !photos.length) return;
    ccPhotoViewers.set(dialog, { photos, index: 0 });
    ccShowPhoto(dialog, 0);
    dialog.showModal();
  };
  const ccStepPhoto = (dialog, offset) => {
    const state = ccPhotoViewers.get(dialog);
    if (state) ccShowPhoto(dialog, state.index + offset);
  };
  document.addEventListener(
    "close",
    (event) => {
      const dialog = $el(event.target);
      if (!dialog?.matches("[data-cc-photo-viewer]:not([open])")) return;
      ccPhotoViewers.delete(dialog);
      dialog.querySelector("[data-cc-photo-image]").removeAttribute("src");
      dialog.querySelector("[data-cc-photo-original]").removeAttribute("href");
    },
    true,
  );
  const ccOpenVisit = (
    row,
    open,
    { reveal = false, instant = false, duration = open ? 240 : 180 } = {},
  ) => {
    const button = row?.querySelector("[data-cc-visit-toggle]");
    if (!button || (ccExpanded(button) === open && !instant)) return;
    const body = document.getElementById(button.getAttribute("aria-controls"));
    if (!open && body.contains(document.activeElement))
      button.focus({ preventScroll: true });
    if (!open) body.querySelectorAll(".cc-order[open]").forEach(ccDismissPop);
    row.classList.toggle("cc-visit-open", open);
    button.setAttribute("aria-expanded", String(open));
    const arrow = row.querySelector("[data-cc-arrow]");
    arrow.setAttribute("aria-label", open ? "방문 접기" : "방문 펼치기");
    arrow.setAttribute("aria-expanded", String(open));
    ccRunDisclosure(body, open, {
      duration,
      instant,
      finished: reveal && open ? () => ccRevealVisit(row) : undefined,
    });
  };
  const ccVisitToggles = "#cc-history [data-cc-visit-toggle]";
  const ccLedgerDates = ".cc-ledger-date:not([hidden]) [data-cc-sale-group]";
  const ccExpandLabel = (root, scope = "sales") => {
    const button = root.querySelector(`[data-cc-expand="${scope}"]`);
    if (!button) return false;
    const visits = scope === "visits";
    const items = [
      ...root.querySelectorAll(
        visits ? ccVisitToggles : `${ccLedgerDates} > summary`,
      ),
    ];
    const open = items.length > 0 && items.every(ccExpanded);
    const labels = visits
      ? ["모두 펼치기", "모두 접기"]
      : ["날짜 모두 펼치기", "날짜 모두 접기"];
    const label = labels[Number(open)];
    button.disabled = items.length === 0;
    button.setAttribute("aria-label", label);
    button.setAttribute("data-tip", label);
    button.classList.toggle("cc-expanded", open);
    return open;
  };
  const ccMoveCard = (button) => {
    const carousel = button.closest("[data-cc-cards]");
    const cards = [...carousel.querySelectorAll("[data-cc-card-side]")];
    const index = cards.findIndex(
      (card) => card.dataset.ccCardSide === "current",
    );
    ccShowCard(
      carousel,
      cards,
      index + Number(button.dataset.ccCardStep),
      button,
    );
  };
  const ccShowCard = (carousel, cards, next, button) => {
    if (!cards[next]) return;
    cards.forEach((card, i) => {
      const offset = i - next;
      card.dataset.ccCardSide =
        offset === 0
          ? "current"
          : offset === -1
            ? "before"
            : offset === 1
              ? "after"
              : "off";
      card.toggleAttribute("inert", offset !== 0);
      if (offset === 0) card.removeAttribute("aria-hidden");
      else card.setAttribute("aria-hidden", "true");
    });
    carousel.querySelectorAll("[data-cc-card-dot]").forEach((dot, i) => {
      dot.classList.toggle("cc-card-dot-current", i === next);
    });
    const previous = carousel.querySelector('[data-cc-card-step="-1"]');
    const following = carousel.querySelector('[data-cc-card-step="1"]');
    if (!previous || !following) return;
    previous.hidden = next === 0;
    following.hidden = next === cards.length - 1;
    if (button?.hidden)
      (button === previous ? following : previous).focus({
        preventScroll: true,
      });
  };
  document.addEventListener("htmx:oobBeforeSwap", (event) => {
    const { target, fragment } = event.detail;
    if (target.id !== "cc-holdings") return;
    const incoming = fragment.firstElementChild;
    if (target.dataset.ccHoldings === incoming?.dataset.ccHoldings) {
      event.detail.shouldSwap = false;
      return;
    }
    const expanded = target.querySelector(
      '[data-cc-ticket-toggle][aria-expanded="true"]',
    );
    if (expanded)
      incoming
        ?.querySelector("[data-cc-ticket-toggle]")
        ?.setAttribute("aria-expanded", "true");
    if (target.querySelector("#cc-ticket-history[open]"))
      incoming?.querySelector("#cc-ticket-history")?.setAttribute("open", "");
  });
  const ccRestoreCard = (chart) => {
    const carousel = chart?.querySelector("[data-cc-cards]");
    if (!carousel || !chart.dataset.ccActiveCard) return;
    const cards = [...carousel.querySelectorAll("[data-cc-card-id]")];
    ccShowCard(
      carousel,
      cards,
      cards.findIndex(
        (card) => card.dataset.ccCardId === chart.dataset.ccActiveCard,
      ),
    );
    delete chart.dataset.ccActiveCard;
  };

  const ccCatalogUpdate = (dialog) => {
    const query =
      dialog
        .querySelector("[data-cc-product-search]")
        ?.value.trim()
        .toLocaleLowerCase() || "";
    const kind =
      dialog.querySelector("[data-cc-product-kind][aria-pressed=true]")?.dataset
        .ccProductKind || "전체";
    let visible = false;
    let label = "";
    for (const row of dialog.querySelectorAll("[data-cc-choice-kind]")) {
      const name = row.querySelector("[data-cc-choice-name]").textContent;
      row.hidden =
        (kind !== "전체" && kind !== row.dataset.ccChoiceKind) ||
        !name.toLocaleLowerCase().includes(query);
      const radio = row.querySelector("input");
      if (!row.hidden) visible = true;
      if (radio.checked)
        label =
          name +
          " · " +
          row.querySelector("[data-cc-choice-price]").textContent;
    }
    const summary = dialog.querySelector("[data-cc-choice-summary]");
    summary.textContent = label || summary.dataset.empty;
    summary.title = label;
    const submit = dialog.querySelector("[data-cc-purchase-submit]");
    const available = !!dialog.querySelector(
      "[data-cc-purchase-option]:checked",
    );
    if (submit) submit.disabled = !available;
    dialog.querySelector("[data-cc-choice-reason]").hidden =
      !label || available;
    dialog.querySelector(".cc-catalog-empty").hidden = visible;
  };
  const ccCatalogInput = (event) => {
    const dialog = $el(event.target)?.closest("#cc-catalog");
    if (dialog?.querySelector("[data-cc-choice-summary]"))
      ccCatalogUpdate(dialog);
  };
  document.addEventListener("input", ccCatalogInput);
  document.addEventListener("click", (event) => {
    const chip = $el(event.target)?.closest("[data-cc-product-kind]");
    if (!chip) return;
    const dialog = chip.closest("dialog");
    for (const button of dialog.querySelectorAll("[data-cc-product-kind]"))
      button.setAttribute("aria-pressed", String(button === chip));
    ccCatalogUpdate(dialog);
  });
  const ccFlash = (element) => {
    element.classList.add("cc-flash");
    runtime.defer(
      element,
      "cc-flash",
      () => element.classList.remove("cc-flash"),
      1600,
    );
  };
  const ccHighlight = (element) => {
    if (!element) return;
    element.focus({ preventScroll: true });
    element.scrollIntoView({
      block: "center",
      inline: "nearest",
      behavior: runtime.reducedMotion() ? "instant" : "smooth",
    });
    ccFlash(element);
  };
  const ccFocusVisit = (root, id, taskId = null) => {
    const row = root.querySelector(`[id="cc-visit-${CSS.escape(id)}"]`);
    if (!row) return false;
    const header = row.querySelector("[data-cc-visit-toggle]");
    if (header) {
      root.querySelectorAll("#cc-history .cc-visit-open").forEach((openRow) => {
        if (openRow !== row) ccOpenVisit(openRow, false, { instant: true });
      });
      ccOpenVisit(row, true, { instant: true });
      ccExpandLabel(root, "visits");
    }
    if (!row.closest("[hidden]")) {
      const task =
        taskId && row.querySelector(`[id="cc-task-${CSS.escape(taskId)}"]`);
      (task || header || row).focus({ preventScroll: true });
      ccRevealVisit(task || row);
    }
    return true;
  };
  const ccCalendarDraw = (calendar, offset = 0) => {
    const form = calendar.closest("form");
    const today = calendar.dataset.ccToday;
    const base =
      calendar.dataset.ccMonthValue ||
      form.elements.start.value ||
      form.elements.end.value ||
      today;
    const [year, month] = base.split("-").map(Number);
    const first = new Date(Date.UTC(year, month - 1 + offset, 1));
    const monthKey = first.toISOString().slice(0, 7);
    calendar.dataset.ccMonthValue = monthKey;
    calendar.querySelector("[data-cc-month-label]").textContent =
      `${first.getUTCFullYear()}년 ${first.getUTCMonth() + 1}월`;
    calendar.querySelector('[data-cc-month="1"]').disabled =
      monthKey >= today.slice(0, 7);
    const start = 1 - first.getUTCDay();
    const last = new Date(Date.UTC(year, month + offset, 0)).getUTCDate();
    const weeks = Math.ceil((last + first.getUTCDay()) / 7);
    const nodes = [];
    for (let index = 0; index < weeks * 7; index += 1) {
      const button = document.createElement("button");
      const date = new Date(Date.UTC(year, month - 1 + offset, start + index));
      const iso = date.toISOString().slice(0, 10);
      button.type = "button";
      button.dataset.ccDay = iso;
      button.textContent = String(date.getUTCDate());
      button.disabled = iso > today;
      button.setAttribute("aria-label", iso);
      if (iso === today) button.setAttribute("aria-current", "date");
      if (!iso.startsWith(monthKey)) button.classList.add("cc-outside-month");
      const selected = [
        form.elements.start.value,
        form.elements.end.value,
      ].includes(iso);
      button.setAttribute("aria-pressed", String(selected));
      if (form.elements.start.value < iso && iso < form.elements.end.value)
        button.classList.add("cc-in-range");
      nodes.push(button);
    }
    calendar.querySelector("[data-cc-calendar-grid]").replaceChildren(...nodes);
  };
  const ccCalendarLabel = (calendar) => {
    const { start, end } = calendar.closest("form").elements;
    const first = start.value.replaceAll("-", ".") || "시작일 선택";
    const last = end.value.replaceAll("-", ".") || "종료일 선택";
    calendar.querySelector("[data-cc-range-label]").textContent =
      `${first} ~ ${last}`;
  };
  const ccCalendarPick = (button) => {
    const calendar = button.closest("[data-cc-date-fields]");
    const form = calendar.closest("form");
    const start = form.elements.start;
    const end = form.elements.end;
    const day = button.dataset.ccDay;
    if (!start.value || end.value) {
      start.value = day;
      end.value = "";
      calendar.dataset.ccMonthValue = day.slice(0, 7);
      ccCalendarDraw(calendar);
      calendar
        .querySelector('[aria-pressed="true"]')
        ?.focus({ preventScroll: true });
      ccCalendarLabel(calendar);
      return;
    }
    [start.value, end.value] = [start.value, day].sort();
    ccCalendarLabel(calendar);
    ccCloseDetails(calendar);
    if (form.matches("[data-cc-filters]")) ccFilter(form);
  };
  const ccSetSaleDay = (root, detail, open, instant = false) => {
    if (!ccSaleDayStates.has(root)) ccSaleDayStates.set(root, new Map());
    ccSaleDayStates.get(root).set(detail.dataset.ccSaleGroup, open);
    ccSetDetails(detail, open, instant);
  };
  const ccSetSaleDetail = (button, open, instant = false) => {
    const body = document.getElementById(button.getAttribute("aria-controls"));
    if (open) {
      const content = body.querySelector("[data-cc-sale-detail-body]");
      if (content && !content.hasChildNodes()) {
        const template = document.getElementById(
          `cc-ledger-purchase-${button.dataset.ccSaleDetail}`,
        );
        content.append(template.content.cloneNode(true));
        if (!body.hasAttribute("data-cc-sale-checkout"))
          content.querySelector(".cc-ledger-checkout")?.remove();
        syncPaymentChecks(content);
      }
    } else if (body.contains(document.activeElement)) {
      button.focus({ preventScroll: true });
    }
    button.setAttribute("aria-expanded", String(open));
    ccRunDisclosure(body, open, { instant });
  };
  const ccOpenSaleDetails = (root, buttons, instant = false) => {
    const chosen = new Set(buttons);
    root
      .querySelectorAll('[data-cc-sale-detail][aria-expanded="true"]')
      .forEach((button) => {
        if (!chosen.has(button)) ccSetSaleDetail(button, false, instant);
      });
    buttons.forEach((button) => {
      if (!ccExpanded(button)) ccSetSaleDetail(button, true, instant);
    });
  };
  const ccFocusOriginalSale = (root, id) => {
    const row = document.getElementById(`cc-ledger-payment-${id}`);
    const button = row?.querySelector("[data-cc-sale-detail]");
    if (!button || !root.contains(row)) return;
    if (row.hidden) ccApplyLedgerFilter(root, "all");
    ccSetSaleDay(root, row.closest("[data-cc-sale-group]"), true, true);
    ccOpenSaleDetails(root, [button]);
    ccExpandLabel(root);
    button.focus({ preventScroll: true });
    row.scrollIntoView({
      block: "nearest",
      behavior: runtime.reducedMotion() ? "instant" : "smooth",
    });
  };
  const ccFocusSale = (root, id) => {
    const rows = [
      ...root.querySelectorAll(`[data-cc-sale="${CSS.escape(id)}"]`),
    ];
    if (!rows.length) return false;
    if (rows.some((row) => row.hidden)) ccApplyLedgerFilter(root, "all");
    const days = new Set(
      rows.map((row) => row.closest("[data-cc-sale-group]")),
    );
    root
      .querySelectorAll("[data-cc-sale-group]")
      .forEach((detail) => ccSetSaleDay(root, detail, days.has(detail), true));
    ccExpandLabel(root);
    if (!rows[0].closest("[hidden]")) {
      ccHighlight(rows[0]);
      rows.slice(1).forEach(ccFlash);
    }
    return true;
  };
  const ccFocusCollection = (root, id, state, expected = []) => {
    const due = state === "due";
    const buttons = due
      ? []
      : [...root.querySelectorAll(`[data-cc-unpaid="${CSS.escape(id)}"]`)];
    const rows = due
      ? [...root.querySelectorAll('[data-cc-ledger-state="due"]')]
      : buttons.map((button) => button.closest(".cc-ledger-row"));
    const first = rows[0];
    if (!first) return false;
    const targets = new Set(
      due
        ? rows.map((row) => row.id)
        : buttons.map((button) => button.getAttribute("aria-controls")),
    );
    if (expected.some((target) => !targets.has(target))) return false;
    if (rows.some((row) => row.closest("[hidden]")))
      ccApplyLedgerFilter(root, "all");
    ccSetSaleDay(root, first.closest("[data-cc-sale-group]"), true, true);
    ccOpenSaleDetails(root, buttons.slice(0, 1), true);
    ccExpandLabel(root);
    for (const row of root.querySelectorAll(
      "#cc-sale-groups .cc-ledger-row.cc-flash",
    )) {
      runtime.cancel(row, "cc-flash");
      row.classList.remove("cc-flash");
    }
    ccHighlight(first);
    return true;
  };
  const ccFilterState = (form) => {
    const data = new FormData(form);
    const period = data.get("period");
    const active =
      period !== "all" || data.get("procedure") || data.get("doctor");
    const calendar = form.querySelector("[data-cc-date-fields]");
    calendar.hidden = period !== "custom";
    if (calendar.hidden) {
      calendar.open = false;
      delete calendar.dataset.ccMonthValue;
    }
    ccCalendarLabel(calendar);
    form.querySelector(".cc-filter-dot").hidden = !active;
    form
      .querySelector(".cc-filter")
      .classList.toggle("cc-filter-active", Boolean(active));
    form.querySelector('[data-cc-reset="filters"]').disabled = !active;
    return period !== "custom" || Boolean(data.get("start") && data.get("end"));
  };
  const ccApplyLedgerFilter = (
    root,
    choice = root.dataset.ccLedgerFilter,
    reveal = false,
  ) => {
    const chips = [...root.querySelectorAll("[data-cc-ledger-filter]")];
    const selected = chips.find(
      (chip) => chip.dataset.ccLedgerFilter === choice,
    );
    const value = selected?.dataset.ccLedgerFilter || "all";
    root.dataset.ccLedgerFilter = value;
    for (const chip of chips) {
      const active = chip.dataset.ccLedgerFilter === value;
      chip.classList.toggle("is-active", active);
      chip.setAttribute("aria-pressed", String(active));
    }
    for (const date of root.querySelectorAll(".cc-ledger-date")) {
      const rows = [...date.querySelectorAll("[data-cc-ledger-state]")];
      for (const row of rows)
        row.hidden = value !== "all" && row.dataset.ccLedgerState !== value;
      date.hidden = value !== "all" && rows.every((row) => row.hidden);
    }
    if (
      reveal &&
      value !== "all" &&
      !root.querySelector(`${ccLedgerDates}[open]`)
    ) {
      const first = root.querySelector(ccLedgerDates);
      if (first) ccSetSaleDay(root, first, true, true);
    }
    ccExpandLabel(root);
  };
  const ccFilter = (form, focus = null, taskId = null) => {
    if (!form || (!ccFilterState(form) && !focus)) return;
    if (!focus) window.htmx.trigger(form, "cc:filter");
    else {
      const url = new URL(form.getAttribute("hx-get"), window.location.origin);
      url.searchParams.set("focus", focus);
      if (taskId) url.searchParams.set("focus_task", taskId);
      window.htmx.ajax("GET", url.pathname + url.search, {
        source: form,
        target: form.getAttribute("hx-target"),
        swap: "outerHTML",
      });
    }
  };
  const ccRefreshPayments = (root, confirmedUntil = 0) => {
    if (!root.open) return;
    runtime.defer(
      root,
      "cc-payment-refresh",
      () => ccRefreshPayments(root),
      CC_PAYMENT_INTERVAL,
    );
    const form = root.querySelector("#cc-filters-pay");
    const scope = root.querySelector(".cc-layout");
    if (document.hidden || !form) return;
    if (
      form.classList.contains("htmx-request") ||
      scope?.querySelector("[data-cc-pop][open]")
    ) {
      if (confirmedUntil > Date.now())
        runtime.defer(
          root,
          "cc-payment-confirmed",
          () => ccRefreshPayments(root, confirmedUntil),
          250,
        );
      return;
    }
    if (!ccFilterState(form)) return;
    runtime.cancel(root, "cc-payment-confirmed");
    window.htmx.trigger(form, "cc:refresh-payments");
  };
  const ccUpdateVisitPayment = (root, visit) => {
    if (!visit) return;
    const selector = `#cc-visit-pay-${CSS.escape(visit)}`;
    const amount = root.querySelector(selector);
    const form = root.querySelector("#cc-filters-visit");
    if (!amount || !form || !ccFilterState(form)) return;
    window.htmx.ajax("GET", form.getAttribute("hx-get"), {
      source: amount,
      target: amount,
      select: selector,
      swap: "outerHTML",
      values: Object.fromEntries(new FormData(form)),
    });
  };
  const ccPendingHoldings = new WeakSet();
  const ccRefreshHoldings = (root) => {
    const button = root.querySelector("[data-cc-holdings-refresh]");
    if (!button || !root.open) return;
    if (button.classList.contains("htmx-request"))
      ccPendingHoldings.add(button);
    else window.htmx.trigger(button, "cc:refresh-holdings");
  };
  document.addEventListener(
    "day:holdings-returned",
    (event) => {
      if (event.target.matches?.("[data-cc-chart]"))
        ccRefreshHoldings(event.target);
    },
    true,
  );
  document.addEventListener(
    "day:payment-refreshed",
    (event) => {
      const root = event.target;
      if (!root.matches?.("[data-cc-chart]")) return;
      ccRefreshPayments(root, Date.now() + 15000);
      ccUpdateVisitPayment(root, event.detail.visit);
      ccRefreshHoldings(root);
    },
    true,
  );
  const ccHoldingsAfterRequest = (event) => {
    const button = event.detail?.elt;
    if (!button?.matches?.("[data-cc-holdings-refresh]")) return;
    const root = cc(button);
    if (!root?.open) return;
    const { xhr } = event.detail;
    const completed = xhr.status === 204;
    root.querySelector("[data-cc-holdings-feedback]").hidden =
      completed && xhr.getResponseHeader("X-Day-Holdings-Partial") !== "true";
    if (completed) ccRefreshPayments(root, Date.now() + 15000);
    if (ccPendingHoldings.delete(button))
      runtime.defer(
        button,
        "cc-holdings-confirmed",
        () => ccRefreshHoldings(root),
        0,
      );
  };
  document.addEventListener("htmx:afterRequest", ccHoldingsAfterRequest);
  const ccPaymentControls = (scope) => [
    ...(scope?.querySelectorAll("button, a[href], summary") || []),
  ];
  const ccRememberPaymentView = (root, sales) => {
    const active = document.activeElement;
    const container = active?.closest(".cc-ledger-detail[id]");
    const scope =
      container || active?.closest("#cc-sale-groups, #cc-payment-overview");
    const details = new Map();
    for (const button of sales.querySelectorAll(
      '[data-cc-sale-detail][aria-expanded="true"]',
    )) {
      const id = button.getAttribute("aria-controls");
      const body = document.getElementById(id);
      details.set(
        button.dataset.ccSaleKey,
        [...body.querySelectorAll(".cc-ledger-composition")].map(
          (item) => item.open,
        ),
      );
    }
    ccPaymentSwaps.set(root, {
      details,
      days: new Map(
        [...sales.querySelectorAll("[data-cc-sale-group]")].map((item) => [
          item.dataset.ccSaleGroup,
          item.open,
        ]),
      ),
      focus: scope ? active : null,
      scope: scope?.id,
      row: (container || active)?.dataset.ccSaleKey,
      position: container ? ccPaymentControls(container).indexOf(active) : -1,
      day: active?.matches("[data-cc-sale-group] > summary")
        ? active.closest("[data-cc-sale-group]")?.dataset.ccSaleGroup
        : undefined,
    });
  };
  const ccRestorePaymentView = (root, sales) => {
    const previous = ccPaymentSwaps.get(root);
    if (!previous) return;
    ccPaymentSwaps.delete(root);
    for (const item of sales.querySelectorAll("[data-cc-sale-group]")) {
      const open = previous.days.get(item.dataset.ccSaleGroup);
      if (open !== undefined && open !== item.open)
        ccSetDetails(item, open, true);
    }
    for (const button of sales.querySelectorAll("[data-cc-sale-detail]")) {
      const id = button.getAttribute("aria-controls");
      const composition = previous.details.get(button.dataset.ccSaleKey);
      if (!composition) continue;
      ccSetSaleDetail(button, true);
      document
        .getElementById(id)
        .querySelectorAll(".cc-ledger-composition")
        .forEach((item, index) => (item.open = Boolean(composition[index])));
    }
    ccApplyLedgerFilter(root);
    const { focus, scope, position, day, row } = previous;
    if (!focus || focus.isConnected || document.activeElement !== document.body)
      return;
    const rowControl =
      row &&
      [...sales.querySelectorAll("[data-cc-sale-key]")].find(
        (item) =>
          item.dataset.ccSaleKey === row && item.tagName === focus.tagName,
      );
    const rowBody =
      row &&
      position >= 0 &&
      [...sales.querySelectorAll(".cc-ledger-detail[data-cc-sale-key]")].find(
        (item) => item.dataset.ccSaleKey === row,
      );
    const controls = ccPaymentControls(
      row ? rowBody || null : document.getElementById(scope),
    );
    const dayHeader =
      day &&
      [...sales.querySelectorAll("[data-cc-sale-group]")]
        .find((item) => item.dataset.ccSaleGroup === day)
        ?.querySelector(":scope > summary");
    const filter = focus.dataset.ccLedgerFilter;
    const activeChip = sales.querySelector(
      '[data-cc-ledger-filter][aria-pressed="true"]',
    );
    const selectedFilter =
      filter &&
      (sales.querySelector(`[data-cc-ledger-filter="${CSS.escape(filter)}"]`) ||
        activeChip);
    const candidate =
      selectedFilter ||
      (!rowBody && rowControl) ||
      controls.find((control) => control.outerHTML === focus.outerHTML) ||
      controls[position] ||
      dayHeader;
    const closed = candidate?.closest("details:not([open])");
    const visible =
      candidate &&
      !candidate.closest(
        "[hidden], [inert], .cc-ledger-row[hidden] + .cc-ledger-detail",
      ) &&
      (!closed || candidate === closed.querySelector("summary"));
    const fallback =
      activeChip && !activeChip.closest("[hidden], [inert]")
        ? activeChip
        : root.querySelector('[role="tab"][aria-selected="true"]');
    (visible ? candidate : fallback)?.focus({ preventScroll: true });
  };
  const ccReset = (form, all) => {
    if (!form) return;
    if (all && form.elements.q) form.elements.q.value = "";
    form.elements.period.value = "all";
    for (const key of ["start", "end", "procedure", "doctor"])
      form.elements[key].value = "";
    for (const combo of form.querySelectorAll("[data-day-combo]")) {
      const label = combo.querySelector("[data-day-combo-value]");
      combo.querySelectorAll("[role=option]").forEach((opt) => {
        const reset = opt.dataset.value === "";
        opt.setAttribute("aria-selected", String(reset));
        if (reset) label.textContent = opt.querySelector("span").textContent;
      });
    }
    const clear = form.querySelector("[data-day-clear]");
    if (clear) clear.hidden = !form.elements.q.value;
    ccFilterState(form);
  };
  const ccMemoTriggers = new WeakMap();
  const ccCloseDetails = (detail, restoreFocus = true) => {
    if (!detail) return;
    if (detail.querySelector("[data-cc-memo-form].htmx-request")) return;
    ccDismissPop(detail);
    if (detail.matches("[data-cc-memo-detail]")) {
      detail.querySelector("form")?.reset();
      const message = detail.querySelector(".cc-form-message");
      if (message) message.replaceChildren();
    }
    if (restoreFocus) {
      const menu = detail
        .closest(".cc-memo-record")
        ?.querySelector("[data-cc-memo-menu]");
      (
        ccMemoTriggers.get(detail) ||
        menu ||
        detail.querySelector("summary")
      )?.focus({
        preventScroll: true,
      });
    }
    ccMemoTriggers.delete(detail);
  };
  const ccOpenMemo = (root, detail, trigger) => {
    if (!detail || root.querySelector("[data-cc-memo-form].htmx-request"))
      return;
    root.querySelectorAll("[data-cc-memo-detail][open]").forEach((other) => {
      ccCloseDetails(other, false);
    });
    ccMemoTriggers.set(detail, trigger);
    detail.open = true;
  };
  const ccBoardTransitions = new WeakMap();
  const ccDirectoryRetry = new WeakMap();
  const ccCloseChart = (root) => {
    if (!root.open || root.inert) return;
    ccCloseMemoMenu(root);
    if (
      !root.closest("#customer-chart-root") ||
      !document.getElementById("customer-list") ||
      runtime.reducedMotion()
    ) {
      root.close();
      return;
    }
    const translate = getComputedStyle(root).translate;
    root.inert = true;
    runtime
      .motion(
        root,
        "cc-chart-leave",
        [{ translate }, { translate: "100% 0" }],
        { duration: 260, easing: "ease-in", fill: "forwards" },
      )
      .then(() => {
        if (root.isConnected && root.open) root.close();
      });
  };
  const ccOpenFromBoard = (editor, url) => {
    const move = () => {
      ccBoardTransitions.set(editor, url);
      editor.close();
    };
    if (chartGuarded(editor)) chartAskClose(editor, move);
    else move();
  };
  // The chart save guard handles close first. Capture successful closes before
  // the editor's own cleanup releases its element listeners.
  document.addEventListener(
    "close",
    (event) => {
      const editor = $el(event.target);
      if (!editor?.matches("dialog[data-day-chart]")) return;
      const next = ccBoardTransitions.get(editor);
      if (next) {
        ccBoardTransitions.delete(editor);
        ccFromBoard = editor.dataset.dayChartRead;
        window.htmx.ajax("GET", next, { target: "#customer-chart-root" });
        return;
      }
      const root = ccChart();
      if (root?.open) {
        const visit = editor.dataset.dayChartVisit;
        const displayedVisit =
          visit && root.querySelector(`#cc-visit-${CSS.escape(visit)}`);
        ccFilter(
          root.querySelector('[data-cc-filters="visit"]'),
          displayedVisit ? visit : null,
        );
      }
    },
    true,
  );
  const ccInit = () => {
    const root = ccChart();
    if (!root) return;
    if (root !== ccCurrent) {
      ccCurrent = root;
      runtime.defer(
        root,
        "cc-payment-refresh",
        () => ccRefreshPayments(root),
        CC_PAYMENT_INTERVAL,
      );
      runtime.listen(root, "cc-payment-focus", window, "focus", () =>
        ccRefreshPayments(root),
      );
      runtime.listen(
        root,
        "cc-payment-visible",
        document,
        "visibilitychange",
        () => {
          if (!document.hidden) ccRefreshPayments(root);
        },
      );
      root.querySelectorAll(".cc-scroll").forEach((panel) => {
        runtime.listen(panel, "cc-scroll-shadow", panel, "scroll", () =>
          ccScrollShadow(panel),
        );
      });
      if (root.closest("#customer-chart-root")) {
        ccHistoryUrl = window.location.href;
        if (!window.history.state?.ccChart)
          window.history.pushState(
            { ccChart: true, ccLink: ccOpener?.getAttribute("href") },
            "",
          );
      }
      runtime.listen(
        root,
        "cc-close",
        root,
        "close",
        () => {
          runtime.cancel(root, "cc-payment-refresh");
          ccCloseMemoMenu(root);
          if (window.history.state?.ccChart) window.history.back();
          if (ccFromBoard) {
            const url = ccFromBoard;
            ccFromBoard = "";
            window.htmx.ajax("GET", url, { target: "#modal-root" });
          } else if (ccOpener?.isConnected) ccOpener.focus();
          ccOpener = null;
          ccCurrent = null;
        },
        { once: true },
      );
    }
    root.querySelectorAll("[data-cc-filters]").forEach(ccFilterState);
    ccExpandLabel(root);
    ccExpandLabel(root, "visits");
    const history = root.querySelector("[data-cc-focus]");
    if (history) {
      ccFocusVisit(root, history.dataset.ccFocus, history.dataset.ccFocusTask);
      history.removeAttribute("data-cc-focus");
      history.removeAttribute("data-cc-focus-task");
    }
    const sale = root.querySelector("[data-cc-pay-focus]");
    if (sale) {
      const id = sale.dataset.ccPayFocus;
      const form = root.querySelector('[data-cc-filters="pay"]');
      if (form?.dataset.ccCollectionVisit === id) {
        const state = form.dataset.ccCollectionFocus;
        delete form.dataset.ccCollectionFocus;
        delete form.dataset.ccCollectionVisit;
        ccFocusCollection(root, id, state);
      } else ccFocusSale(root, id);
      sale.removeAttribute("data-cc-pay-focus");
    }
  };
  document.addEventListener("click", (event) => {
    const el = $el(event.target);
    const directory = el?.closest("#customer-list");
    const listCalendar = document.querySelector(
      "#cc-list-filters [data-cc-date-fields][open]",
    );
    if (listCalendar && !listCalendar.contains(el)) listCalendar.open = false;
    if (el?.closest("[data-cc-list-retry]")) {
      const request = ccDirectoryRetry.get(directory);
      if (request instanceof HTMLFormElement) request.requestSubmit();
      else request?.click();
      return;
    }
    const opener = el?.closest("[data-cc-open]");
    if (opener) ccOpener = opener;
    const fromBoard = el?.closest("[data-cc-from-board]");
    if (fromBoard)
      ccOpenFromBoard(
        fromBoard.closest("dialog"),
        fromBoard.dataset.ccFromBoard,
      );
    const customerRow = el?.closest("[data-cc-customer-row]");
    if (
      customerRow &&
      !el.closest("a, button, input") &&
      !window.getSelection()?.toString()
    )
      customerRow.querySelector("a")?.click();

    const root = cc(el);
    const visitMemoBox = el?.closest("[data-cc-visit-memo] .cc-note-box");
    if (
      visitMemoBox &&
      !el.closest("button") &&
      !window.getSelection()?.toString()
    )
      visitMemoBox.querySelector(".cc-visit-memo-trigger")?.click();
    const ledgerRow = el?.closest(".cc-ledger-row");
    const hit =
      el?.closest("button") ??
      (ledgerRow && !el.closest("a") && !window.getSelection()?.toString()
        ? ledgerRow.querySelector("[data-cc-sale-detail]")
        : null);
    if (hit?.matches("[data-cc-agreement-zoom]")) {
      const body = hit.closest("dialog").querySelector(".cc-agreement-body");
      const zoomed = body.classList.toggle("is-zoomed");
      hit.textContent = zoomed ? "한 장 맞춤" : "확대";
      body.scrollTo(0, 0);
      return;
    }
    root?.querySelectorAll("[data-cc-pop][open]").forEach((detail) => {
      if (!detail.contains(el)) ccDismissPop(detail);
    });
    const calendar = hit?.closest("[data-cc-date-fields]");
    if (calendar && hit.dataset.ccMonth) {
      ccCalendarDraw(calendar, Number(hit.dataset.ccMonth));
      if (hit.disabled) calendar.querySelector('[data-cc-month="-1"]').focus();
      return;
    }
    if (calendar && hit.dataset.ccDay) {
      ccCalendarPick(hit);
      return;
    }
    if (!root) return;
    if (el.matches("dialog[data-cc-photo-viewer]")) return el.close();
    const summary = el.closest("summary");
    const detail = summary?.parentElement;
    if (detail instanceof HTMLDetailsElement && !event.defaultPrevented) {
      event.preventDefault();
      if (summary.getAttribute("aria-disabled") === "true") return;
      if (
        summary.hasAttribute("aria-expanded") &&
        detail.querySelector("[data-cc-disclosure-body]")
      ) {
        if (detail.matches("[data-cc-sale-group]")) {
          ccSetSaleDay(root, detail, !ccExpanded(summary));
          ccExpandLabel(root);
        } else ccSetDetails(detail, !ccExpanded(summary));
      } else if (detail.matches("[data-cc-memo-detail]")) {
        if (detail.open) ccCloseDetails(detail);
        else ccOpenMemo(root, detail, summary);
      } else if (detail.open && detail.matches("[data-cc-pop]"))
        ccCloseDetails(detail);
      else detail.open = !detail.open;
      return;
    }
    if (!hit) return;
    if (hit.matches("[data-cc-photo-open]"))
      return ccOpenPhotoViewer(root, hit);
    if (hit.dataset.ccPhotoStep)
      return ccStepPhoto(
        hit.closest("dialog"),
        Number(hit.dataset.ccPhotoStep),
      );

    const form = root.querySelector(
      el.closest("#cc-panel-pay")
        ? '[data-cc-filters="pay"]'
        : '[data-cc-filters="visit"]',
    );
    if (hit.matches("[data-cc-close]")) ccCloseChart(root);
    else if (hit.dataset.ccTab) ccTab(root, hit.dataset.ccTab, true);
    else if (hit.dataset.ccMemoOpen) {
      const detail = hit
        .closest(".cc-memo-record")
        ?.querySelector(
          `[data-cc-memo-detail="${CSS.escape(hit.dataset.ccMemoOpen)}"]`,
        );
      const menu = detail
        ?.closest(".cc-memo-record")
        ?.querySelector("[data-cc-memo-menu]");
      ccOpenMemo(root, detail, menu);
    } else if (hit.hasAttribute("data-cc-memo-body")) {
      if (ccExpanded(hit) && hit.hasAttribute("data-cc-memo-body-edit")) {
        if (root.querySelector("[data-cc-memo-detail][open]")) return;
        const detail = hit
          .closest(".cc-memo-record")
          .querySelector(".cc-memo-edit");
        ccOpenMemo(root, detail, hit);
      } else hit.setAttribute("aria-expanded", String(!ccExpanded(hit)));
    } else if (hit.matches("[data-cc-pop-close]"))
      ccCloseDetails(hit.closest("details"));
    else if (hit.dataset.ccCopy) {
      Promise.resolve()
        .then(() => navigator.clipboard.writeText(hit.dataset.ccCopy))
        .then(
          () => ccToast(root, "ok"),
          () => ccToast(root, "error"),
        );
    } else if (hit.matches("[data-cc-visit-toggle], [data-cc-arrow]")) {
      const row = hit.closest("[data-cc-visit]");
      ccOpenVisit(row, !row.classList.contains("cc-visit-open"), {
        reveal: true,
      });
      ccExpandLabel(root, "visits");
    } else if (hit.matches("[data-cc-ticket-toggle]"))
      hit.setAttribute("aria-expanded", String(!ccExpanded(hit)));
    else if (hit.dataset.ccCardStep) ccMoveCard(hit);
    else if (hit.dataset.ccExpand === "visits") {
      const open = !ccExpandLabel(root, "visits");
      root.querySelectorAll(ccVisitToggles).forEach((button) => {
        ccOpenVisit(button.closest("[data-cc-visit]"), open, {
          duration: ccDisclosureDuration(open),
        });
      });
      ccExpandLabel(root, "visits");
    } else if (hit.dataset.ccExpand === "sales") {
      const open = !ccExpandLabel(root);
      root.querySelectorAll(ccLedgerDates).forEach((group) => {
        ccSetSaleDay(root, group, open);
      });
      ccExpandLabel(root);
    } else if (hit.dataset.ccLedgerFilter) {
      ccApplyLedgerFilter(root, hit.dataset.ccLedgerFilter, true);
    } else if (hit.hasAttribute("data-cc-sale-detail")) {
      if (ccExpanded(hit)) ccSetSaleDetail(hit, false);
      else ccOpenSaleDetails(root, [hit]);
    } else if (hit.dataset.ccSaleOriginal) {
      ccFocusOriginalSale(root, hit.dataset.ccSaleOriginal);
    } else if (hit.dataset.ccReset) {
      ccReset(form, hit.dataset.ccReset === "all");
      ccFilter(form);
      if (hit.dataset.ccReset === "all") form.elements.q.focus();
      else form.querySelector("summary").focus();
    } else if (hit.matches("[data-cc-retry]"))
      ccFilter(form, hit.dataset.ccRetry || null);
    else if (hit.hasAttribute("data-cc-memo-toggle"))
      ccSetMemoDisclosure(hit, !ccExpanded(hit));
    else if (hit.dataset.ccUnpaidLink || hit.dataset.ccDueLink) {
      ccTab(root, "pay");
      const state = hit.dataset.ccDueLink ? "due" : "unpaid";
      const id = hit.dataset.ccDueLink || hit.dataset.ccUnpaidLink;
      const expected = hit.getAttribute("aria-controls")?.split(/\s+/) ?? [];
      const pay = root.querySelector('[data-cc-filters="pay"]');
      if (pay?.dataset.ccCollectionVisit) {
        delete pay.dataset.ccCollectionFocus;
        delete pay.dataset.ccCollectionVisit;
        window.htmx.trigger(pay, "htmx:abort");
      }
      if (ccFocusCollection(root, id, state, expected)) return;
      if (!pay) return;
      ccReset(pay, true);
      pay.dataset.ccCollectionFocus = state;
      pay.dataset.ccCollectionVisit = id;
      ccFilter(pay, id);
    } else if (hit.dataset.ccCross) {
      const {
        ccCross: destination,
        ccTarget: id,
        ccTask: taskId,
      } = hit.dataset;
      ccTab(root, destination, true);
      if (destination === "visit") {
        if (ccFocusVisit(root, id, taskId)) return;
      } else if (ccFocusSale(root, id)) return;
      const target = root.querySelector(`[data-cc-filters="${destination}"]`);
      if (target) {
        ccReset(target, true);
        ccFilter(target, id, taskId);
      }
    }
  });
  document.addEventListener(
    "toggle",
    (event) => {
      const element = $el(event.target);
      if (element?.matches("[data-cc-date-fields][open]"))
        ccCalendarDraw(element);
      const root = cc(element);
      if (!root) return;
      if (!element.matches("[data-cc-memo-detail]")) return;
      const section = element.closest("#cc-memo-summary");
      const add = section?.querySelector("[data-cc-memo-add]");
      const addTrigger = add?.querySelector("summary");
      if (addTrigger) {
        const blocked = !!section.querySelector("[data-cc-memo-detail][open]");
        addTrigger.setAttribute("aria-disabled", String(blocked));
      }
      if (element.open) {
        const textarea = element.querySelector("textarea");
        if (textarea) {
          textarea.focus();
          if (element.matches(".cc-memo-edit")) {
            const end = textarea.value.length;
            textarea.setSelectionRange(end, end);
          }
        } else
          (
            element.querySelector("[name=important]") ||
            element.querySelector("[data-cc-pop-close]")
          )?.focus();
      }
    },
    true,
  );
  const ccSearch = (e) => {
    const field = $el(e.target);
    if (!field?.matches('[data-cc-filters] [name="q"]') || e.isComposing)
      return;
    const form = field.form;
    runtime.defer(form, "cc-search", () => ccFilter(form), 180);
  };
  runtime.listen(document, "cc-search-input", document, "input", ccSearch);
  document.addEventListener("compositionend", ccSearch);
  document.addEventListener("change", (event) => {
    const field = $el(event.target);
    if (field?.matches("#cc-list-filters [name=kind]")) {
      const query = field.form.elements.q;
      const list = `cc-staff-${field.value}`;
      if (document.getElementById(list)) query.setAttribute("list", list);
      else query.removeAttribute("list");
    }
    if (
      field?.matches(
        "[data-cc-filters] [name=procedure], [data-cc-filters] [name=doctor], [data-cc-filters] [name=period]",
      )
    )
      ccFilter(field.form);
  });
  function ccAgreementImageState(event) {
    const image = $el(event.target);
    if (!image?.matches("[data-cc-agreement-image]")) return;
    const viewer = image.closest("dialog");
    const loaded = event.type === "load" && image.naturalWidth > 0;
    viewer.querySelector("[data-cc-agreement-zoom]").disabled = !loaded;
    viewer.querySelector("[data-cc-agreement-print]").disabled = !loaded;
    viewer.querySelector("[data-cc-agreement-error]").hidden = loaded;
    image.hidden = !loaded;
  }
  document.addEventListener("load", ccAgreementImageState, true);
  document.addEventListener("error", ccAgreementImageState, true);
  function ccAgreementPrintAfterRequest(event) {
    if (event.detail?.xhr?.getResponseHeader?.("X-Day-Agreement-Print") !== "1")
      return;
    const button = $el(event.detail.elt);
    if (
      button?.matches("[data-cc-agreement-print]") &&
      button.closest("#cc-agreement-viewer[open]")
    )
      window.print();
  }
  document.addEventListener("htmx:afterRequest", ccAgreementPrintAfterRequest);
  document.addEventListener("keydown", (event) => {
    const el = $el(event.target);
    const root = cc(el);
    const viewer = el?.closest("[data-cc-photo-viewer][open]");
    if (viewer) {
      const offset = { ArrowLeft: -1, ArrowRight: 1 }[event.key];
      if (offset !== undefined) {
        event.preventDefault();
        ccStepPhoto(viewer, offset);
      }
      return;
    }
    if (event.key === "Escape" && !event.defaultPrevented) {
      const detail =
        el?.closest(
          "[data-cc-date-fields][open], [data-cc-memo-detail][open], [data-cc-pop][open]",
        ) ||
        root?.querySelector("[data-cc-pop][open]") ||
        el
          ?.closest("#customer-list")
          ?.querySelector("[data-cc-date-fields][open]");
      if (detail) {
        event.preventDefault();
        ccCloseDetails(detail);
      }
    }
    if (!root || !el.matches('[role="tab"][data-cc-tab]')) return;
    const tabs = [...root.querySelectorAll('[role="tab"][data-cc-tab]')];
    const current = tabs.indexOf(el);
    const offset = {
      ArrowLeft: -1,
      ArrowRight: 1,
      Home: -current,
      End: tabs.length - current - 1,
    }[event.key];
    if (offset === undefined) return;
    event.preventDefault();
    ccTab(
      root,
      tabs[(current + offset + tabs.length) % tabs.length].dataset.ccTab,
      true,
    );
  });
  window.addEventListener(
    "popstate",
    (event) => {
      const link = event.state?.ccLink;
      if (link && !ccCurrent?.open) {
        const opener = document.querySelector(
          `#customer-list [data-cc-open][href="${CSS.escape(link)}"]`,
        );
        if (opener) {
          event.stopImmediatePropagation();
          opener.click();
        }
        return;
      }
      if (window.location.href !== ccHistoryUrl || event.state?.ccChart) return;
      // Closing the chart changes the history entry at the same URL. Keep the
      // existing directory and its focus instead of asking HTMX to reload it.
      event.stopImmediatePropagation();
      ccHistoryUrl = "";
      if (ccCurrent?.open) ccCurrent.close();
    },
    true,
  );
  document.addEventListener("htmx:afterSwap", (event) => {
    const sales = event.detail?.elt;
    if (sales?.id === "cc-sale-groups") {
      const root = cc(sales);
      ccRestoreCard(root);
      const states = ccSaleDayStates.get(root);
      if (states)
        sales.querySelectorAll("[data-cc-sale-group]").forEach((detail) => {
          const open = states.get(detail.dataset.ccSaleGroup);
          if (open !== undefined && open !== detail.open)
            ccSetDetails(detail, open, true);
        });
      if (ccPaymentSwaps.has(root)) ccRestorePaymentView(root, sales);
      else ccApplyLedgerFilter(root);
    }
    ccInit();
    if (event.detail?.elt?.matches?.("[data-cc-info]")) {
      const info = event.detail.elt;
      if (!info.querySelector("[data-cc-profile-poll]")) {
        const focus =
          info.querySelector("[data-cc-profile-message]:not([hidden])") ??
          info.querySelector("#cc-profile-name, [data-cc-profile-open]");
        focus?.focus({ preventScroll: true });
      }
    }
    if (event.detail?.elt?.matches?.("[data-cc-visit-memo]")) {
      const memo = event.detail.elt;
      if (
        !event.detail.requestConfig?.elt?.matches?.("[data-cc-visit-memo-poll]")
      )
        memo
          .querySelector("textarea, .cc-visit-memo-trigger")
          ?.focus({ preventScroll: true });
    }
    if (event.detail?.elt?.id === "customer-list") {
      const source = event.detail.requestConfig?.elt;
      const target = source?.matches?.("[data-cc-list-page]")
        ? "h1"
        : '[name="q"]';
      event.detail.elt.querySelector(target)?.focus();
    }
    const form = event.detail?.elt?.closest?.("[data-cc-memo-form]");
    if (
      form?.isConnected &&
      form.querySelector(".cc-form-message")?.textContent.trim()
    )
      form.querySelector("textarea")?.focus();
  });
  document.addEventListener("htmx:beforeSwap", (event) => {
    const { target, xhr, requestConfig } = event.detail || {};
    if (target?.id === "cc-sale-groups" && xhr?.status === 200) {
      const root = cc(target);
      const digest = xhr.getResponseHeader("X-Day-Customer-Payments");
      if (root && digest) {
        if (requestConfig?.triggeringEvent?.type === "cc:refresh-payments") {
          if (ccPaymentDigests.get(root) === digest) {
            event.detail.shouldSwap = false;
            return;
          }
          ccRememberPaymentView(root, target);
        }
        root.dataset.ccActiveCard =
          root.querySelector('[data-cc-card-side="current"]')?.dataset
            .ccCardId || "";
        ccPaymentDigests.set(root, digest);
      }
    }
    if (
      xhr?.getResponseHeader("X-Day-Customer-Memo-Error") === "true" ||
      xhr?.getResponseHeader("X-Day-Visit-Memo-Error") === "true" ||
      xhr?.getResponseHeader("X-Day-Customer-Profile-Error") === "true"
    ) {
      event.detail.shouldSwap = true;
      event.detail.isError = false;
    }
  });
  document.addEventListener("change", (event) => {
    const option = event.target;
    if (!(option instanceof HTMLInputElement)) return;
    const category = option.dataset.ccProfileCategoryOption;
    if (!category) return;
    const group = option.closest("[data-cc-profile-categories]");
    const badge = group?.querySelector(
      `[data-cc-profile-category="${CSS.escape(category)}"]`,
    );
    if (badge) badge.hidden = !option.checked;
    if (openPop && group?.contains(openPop.pop))
      placePop(openPop.pop, openPop.trigger);
  });
  document.addEventListener("click", (event) => {
    const remove = $el(event.target)?.closest(
      "[data-cc-profile-category-remove]",
    );
    if (!remove) return;
    const category = remove.closest("[data-cc-profile-category]")?.dataset
      .ccProfileCategory;
    if (!category) return;
    const group = remove.closest("[data-cc-profile-categories]");
    const option = group?.querySelector(
      `[data-cc-profile-category-option="${CSS.escape(category)}"]:checked:not(:disabled)`,
    );
    if (!option) return;
    group.querySelector("[data-day-pop]")?.focus({ preventScroll: true });
    option.click();
  });
  const ccProfileError = (info, text) => {
    const message = info?.querySelector("[data-cc-profile-message]");
    const banner = message?.querySelector(".ms-banner");
    if (!banner) return;
    banner.classList.remove("ms-banner--neutral");
    banner.classList.add("ms-banner--danger");
    banner.setAttribute("role", "alert");
    banner.textContent = text;
    message.hidden = false;
    message.focus({ preventScroll: true });
  };
  const ccProfileBusy = (form, busy) => {
    if (!form?.matches?.("#cc-info-form")) return;
    form.querySelector("fieldset").disabled = busy;
    form.querySelector("[data-cc-profile-cancel]").disabled = busy;
    form.setAttribute("aria-busy", String(busy));
  };
  document.addEventListener("cc:profile-failed", (event) => {
    const info = event.target;
    if (!info?.matches?.("[data-cc-info]")) return;
    info.querySelector("[data-cc-profile-poll]")?.remove();
    const form = info.querySelector("#cc-info-form");
    if (!form) return;
    ccProfileBusy(form, false);
    form.querySelector("button[type=submit]").disabled = false;
    ccProfileError(info, event.detail.message);
  });
  const ccMemoBusy = (event, busy) => {
    const form = event.detail?.elt;
    if (!form?.matches?.("[data-cc-memo-form]")) return;
    const submit = form.querySelector("button[type=submit]");
    if (submit) submit.disabled = busy;
    if (
      !busy &&
      event.detail?.xhr?.getResponseHeader("X-Day-Customer-Memo-Error") ===
        "true"
    )
      form.querySelector("textarea")?.focus();
  };
  runtime.listen(
    document,
    "cc-memo-busy-start",
    document,
    "htmx:beforeSend",
    (event) => {
      ccMemoBusy(event, true);
      ccProfileBusy(event.detail.elt, true);
      const directory = event.detail.elt?.closest?.("#customer-list");
      if (directory && event.detail.elt.matches("[data-cc-list-read]"))
        directory.querySelector("[data-cc-list-error]").hidden = true;
      const photoError = event.detail.elt
        ?.closest?.("[data-cc-visit-photos]")
        ?.querySelector("[data-cc-visit-photo-error]");
      if (photoError) photoError.hidden = true;
    },
  );
  runtime.listen(
    document,
    "cc-memo-busy-end",
    document,
    "htmx:afterRequest",
    (event) => {
      ccMemoBusy(event, false);
      ccProfileBusy(event.detail.elt, false);
    },
  );
  const ccRequestError = (event) => {
    const el = event.detail?.elt;
    const photoError = el
      ?.closest?.("[data-cc-visit-photos]")
      ?.querySelector("[data-cc-visit-photo-error]");
    if (photoError) photoError.hidden = false;
    if (el?.matches?.("[data-cc-list-read]")) {
      const directory = el.closest("#customer-list");
      if (directory) {
        ccDirectoryRetry.set(directory, el);
        directory.querySelector("[data-cc-list-error]").hidden = false;
      }
    }
    if (el?.matches?.("[data-cc-filters]"))
      document
        .querySelector(el.getAttribute("hx-target"))
        ?.querySelector(".cc-panel-error")
        ?.removeAttribute("hidden");
    if (el?.matches?.("[data-cc-profile-action]")) {
      ccProfileError(
        el.closest("[data-cc-info]"),
        el.matches("form")
          ? "저장하지 못했어요. 다시 시도해 주세요."
          : "고객 정보를 열지 못했어요. 다시 시도해 주세요.",
      );
    }
    if (el?.matches?.("[data-cc-memo-form], [data-cc-visit-memo-action]")) {
      const message = (el.closest("[data-cc-visit-memo]") || el).querySelector(
        ".cc-form-message",
      );
      if (message) {
        message.hidden = false;
        message.textContent = el.matches("form")
          ? "저장하지 못했어요. 다시 시도해 주세요."
          : "메모를 열지 못했어요. 다시 시도해 주세요.";
      }
    }
  };
  document.addEventListener("htmx:responseError", ccRequestError);
  document.addEventListener("htmx:sendError", ccRequestError);
  document.addEventListener("htmx:timeout", ccRequestError);
  const ccMemoSwaps = new WeakMap();
  document.addEventListener("htmx:oobBeforeSwap", (event) => {
    const section = event.detail?.target;
    if (section?.id !== "cc-memo-summary") return;
    const openDetail = section.querySelector("[data-cc-memo-detail][open]");
    const focus = ccMemoTriggers.get(openDetail) || document.activeElement;
    ccMemoSwaps.set(section, {
      more: Boolean(
        section.querySelector('[data-cc-memo-toggle][aria-expanded="true"]'),
      ),
      expanded: [
        ...section.querySelectorAll(
          '[data-cc-memo-body][aria-expanded="true"]',
        ),
      ].map((button) => button.closest(".cc-memo-record").id),
      restoreFocus: Boolean(openDetail) || section.contains(focus),
      memoId: focus?.closest(".cc-memo-record")?.id,
      focusBody: focus?.hasAttribute("data-cc-memo-body"),
    });
  });
  document.addEventListener("htmx:oobAfterSwap", (event) => {
    const target = event.detail?.target;
    if (target?.id === "cc-toasts") showToasts(target);
    const previous = ccMemoSwaps.get(target);
    if (!previous) return;
    ccMemoSwaps.delete(target);
    const section = document.getElementById(target.id);
    if (!section) return;
    const more = section?.querySelector("[data-cc-memo-toggle]");
    if (more) ccSetMemoDisclosure(more, previous.more, true);
    for (const id of previous.expanded) {
      document
        .getElementById(id)
        ?.querySelector("[data-cc-memo-body]")
        ?.setAttribute("aria-expanded", "true");
    }
    if (!previous.restoreFocus) return;
    const record = previous.memoId && document.getElementById(previous.memoId);
    const trigger =
      record &&
      !record.closest("[hidden], [inert]") &&
      record.querySelector(
        previous.focusBody ? "[data-cc-memo-body]" : "[data-cc-memo-menu]",
      );
    (trigger || section.querySelector("[data-cc-memo-add] > summary"))?.focus({
      preventScroll: true,
    });
  });
  document.addEventListener("DOMContentLoaded", ccInit);

  // ── 고객 문진 웹(DAY-SPEC-007 고침 6 · 고침 22 「문진 v2」 · 시안 questionnaire-v2 qv2.js) ──────────
  // 고객 자기 휴대폰 · 태블릿 · 로그인 없음 · 토큰 = 주소 # 뒤(서버로 안 감) → 헤더 X-Questionnaire-Token 으로만.
  // ① 불러오기 → 시작(인사 · 언어 · 동의 — 필수 동의 전 [시작] 꺼짐 · F45) → 1 기본 정보 → 2 시술 정보 →
  // 3 건강 정보 [제출] → 4 끝(머리 n / 4). [다음] 은 늘 켜짐 — 누르면 빠진 필수 칸 빨강 · 그 쪽에 머문다.
  // 질문 · 선택지 · 약관 = KOS 양식 그대로 — DAY 는 쪽 나눔(한국어 질문 제목) · 순서 · 필수(화면만)만 정한다(F13).
  // 쓰던 답은 브라우저에 저장하지 않는다. 글자 = data-day-q-text · 양식 · 약관 글자 = KOS 응답(translsMap).
  const Q_TOKEN = /^[A-Za-z0-9_-]{43}$/;
  const Q_SCREEN_CODES = new Set([
    "q_expired",
    "q_canceled",
    "q_submitted",
    "q_submitting",
    "q_not_found",
  ]);
  const Q_NONE = "없음";
  const Q_ETC = "기타";
  // 쪽 묶음 = KOS 질문 한국어 원문 제목 전체 비교(D 결정 ④ · 메신저와 같은 방식)
  const Q_EMAIL = "이메일";
  const Q_MESSENGER = "사용 중인 메신저 (복수 선택 가능)";
  const Q_VISIT = "방문 유형";
  const Q_LANGS = "사용 가능한 언어";
  // 2 시술 정보 = 원하시는 시술 · 예산 · 언어 · 통역(F44 · F47) — 못 묶은 질문은 이 쪽 끝에 그대로(잃지 않음)
  const Q_TREAT = [
    "원하시는 시술 (복수 선택 가능)",
    "대략적인 시술 예산",
    Q_LANGS,
    "상담 시 통역이 필요하신가요?",
  ];
  // 3 건강 정보 = 8개 · 모두 필수(F19) — 과거 시술력도 여기(확정 구성)
  const Q_HEALTH = [
    "과거 시술력 (복수 선택 가능)",
    "질환",
    "복용 약물",
    "알레르기",
    "임신 / 수유 중이신가요?",
    "켈로이드 체질이신가요?",
    "신체 내 금속장치",
    "지혈 장애가 있으신가요?",
  ];
  // KOS 질문들(양식 차례) → DAY 쪽. 이메일 = 기본 정보 칸 값으로 답(화면엔 질문 없음 · D 결정 ②) ·
  // 메신저 · 방문 유형 = 기본 정보 · 건강 = 복수 먼저 · 이지선다(하나 고르기)는 아래(F32)
  // 제목 비교 = 뜻을 바꾸지 않는 차이만 무시(검수 3 W3) — 전각/반각(NFKC) · 띄어쓰기(「/」 앞뒤 포함) · 끝 물음표
  const qNorm = (title) =>
    String(title ?? "")
      .normalize("NFKC")
      .replace(/\s+/g, "")
      .replace(/\?+$/, "");
  const qIs = (q, title) => qNorm(q.title) === qNorm(title);
  const qPlace = (qs) => {
    const email = qs.find((q) => qIs(q, Q_EMAIL) && q.input) || null;
    const messenger =
      qs.find((q) => qIs(q, Q_MESSENGER) && !q.input && q !== email) || null;
    const used = new Set([email, messenger]);
    const take = (titles) =>
      qs.filter((q) => !used.has(q) && titles.some((t) => qIs(q, t)));
    const visit = take([Q_VISIT]);
    visit.forEach((q) => used.add(q));
    const health = take(Q_HEALTH);
    health.forEach((q) => used.add(q));
    const treat = take(Q_TREAT);
    treat.forEach((q) => used.add(q));
    return {
      email,
      messenger,
      basic: visit,
      treat: [...treat, ...qs.filter((q) => !used.has(q))],
      health: [
        ...health.filter((q) => !q.single),
        ...health.filter((q) => q.single),
      ],
    };
  };
  // 국가번호 · 휴대폰 자리 표시 = 그 국가번호 묶음 꼴(한국 = 예약 등록 칸과 같은 「010-0000-0000」 · 시안 phoneHint)
  const Q_DIAL_LEN = { 82: 11, 886: 10, 81: 11, 86: 11, 852: 8, 1: 10, 61: 10 };
  const qPhoneHint = (cc) =>
    cc === "82"
      ? "010-0000-0000"
      : Q_DIAL_LEN[cc]
        ? phoneFormat(cc, "0".repeat(Q_DIAL_LEN[cc]))
        : "";
  // 화면 아이콘 = templates/icons.html 그대로(문진은 JS 가 그려 매크로를 못 씀)
  const Q_ICONS = {
    "calendar-days": [
      "0 0 16 16",
      1,
      "M5.33333 1.33333V3.33333M10.6667 1.33333V3.33333M2 6H14M5.33333 8.66667H5.34M8 8.66667H8.00667M10.6667 8.66667H10.6733M5.33333 11.3333H5.34M8 11.3333H8.00667M10.6667 11.3333H10.6733M3.33333 2H12.6667C13.403 2 14 2.59695 14 3.33333V12.6667C14 13.403 13.403 14 12.6667 14H3.33333C2.59695 14 2 13.403 2 12.6667V3.33333C2 2.59695 2.59695 2 3.33333 2Z",
    ],
    "chevron-left": ["0 0 20 20", 1.5, "M12.5 15L7.5 10L12.5 5"],
    "chevron-right": ["0 0 20 20", 1.5, "M7.5 15L12.5 10L7.5 5"],
    "chevron-down-20": ["0 0 20 20", 1.5, "M5 7.5L10 12.5L15 7.5"],
    check: ["0 0 12 12", 1, "M10 3L4.5 8.5L2 6"],
    x: ["0 0 24 24", 2, "M18 6L12 12M12 12L6 18M12 12L6 6M12 12L18 18"],
  };
  // 메신저 브랜드 아이콘(SPEC-007 고침 22 · 시안 qv2-sns.js · F38 · F39) — Simple Icons 13.21.0 경로(CC0 · static/SIMPLE-ICONS-LICENSE.txt) ·
  // 색 = 각 브랜드 고유색(DS 토큰 밖 예외 · F38). 열쇠 = KOS 선택지 한국어 원문 제목. 없으면(「없음」 등) 아이콘 자리만 비운다
  const Q_SNS = {
    카카오톡: [
      "#FFCD00",
      "M22.125 0H1.875C.8394 0 0 .8394 0 1.875v20.25C0 23.1606.8394 24 1.875 24h20.25C23.1606 24 24 23.1606 24 22.125V1.875C24 .8394 23.1606 0 22.125 0zM12 18.75c-.591 0-1.1697-.0413-1.7317-.1209-.5626.3965-3.813 2.6797-4.1198 2.7225 0 0-.1258.0489-.2328-.0141s-.0876-.2282-.0876-.2282c.0322-.2198.8426-3.0183.992-3.5333-2.7452-1.36-4.5701-3.7686-4.5701-6.5135C2.25 6.8168 6.6152 3.375 12 3.375s9.75 3.4418 9.75 7.6875c0 4.2457-4.3652 7.6875-9.75 7.6875zM8.0496 9.8672h-.8777v3.3417c0 .2963-.2523.5372-.5625.5372s-.5625-.2409-.5625-.5372V9.8672h-.8777c-.3044 0-.552-.2471-.552-.5508s.2477-.5508.552-.5508h2.8804c.3044 0 .552.2471.552.5508s-.2477.5508-.552.5508zm10.9879 2.9566a.558.558 0 0 1 .108.4167.5588.5588 0 0 1-.2183.371.5572.5572 0 0 1-.3383.1135.558.558 0 0 1-.4493-.2236l-1.3192-1.7479-.1952.1952v1.2273a.5635.5635 0 0 1-.5627.5628.563.563 0 0 1-.5625-.5625V9.3281c0-.3102.2523-.5625.5625-.5625s.5625.2523.5625.5625v1.209l1.5694-1.5694c.0807-.0807.1916-.1252.312-.1252.1404 0 .2814.0606.3871.1661.0985.0984.1573.2251.1654.3566.0082.1327-.036.2542-.1241.3425l-1.2818 1.2817 1.3845 1.8344zm-8.3502-3.5023c-.095-.2699-.3829-.5475-.7503-.5557-.3663.0083-.6542.2858-.749.5551l-1.3455 3.5415c-.1708.5305-.0217.7272.1333.7988a.8568.8568 0 0 0 .3576.0776c.2346 0 .4139-.0952.4678-.2481l.2787-.7297 1.7152.0001.2785.7292c.0541.1532.2335.2484.4681.2484a.8601.8601 0 0 0 .3576-.0775c.1551-.0713.3041-.2681.1329-.7999l-1.3449-3.5398zm-1.3116 2.4433l.5618-1.5961.5618 1.5961H9.3757zm5.9056 1.3836c0 .2843-.2418.5156-.5391.5156h-1.8047c-.2973 0-.5391-.2314-.5391-.5156V9.3281c0-.3102.2576-.5625.5742-.5625s.5742.2523.5742.5625v3.3047h1.1953c.2974 0 .5392.2314.5392.5156z",
    ],
    라인: [
      "#00C300",
      "M19.365 9.863c.349 0 .63.285.63.631 0 .345-.281.63-.63.63H17.61v1.125h1.755c.349 0 .63.283.63.63 0 .344-.281.629-.63.629h-2.386c-.345 0-.627-.285-.627-.629V8.108c0-.345.282-.63.63-.63h2.386c.346 0 .627.285.627.63 0 .349-.281.63-.63.63H17.61v1.125h1.755zm-3.855 3.016c0 .27-.174.51-.432.596-.064.021-.133.031-.199.031-.211 0-.391-.09-.51-.25l-2.443-3.317v2.94c0 .344-.279.629-.631.629-.346 0-.626-.285-.626-.629V8.108c0-.27.173-.51.43-.595.06-.023.136-.033.194-.033.195 0 .375.104.495.254l2.462 3.33V8.108c0-.345.282-.63.63-.63.345 0 .63.285.63.63v4.771zm-5.741 0c0 .344-.282.629-.631.629-.345 0-.627-.285-.627-.629V8.108c0-.345.282-.63.63-.63.346 0 .628.285.628.63v4.771zm-2.466.629H4.917c-.345 0-.63-.285-.63-.629V8.108c0-.345.285-.63.63-.63.348 0 .63.285.63.63v4.141h1.756c.348 0 .629.283.629.63 0 .344-.282.629-.629.629M24 10.314C24 4.943 18.615.572 12 .572S0 4.943 0 10.314c0 4.811 4.27 8.842 10.035 9.608.391.082.923.258 1.058.59.12.301.079.766.038 1.08l-.164 1.02c-.045.301-.24 1.186 1.049.645 1.291-.539 6.916-4.078 9.436-6.975C23.176 14.393 24 12.458 24 10.314",
    ],
    위챗: [
      "#07C160",
      "M8.691 2.188C3.891 2.188 0 5.476 0 9.53c0 2.212 1.17 4.203 3.002 5.55a.59.59 0 0 1 .213.665l-.39 1.48c-.019.07-.048.141-.048.213 0 .163.13.295.29.295a.326.326 0 0 0 .167-.054l1.903-1.114a.864.864 0 0 1 .717-.098 10.16 10.16 0 0 0 2.837.403c.276 0 .543-.027.811-.05-.857-2.578.157-4.972 1.932-6.446 1.703-1.415 3.882-1.98 5.853-1.838-.576-3.583-4.196-6.348-8.596-6.348zM5.785 5.991c.642 0 1.162.529 1.162 1.18a1.17 1.17 0 0 1-1.162 1.178A1.17 1.17 0 0 1 4.623 7.17c0-.651.52-1.18 1.162-1.18zm5.813 0c.642 0 1.162.529 1.162 1.18a1.17 1.17 0 0 1-1.162 1.178 1.17 1.17 0 0 1-1.162-1.178c0-.651.52-1.18 1.162-1.18zm5.34 2.867c-1.797-.052-3.746.512-5.28 1.786-1.72 1.428-2.687 3.72-1.78 6.22.942 2.453 3.666 4.229 6.884 4.229.826 0 1.622-.12 2.361-.336a.722.722 0 0 1 .598.082l1.584.926a.272.272 0 0 0 .14.047c.134 0 .24-.111.24-.247 0-.06-.023-.12-.038-.177l-.327-1.233a.582.582 0 0 1-.023-.156.49.49 0 0 1 .201-.398C23.024 18.48 24 16.82 24 14.98c0-3.21-2.931-5.837-6.656-6.088V8.89c-.135-.01-.27-.027-.407-.03zm-2.53 3.274c.535 0 .969.44.969.982a.976.976 0 0 1-.969.983.976.976 0 0 1-.969-.983c0-.542.434-.982.97-.982zm4.844 0c.535 0 .969.44.969.982a.976.976 0 0 1-.969.983.976.976 0 0 1-.969-.983c0-.542.434-.982.969-.982z",
    ],
    왓츠앱: [
      "#25D366",
      "M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 00-3.48-8.413Z",
    ],
  };
  function startQuestionnaire(main) {
    const root = main.querySelector("[data-day-q-root]");
    const conf = resJson(main.getAttribute("data-day-q-text")) || {};
    const api = main.getAttribute("data-day-q-api") || "";
    if (!root || !conf.text) return;
    const LANGS = conf.langs || [];
    const obj = (v) =>
      v && typeof v === "object" && !Array.isArray(v) ? v : {};
    const list = (v) =>
      Array.isArray(v) ? v.filter((x) => x && typeof x === "object") : [];
    const str = (v) => (v === null || v === undefined ? "" : String(v));
    const browserLang = () => {
      for (const raw of navigator.languages || []) {
        const l = String(raw).toLowerCase();
        if (l.startsWith("ko")) return "ko";
        if (l.startsWith("ja")) return "ja";
        if (["zh-tw", "zh-hk", "zh-mo"].includes(l) || l.startsWith("zh-hant"))
          return "zh-Hant";
        if (l.startsWith("zh")) return "zh-Hans";
        if (l.startsWith("id") || l.startsWith("in")) return "id";
        if (l.startsWith("en")) return "en";
      }
      return "en";
    };
    const qt = (key, lang, name = "") =>
      str((conf.text[key] || {})[lang] ?? (conf.text[key] || {}).en).replace(
        "{name}",
        name,
      );
    const tr = (item, field, lang, fallback) => {
      const t = obj(obj(obj(item.translsMap)[field]).translation)[lang];
      return typeof t === "string" && t.trim() ? t : fallback;
    };
    const node = (tag, cls, text) => {
      const n = document.createElement(tag);
      if (cls) n.className = cls;
      if (text !== undefined && text !== null) n.textContent = text;
      return n;
    };
    // 동작은 문서 위임(DAY 규칙 — 칸마다 리스너 안 붙임) — 그릴 때마다 새 표(acts)에 이 화면 줄 동작만 둔다
    const acts = new Map();
    let seq = 0;
    const bind = (el, type, fn) => {
      const id = String(++seq);
      el.setAttribute(`data-day-q-${type}`, id);
      acts.set(`${type}:${id}`, fn);
      return el;
    };
    const button = (cls, text, onClick) => {
      const b = node("button", cls, text);
      b.type = "button";
      return onClick ? bind(b, "click", onClick) : b;
    };
    const SVG = "http://www.w3.org/2000/svg";
    const svg = (viewBox, attrs) => {
      const s = document.createElementNS(SVG, "svg");
      for (const [k, v] of Object.entries({
        viewBox,
        "aria-hidden": "true",
        ...attrs,
      }))
        s.setAttribute(k, String(v));
      return s;
    };
    const icon = (name, size) => {
      const [vb, sw, d] = Q_ICONS[name];
      const s = svg(vb, {
        width: size,
        height: size,
        class: "day-ic",
        fill: "none",
        stroke: "currentColor",
        "stroke-width": sw,
        "stroke-linecap": "round",
        "stroke-linejoin": "round",
      });
      const p = document.createElementNS(SVG, "path");
      p.setAttribute("d", d);
      s.append(p);
      return s;
    };
    // 메신저 브랜드 아이콘 20px(F38 · F39) — 색 = path fill 속성(style 아님 · CSP 그대로)
    const brandIcon = (title) => {
      const ic = Q_SNS[title];
      if (!ic) return node("span", "day-q__sns day-q__sns--blank");
      const s = svg("0 0 24 24", {
        width: 20,
        height: 20,
        class: "day-q__sns",
      });
      const p = document.createElementNS(SVG, "path");
      p.setAttribute("d", ic[1]);
      p.setAttribute("fill", ic[0]);
      s.append(p);
      return s;
    };
    // 열린 고르기 판(국가번호 · 메신저 · 머리 언어 · 생년월일 달력) — 바깥 누르기 · Esc = 닫기
    // 고르기 · 체크 · 글자(change · input) = 열린 판을 조용히 닫고 그 동작 · 판 밖 빈 곳 누르기 = 닫고 다시 그림
    let closeOpen = null;
    let quietClose = null;
    for (const type of ["click", "change", "input"])
      document.addEventListener(type, (e) => {
        const t = e.target?.closest?.(`[data-day-q-${type}]`);
        if (t && root.contains(t)) {
          if (type === "change") quietClose?.();
          acts.get(`${type}:${t.getAttribute(`data-day-q-${type}`)}`)?.(t, e);
          return;
        }
        if (
          type === "click" &&
          !e.target?.closest?.(".day-q__pop, label, input")
        )
          closeOpen?.();
      });
    document.addEventListener("keydown", (e) => {
      if (e.key === "Escape") closeOpen?.();
    });
    const failOf = (status, code) => {
      if (
        status === 404 ||
        ["q_token_missing", "q_not_found", "q_token_format"].includes(code)
      )
        return { code, text: "invalid" };
      if (code === "q_expired") return { code, text: "expired" };
      if (code === "q_canceled") return { code, text: "canceled" };
      if (code === "q_submitted") return { code, text: "submitted" };
      if (code === "q_submitting")
        return { code, text: "submitting", action: "reopen" };
      if (status === 429) return { code, text: "rate", action: "retry" };
      return { code, text: "loadFailed", action: "retry" };
    };
    // 맨 위로 = 다른 화면 · 쪽으로 넘길 때만(고침 10 ⑤ ③ — 선택 · 체크로 다시 그릴 때는 위치 그대로)
    let view = 0;
    let shownView = -1;
    const shell = (...children) => {
      const box = node("div", "day-q__shell");
      box.append(...children.filter(Boolean));
      root.replaceChildren(box);
      if (view === shownView) return;
      shownView = view;
      window.scrollTo(0, 0);
    };
    const center = (...children) => {
      const c = node("div", "day-q__center");
      c.append(...children);
      return c;
    };
    const failScreen = (fail, lang, again) => {
      view += 1;
      closeOpen = quietClose = null;
      acts.clear();
      const msg = node("p", "day-q__fail");
      msg.textContent = qt(fail.text, lang).replace(/ · |・/, "\n");
      msg.setAttribute("data-code", fail.code || "");
      const c = center(msg);
      if (fail.action)
        c.append(
          button(
            "ms-btn ms-btn--primary ms-btn--l day-q__wide",
            qt(fail.action === "reopen" ? "reopen" : "retry", lang),
            again,
          ),
        );
      shell(c);
    };
    // 토큰은 읽은 뒤 주소창 · 방문 기록에서 지운다 — 새로고침용은 그 탭 sessionStorage 에만(BW7)
    const Q_KEY = "day-q-token";
    let token = window.location.hash.replace(/^#/, "");
    try {
      if (token) window.sessionStorage.setItem(Q_KEY, token);
      else token = window.sessionStorage.getItem(Q_KEY) || "";
    } catch {
      /* 저장소가 막힌 브라우저 — 주소의 토큰만 쓴다 */
    }
    if (window.location.hash)
      window.history.replaceState(
        null,
        "",
        window.location.pathname + window.location.search,
      );
    const load = () => {
      if (!Q_TOKEN.test(token))
        return failScreen(
          { code: "q_token_format", text: "invalid" },
          browserLang(),
          load,
        );
      view += 1;
      shell(center(node("span", "day-q__spin")));
      runtime
        .exchange(main, "q-load", api, {
          headers: { "X-Questionnaire-Token": token },
        })
        .then((res) => {
          if (!res.ok)
            return failScreen(
              failOf(res.status, str(res.data?.code)),
              browserLang(),
              load,
            );
          form(res.data || {});
        })
        .catch(() =>
          failScreen(
            { code: "error", text: "loadFailed", action: "retry" },
            browserLang(),
            load,
          ),
        );
    };

    function form(data) {
      const offered = (obj(data.language).options || []).filter((l) =>
        LANGS.includes(l),
      );
      const langs = offered.length ? offered : LANGS;
      const kosPages = list(obj(data.form).pages);
      const qs = [];
      kosPages.forEach((raw, kosPage) =>
        list(raw.questions).forEach((q) => {
          const answers = list(q.answers).map((a) => {
            const inputType = str(a.inputType) || "CHECK_BOX";
            return {
              raw: a,
              id: str(a.answerId ?? a.id),
              title: str(a.title),
              inputType,
              isSubText: a.isSubText === true,
              isInput: inputType === "INPUT_BOX",
            };
          });
          qs.push({
            raw: q,
            id: str(q.questionId ?? q.id),
            title: str(q.title),
            kosPage,
            answers,
            single:
              answers.length > 0 &&
              answers.every((a) => a.inputType.endsWith("SELECT_BOX")),
            input: answers.length === 1 && answers[0].isInput,
            required:
              q.required === true ||
              q.isRequired === true ||
              q.essential === true,
          });
        }),
      );
      const place = qPlace(qs);
      const healthSet = new Set(place.health);
      // 필수 = 화면만(D 결정 ③) — 건강 8 · 사용 가능한 언어 · KOS 가 필수라 한 질문
      const isReq = (q) => q.required || healthSet.has(q) || qIs(q, Q_LANGS);
      const pageQs = { p2: place.treat, p3: place.health };
      const ORDER = [
        "start",
        "basic",
        ...["p2", "p3"].filter((k) => pageQs[k].length),
        "thanks",
      ];
      const total = ORDER.length - 2 + 1; // 기본 · 시술 · 건강 + 끝
      const lastPage = ORDER[ORDER.length - 2];
      // 쪽 머리 = 그 쪽 질문이 가장 많이 온 KOS 쪽 제목(「머리 >> 설명」 · 같으면 앞 쪽)
      const headPageOf = (group) => {
        const count = new Map();
        for (const q of group)
          count.set(q.kosPage, (count.get(q.kosPage) || 0) + 1);
        let best = -1;
        for (const [k, n] of count)
          if (
            best < 0 ||
            n > count.get(best) ||
            (n === count.get(best) && k < best)
          )
            best = k;
        return kosPages[best] || null;
      };
      const heads = { p2: headPageOf(pageQs.p2), p3: headPageOf(pageQs.p3) };
      const agreements = list(data.agreements);
      // 고침 10 ④ — 국가번호 = 고르기 칸 · 목록 = 서버 dialOptions · region 있으면 외국어 화면 = Intl 나라 이름(고침 22)
      const dials = list(data.dialOptions)
        .map((o) => ({
          code: phoneDigits(str(obj(o).code)),
          label: str(obj(o).label),
          region: str(obj(o).region),
        }))
        .filter((o) => o.code);
      const p = obj(data.prefill);
      const ymd8 = str(p.dateOfBirth);
      const st = {
        lang: langs.includes(obj(data.language).code)
          ? obj(data.language).code
          : "en",
        step: "start",
        name: str(p.name),
        dob: /^\d{8}$/.test(ymd8)
          ? `${ymd8.slice(0, 4)}.${ymd8.slice(4, 6)}.${ymd8.slice(6)}`
          : "",
        gender: p.gender === "FEMALE" || p.gender === "MALE" ? p.gender : null,
        email: str(p.email),
        dial: dials.findIndex(
          (o) => o.code === phoneDigits(str(obj(p.phone).countryCode)),
        ),
        phone: phoneDigits(str(obj(p.phone).phoneNumber)),
        addr: str(p.address),
        addr2: str(p.addressDetail),
        picked: {},
        texts: {},
        agreed: {},
        tried: {},
        pop: null,
        cal: null,
        sending: false,
        submitErr: null,
      };
      const cc = () => (dials[st.dial] || {}).code || "";
      const t = (k) => qt(k, st.lang, str(data.customerName) || st.name);
      const label = (item, fallback) =>
        tr(item.raw, "title", st.lang, fallback);
      const agreementLabel = (a) => {
        const key = (conf.agreementKey || {})[st.lang];
        return key ? tr(a, "title", key, str(a.title)) : str(a.title);
      };
      const dialLabel = (o) => {
        if (st.lang === "ko" || !o.region) return o.label;
        try {
          const name = new Intl.DisplayNames([st.lang], {
            type: "region",
          }).of(o.region);
          return name && name !== o.region ? `+${o.code} ${name}` : o.label;
        } catch {
          return o.label;
        }
      };
      const isPicked = (q, a) => (st.picked[q.id] || []).includes(a.id);
      // 고침 10 ⑤ ④ — 복수 질문의 「없음」과 다른 답은 함께 켜지지 않는다(누른 쪽이 남고 반대쪽이 풀림)
      const toggle = (q, a) => {
        const cur = st.picked[q.id] || [];
        const had = cur.includes(a.id);
        if (q.single) {
          st.picked[q.id] = had ? [] : [a.id];
          return;
        }
        if (had) {
          st.picked[q.id] = cur.filter((x) => x !== a.id);
          return;
        }
        const none = new Set(
          q.answers.filter((x) => x.title === Q_NONE).map((x) => x.id),
        );
        st.picked[q.id] = [
          ...cur.filter((x) => (a.title === Q_NONE ? false : !none.has(x))),
          a.id,
        ];
      };
      // 고침 10 ⑤ ① — 메신저 「없음」 아닌 선택지 = 아이디 글 칸(isSubText 안 봄)
      const hasSub = (q, a) =>
        !a.isInput &&
        (a.isSubText || (q === place.messenger && a.title !== Q_NONE));
      const answered = (q) =>
        q.input
          ? str(st.texts[q.answers[0].id]).trim() !== ""
          : (st.picked[q.id] || []).length > 0;
      // 기본 정보 빠진 칸 — 이름 · 생년월일(꼴) · 성별 · 이메일(양식에 「이메일」 질문이 있을 때) · 번호 있으면 국가번호
      const missing = () => ({
        name: st.name.trim() === "",
        // 꼴 · 오늘 뒤 · 1900 전 = 빠짐(달력과 같은 범위 · 검수 3 W4)
        dob: !(
          resBirthYmd(st.dob) >= "1900-01-01" &&
          resBirthYmd(st.dob) <= resYmd(new Date())
        ),
        gender: st.gender === null,
        email: !!place.email && !/^[^\s@]+@[^\s@]+$/.test(st.email.trim()),
        cc: phoneDigits(st.phone) !== "" && cc() === "",
      });
      const missingQs = (k) =>
        (pageQs[k] || []).filter((q) => isReq(q) && !answered(q));
      const agreeOk = () =>
        agreements.every((a, i) => a.required !== true || st.agreed[i]);
      const textOf = (q, a) =>
        q === place.email ? st.email.trim() : str(st.texts[a.id]).trim();
      // 제출 answers = KOS 질문 id 그대로(쪽 나눔과 무관) · 이메일 = 「이메일」 질문 INPUT_BOX 답(D 결정 ②)
      const answersBody = () => {
        const out = [];
        for (const q of qs)
          for (const a of q.answers) {
            const text = textOf(q, a);
            if (a.isInput ? text === "" : !isPicked(q, a)) continue;
            out.push({
              ...a.raw,
              parentQuestionId: q.raw.questionId ?? q.raw.id,
              parentQuestionTitle: q.title,
              id: a.raw.answerId ?? a.raw.id,
              title: a.title,
              inputType: a.inputType,
              inputText: a.isInput ? text : "",
              subText: hasSub(q, a) ? text : "",
            });
          }
        return out;
      };

      // ── 부품 ──
      const reqBadge = () =>
        node("span", "ms-badge ms-badge--danger ms-badge--sm", t("required"));
      const lab = (text, req) => {
        const h = node("span", "day-q__lab");
        if (text) h.append(node("span", "", text));
        if (req) h.append(reqBadge());
        return h;
      };
      const input = (value, onInput, attrs = {}, error = false) => {
        const box = node("span", `ms-input${error ? " ms-input--error" : ""}`);
        const i = node("input");
        i.value = value;
        for (const [k, v] of Object.entries(attrs)) i.setAttribute(k, v);
        bind(i, "input", () => onInput(i.value, i));
        box.append(i);
        return box;
      };
      const field = (text, req, ...controls) => {
        const f = node("div", "day-q__field");
        f.append(lab(text, req), ...controls);
        return f;
      };
      const opt = (type, on, text, onChange, extra = "") => {
        const o = node("label", `day-q__opt${on ? " is-on" : ""}${extra}`);
        const c = node("input", type === "radio" ? "ms-radio" : "ms-checkbox");
        c.type = type;
        c.checked = on;
        bind(c, "change", onChange);
        o.append(c, node("span", "day-q__opt-t", text));
        return o;
      };
      const togglePop = (id) => () => {
        st.pop = st.pop === id ? null : id;
        st.cal = null;
        draw();
      };
      // 고르기 = DAY 고르기 부품 모양(day-combo) · 판은 칸 바로 아래(시안 qv2.js combo)
      const combo = (id, items, valueText, error, aria, onPick, ph = "") => {
        const box = node("div", "day-combo");
        box.setAttribute("data-day-q-pick", id);
        const trig = button(
          `day-combo__trigger${error ? " ms-input--error" : ""}`,
          undefined,
          togglePop(id),
        );
        trig.setAttribute("aria-haspopup", "listbox");
        trig.setAttribute("aria-expanded", String(st.pop === id));
        if (aria) trig.setAttribute("aria-label", aria);
        trig.append(
          node(
            "span",
            `day-combo__value${valueText ? "" : " is-placeholder"}`,
            valueText || ph,
          ),
          icon("chevron-down-20", 16),
        );
        box.append(trig);
        if (st.pop !== id) return box;
        const pop = node(
          "div",
          "day-pop day-pop--static day-combo__list day-q__pop",
        );
        pop.setAttribute("role", "listbox");
        for (const it of items) {
          const o = button("day-combo__opt", undefined, () => {
            st.pop = null;
            onPick(it);
            draw();
            root
              .querySelector(`[data-day-q-pick="${id}"] .day-combo__trigger`)
              ?.focus();
          });
          o.setAttribute("role", "option");
          o.setAttribute("aria-selected", String(!!it.on));
          o.disabled = !!it.disabled;
          if (it.brand !== undefined) o.append(brandIcon(it.brand));
          o.append(node("span", "", it.label), icon("check", 16));
          pop.append(o);
        }
        box.append(pop);
        return box;
      };
      const langPick = () => {
        const box = combo(
          "lang",
          langs.map((l) => ({
            l,
            label: (conf.names || {})[l] || l,
            on: l === st.lang,
          })),
          (conf.names || {})[st.lang] || st.lang,
          false,
          "Language",
          (it) => (st.lang = it.l),
        );
        box.classList.add("day-q__lang");
        return box;
      };
      // 머리 = 단계 n / 4 · 언어 고르기 · 진행 막대 → 쪽 제목(+ 설명) → 본문 → [이전] [다음]
      const frame = (n, head, body, nextLabel, onNext, onPrev) => {
        const top = node("div", "day-q__top");
        const row = node("div", "day-q__top-row");
        const step = node("span", "day-q__step");
        step.append(
          node("b", "", String(n)),
          document.createTextNode(` / ${total}`),
        );
        row.append(step, langPick());
        const bar = node("div", "day-q__bar");
        bar.setAttribute("role", "progressbar");
        bar.setAttribute("aria-valuemin", "0");
        bar.setAttribute("aria-valuemax", String(total));
        bar.setAttribute("aria-valuenow", String(n));
        const fill = node("div", "day-q__bar-fill");
        fill.style.width = `${Math.round((n / total) * 100)}%`;
        bar.append(fill);
        top.append(row, bar);
        const headBox = node("div", "day-q__head");
        headBox.append(node("h1", "day-q__title", head[0]));
        if (head[1]) headBox.append(node("p", "day-q__lead", head[1]));
        const body2 = node("div", "day-q__body");
        body2.append(...body.filter(Boolean));
        const foot = node("div", "day-q__foot");
        const next = button(
          "ms-btn ms-btn--primary ms-btn--l day-q__next",
          nextLabel,
          onNext,
        );
        next.disabled = st.sending;
        foot.append(
          button(
            "ms-btn ms-btn--outline ms-btn--l day-q__prev",
            t("prev"),
            onPrev,
          ),
          next,
        );
        shell(top, headBox, body2, foot);
      };
      // KOS 쪽 제목 「머리 >> 설명」 → [머리, 설명](번역 포함 · 고침 10 ⑤ ②)
      const pageHead = (pg) => {
        if (!pg) return ["", ""];
        const [h, ...rest] = tr(pg, "title", st.lang, str(pg.title)).split(
          ">>",
        );
        return [h.trim(), rest.join(">>").trim()];
      };

      // 생년월일 칸 + 달력(예약 등록 칸과 같은 모양 · 머리 → 연도 → 월 → 일 · 외국어 = 브라우저 Intl · 시안 v2-3)
      const intlYm = (y, m) =>
        st.lang === "ko"
          ? `${y}년 ${m + 1}월`
          : new Intl.DateTimeFormat(st.lang, {
              year: "numeric",
              month: "long",
            }).format(new Date(y, m, 1));
      const intlMonth = (m) =>
        st.lang === "ko"
          ? `${m + 1}월`
          : new Intl.DateTimeFormat(st.lang, { month: "short" }).format(
              new Date(2000, m, 1),
            );
      const intlWeekdays = () =>
        st.lang === "ko"
          ? ["일", "월", "화", "수", "목", "금", "토"]
          : Array.from({ length: 7 }, (_, i) =>
              new Intl.DateTimeFormat(st.lang, { weekday: "narrow" }).format(
                new Date(2023, 0, 1 + i),
              ),
            );
      const birthField = (error) => {
        const wrap = node(
          "span",
          `ms-input day-res-birth${error ? " ms-input--error" : ""}`,
        );
        const i = node("input");
        i.value = st.dob;
        i.setAttribute("placeholder", "YYYY.MM.DD");
        i.setAttribute("inputmode", "numeric");
        i.setAttribute("autocomplete", "bday");
        bind(i, "input", () => (st.dob = i.value));
        const b = button("day-res-birth__btn", undefined, togglePop("birth"));
        b.setAttribute("aria-label", t("dob"));
        b.setAttribute("aria-expanded", String(st.pop === "birth"));
        b.append(icon("calendar-days", 20));
        wrap.append(i, b);
        return wrap;
      };
      const birthPop = () => {
        const now = new Date();
        if (!st.cal) {
          const v = resBirthYmd(st.dob);
          const d = v ? new Date(+v.slice(0, 4), +v.slice(5, 7) - 1, 1) : now;
          st.cal = { y: d.getFullYear(), m: d.getMonth(), view: "day" };
        }
        const { y, m, view: calView } = st.cal;
        const picked = resBirthYmd(st.dob);
        const pop = node(
          "div",
          "day-pop day-pop--static day-res-cal day-q__pop",
        );
        pop.setAttribute("role", "dialog");
        const cap = node("div", "day-res-cal__cap");
        const go2 = (n) => () => {
          const d = new Date(y, m + n, 1);
          st.cal = { y: d.getFullYear(), m: d.getMonth(), view: "day" };
          draw();
        };
        const prev = button(
          "day-res-cal__nav day-res-cal__nav--prev",
          undefined,
          go2(-1),
        );
        prev.append(icon("chevron-left", 20));
        const next = button(
          "day-res-cal__nav day-res-cal__nav--next",
          undefined,
          go2(1),
        );
        next.append(icon("chevron-right", 20));
        prev.hidden = next.hidden = calView !== "day";
        const ym = button("day-res-cal__ym", intlYm(y, m), () => {
          st.cal.view = calView === "day" ? "year" : "day";
          draw();
        });
        cap.append(prev, ym, next);
        pop.append(cap);
        if (calView === "day") {
          const grid = node("div", "day-res-cal__grid");
          for (const w of intlWeekdays())
            grid.append(node("span", "day-res-cal__wd", w));
          const first = new Date(y, m, 1);
          const days = new Date(y, m + 1, 0).getDate();
          const cells = Math.ceil((first.getDay() + days) / 7) * 7;
          for (let i = 0; i < cells; i += 1) {
            const d = new Date(y, m, 1 - first.getDay() + i);
            const value = resYmd(d);
            const b = button("day-res-cal__day", String(d.getDate()), () => {
              st.dob = value.replaceAll("-", ".");
              st.pop = null;
              st.cal = null;
              draw();
            });
            b.classList.toggle("is-out", d.getMonth() !== m);
            b.classList.toggle("is-on", value === picked);
            b.disabled = value > resYmd(now); // 오늘 뒤는 못 고름
            grid.append(b);
          }
          pop.append(grid);
          return pop;
        }
        const pick = node(
          "div",
          `day-res-cal__pick${calView === "year" ? " is-year" : ""}`,
        );
        const items =
          calView === "year"
            ? Array.from(
                { length: now.getFullYear() - 1899 },
                (_, i) => 1900 + i,
              )
            : Array.from({ length: 12 }, (_, i) => i);
        for (const v of items) {
          const b = button(
            "day-res-cal__ym-o",
            calView === "year" ? String(v) : intlMonth(v),
            () => {
              st.cal =
                calView === "year"
                  ? { y: v, m, view: "month" }
                  : { y, m: v, view: "day" };
              draw();
            },
          );
          b.classList.toggle("is-on", calView === "year" ? v === y : v === m);
          if (calView === "month")
            b.disabled =
              y > now.getFullYear() ||
              (y === now.getFullYear() && v > now.getMonth());
          pick.append(b);
        }
        pop.append(pick);
        return pop;
      };

      // 메신저(F21 · F22 · F28) — 맨 위 고르기 하나 [선택해주세요 ▾] → 고르면 아래 줄 [아이콘 이름][아이디][×] ·
      // 이미 고른 메신저 = 고르기에서 흐림 · × = 그 줄 빼기 · 「없음」 = 줄 전부 지움
      const messengerField = (q) => {
        const cur = st.picked[q.id] || [];
        const noneA = q.answers.find((a) => a.title === Q_NONE);
        const noneOn = !!noneA && cur.includes(noneA.id);
        const pick = combo(
          "messenger",
          q.answers.map((a) => ({
            a,
            label: label(a, a.title),
            brand: a.title,
            on: a === noneA && noneOn,
            disabled: a !== noneA && cur.includes(a.id),
          })),
          noneOn ? label(noneA, Q_NONE) : "",
          false,
          label(q, q.title),
          (it) => {
            if (it.a === noneA) {
              st.picked[q.id] = [it.a.id];
              for (const a of q.answers) delete st.texts[a.id];
              return;
            }
            st.picked[q.id] = [
              ...(st.picked[q.id] || []).filter((id) => id !== noneA?.id),
              it.a.id,
            ];
          },
          t("select"),
        );
        const f = field(label(q, q.title), isReq(q), pick);
        f.classList.add("day-q__field--pop");
        const rows = node("div", "day-q__ct-list");
        for (const a of q.answers.filter(
          (x) => x !== noneA && cur.includes(x.id),
        )) {
          const r = node("div", "day-q__ct");
          r.setAttribute("data-day-q-msg", a.id);
          const name = node("span", "day-q__ct-name");
          name.append(brandIcon(a.title), node("span", "", label(a, a.title)));
          const ph = a.isSubText
            ? tr(a.raw, "subText", st.lang, str(a.raw.subText))
            : "";
          const x = button("day-q__ct-x", undefined, () => {
            st.picked[q.id] = (st.picked[q.id] || []).filter(
              (id) => id !== a.id,
            );
            delete st.texts[a.id];
            draw();
          });
          x.setAttribute("aria-label", "×");
          x.append(icon("x", 16));
          r.append(
            name,
            input(
              str(st.texts[a.id]),
              (v) => (st.texts[a.id] = v),
              ph ? { placeholder: ph } : {},
            ),
            x,
          );
          rows.append(r);
        }
        if (rows.childElementCount) f.append(rows);
        return f;
      };

      // 질문 — 선택지 2개 = 2열(F23) · 사용 가능한 언어 = 3열(F27) · 그 밖 1열(F43 · F47) ·
      // 보충 글 = [☑ 선택지][입력 칸] 같은 줄 · 입력 칸 시작 같음(F25) · 자리 글 = KOS subText 만
      const subBox = (a) => {
        const ph = tr(a.raw, "subText", st.lang, str(a.raw.subText));
        const b = input(
          str(st.texts[a.id]),
          (v) => (st.texts[a.id] = v),
          ph ? { placeholder: ph } : {},
        );
        b.setAttribute("data-day-q-other", "");
        return b;
      };
      const options = (q, error) => {
        const err = error ? " is-error" : "";
        const mk = (a, extra = "") =>
          opt(
            q.single ? "radio" : "checkbox",
            isPicked(q, a),
            label(a, a.title),
            () => {
              toggle(q, a);
              draw();
            },
            err + extra,
          );
        if (qIs(q, Q_LANGS)) {
          // 3열 격자 · 「기타」 = 마지막 행 [기타 = 한 칸][입력 = 나머지]
          const g = node("div", "day-q__choices day-q__choices--grid");
          g.setAttribute("data-cols", "3/3");
          const etc = q.answers.filter((a) => a.title === Q_ETC);
          for (const a of q.answers.filter((x) => x.title !== Q_ETC))
            g.append(mk(a));
          for (const a of q.answers.filter(
            (x) => x.title !== Q_ETC && x.isSubText && isPicked(q, x),
          ))
            g.append(
              node("span", "day-q__ct-name day-q__subname", label(a, a.title)),
              subBox(a),
            );
          for (const a of etc) {
            g.append(mk(a, " day-q__opt--etc"));
            if (a.isSubText && isPicked(q, a)) g.append(subBox(a));
          }
          return g;
        }
        if (q.answers.length === 2) {
          const g = node("div", "day-q__choices day-q__choices--2");
          for (const a of q.answers) g.append(mk(a));
          return g;
        }
        const sub = q.answers.some((a) => a.isSubText);
        const g = node(
          "div",
          `day-q__choices${sub ? " day-q__choices--sub" : ""}`,
        );
        for (const a of q.answers) {
          const on = isPicked(q, a) && a.isSubText;
          g.append(mk(a, on ? " day-q__opt--with-input" : ""));
          if (on) g.append(subBox(a));
        }
        return g;
      };
      // 질문 = 제목 + 선택지(감싸는 패널 없음 · F24) · 필수 빠짐 = 제목 · 선택지 빨강
      const question = (q, error) => {
        const box = node("section", `day-q__q${error ? " is-error" : ""}`);
        box.setAttribute("data-day-q-question", q.id);
        const h = node("h2", "day-q__qtitle");
        h.append(node("span", "", label(q, q.title)));
        if (isReq(q)) h.append(reqBadge());
        box.append(h);
        if (q.input) {
          const a = q.answers[0];
          box.append(input(str(st.texts[a.id]), (v) => (st.texts[a.id] = v)));
        } else box.append(options(q, error));
        return box;
      };
      const questions = (k) => {
        const miss = new Set(st.tried[k] ? missingQs(k) : []);
        return pageQs[k].map((q) => question(q, miss.has(q)));
      };

      // ── 1 기본 정보 ──
      const basic = () => {
        const m = st.tried.basic ? missing() : {};
        const name = field(t("name"), true);
        // 외국어 화면 = 칸 이름 밑 「여권 영문명으로」 안내(F35 · 미리 채움이 있어도 늘)
        if (st.lang !== "ko")
          name.append(node("span", "day-q__hint", t("namePassport")));
        name.append(
          input(
            st.name,
            (v) => (st.name = v),
            { autocomplete: "name" },
            m.name,
          ),
        );
        const dob = field(t("dob"), true, birthField(m.dob));
        dob.classList.add("day-q__field--pop");
        if (st.pop === "birth") dob.append(birthPop());
        const gender = node("div", "day-q__choices day-q__choices--2");
        for (const g of ["FEMALE", "MALE"])
          gender.append(
            opt(
              "radio",
              st.gender === g,
              t(g === "FEMALE" ? "female" : "male"),
              () => {
                st.gender = g;
                draw();
              },
              m.gender ? " is-error" : "",
            ),
          );
        const must = node("section", "day-q__sec");
        must.append(name, dob, field(t("gender"), true, gender));
        if (place.email)
          must.append(
            field(
              t("email"),
              true,
              input(
                st.email,
                (v) => (st.email = v),
                { type: "email", autocomplete: "email", inputmode: "email" },
                m.email,
              ),
            ),
          );
        // 국가번호 : 휴대폰 = 1 : 2(F36) · 번호 칸 = 공용 data-day-phone(국가번호별 「-」 · 숨은 칸 = 지금 국가번호)
        const dialPick = combo(
          "dial",
          dials.map((o, i) => ({ i, label: dialLabel(o), on: i === st.dial })),
          dials[st.dial] ? dialLabel(dials[st.dial]) : "",
          m.cc,
          t("countryCode"),
          (it) => (st.dial = it.i),
        );
        const dialField = field(t("countryCode"), false, dialPick);
        dialField.classList.add("day-q__field--pop");
        const dialValue = node("input");
        dialValue.type = "hidden";
        dialValue.value = cc();
        dialValue.setAttribute("data-day-phone-dial", "");
        const hint = qPhoneHint(cc());
        const phone = field(
          t("phone"),
          false,
          input(
            phoneFormat(cc(), st.phone),
            (v) => (st.phone = phoneDigits(v)),
            {
              type: "tel",
              inputmode: "numeric",
              autocomplete: "tel-national",
              "data-day-phone": "",
              ...(hint ? { placeholder: hint } : {}),
            },
          ),
        );
        const phoneRow = node("div", "day-q__row day-q__row--phone");
        phoneRow.setAttribute("data-day-phone-box", "[data-day-phone-dial]");
        phoneRow.append(dialValue, dialField, phone);
        const optional = node("section", "day-q__sec");
        optional.append(phoneRow);
        if (place.messenger) optional.append(messengerField(place.messenger));
        optional.append(
          field(
            t("address"),
            false,
            input(st.addr, (v) => (st.addr = v), {
              autocomplete: "address-line1",
            }),
          ),
          field(
            t("addressDetail"),
            false,
            input(st.addr2, (v) => (st.addr2 = v), {
              autocomplete: "address-line2",
            }),
          ),
        );
        const miss = new Set(
          st.tried.basic
            ? place.basic.filter((q) => isReq(q) && !answered(q))
            : [],
        );
        const body = [
          must,
          optional,
          ...place.basic.map((q) => question(q, miss.has(q))),
        ];
        if (lastPage === "basic" && st.submitErr) body.push(submitErrLine());
        frame(
          1,
          [t("basic"), ""],
          body,
          nextLabel("basic"),
          () => {
            st.tried.basic = true;
            if (
              Object.values(missing()).some(Boolean) ||
              place.basic.some((q) => isReq(q) && !answered(q))
            )
              return draw(true);
            // 시술 · 건강 쪽이 둘 다 비면 기본 정보가 마지막 쪽 = 여기서 제출(검수 3 W1)
            if (lastPage === "basic") return submit();
            go(nextOf("basic"));
          },
          () => go("start"),
        );
      };

      // 마지막 쪽 버튼 = 제출(보내는 중 · 다시 제출) · 그 밖 = 다음
      const nextLabel = (k) =>
        k !== lastPage
          ? t("next")
          : st.sending
            ? t("sending")
            : st.submitErr
              ? t("retrySubmit")
              : t("submit");
      const submitErrLine = () => {
        const err = node("p", "day-q__err", t(st.submitErr));
        err.setAttribute("role", "alert");
        return err;
      };
      const nextOf = (s) => ORDER[ORDER.indexOf(s) + 1];
      const prevOf = (s) => ORDER[ORDER.indexOf(s) - 1];
      const go = (step) => {
        st.step = step;
        st.pop = null;
        st.cal = null;
        draw();
      };
      const submit = () => {
        st.sending = true;
        st.submitErr = null;
        draw();
        const body = {
          language: st.lang,
          name: st.name.trim(),
          dateOfBirth: resBirthYmd(st.dob).replace(/-/g, ""),
          gender: st.gender,
          phone: {
            countryCode: phoneDigits(cc()),
            phoneNumber: phoneDigits(st.phone),
          },
          address: st.addr.trim(),
          addressDetail: st.addr2.trim(),
          agreements: agreements.map((a, i) => ({
            ...a,
            agreed: !!st.agreed[i],
          })),
          answers: answersBody(),
        };
        runtime
          .exchange(main, "q-submit", api, {
            method: "POST",
            headers: {
              "Content-Type": "application/json",
              "X-Questionnaire-Token": token,
            },
            body: JSON.stringify(body),
          })
          .then((res) => {
            st.sending = false;
            if (res.ok) return go("thanks");
            const f = failOf(res.status, str(res.data?.code));
            if (Q_SCREEN_CODES.has(f.code)) return failScreen(f, st.lang, load);
            st.submitErr = f.text === "rate" ? "rate" : "failed";
            draw();
          })
          .catch(() => {
            st.sending = false;
            st.submitErr = "failed";
            draw();
          });
      };

      // 동의 묶음 — 시작 화면(인사 · 언어 밑 · F45) · 약관 = KOS 가 주는 대로(개수 · 필수 = KOS required · D 결정 ①)
      const agreeBlock = () => {
        const g = node("section", "day-q__group");
        const gh = node("div", "day-q__group-head");
        gh.append(node("h2", "day-q__group-title", t("agree")));
        const box = node("div", "day-q__agree-box");
        const all =
          agreements.length > 0 && agreements.every((_, i) => st.agreed[i]);
        if (agreements.length > 1)
          box.append(
            opt(
              "checkbox",
              all,
              t("agreeAll"),
              () => {
                agreements.forEach((_, i) => (st.agreed[i] = !all));
                draw();
              },
              " day-q__opt--all",
            ),
          );
        const rows = node("div", "day-q__agree-list");
        agreements.forEach((a, i) => {
          const row = node("label", "day-q__agree");
          const c = node("input", "ms-checkbox");
          c.type = "checkbox";
          c.checked = !!st.agreed[i];
          bind(c, "change", () => {
            st.agreed[i] = c.checked;
            draw();
          });
          // 본문 = KOS link(병원 사이트 · http(s) 만 · 새 탭) — 없으면 제목 글자만
          const text = node("span", "day-q__agree-t");
          const href = str(a.link);
          if (/^https?:\/\//i.test(href)) {
            const link = node("a", "day-q__agree-link", agreementLabel(a));
            link.href = href;
            link.target = "_blank";
            link.rel = "noopener noreferrer";
            text.append(link);
          } else text.textContent = agreementLabel(a);
          row.append(c, text);
          if (a.required === true) row.append(reqBadge());
          rows.append(row);
        });
        box.append(rows);
        g.append(gh, box);
        return g;
      };

      let shownKey = "";
      // toError = [다음] 이 빠진 칸 때문에 멈춤 — 첫 빨간 칸으로 스크롤
      function draw(toError = false) {
        acts.clear();
        if (st.step !== shownKey) {
          shownKey = st.step;
          view += 1;
        }
        document.documentElement.lang = st.lang;
        closeOpen = () => {
          if (!st.pop) return;
          st.pop = null;
          st.cal = null;
          draw();
        };
        quietClose = () => {
          st.pop = null;
          st.cal = null;
        };
        if (st.step === "thanks") {
          closeOpen = quietClose = null;
          const mark = node("span", "day-q__done", "✓");
          mark.setAttribute("aria-hidden", "true");
          return shell(
            center(
              mark,
              node("h1", "day-q__hello", t("thanks")),
              node("p", "day-q__intro", t("thanksSub")),
            ),
          );
        }
        if (st.step === "start") {
          const intro = node("div", "day-q__intro-box");
          intro.append(
            node("h1", "day-q__hello", t("hello")),
            node("p", "day-q__intro", t("intro")),
          );
          const langBox = node("div", "day-q__langs");
          const g = node("div", "day-q__opts");
          for (const l of langs)
            g.append(
              opt("radio", st.lang === l, (conf.names || {})[l] || l, () => {
                st.lang = l;
                draw();
              }),
            );
          langBox.append(g);
          const agree = agreements.length ? node("div", "day-q__langs") : null;
          agree?.append(agreeBlock());
          const foot = node("div", "day-q__foot");
          const b = button(
            "ms-btn ms-btn--primary ms-btn--l ms-btn--block",
            t("start"),
            () => go("basic"),
          );
          b.disabled = !agreeOk(); // 필수 동의 전엔 꺼짐(F45)
          foot.append(b);
          return shell(intro, langBox, agree, node("div", "day-q__grow"), foot);
        }
        if (st.step === "basic") basic();
        else {
          const k = st.step;
          const last = k === lastPage;
          const body = questions(k);
          if (last && st.submitErr) body.push(submitErrLine());
          frame(
            ORDER.indexOf(k),
            pageHead(heads[k]),
            body,
            nextLabel(k),
            () => {
              st.tried[k] = true;
              if (missingQs(k).length) return draw(true);
              if (last) submit();
              else go(nextOf(k));
            },
            () => go(prevOf(k)),
          );
        }
        // 생년월일 연도 목록 = 고른 해가 가운데(예약 등록 달력과 같음)
        root
          .querySelector(".day-res-cal__pick.is-year .is-on")
          ?.scrollIntoView?.({ block: "center" });
        if (toError)
          root
            .querySelector(".is-error, .ms-input--error")
            ?.scrollIntoView?.({ block: "center" });
      }
      draw();
    }
    window.addEventListener("hashchange", () => window.location.reload());
    load();
  }

  // ── 에이전시 요청 페이지(DAY-SPEC-008 개정 ① §2 「에이전시 페이지」 · 시안 v6) ─────────────────
  // GET /agency 한 장 — [data-day-ag-root] 안에 로그인(AG-L) · 틀(AG-S) · 요청 현황(AG-N) · 상세(AG-D) · 폼 + 시간 표(AG-F · AG-T) ·
  // 요청 목록 + 상세 모달(AG-R) · 창 · 토스트(AG-M)를 그린다. 호출 = 같은 도메인 ext JSON(A1 ~ A7 · E1 ~ E8) ·
  // Authorization: Bearer {토큰} · 쿠키 안 보냄(credentials omit) · 토큰 = 탭 sessionStorage(U-A1) · 어느 호출이든 401 = 토큰 버리고 로그인.
  // 글자 = config.text 만(「에이전시 임시 글자 목록」 · 비움 = 빈 글자) · 글자 넣기 = textContent 만(아이콘 = <template> 복제).
  // 규칙(버튼 · 묶음 · 금액 · 판정)은 서버 값 그대로 — 화면은 E5 reservationId · status · A5 amount · beforeVisit 로 고르기만 한다.
  function startAgency(main) {
    const root = main.querySelector("[data-day-ag-root]");
    const conf = resJson(main.getAttribute("data-day-ag-config")) || {};
    if (!root || !conf.text) return;
    const T = conf.text;
    const API = conf.api || "/api/ext";
    const ZONE = conf.zone || "Asia/Seoul";
    const STORE = "day-agency";
    const obj = (v) =>
      v && typeof v === "object" && !Array.isArray(v) ? v : {};
    const list = (v) =>
      Array.isArray(v) ? v.filter((x) => x && typeof x === "object") : [];
    const str = (v) => (v === null || v === undefined ? "" : String(v));
    const pairs = (v) => (Array.isArray(v) ? v.filter(Array.isArray) : []);
    const tx = (key, vals = {}) =>
      str(T[key]).replace(/\{(\w+)\}/g, (_, k) => str(vals[k]));
    const label = (options, value) =>
      (pairs(options).find(([k]) => k === value) || [value, value])[1] || "";

    // ── DOM — 글자는 textContent 만 · 동작은 문서 위임(그릴 때마다 새 표) ──
    const acts = new Map();
    let seq = 0;
    const on = (el, type, fn) => {
      const id = String(++seq);
      el.setAttribute(`data-day-ag-${type}`, id);
      acts.set(`${type}:${id}`, fn);
      return el;
    };
    for (const type of ["click", "input", "change", "submit"])
      document.addEventListener(type, (e) => {
        const t = e.target?.closest?.(`[data-day-ag-${type}]`);
        if (!t || !main.contains(t)) return;
        acts.get(`${type}:${t.getAttribute(`data-day-ag-${type}`)}`)?.(e, t);
      });
    const h = (tag, props, ...kids) => {
      const n = document.createElement(tag);
      for (const [k, v] of Object.entries(props || {})) {
        if (v === null || v === undefined || v === false) continue;
        if (k === "class") n.className = v;
        else if (k === "text") n.textContent = v;
        else n.setAttribute(k, v === true ? "" : String(v));
      }
      for (const kid of kids.flat(Infinity)) {
        if (kid === null || kid === undefined || kid === false || kid === "")
          continue;
        n.append(kid instanceof Node ? kid : document.createTextNode(kid));
      }
      return n;
    };
    const ic = (name) => {
      const t = main.querySelector(`template[data-day-ag-icon="${name}"]`);
      const svg = t?.content?.firstElementChild;
      return svg ? svg.cloneNode(true) : null;
    };
    const BTN = {
      primary: "ms-btn--primary",
      gray: "ms-btn--gray",
      black: "day-btn--black",
      outline: "ms-btn--outline",
      "solid-red": "day-btn--solid-red",
      "filled-gray": "day-btn--filled-gray",
    };
    const SIZE = {
      l: "ms-btn--l",
      m: "",
      m36: "day-btn--m",
      ss: "ms-btn--ss",
      xs: "day-btn--xs",
    };
    const btn = (variant, size, text, fn, extra = "") => {
      const b = h("button", {
        type: "button",
        class: ["ms-btn", BTN[variant], SIZE[size], extra]
          .filter(Boolean)
          .join(" "),
      });
      if (Array.isArray(text)) b.append(...text.filter(Boolean));
      else b.textContent = text;
      return fn ? on(b, "click", fn) : b;
    };
    const badge = (text, tone) =>
      h("span", {
        class: `day-badge day-badge--${tone} day-badge--solid`,
        text,
      });
    const off = (text = T.none) => h("span", { class: "day-rq-off", text });
    const val = (s) => (s ? s : off());
    const toast = (msg) => {
      const box = document.getElementById("day-toasts");
      if (!box || !msg) return;
      box.append(
        h(
          "div",
          { class: "day-toast", "data-day-toast": "", role: "status" },
          ic("toast-check"),
          h("span", { text: msg }),
        ),
      );
    };
    const uuid = () => {
      if (window.crypto?.randomUUID) return window.crypto.randomUUID();
      const b = window.crypto.getRandomValues(new Uint8Array(16));
      return [...b].map((x) => x.toString(16).padStart(2, "0")).join("");
    };

    // ── 시각 — 병원 시간대(config.zone) 글자 ──
    const WD = str(T.weekdays);
    const zoned = new Intl.DateTimeFormat("en-CA", {
      timeZone: ZONE,
      year: "numeric",
      month: "2-digit",
      day: "2-digit",
      hour: "2-digit",
      minute: "2-digit",
      hourCycle: "h23",
    });
    const partsOf = (d) => {
      const o = {};
      for (const p of zoned.formatToParts(d)) o[p.type] = p.value;
      const hour = o.hour === "24" ? "00" : o.hour;
      return {
        ymd: `${o.year}-${o.month}-${o.day}`,
        hm: `${hour}:${o.minute}`,
      };
    };
    const at = (iso) => {
      if (!iso) return null;
      const d = new Date(iso);
      return Number.isNaN(d.getTime()) ? null : partsOf(d);
    };
    const now = () => partsOf(new Date());
    const today = () => now().ymd;
    const wdOf = (ymd) => WD[new Date(`${ymd}T00:00:00Z`).getUTCDay()] || "";
    const addDays = (ymd, n) => {
      const d = new Date(`${ymd}T00:00:00Z`);
      d.setUTCDate(d.getUTCDate() + n);
      return d.toISOString().slice(0, 10);
    };
    const md = (ymd) => ymd.slice(5);
    const dayLabel = (ymd) => `${md(ymd)}(${wdOf(ymd)})`;
    const fullDay = (ymd) => `${ymd} (${wdOf(ymd)})`;
    const whenOf = (iso) => {
      const p = at(iso);
      return p ? `${dayLabel(p.ymd)} ${p.hm}` : "";
    };
    const stamp = (iso) => {
      const p = at(iso);
      return p ? `${md(p.ymd)} ${p.hm}` : "";
    };
    const isPast = (ymd, hm) => {
      const n = now();
      return ymd < n.ymd || (ymd === n.ymd && hm <= n.hm);
    };
    const monthOf = (k) => {
      const [y, m] = today().split("-").map(Number);
      const a = new Date(Date.UTC(y, m - 1 + k, 1));
      const b = new Date(Date.UTC(y, m + k, 0));
      return [a.toISOString().slice(0, 10), b.toISOString().slice(0, 10)];
    };
    const won = (n) => tx("won", { n: Number(n || 0).toLocaleString("ko-KR") });
    const num = (n) => Number(n || 0).toLocaleString("ko-KR");

    // ── 표시 이름 ──
    const KIND = { new: T.kindNew, change: T.kindChange, cancel: T.kindCancel };
    const KIND_TONE = { new: "primary", change: "proc", cancel: "red" };
    const ST_ALL = ["requested", "confirmed", "canceled", "closed"];
    const ST = {
      requested: T.stRequested,
      confirmed: T.stConfirmed,
      canceled: T.stCanceled,
      closed: T.stClosed,
    };
    const ST_TONE = {
      requested: "primary",
      confirmed: "going-wait",
      canceled: "red",
      closed: "gone",
    };
    const WHY = {
      withdrawn: T.whyWithdrawn,
      expired: T.whyExpired,
      folded: T.whyFolded,
    };
    const PROP = {
      waiting: [T.propWaiting, "primary"],
      superseded: [T.propSuperseded, "gone"],
      withdrawn: [T.propWithdrawn, "gone"],
    };
    const APPLIED = {
      create: T.appliedCreate,
      update: T.appliedUpdate,
      cancel: T.appliedCancel,
    };
    const stBadge = (status, why) =>
      badge(
        [ST[status], status === "closed" ? WHY[why] : ""]
          .filter(Boolean)
          .join(" · "),
        ST_TONE[status] || "gone",
      );
    const kindBadge = (kind, n) =>
      badge(`${KIND[kind] || ""} v${n}`, KIND_TONE[kind] || "gone");
    const waitBadge = () => badge(T.propWaiting, "primary");

    // ── 상태 ──
    const store = {
      get() {
        try {
          return JSON.parse(window.sessionStorage.getItem(STORE) || "null");
        } catch {
          return null;
        }
      },
      set(v) {
        try {
          window.sessionStorage.setItem(STORE, JSON.stringify(v));
        } catch {
          /* 저장소가 막힌 브라우저 — 이 탭 메모리에만 */
        }
      },
      clear() {
        try {
          window.sessionStorage.removeItem(STORE);
        } catch {
          /* 위와 같음 */
        }
      },
    };
    let auth = (() => {
      const a = obj(store.get());
      return a.token ? a : null;
    })();
    const q0 = (k) => {
      const [from, to] = monthOf(k);
      return { mon: k, from, to, st: [...ST_ALL], name: "" };
    };
    const fresh = () => ({
      login: { id: "", err: "" },
      busy: false,
      tab: "now",
      back: "now",
      sel: null,
      row: null,
      form: null,
      modal: null,
      text: {},
      q: q0(0),
      qa: q0(0),
      qOpen: false,
      stDD: false,
      open: {},
      rows: null,
      groups: [],
      staff: [],
      sums: new Map(),
      details: new Map(),
      since: null,
      tl: {},
    });
    let S = fresh();

    // ── ext 호출 — Bearer · 쿠키 없음 · 401 = 로그인으로 ──
    const call = async (key, path, opts = {}) => {
      const headers = { Accept: "application/json" };
      if (auth?.token) headers.Authorization = `Bearer ${auth.token}`;
      if (opts.idem) headers["Idempotency-Key"] = opts.idem;
      let body;
      if (opts.json !== undefined) {
        headers["Content-Type"] = "application/json";
        body = JSON.stringify(opts.json);
      } else if (opts.form) {
        headers["Content-Type"] = "application/x-www-form-urlencoded";
        body = new URLSearchParams(opts.form).toString();
      }
      const init = {
        method: opts.method || "GET",
        headers,
        body,
        credentials: "omit",
        cache: "no-store",
      };
      let res;
      try {
        res = opts.file
          ? await runtime.file(main, `ag-${key}`, API + path, init)
          : await runtime.exchange(main, `ag-${key}`, API + path, init);
      } catch {
        return { ok: false, status: 0, data: null, aborted: true };
      }
      if (res.status === 401 && auth && !opts.login) {
        drop();
        return { ok: false, status: 401, data: null };
      }
      return res;
    };
    const drop = () => {
      store.clear();
      auth = null;
      runtime.cancel(main, "ag-poll");
      const id = S.login.id;
      S = fresh();
      S.login.id = id;
      render();
    };
    const loadDetail = async (id) => {
      const r = await call(
        `e5-${id}`,
        `/reservation-requests/${encodeURIComponent(id)}`,
      );
      if (r.ok && r.data) S.details.set(id, r.data);
      return r.ok;
    };
    // U-A2 갱신 — E4(updated_since 5분 겹쳐 읽기 · 커서) → 바뀐 「요청됨」 · 열린 스레드만 E5
    let polling = false;
    let pollAgain = false;
    const poll = async () => {
      if (!auth) return;
      if (polling) {
        pollAgain = true;
        return;
      }
      polling = true;
      try {
        await pollOnce();
      } finally {
        polling = false;
      }
      if (pollAgain && auth) {
        pollAgain = false;
        return poll();
      }
      if (!auth) return;
      runtime.defer(
        main,
        "ag-poll",
        () => {
          if (document.hidden) runtime.defer(main, "ag-poll", poll, 5000);
          else poll();
        },
        (Number(conf.pollSeconds) || 30) * 1000,
      );
    };
    const pollOnce = async () => {
      runtime.cancel(main, "ag-poll");
      let cursor = null;
      let latest = null;
      const changed = [];
      do {
        const qs = new URLSearchParams();
        if (S.since) qs.set("updated_since", S.since);
        if (cursor) qs.set("cursor", cursor);
        const r = await call(
          "e4",
          `/reservation-requests${qs.toString() ? `?${qs}` : ""}`,
        );
        if (!auth) return;
        if (!r.ok) break;
        for (const it of list(r.data?.items)) {
          const old = S.sums.get(it.requestId);
          if (
            !old ||
            old.updatedAt !== it.updatedAt ||
            old.latestVersion !== it.latestVersion ||
            old.status !== it.status
          )
            changed.push(it);
          S.sums.set(it.requestId, it);
          const t = Date.parse(it.updatedAt);
          if (!Number.isNaN(t) && (latest === null || t > latest)) latest = t;
        }
        cursor = r.data?.nextCursor || null;
      } while (cursor);
      if (latest !== null) S.since = new Date(latest - 5 * 60000).toISOString();
      let dirty = false;
      for (const it of changed)
        if (
          it.status === "requested" ||
          it.requestId === S.sel ||
          S.details.has(it.requestId)
        )
          dirty = (await loadDetail(it.requestId)) || dirty;
      if (auth && dirty) render();
    };
    const loadBase = async () => {
      const [g, s] = await Promise.all([
        call("e7", "/reservation-groups"),
        call("a7", "/agency/staff"),
      ]);
      if (!auth) return;
      S.groups = list(g.data?.items);
      S.staff = list(s.data?.items);
      render();
    };
    const begin = () => {
      render();
      loadBase();
      poll();
    };

    // ── 값 읽기(E5 · A7 · E7) ──
    const vers = (d) => list(d.versions);
    const topV = (d) => vers(d).at(-1) || {};
    const curV = (d) => {
      const l = vers(d);
      for (let i = l.length - 1; i >= 0; i--)
        if (l[i].kind !== "cancel") return l[i];
      return l[0] || {};
    };
    const cu = (v) => obj(v.customer);
    const nameOf = (v) => str(cu(v).phoneticName) || str(cu(v).name);
    const waiting = (d) =>
      list(d.comments).find(
        (c) => c.type === "change_request" && c.state === "waiting",
      );
    const isOpen = (d) => d.status === "requested" || d.status === "confirmed";
    const groupName = (id) => str(S.groups.find((g) => g.groupId === id)?.name);
    const staffName = (id) =>
      id ? str(S.staff.find((s) => s.staffId === id)?.name) : "";
    const nation = (code) => (code ? label(conf.nations, code) : "");
    const contactOf = (c) => {
      const p = obj(c.phone);
      return p.number ? `+${str(p.dial)} ${str(p.number)}` : "";
    };
    const snsOf = (c) => {
      const s = obj(c.sns);
      return s.id ? `${label(conf.sns, str(s.type))} / ${str(s.id)}` : "";
    };
    const langName = (code) => label(conf.langs, code);
    const staffPair = (v) => [
      val(staffName(v.doctorStaffId)),
      " / ",
      val(staffName(v.counselorStaffId)),
    ];

    // ── AG-D 상세 — 요약(U-A3) · 버튼(U-A4) · 스레드(U-A5) ──
    const kv = (name, value, cls = "") => {
      const box = h("div", {}, value);
      box.title = box.textContent;
      return h(
        "div",
        { class: `day-rq-kv${cls ? ` ${cls}` : ""}` },
        h("span", { text: name }),
        box,
      );
    };
    const actions = (d) => {
      if (!isOpen(d)) return [];
      const edit = btn("primary", "ss", T.edit, () => openForm("edit", d));
      if (!d.reservationId)
        return [
          btn("black", "ss", T.withdraw, () => openModal("withdraw", d)),
          edit,
        ];
      if (topV(d).kind === "cancel") return [edit];
      return [
        btn("solid-red", "ss", T.cancel, () => openModal("cancel", d)),
        edit,
      ];
    };
    const summary = (d) => {
      const v = curV(d);
      const c = cu(v);
      const tv = topV(d);
      const w = waiting(d);
      return h(
        "section",
        { class: "day-ag-sum", "data-day-ag-scroll": `sum-${d.requestId}` },
        h(
          "div",
          { class: "day-rq__blk" },
          h(
            "div",
            { class: "day-rq__name" },
            h("b", { text: nameOf(v), title: nameOf(v) }),
            stBadge(d.status, d.closedReason),
            w ? waitBadge() : null,
          ),
          h(
            "div",
            { class: "day-rq__kvs" },
            kv(T.passportName, val(str(c.name))),
            kv(T.phoneticName, val(str(c.phoneticName))),
            kv(T.birthGender, [
              val(str(c.birthDate)),
              " / ",
              val(c.gender ? label(conf.genders, str(c.gender)) : ""),
            ]),
            kv(T.nationality, val(nation(str(c.nationality)))),
            kv(T.contact, val(contactOf(c))),
            kv(T.sns, val(snsOf(c))),
            kv(T.email, val(str(c.email))),
          ),
        ),
        h("hr", { class: "day-rq__hr" }),
        h(
          "div",
          { class: "day-rq__rq" },
          h(
            "div",
            { class: "day-rq__h" },
            h("h4", {}, T.reservationInfo, kindBadge(tv.kind, tv.version)),
          ),
          kv(
            T.visitAt,
            h("b", {
              text: [whenOf(v.start), groupName(v.groupId)]
                .filter(Boolean)
                .join(" · "),
            }),
            "is-head",
          ),
          kv(T.doctorCounselor, staffPair(v)),
          kv(T.procedures, val(str(v.desiredProcedures))),
          kv(
            T.interpreter,
            v.interpreterLanguage
              ? tx("interpreterNeeded", {
                  lang: langName(str(v.interpreterLanguage)),
                })
              : T.interpreterNone,
          ),
          kv(T.funnel, val(str(auth?.funnel))),
          kv(T.memo, val(str(v.memo)), "day-ag-kv--wrap"),
          tv.kind === "cancel"
            ? kv(T.cancelReason, val(str(tv.reason)), "day-ag-kv--wrap")
            : null,
          d.status === "closed" && d.closedReason
            ? kv(T.closedWhy, str(WHY[d.closedReason]))
            : null,
          h("div", { class: "day-rq__act" }, actions(d)),
        ),
      );
    };
    const diff = (now, before, hasPrev) =>
      hasPrev && now !== before
        ? [
            h("s", { text: before || T.none }),
            " → ",
            h("b", { text: now || T.none }),
          ]
        : now || T.none;
    const verRow = (name, now, before, hasPrev, wrap = false) =>
      h(
        "p",
        { class: `day-rq-ver__kv${wrap ? " is-wrap" : ""}` },
        h("span", { text: name }),
        h("span", {}, diff(now, before, hasPrev)),
      );
    const staffText = (v) =>
      `${staffName(v.doctorStaffId) || T.none} / ${staffName(v.counselorStaffId) || T.none}`;
    const verCard = (d, v) => {
      const l = vers(d);
      const i = l.indexOf(v);
      const latest = i === l.length - 1;
      let p = null;
      for (let j = i - 1; j >= 0 && !p; j--)
        if (l[j].kind !== "cancel") p = l[j];
      const hp = p !== null;
      const pv = p || {};
      const box = h(
        "div",
        { class: `day-rq-ver${latest ? " is-top" : ""}` },
        h(
          "p",
          { class: "day-rq-ver__h" },
          badge(
            tx("kindRequest", { kind: KIND[v.kind] || "" }),
            KIND_TONE[v.kind] || "gone",
          ),
          h("b", { text: `v${v.version}` }),
          latest
            ? h("span", { class: "day-rq-tag is-new", text: T.latest })
            : null,
          h("time", { text: stamp(v.receivedAt) }),
        ),
      );
      if (v.kind === "cancel") {
        box.append(verRow(T.cancelReason, str(v.reason), "", false, true));
        return box;
      }
      if (hp)
        for (const [name, get] of [
          [T.passportName, (x) => str(cu(x).name)],
          [T.contact, (x) => contactOf(cu(x))],
          [T.sns, (x) => snsOf(cu(x))],
          [T.email, (x) => str(cu(x).email)],
          [T.birthDate, (x) => str(cu(x).birthDate)],
        ])
          if (get(v) !== get(pv))
            box.append(verRow(name, get(v), get(pv), true));
      box.append(
        verRow(T.visitAt, whenOf(v.start), whenOf(pv.start), hp),
        verRow(T.group, groupName(v.groupId), groupName(pv.groupId), hp),
        verRow(T.doctorCounselor, staffText(v), hp ? staffText(pv) : "", hp),
        verRow(
          T.procedures,
          str(v.desiredProcedures),
          str(pv.desiredProcedures),
          hp,
          true,
        ),
      );
      return box;
    };
    const comment = (d, c) => {
      const author = obj(c.author);
      if (c.type === "reservation_applied")
        return h("p", {
          class: "day-rq-sys",
          text: [
            APPLIED[c.action],
            str(author.name),
            stamp(c.appliedAt || c.createdAt),
          ]
            .filter(Boolean)
            .join(" · "),
        });
      const mine = author.side === "partner";
      const who = mine
        ? str(author.name) || str(auth?.agency)
        : tx("hospitalAuthor", { name: str(author.name) });
      const box = h(
        "div",
        { class: `day-rq-cmt${mine ? " is-us" : ""}` },
        h(
          "p",
          { class: "day-rq-cmt__who" },
          h("b", { text: who }),
          h("time", { text: stamp(c.createdAt) }),
        ),
      );
      if (c.type === "change_request") {
        const [st, tone] = PROP[c.state] || ["", "gone"];
        const props = list(c.proposals);
        const live = c.state === "waiting" && isOpen(d);
        box.append(
          h(
            "div",
            { class: "day-rq-prop" },
            h(
              "span",
              {},
              h("span", { class: "day-rq-tag", text: T.changeRequest }),
              st ? badge(st, tone) : null,
            ),
            h(
              "span",
              {},
              props.map((x) =>
                h("span", { class: "day-rq-chip", text: whenOf(x.start) }),
              ),
            ),
            live
              ? h(
                  "span",
                  {},
                  props.map((x) =>
                    btn(
                      "outline",
                      "xs",
                      props.length > 1
                        ? `${whenOf(x.start)} ${T.useProposal}`
                        : T.useProposal,
                      () => openForm("edit", d, x.start),
                    ),
                  ),
                )
              : null,
          ),
        );
      }
      if (c.body)
        box.append(h("p", { class: "day-rq-cmt__txt", text: str(c.body) }));
      return box;
    };
    const thread = (d) => {
      const id = d.requestId;
      const items = [
        ...vers(d).map((v) => ({ t: Date.parse(v.receivedAt) || 0, v })),
        ...list(d.comments).map((c) => ({
          t: Date.parse(c.createdAt) || 0,
          c,
        })),
      ].sort((a, b) => a.t - b.t);
      const tl = h(
        "div",
        {
          class: "day-rq__tl",
          "data-day-ag-tl": id,
          "data-day-ag-n": items.length,
        },
        items.map((x) => (x.v ? verCard(d, x.v) : comment(d, x.c))),
      );
      let input = null;
      if (isOpen(d)) {
        const area = h("textarea", {
          class: "day-textarea day-rq__text",
          "aria-label": T.thread,
          "data-day-ag-key": `cmt-${id}`,
        });
        area.value = str(S.text[id]);
        on(area, "input", () => {
          S.text[id] = area.value;
        });
        input = h(
          "div",
          { class: "day-rq__in" },
          area,
          h(
            "div",
            { class: "day-rq__in-f" },
            btn("primary", "ss", T.send, () => sendComment(d), "day-rq__send"),
          ),
        );
      }
      return h(
        "section",
        { class: "day-rq__c3 day-ag-thread", "aria-label": T.thread },
        h(
          "div",
          { class: "day-rq__h day-rq__h--pad" },
          h("h4", { text: T.thread }),
          stBadge(d.status, d.closedReason),
        ),
        tl,
        input,
      );
    };
    const detail = (d) =>
      h("div", { class: "day-ag-detail" }, summary(d), thread(d));

    // ── AG-N 요청 현황(U-A2) — 「요청됨」만 · 「답변 대기중」 묶음 맨 위 · 묶음 안 = 마지막 버전 받은 시각 최신 위 ──
    const nowThreads = () =>
      [...S.sums.values()]
        .filter((s) => s.status === "requested")
        .map((s) => S.details.get(s.requestId))
        .filter((d) => d && d.status === "requested");
    const recv = (d) => Date.parse(topV(d).receivedAt) || 0;
    const card = (d) => {
      const v = curV(d);
      const tv = topV(d);
      const s = at(v.start);
      const late = d.status === "requested" && s && isPast(s.ymd, s.hm);
      return h(
        "div",
        { class: `day-rq-card${S.sel === d.requestId ? " is-on" : ""}` },
        on(
          h(
            "button",
            { type: "button", class: "day-rq-card__main" },
            h(
              "span",
              { class: "day-rq-card__c" },
              h(
                "span",
                { class: "day-rq-card__t" },
                h("b", { text: nameOf(v) }),
                waiting(d) ? waitBadge() : null,
                stBadge(d.status, d.closedReason),
                kindBadge(tv.kind, tv.version),
              ),
              h(
                "span",
                { class: "day-rq-card__l" },
                h("span", {
                  class: late ? "day-ag-late" : null,
                  text: whenOf(v.start),
                }),
                ` / ${groupName(v.groupId)}`,
              ),
              h("span", {
                class: "day-ag-card-s",
                text: tx("requestedAt", { at: stamp(vers(d)[0]?.receivedAt) }),
              }),
              h("span", { class: "day-ag-card-s", text: str(cu(v).name) }),
            ),
          ),
          "click",
          () => select(d.requestId),
        ),
      );
    };
    const groupHead = (name, n) =>
      h("h3", { class: "day-ag-gh" }, name, h("b", { text: String(n) }));
    const nowView = () => {
      const all = nowThreads().sort((a, b) => recv(b) - recv(a));
      const wait = all.filter((d) => waiting(d));
      const rest = all.filter((d) => !waiting(d));
      const d = S.sel ? S.details.get(S.sel) : null;
      return h(
        "div",
        { class: `day-ag-list${d ? " has-sel" : ""}` },
        h(
          "aside",
          { class: "day-ag-side", "data-day-ag-scroll": "side" },
          wait.length
            ? [
                groupHead(T.waitingGroup, wait.length),
                h("div", { class: "day-ag-cards" }, wait.map(card)),
              ]
            : null,
          groupHead(T.sentGroup, rest.length),
          h("div", { class: "day-ag-cards" }, rest.map(card)),
        ),
        d ? detail(d) : h("div", { class: "day-ag-detail is-blank" }),
      );
    };
    const select = (id) => {
      S.sel = id;
      render();
      if (!S.details.has(id)) loadDetail(id).then(() => auth && render());
    };

    // ── AG-F 새 요청 · 수정 요청 폼(U-A6) + AG-T 시간 표(U-A7) ──
    const blank = () => ({
      name: "",
      phonetic: "",
      birth: "",
      by: "",
      bm: "",
      bd: "",
      nation: "",
      gender: "",
      dial: "",
      phone: "",
      sns: "",
      sid: "",
      email: "",
      date: "",
      time: "",
      group: "",
      doctor: "",
      counselor: "",
      procedures: "",
      lang: "",
      memo: "",
    });
    // 생년월일 = 연 · 월 · 일 콤보 셋(고침 9) — 셋 다 골라야 값(YYYY-MM-DD) · 하나라도 비면 없음(판정 · 보내기에서 빠짐)
    const daysIn = (y, m) =>
      new Date(Date.UTC(Number(y) || 2000, Number(m), 0)).getUTCDate(); // 연 없으면 윤년으로 셈(2/29 고를 수 있음)
    const fitBirth = (v) => {
      if (v.bd && v.bm && Number(v.bd) > daysIn(v.by, v.bm)) v.bd = "";
      v.birth = v.by && v.bm && v.bd ? `${v.by}-${v.bm}-${v.bd}` : "";
    };
    const fromVersion = (v) => {
      const c = cu(v);
      const s = at(v.start);
      const [by = "", bm = "", bd = ""] = /^\d{4}-\d{2}-\d{2}$/.test(
        str(c.birthDate),
      )
        ? str(c.birthDate).split("-")
        : [];
      return {
        ...blank(),
        name: str(c.name),
        phonetic: str(c.phoneticName),
        birth: by ? str(c.birthDate) : "",
        by,
        bm,
        bd,
        nation: str(c.nationality),
        gender: str(c.gender),
        dial: str(obj(c.phone).dial),
        phone: str(obj(c.phone).number),
        sns: str(obj(c.sns).type),
        sid: str(obj(c.sns).id),
        email: str(c.email),
        date: s ? s.ymd : "",
        time: s ? s.hm : "",
        group: str(v.groupId),
        doctor: str(v.doctorStaffId),
        counselor: str(v.counselorStaffId),
        procedures: str(v.desiredProcedures),
        lang: str(v.interpreterLanguage),
        memo: str(v.memo),
      };
    };
    const idents = (v) =>
      ["birth", "phone", "sid", "email"].filter((k) => v[k].trim());
    const openForm = (mode, d, start) => {
      const v = mode === "new" ? blank() : fromVersion(curV(d));
      const s = at(start);
      if (s) Object.assign(v, { date: s.ymd, time: s.hm });
      const t = today();
      S.form = {
        mode,
        id: d ? d.requestId : null,
        name: d ? nameOf(curV(d)) : "",
        v,
        err: {},
        day: v.date && v.date > t ? v.date : t,
        sum: null,
        sums: {},
        fit: false,
        judge: null,
        judgeKey: "",
        key: "",
        sent: "",
        sending: false,
      };
      if (S.tab !== "form") S.back = S.tab;
      S.tab = "form";
      S.modal = null;
      render();
      loadSum();
      if (v.date && v.date !== S.form.day) loadSum(v.date);
      judgeSoon();
    };
    const closeForm = () => {
      const f = S.form;
      S.form = null;
      S.tab = S.back;
      if (f?.id) S.sel = f.id;
      render();
    };
    const validate = (v) => {
      const e = {};
      if (!v.name.trim()) e.name = T.errName;
      if (!idents(v).length) e.ident = T.errIdent;
      if (!v.date || !v.time) e.when = T.errWhen;
      else if (isPast(v.date, v.time)) e.when = T.errPast;
      if (!v.group) e.group = T.errGroup;
      return e;
    };
    const customerOf = (v) => {
      const c = { name: v.name.trim() };
      if (v.birth.trim()) c.birthDate = v.birth.trim();
      if (v.nation) c.nationality = v.nation;
      if (v.phone.trim()) c.phone = { dial: v.dial, number: v.phone.trim() };
      if (v.sid.trim()) c.sns = { type: v.sns, id: v.sid.trim() };
      if (v.email.trim()) c.email = v.email.trim();
      return c;
    };
    const bodyOf = (v) => {
      const c = customerOf(v);
      if (v.phonetic.trim()) c.phoneticName = v.phonetic.trim();
      if (v.gender) c.gender = v.gender;
      return {
        customer: c,
        start: `${v.date}T${v.time}:00`,
        groupId: v.group,
        doctorStaffId: v.doctor || null,
        counselorStaffId: v.counselor || null,
        desiredProcedures: v.procedures.trim() || null,
        interpreterLanguage: v.lang || null,
        memo: v.memo.trim() || null,
      };
    };
    // 판정(A3 · AQ10) — 이름 + 식별값이 차면 입력이 멈춘 뒤 한 번 · 값이 바뀌면 다시 · 보이기용(보내기를 막지 않음)
    // 뱃지 = DAY 사각 뱃지(day-badge) 큰 크기(day-badge--l) · 색 = 상태별 그대로 · 글자 그대로
    const bigBadge = (text, tone) => {
      const b = badge(text, tone);
      b.classList.add("day-badge--l");
      return b;
    };
    const judgeView = (f) => {
      const j = f.judge;
      if (j === "fail")
        return h("span", {
          class: "day-ag-judge",
          "data-day-ag-judge": "fail",
        });
      if (!j)
        return h(
          "span",
          { class: "day-ag-judge", "data-day-ag-judge": "before" },
          bigBadge(T.judgeBefore, "gone"),
          T.judgeHint,
        );
      const [text, tone, more] = {
        new: [T.judgeNew, "going-wait", ""],
        returning: [T.judgeReturning, "gray", ""],
        ambiguous: [T.judgeAmbiguous, "red", T.judgeCheck],
      }[j] || ["", "gone", ""];
      return h(
        "span",
        { class: "day-ag-judge", "data-day-ag-judge": j },
        text ? bigBadge(text, tone) : null,
        more,
      );
    };
    const paintJudge = () => {
      const el = root.querySelector("[data-day-ag-judge]");
      if (el && S.form) el.replaceWith(judgeView(S.form));
    };
    const judgeSoon = () => {
      const f = S.form;
      if (!f) return;
      const v = f.v;
      if (!v.name.trim() || !idents(v).length) {
        runtime.cancel(main, "ag-judge");
        f.judgeKey = "";
        if (f.judge !== null) {
          f.judge = null;
          paintJudge();
        }
        return;
      }
      const body = customerOf(v);
      const key = JSON.stringify(body);
      if (key === f.judgeKey) return;
      runtime.defer(
        main,
        "ag-judge",
        async () => {
          if (S.form !== f) return;
          f.judgeKey = key;
          const r = await call("a3", "/agency/customer-match", {
            method: "POST",
            json: body,
          });
          if (S.form !== f || f.judgeKey !== key || r.aborted) return;
          const result = str(r.data?.result);
          f.judge =
            r.ok && ["new", "returning", "ambiguous"].includes(result)
              ? result
              : "fail";
          paintJudge();
        },
        Number(conf.judgeDelayMs) || 300,
      );
    };
    // A4 — 표(f.day) · 시각 목록(f.v.date · 고른 그룹의 groups[].times — 병원 예약 등록처럼 그룹에 묶임)
    const loadSum = async (want) => {
      const f = S.form;
      if (!f) return;
      const day = want || f.day;
      const r = await call(
        `a4-${day}`,
        `/agency/day-summary?date=${encodeURIComponent(day)}`,
      );
      if (S.form !== f || r.aborted) return;
      const data = r.ok && r.data ? r.data : { groups: [], rows: [] };
      f.sums[day] = data;
      if (day === f.day) f.sum = data;
      if (f.fit && day === f.v.date) {
        f.fit = false;
        fitTime(f);
      }
      render();
    };
    const timesOf = (f) => {
      const s = f.sums[f.v.date];
      if (!s) return null;
      const g = list(s.groups).find((x) => str(x.groupId) === f.v.group);
      return g && Array.isArray(g.times)
        ? g.times.map((x) => str(x).slice(0, 5))
        : [];
    };
    // 그룹 · 날짜를 바꿔 지금 시각이 그 목록에 없으면 비움(병원 resBookSlots 와 같음)
    const fitTime = (f) => {
      const ts = timesOf(f);
      if (ts && f.v.time && !ts.includes(f.v.time)) f.v.time = "";
    };
    const sumView = (f) => {
      const t = today();
      const sum = obj(f.sum);
      const groups = list(sum.groups);
      // 고른 시각(분) — 그 줄 구간에 들면 줄 강조
      const minOf = (hm) =>
        Number(hm.slice(0, 2)) * 60 + Number(hm.slice(3, 5));
      const chosenMin = f.v.date === f.day && f.v.time ? minOf(f.v.time) : -1;
      const hmOf = (m) =>
        `${String(Math.floor(m / 60)).padStart(2, "0")}:${String(m % 60).padStart(2, "0")}`;
      const step = (n) => {
        const day = addDays(f.day, n);
        f.day = day < t ? t : day;
        f.sum = null;
        render();
        loadSum();
      };
      const prev = on(
        h(
          "button",
          { type: "button", class: "day-ag-nav", "aria-label": T.prevDay },
          ic("chevron-left"),
        ),
        "click",
        () => step(-1),
      );
      prev.disabled = f.day <= t;
      const next = on(
        h(
          "button",
          { type: "button", class: "day-ag-nav", "aria-label": T.nextDay },
          ic("chevron-right"),
        ),
        "click",
        () => step(1),
      );
      return h(
        "section",
        { class: "day-rq__c2 day-ag-sumcol", "aria-label": T.summary },
        h(
          "div",
          { class: "day-rq__sum-h" },
          h("h4", { text: T.summary }),
          h("i", { "aria-hidden": "true" }),
          h(
            "span",
            { class: "day-rq__nav" },
            prev,
            h("span", { class: "day-ag-sumdate", text: fullDay(f.day) }),
            next,
          ),
        ),
        h(
          "div",
          { class: "day-rq__sum day-ag-sumbox", "data-day-ag-scroll": "sum" },
          h(
            "table",
            { class: "day-rq__t" },
            h(
              "thead",
              {},
              h(
                "tr",
                {},
                h("th", {}),
                groups.map((g) => h("th", { text: str(g.name) })),
              ),
            ),
            h(
              "tbody",
              {},
              // 줄 = A4 rows 그대로(startMin = 예약 현황 row_starts — 정시로 내리지 않음 · 범위는 서버) ·
              // closed[i] = 예약 현황 gray_spans 회색 칸(day-res-gray) · 숫자 없음 · 못 누름
              // 줄 구간 = [startMin, 다음 줄 startMin) · 마지막 줄 = 1440 까지(SPEC-008 고침 8 ③ · BE agency_day 와 같음)
              list(sum.rows).map((r, ri, all) => {
                const start = Number(r.startMin) || 0;
                const end =
                  ri + 1 < all.length
                    ? Number(all[ri + 1].startMin) || 0
                    : 1440;
                const mine = (m) => m >= start && m < end;
                const counts = Array.isArray(r.counts) ? r.counts : [];
                const closed = Array.isArray(r.closed) ? r.closed : [];
                const here = mine(chosenMin);
                return h(
                  "tr",
                  { class: here ? "is-req" : null },
                  h("th", { text: hmOf(start) }),
                  groups.map((g, i) => {
                    if (closed[i] === true)
                      return h(
                        "td",
                        { class: "day-ag-off", "data-day-ag-closed": "" },
                        h("div", { class: "day-res-gray" }),
                      );
                    // 누르면 날짜 · 그룹 · 그 줄에 든 그 그룹 첫 times 값 — 없으면 시각 비움(SPEC-008 AG-T2)
                    const first =
                      (Array.isArray(g.times) ? g.times : [])
                        .map((x) => str(x).slice(0, 5))
                        .find((x) => mine(minOf(x))) || "";
                    const pick = here && f.v.group === str(g.groupId);
                    const b = h("button", {
                      type: "button",
                      class: `day-ag-slot${pick ? " is-on" : ""}`,
                      text: str(counts[i] ?? 0),
                    });
                    on(b, "click", () => {
                      Object.assign(f.v, {
                        date: f.day,
                        time: first,
                        group: str(g.groupId),
                      });
                      delete f.err.when;
                      delete f.err.group;
                      render();
                    });
                    return h("td", {}, b);
                  }),
                );
              }),
            ),
          ),
        ),
      );
    };
    const errLine = (text, cls = "day-ag-err") =>
      text ? h("p", { class: cls, role: "alert" }, ic("warn"), text) : null;
    const control = (f, k, el, err = false) => {
      el.setAttribute("data-day-ag-key", `f-${k}`);
      on(el, "input", () => {
        f.v[k] = el.hasAttribute("data-day-phone")
          ? phoneDigits(el.value)
          : el.value;
        judgeSoon();
      });
      return h(
        "span",
        {
          class: `ms-input ms-input--m day-ag-box${err ? " ms-input--error" : ""}`,
        },
        el,
      );
    };
    // 접근 이름(aria-label) — 칸 이름 글자 그대로(병원 pick 처럼 · 새 글자 없음). label 은 첫 칸에만 이름을 주므로
    // 한 칸에 둘이 든 줄(연락처 · SNS · 내원 일시)의 둘째 칸과 콤보 트리거 · 목록에 둔다
    const ARIA = {
      nation: T.nationality,
      gender: T.gender,
      by: T.birthDate,
      bm: T.birthDate,
      bd: T.birthDate,
      dial: T.contact,
      phone: `${str(T.contact)} ${str(T.number)}`,
      sns: T.sns,
      sid: `${str(T.sns)} ${str(T.account)}`,
      date: T.visitAt,
      time: T.visitAt,
      group: T.group,
      doctor: T.doctor,
      counselor: T.counselor,
      lang: T.language,
    };
    const input = (f, k, ph = "", err = false) => {
      const phone = k === "phone";
      const el = h("input", {
        type: "text",
        "aria-label": ARIA[k] || null,
        placeholder: ph || null,
        autocomplete: "off",
        inputmode: phone ? "numeric" : null,
        "data-day-phone": phone ? "" : null,
      });
      // 연락처 = 보이기 묶음 · 값은 숫자만(phoneFormat — 공용 · SPEC-007 §3)
      el.value = phone ? phoneFormat(f.v.dial, f.v.phone) : f.v[k];
      return control(f, k, el, err);
    };
    // 고르기 칸 = 병원 예약 등록과 같은 콤보(ui.html combobox · day-combo) — 열기 · ↑↓ · 바깥 누르면 닫힘 · 고른 줄 체크는
    // 문서 공용 팝오버 · pickOption 이 맡는다. 고르면 숨은 칸 change → 값 저장 · 그리기는 pickOption 이 끝난 뒤(포커스 = 새 트리거)
    const combo_ = (f, k, options, err = false, disabled = false) => {
      const id = `day-ag-pick-${k}`;
      const opts = pairs(options).map(([value, text]) => [
        str(value),
        str(text),
      ]);
      const chosen = opts.find(([value]) => value === f.v[k]);
      const hidden = h("input", {
        type: "hidden",
        value: f.v[k],
        "data-day-ag-val": `f-${k}`,
      });
      on(hidden, "change", () => {
        f.v[k] = hidden.value;
        f.key = "";
        if (k === "date" && hidden.value) {
          const t = today();
          f.day = hidden.value < t ? t : hidden.value;
          f.sum = null;
          f.fit = true;
          loadSum();
          if (hidden.value !== f.day) loadSum(hidden.value);
        }
        if (k === "group") fitTime(f);
        if (k === "by" || k === "bm" || k === "bd") fitBirth(f.v);
        runtime.defer(main, "ag-combo", render, 0);
        judgeSoon();
      });
      const placeholder = opts[0] && opts[0][0] === "" ? opts[0][1] : "";
      return h(
        "div",
        { class: "day-combo", "data-day-combo": "" },
        hidden,
        h(
          "button",
          {
            type: "button",
            class: `day-combo__trigger${err ? " ms-input--error" : ""}`,
            "data-day-pop": id,
            "data-day-ag-key": `f-${k}`,
            "aria-haspopup": "listbox",
            "aria-expanded": "false",
            "aria-controls": id,
            "aria-label": ARIA[k] || null,
            disabled,
          },
          h("span", {
            class: `day-combo__value${chosen && chosen[0] ? "" : " is-placeholder"}`,
            "data-day-combo-value": "",
            "data-placeholder": placeholder,
            text: chosen ? chosen[1] : placeholder,
          }),
          ic("combo-chevron"),
        ),
        h(
          "div",
          {
            id,
            class: "day-pop day-combo__list",
            role: "listbox",
            "aria-label": ARIA[k] || null,
            hidden: true,
          },
          opts.map(([value, text]) =>
            h(
              "button",
              {
                type: "button",
                class: "day-combo__opt",
                role: "option",
                "data-value": value,
                "aria-selected": String(value === f.v[k]),
              },
              h("span", { text }),
              ic("combo-check"),
            ),
          ),
        ),
      );
    };
    // 생년월일 연 · 월 · 일(고침 9) — 연 = 올해 → 1900 · 월 01 ~ 12 · 일 = 고른 연 · 월의 날 수 · 단위 글자 없이 숫자만
    const birthView = (f, err) => {
      const v = f.v;
      const pad = (n) => String(n).padStart(2, "0");
      const years = [];
      for (let y = Number(today().slice(0, 4)); y >= 1900; y--)
        years.push(String(y));
      if (v.by && !years.includes(v.by)) years.push(v.by); // 불러온 값이 범위 밖이어도 보임
      const months = Array.from({ length: 12 }, (_, i) => pad(i + 1));
      const days = Array.from({ length: daysIn(v.by, v.bm || 1) }, (_, i) =>
        pad(i + 1),
      );
      const list_ = (xs) => [["", T.choose], ...xs.map((x) => [x, x])];
      return h(
        "span",
        { class: "day-ag-ymd" },
        combo_(f, "by", list_(years), err),
        combo_(f, "bm", list_(months), err),
        combo_(f, "bd", list_(days), err),
      );
    };
    const fld = (name, box, { req = false, err = "", cls = "" } = {}) =>
      h(
        "label",
        { class: `day-ag-fld${cls ? ` ${cls}` : ""}` },
        h(
          "span",
          { class: "day-ag-fld__lb" },
          name,
          req ? h("i", { class: "day-ag-req", text: "*" }) : null,
        ),
        box,
        err ? errLine(err) : null,
      );
    const row = (...kids) =>
      h(
        "div",
        { class: `day-ag-row${kids.length > 1 ? " day-ag-row--2" : ""}` },
        kids,
      );
    const formView = () => {
      const f = S.form;
      const v = f.v;
      const e = f.err;
      const t = today();
      const days = [];
      for (let i = -1; i <= 14; i++) days.push(addDays(t, i));
      if (v.date && !days.includes(v.date)) days.push(v.date);
      days.sort();
      // 시각 목록 = 고른 날의 A4 groups[].times(고른 그룹) · 그룹 안 고르면 못 고름 · 아직 안 받았으면 지금 값만
      const times = [...(timesOf(f) || [])];
      if (v.time && !times.includes(v.time)) times.push(v.time);
      times.sort();
      const choose = [["", T.choose]];
      const doctors = S.staff.filter((s) =>
        (s.roleTags || []).includes("DOCTOR"),
      );
      const counselors = S.staff.filter((s) =>
        (s.roleTags || []).includes("COUNSELOR"),
      );
      const memo = h("textarea", {
        class: "day-textarea day-ag-memo",
        "aria-label": T.memo,
      });
      memo.value = v.memo;
      const memoBox = control(f, "memo", memo);
      memoBox.className = "day-ag-memo-box";
      const send = btn(
        "primary",
        "l",
        f.mode === "edit" ? T.formSendEdit : T.formSend,
        () => sendForm(),
      );
      send.disabled = f.sending;
      return h(
        "div",
        { class: "day-ag-book" },
        h(
          "div",
          { class: "day-ag-book__l" },
          h(
            "div",
            { class: "day-ag-form", "data-day-ag-scroll": "form" },
            Object.keys(e).length
              ? errLine(T.formError, "day-ag-err is-blk")
              : null,
            h(
              "div",
              { class: "day-ag-sec" },
              // 판정 = 「고객」 제목 옆 큰 뱃지(고침 9 · 칸 아래 칩 자리 없앰)
              h(
                "div",
                { class: "day-ag-sec__h" },
                h("h4", { text: T.customer }),
                judgeView(f),
              ),
              fld(T.nameField, input(f, "name", T.phName, !!e.name), {
                req: true,
                err: e.name,
              }),
              row(
                fld(T.phoneticName, input(f, "phonetic", T.phPhonetic)),
                fld(T.birthDate, birthView(f, !!e.ident)),
              ),
              row(
                fld(
                  T.nationality,
                  combo_(f, "nation", [...choose, ...pairs(conf.nations)]),
                ),
                fld(
                  T.gender,
                  combo_(f, "gender", [...choose, ...pairs(conf.genders)]),
                ),
              ),
              fld(
                T.contact,
                h(
                  "span",
                  {
                    class: "day-ag-ct",
                    "data-day-phone-box": '[data-day-ag-val="f-dial"]',
                  },
                  combo_(
                    f,
                    "dial",
                    [...choose, ...pairs(conf.dials)],
                    !!e.ident,
                  ),
                  input(f, "phone", T.number, !!e.ident),
                ),
              ),
              fld(
                T.sns,
                h(
                  "span",
                  { class: "day-ag-ct" },
                  combo_(f, "sns", [...choose, ...pairs(conf.sns)], !!e.ident),
                  input(f, "sid", T.account, !!e.ident),
                ),
              ),
              fld(T.email, input(f, "email", T.phEmail, !!e.ident)),
              e.ident
                ? errLine(e.ident)
                : h("p", { class: "day-ag-hint" }, ic("warn"), T.identHint),
            ),
            h(
              "div",
              { class: "day-ag-sec" },
              h("h4", { text: T.reservationInfo }),
              row(
                fld(
                  T.visitAt,
                  h(
                    "span",
                    { class: "day-ag-row day-ag-row--2" },
                    combo_(
                      f,
                      "date",
                      [...choose, ...days.map((d) => [d, dayLabel(d)])],
                      !!e.when,
                    ),
                    combo_(
                      f,
                      "time",
                      [...choose, ...times.map((x) => [x, x])],
                      !!e.when,
                      !v.group,
                    ),
                  ),
                  { req: true, err: e.when },
                ),
                fld(
                  T.group,
                  combo_(
                    f,
                    "group",
                    [
                      ...choose,
                      ...S.groups.map((g) => [str(g.groupId), str(g.name)]),
                    ],
                    !!e.group,
                  ),
                  { req: true, err: e.group },
                ),
              ),
              row(
                fld(
                  T.doctor,
                  combo_(f, "doctor", [
                    ["", T.noStaff],
                    ...doctors.map((s) => [
                      str(s.staffId),
                      tx("doctorName", { name: str(s.name) }),
                    ]),
                  ]),
                ),
                fld(
                  T.counselor,
                  combo_(f, "counselor", [
                    ["", T.noStaff],
                    ...counselors.map((s) => [str(s.staffId), str(s.name)]),
                  ]),
                ),
              ),
              fld(T.procedures, input(f, "procedures", T.phProcedures)),
              fld(
                T.language,
                combo_(f, "lang", [["", T.languageNone], ...pairs(conf.langs)]),
              ),
              fld(T.memo, memoBox),
              kv(T.funnel, val(str(auth?.funnel))),
            ),
          ),
          h(
            "div",
            { class: "day-ag-foot" },
            btn("filled-gray", "l", T.formCancel, closeForm),
            send,
          ),
        ),
        sumView(f),
      );
    };
    const sendForm = async () => {
      const f = S.form;
      if (!f || f.sending) return;
      f.err = validate(f.v);
      if (Object.keys(f.err).length) return render();
      const body = bodyOf(f.v);
      const sent = JSON.stringify(body);
      // 같은 본문 다시 보내기 = 같은 Idempotency-Key(처음 응답 재생) · 본문이 바뀌면 새 키
      if (!f.key || f.sent !== sent) {
        f.key = uuid();
        f.sent = sent;
      }
      f.sending = true;
      render();
      const r =
        f.mode === "new"
          ? await call("send", "/reservation-requests", {
              method: "POST",
              json: body,
              idem: f.key,
            })
          : await call(
              "send",
              `/reservation-requests/${encodeURIComponent(f.id)}/versions`,
              {
                method: "POST",
                json: { kind: "change", ...body },
                idem: f.key,
              },
            );
      if (S.form !== f) return;
      f.sending = false;
      if (!r.ok) {
        // 칸 오류로 그릴 수 있는 것(지난 시각)만 칸에 · 그 밖 400 · 404 · 409 · 429 · 통신 실패 =
        // AG-F3 머리 글만(칸 강조는 다음 판 — 코드 검수 1 W5 코디 결정) · 말없이 다시 켜지지 않게
        f.err =
          r.data?.error?.code === "request_past_start"
            ? { when: T.errPast }
            : { server: T.formError };
        return render();
      }
      const id = str(r.data?.requestId) || f.id;
      toast(f.mode === "new" ? T.toastSent : T.toastEdited);
      S.form = null;
      S.tab = S.back;
      S.sel = id;
      S.row = null;
      await loadDetail(id);
      const d = S.details.get(id);
      if (S.tab === "all" && d)
        S.row = {
          requestId: id,
          phoneticName: str(cu(curV(d)).phoneticName),
          name: str(cu(curV(d)).name),
        };
      render();
      poll();
      if (S.tab === "all") search();
    };

    // ── 스레드 쓰기 — 댓글(E6) · 철회(E3) · 취소 요청(E2 cancel) ──
    const sendComment = async (d) => {
      const id = d.requestId;
      const body = str(S.text[id]).trim();
      if (!body) return;
      const r = await call(
        "e6",
        `/reservation-requests/${encodeURIComponent(id)}/comments`,
        {
          method: "POST",
          json: { type: "message", body },
          idem: uuid(),
        },
      );
      if (!r.ok) return;
      S.text[id] = "";
      await loadDetail(id);
      render();
    };
    const openModal = (kind, d) => {
      S.modal = { kind, id: d.requestId, reason: "", busy: false, key: uuid() };
      render();
    };
    const confirmModal = async () => {
      const m = S.modal;
      if (!m || m.busy) return;
      m.busy = true;
      render();
      const path = `/reservation-requests/${encodeURIComponent(m.id)}`;
      const r =
        m.kind === "withdraw"
          ? await call("e3", `${path}/withdraw`, { method: "POST" })
          : await call("e2c", `${path}/versions`, {
              method: "POST",
              json: { kind: "cancel", reason: m.reason.trim() || null },
              idem: m.key,
            });
      if (S.modal !== m) return;
      m.busy = false;
      if (!r.ok) return render();
      toast(m.kind === "withdraw" ? T.toastWithdrawn : T.toastCanceled);
      S.modal = null;
      await loadDetail(m.id);
      render();
      poll();
    };
    const modalView = () => {
      const m = S.modal;
      if (!m) return null;
      const wd = m.kind === "withdraw";
      let body;
      if (wd) body = h("p", { class: "day-ag-md__p", text: T.withdrawBody });
      else {
        const area = h("textarea", {
          class: "day-textarea",
          "data-day-ag-key": "cx-reason",
        });
        area.value = m.reason;
        on(area, "input", () => {
          m.reason = area.value;
        });
        body = h(
          "label",
          { class: "day-ag-fld" },
          h("span", { class: "day-ag-fld__lb", text: T.cancelReasonField }),
          area,
        );
      }
      const close = () => {
        S.modal = null;
        render();
      };
      const ok = btn(
        wd ? "solid-red" : "primary",
        "l",
        wd ? T.withdraw : T.cancelSend,
        confirmModal,
      );
      ok.disabled = m.busy;
      return [
        on(h("div", { class: "day-ag-scrim is-top" }), "click", close),
        h(
          "div",
          {
            class: "day-ag-md day-ag-md--s",
            role: "dialog",
            "aria-modal": "true",
            "aria-labelledby": "day-ag-md-title",
          },
          h(
            "div",
            { class: "day-ag-md__head" },
            h("h3", {
              id: "day-ag-md-title",
              text: wd ? T.withdrawTitle : T.cancelTitle,
            }),
            on(
              h(
                "button",
                {
                  type: "button",
                  class: "day-ag-md__x",
                  "aria-label": T.close,
                },
                ic("x"),
              ),
              "click",
              close,
            ),
          ),
          h("div", { class: "day-ag-md__body day-ag-md__body--col" }, body),
          h(
            "div",
            { class: "day-ag-md__foot" },
            btn("filled-gray", "l", T.close, close),
            ok,
          ),
        ),
      ];
    };

    // ── AG-R 요청 목록(U-A8) — 조회 줄 · 합계 · 표(모바일 카드) · 품목 접기 · 상세 모달 · 엑셀(A6) ──
    const qsOf = (q) => {
      const qs = new URLSearchParams({ from: q.from, to: q.to });
      for (const s of q.st) qs.append("status", s);
      if (q.name.trim()) qs.set("name", q.name.trim());
      return qs;
    };
    const search = async () => {
      const q = S.qa;
      if (!q.st.length) {
        S.rows = {
          items: [],
          totals: { requests: 0, confirmed: 0, amount: 0 },
        };
        return render();
      }
      const r = await call("a5", `/agency/reservations?${qsOf(q)}`);
      if (r.aborted || S.qa !== q) return;
      S.rows = r.ok && r.data ? r.data : { items: [], totals: null };
      render();
    };
    const apply = () => {
      S.qa = { ...S.q, st: [...S.q.st] };
      S.stDD = false;
      S.qOpen = false;
      render();
      search();
    };
    const excel = async () => {
      const q = S.qa;
      if (!q.st.length) return;
      const r = await call("a6", `/agency/reservations.xlsx?${qsOf(q)}`, {
        file: true,
      });
      if (!r.ok || !r.blob) return;
      const url = URL.createObjectURL(r.blob);
      const m = /filename\*=UTF-8''([^;]+)|filename="?([^";]+)"?/i.exec(
        str(r.disposition),
      );
      let name = "reservations.xlsx";
      try {
        if (m) name = decodeURIComponent(m[1] || m[2]);
      } catch {
        /* 이름을 못 읽으면 기본 이름 */
      }
      const a = h("a", { href: url, download: name, hidden: true });
      document.body.append(a);
      a.click();
      a.remove();
      runtime.defer(main, "ag-xls-url", () => URL.revokeObjectURL(url), 1000);
      toast(T.toastExcel);
    };
    const rowKey = (r) => str(r.requestId) || `v:${str(r.reservationId)}`;
    const amountCell = (r) =>
      r.amount !== null && r.amount !== undefined
        ? h("b", { text: won(r.amount) })
        : off(r.beforeVisit ? T.beforeVisit : T.dash);
    const lines = (r) => {
      const out = [];
      for (const it of list(r.items)) {
        out.push({
          p: true,
          cx: !!it.canceled,
          name: str(it.name),
          amount: it.amount,
        });
        for (const part of Array.isArray(it.parts) ? it.parts : [])
          out.push({
            p: false,
            cx: !!it.canceled,
            name: tx("part", { name: str(part) }),
            amount: null,
          });
      }
      return out;
    };
    const cx = (x, text) => (x.cx ? h("s", { text }) : text);
    const openRow = (r) => {
      S.row = r;
      S.sel = r.requestId || null;
      render();
      if (r.requestId && !S.details.has(r.requestId))
        loadDetail(r.requestId).then(() => auth && render());
    };
    const fold = (key, cls, content) =>
      on(
        h(
          "button",
          {
            type: "button",
            class: `${cls}${S.open[key] ? " is-open" : ""}`,
            "aria-expanded": S.open[key] ? "true" : "false",
          },
          content,
        ),
        "click",
        () => {
          S.open[key] = !S.open[key];
          render();
        },
      );
    const visitText = (iso) => whenOf(iso);
    const tableRow = (r) => {
      const key = rowKey(r);
      const all = lines(r);
      const open = !!S.open[key];
      const tb = on(
        h(
          "tbody",
          { class: S.row && rowKey(S.row) === key ? "is-on" : null },
          h(
            "tr",
            { class: "day-ag-tr" },
            h("td", { text: visitText(r.visitAt) }),
            h("td", {}, h("b", { text: str(r.phoneticName) || str(r.name) })),
            h("td", { text: str(r.name), title: str(r.name) }),
            h("td", {}, val(nation(str(r.nationality)))),
            h("td", { text: str(r.groupName) }),
            h("td", {}, stBadge(r.status)),
            h("td", {
              class: "day-ag-s",
              text: r.requestedAt ? stamp(r.requestedAt) : T.dash,
            }),
            h("td", { class: "is-r" }, amountCell(r)),
            h(
              "td",
              { class: "day-ag-fc" },
              all.length ? fold(key, "day-ag-fold", ic("chevron-down")) : null,
            ),
          ),
          (open ? all : []).map((x) =>
            h(
              "tr",
              {
                class: `day-ag-it ${x.p ? "is-p" : "is-c"}${x.cx ? " is-cx" : ""}`,
              },
              h("td", {}),
              h(
                "td",
                { class: "day-ag-nm", colspan: "6", title: x.name },
                cx(x, x.name),
              ),
              h(
                "td",
                { class: "is-r" },
                x.amount === null || x.amount === undefined
                  ? null
                  : cx(x, num(x.amount)),
              ),
              h("td", {}),
            ),
          ),
        ),
        "click",
        () => openRow(r),
      );
      return tb;
    };
    const mobileCard = (r) => {
      const key = rowKey(r);
      const all = lines(r);
      const open = !!S.open[key];
      const n = list(r.items).length;
      return on(
        h(
          "div",
          {
            class: `day-ag-rcard${S.row && rowKey(S.row) === key ? " is-on" : ""}`,
            role: "button",
            tabindex: "0",
          },
          h(
            "span",
            { class: "day-ag-rcard__t" },
            h("b", { text: str(r.phoneticName) || str(r.name) }),
            stBadge(r.status),
          ),
          h("span", {
            class: "day-ag-rcard__l",
            text: [visitText(r.visitAt), str(r.groupName)]
              .filter(Boolean)
              .join(" / "),
          }),
          h("span", {
            class: "day-ag-rcard__s",
            text: [
              str(r.name),
              r.requestedAt
                ? tx("requestedAt", { at: stamp(r.requestedAt) })
                : "",
            ]
              .filter(Boolean)
              .join(" · "),
          }),
          open && all.length
            ? h(
                "span",
                { class: "day-ag-rcard__it" },
                all.map((x) =>
                  h(
                    "p",
                    {
                      class: `day-ag-ci ${x.p ? "is-p" : "is-c"}${x.cx ? " is-cx" : ""}`,
                    },
                    h("span", {}, cx(x, x.name)),
                    x.amount === null || x.amount === undefined
                      ? null
                      : h("i", {}, cx(x, num(x.amount))),
                  ),
                ),
              )
            : null,
          h(
            "span",
            { class: "day-ag-rcard__sum" },
            all.length
              ? fold(key, "day-ag-cfold", [
                  tx("items", { n }),
                  ic("chevron-down"),
                ])
              : h("span", { text: T.colAmount }),
            amountCell(r),
          ),
        ),
        "click",
        () => openRow(r),
      );
    };
    const statusCombo = () => {
      const picked = ST_ALL.filter((k) => S.q.st.includes(k));
      const show = picked.slice(0, 2);
      const more = picked.length - show.length;
      const trigger = on(
        h(
          "div",
          {
            class: `day-ag-combo${S.stDD ? " is-open" : ""}`,
            role: "button",
            tabindex: "0",
            "aria-haspopup": "listbox",
            "aria-expanded": S.stDD ? "true" : "false",
            "data-day-ag-key": "st-combo",
          },
          h(
            "span",
            { class: "day-ag-tags" },
            picked.length
              ? [
                  show.map((k) =>
                    h(
                      "span",
                      { class: "day-ag-tag" },
                      ST[k],
                      on(
                        h(
                          "button",
                          { type: "button", "aria-label": ST[k] },
                          ic("x-12"),
                        ),
                        "click",
                        () => {
                          S.q.st = S.q.st.filter((x) => x !== k);
                          render();
                        },
                      ),
                    ),
                  ),
                  more
                    ? h("span", {
                        class: "day-ag-more",
                        text: tx("more", { n: more }),
                      })
                    : null,
                ]
              : h("span", { class: "day-ag-ph", text: T.statusPick }),
          ),
          ic("chevron-down-20"),
        ),
        "click",
        () => {
          S.stDD = !S.stDD;
          render();
        },
      );
      return h(
        "div",
        { class: "day-ag-stc", "data-day-ag-stc": "" },
        trigger,
        S.stDD
          ? h(
              "div",
              {
                class: "day-ag-dd",
                role: "listbox",
                "aria-multiselectable": "true",
              },
              ST_ALL.map((k) => {
                const onK = picked.includes(k);
                const box = h("input", {
                  type: "checkbox",
                  class: "ms-checkbox",
                  tabindex: "-1",
                  "aria-hidden": "true",
                });
                box.checked = onK;
                return on(
                  h(
                    "button",
                    {
                      type: "button",
                      class: "day-ag-opt",
                      role: "option",
                      "aria-selected": onK ? "true" : "false",
                    },
                    box,
                    ST[k],
                  ),
                  "click",
                  (e) => {
                    e.preventDefault();
                    S.q.st = onK
                      ? S.q.st.filter((x) => x !== k)
                      : ST_ALL.filter((x) => S.q.st.includes(x) || x === k);
                    render();
                  },
                );
              }),
            )
          : null,
      );
    };
    const dateInput = (k) => {
      const el = h("input", {
        type: "date",
        class: "day-ag-date",
        "data-day-ag-key": `q-${k}`,
        required: true,
      });
      el.value = S.q[k];
      return on(el, "change", () => {
        if (el.value) S.q[k] = el.value;
      });
    };
    const queryView = () => {
      const qa = S.qa;
      const status =
        qa.st.length === ST_ALL.length
          ? T.statusAll
          : qa.st.map((k) => ST[k]).join(", ") || T.none;
      const nameIn = h("input", {
        type: "search",
        placeholder: T.phNameSearch,
        "aria-label": T.customerName,
        autocomplete: "off",
        "data-day-ag-key": "q-name",
      });
      nameIn.value = S.q.name;
      on(nameIn, "input", () => {
        S.q.name = nameIn.value;
      });
      const month = (n) => () => {
        const k = S.q.mon + n;
        S.q = { ...q0(k), st: [...S.q.st], name: S.q.name };
        apply();
      };
      const form = on(
        h(
          "form",
          { class: `day-ag-q${S.qOpen ? " is-open" : ""}`, role: "search" },
          h(
            "div",
            { class: "day-ag-q__f" },
            h("span", { text: T.period }),
            h(
              "span",
              { class: "day-ag-q__per" },
              on(
                h(
                  "button",
                  {
                    type: "button",
                    class: "day-ag-nav",
                    "aria-label": T.prevMonth,
                  },
                  ic("chevron-left"),
                ),
                "click",
                month(-1),
              ),
              dateInput("from"),
              h("span", { class: "day-ag-to", text: T.to }),
              dateInput("to"),
              on(
                h(
                  "button",
                  {
                    type: "button",
                    class: "day-ag-nav",
                    "aria-label": T.nextMonth,
                  },
                  ic("chevron-right"),
                ),
                "click",
                month(1),
              ),
            ),
          ),
          h(
            "div",
            { class: "day-ag-q__f" },
            h("span", { text: T.status }),
            statusCombo(),
          ),
          h(
            "div",
            { class: "day-ag-q__f" },
            h("span", { text: T.customerName }),
            h(
              "label",
              { class: "ms-input ms-input--m day-ag-search" },
              nameIn,
              ic("search"),
            ),
          ),
          h("button", {
            type: "submit",
            class: "ms-btn ms-btn--primary day-btn--m day-ag-q__go",
            text: T.search,
          }),
        ),
        "submit",
        (e) => {
          e.preventDefault();
          apply();
        },
      );
      return [
        on(
          h(
            "button",
            {
              type: "button",
              class: `day-ag-q__tog${S.qOpen ? " is-open" : ""}`,
              "aria-expanded": S.qOpen ? "true" : "false",
            },
            h("span", {
              text: tx("queryLine", {
                range: `${md(qa.from)} ${T.to} ${md(qa.to)}`,
                status,
                name: qa.name.trim() ? ` · 「${qa.name.trim()}」` : "",
              }),
            }),
            ic("chevron-down"),
          ),
          "click",
          () => {
            S.qOpen = !S.qOpen;
            render();
          },
        ),
        form,
      ];
    };
    const allView = () => {
      const data = S.rows;
      const items = list(data?.items);
      const totals = obj(data?.totals);
      const empty = h("span", { class: "day-ag-empty", text: T.emptyResult });
      const kpi = (name, value, cls = "") =>
        h(
          "span",
          { class: `day-ag-kpi${cls ? ` ${cls}` : ""}` },
          name,
          h("b", { text: value }),
        );
      const heads = [
        T.colVisit,
        T.colPhonetic,
        T.colName,
        T.colNationality,
        T.colGroup,
        T.colStatus,
        T.colRequested,
        T.colAmount,
      ];
      const cols = [
        "visit",
        "phonetic",
        "name",
        "nation",
        "group",
        "status",
        "requested",
        "amount",
        "fold",
      ];
      return h(
        "div",
        { class: "day-ag-tv", "data-day-ag-scroll": "tv" },
        queryView(),
        h(
          "div",
          { class: "day-ag-kpis" },
          kpi(T.kpiRequests, tx("kpiCount", { n: num(totals.requests) })),
          kpi(T.kpiConfirmed, tx("kpiCount", { n: num(totals.confirmed) })),
          kpi(T.kpiAmount, won(totals.amount), "is-sum"),
          btn("black", "m36", T.excel, excel, "day-ag-xls"),
        ),
        h(
          "div",
          { class: "day-ag-tw" },
          h(
            "table",
            { class: "day-ag-t" },
            h(
              "colgroup",
              {},
              cols.map((c) => h("col", { class: `day-ag-col--${c}` })),
            ),
            h(
              "thead",
              {},
              h(
                "tr",
                {},
                heads.map((t, i) =>
                  h("th", { class: i === 7 ? "is-r" : null, text: t }),
                ),
                h("th", {}),
              ),
            ),
            data === null
              ? null
              : items.length
                ? items.map(tableRow)
                : h(
                    "tbody",
                    { class: "day-ag-none" },
                    h(
                      "tr",
                      { class: "is-empty" },
                      h("td", { colspan: "9" }, empty),
                    ),
                  ),
          ),
        ),
        h(
          "div",
          { class: "day-ag-rcards" },
          data === null
            ? null
            : items.length
              ? items.map(mobileCard)
              : empty.cloneNode(true),
        ),
      );
    };
    // 상세 모달(AG-R7) — 스레드 있는 줄 = 요약 + 스레드 · 스레드 없는 예약 줄 = 예약 요약만(내원 일시 · 예약 그룹 · 이름 · 국적 · 품목)
    const rowModal = () => {
      const r = S.row;
      if (!r || S.tab !== "all") return null;
      const close = () => {
        S.row = null;
        S.sel = null;
        render();
      };
      const d = r.requestId ? S.details.get(r.requestId) : null;
      let body;
      if (r.requestId)
        body = d ? detail(d) : h("div", { class: "day-ag-detail is-blank" });
      else
        body = h(
          "section",
          { class: "day-ag-sum day-ag-sum--only" },
          h(
            "div",
            { class: "day-rq__kvs" },
            kv(T.visitAt, h("b", { text: visitText(r.visitAt) }), "is-head"),
            kv(T.group, val(str(r.groupName))),
            kv(T.passportName, val(str(r.name))),
            kv(T.phoneticName, val(str(r.phoneticName))),
            kv(T.nationality, val(nation(str(r.nationality)))),
            kv(T.colAmount, amountCell(r)),
          ),
          lines(r).length
            ? h(
                "div",
                { class: "day-ag-rcard__it day-ag-items" },
                lines(r).map((x) =>
                  h(
                    "p",
                    {
                      class: `day-ag-ci ${x.p ? "is-p" : "is-c"}${x.cx ? " is-cx" : ""}`,
                    },
                    h("span", {}, cx(x, x.name)),
                    x.amount === null || x.amount === undefined
                      ? null
                      : h("i", {}, cx(x, num(x.amount))),
                  ),
                ),
              )
            : null,
        );
      return [
        on(h("div", { class: "day-ag-scrim" }), "click", close),
        h(
          "div",
          {
            class: "day-ag-md day-ag-md--detail",
            role: "dialog",
            "aria-modal": "true",
            "aria-labelledby": "day-ag-dmd-title",
          },
          h(
            "div",
            { class: "day-ag-md__head" },
            h(
              "h3",
              { id: "day-ag-dmd-title" },
              h("span", { text: str(r.phoneticName) || str(r.name) }),
              h("small", { text: str(r.name) }),
            ),
            on(
              h(
                "button",
                {
                  type: "button",
                  class: "day-ag-md__x",
                  "aria-label": T.close,
                },
                ic("x"),
              ),
              "click",
              close,
            ),
          ),
          h("div", { class: "day-ag-md__body" }, body),
        ),
      ];
    };

    // ── AG-L 로그인(U-A1) ──
    const login = async (id, pw) => {
      if (S.busy) return;
      S.login.id = id;
      S.busy = true;
      render();
      const r = await call("a1", "/agency/token", {
        method: "POST",
        form: { grant_type: "password", username: id, password: pw },
        login: true,
      });
      S.busy = false;
      if (!r.ok || !r.data?.access_token) {
        S.login.err = r.status === 429 ? "locked" : "fail";
        return render();
      }
      const d = r.data;
      auth = {
        token: str(d.access_token),
        agency: str(obj(d.agency).name),
        hospital: str(obj(d.hospital).name),
        funnel: str(obj(d.funnel).name),
      };
      store.set(auth);
      S = fresh();
      begin();
    };
    const logout = async () => {
      await call("a2", "/agency/logout", { method: "POST", login: true });
      drop();
    };
    const loginView = () => {
      const l = S.login;
      const err = !!l.err;
      const box = (el) =>
        h("span", { class: `ms-input${err ? " ms-input--error" : ""}` }, el);
      const idIn = h("input", {
        type: "text",
        name: "username",
        autocomplete: "username",
        "data-day-ag-key": "login-id",
      });
      idIn.value = l.id;
      on(idIn, "input", () => {
        l.id = idIn.value;
      });
      const pwIn = h("input", {
        type: "password",
        name: "password",
        autocomplete: "current-password",
        "data-day-ag-key": "login-pw",
      });
      const submit = h("button", {
        type: "submit",
        class: "ms-btn ms-btn--primary ms-btn--l day-btn--full",
        text: T.login,
      });
      submit.disabled = S.busy;
      return h(
        "div",
        { class: "day-login day-ag-login" },
        h(
          "section",
          { class: "day-login__card", "aria-labelledby": "day-ag-login-title" },
          h("p", { class: "day-login__brand", text: T.brand }),
          h(
            "h1",
            {
              id: "day-ag-login-title",
              class: "day-login__title day-ag-login__title",
            },
            T.product,
            h("small", { text: T.forAgency }),
          ),
          err
            ? h("div", {
                role: "alert",
                class: "ms-banner ms-banner--danger",
                text: l.err === "locked" ? T.loginLocked : T.loginFail,
              })
            : null,
          on(
            h(
              "form",
              { class: "day-login__form", novalidate: true },
              h(
                "label",
                { class: "ms-field" },
                h("span", { class: "ms-label", text: T.loginId }),
                box(idIn),
              ),
              h(
                "label",
                { class: "ms-field" },
                h("span", { class: "ms-label", text: T.password }),
                box(pwIn),
              ),
              submit,
            ),
            "submit",
            (e) => {
              e.preventDefault();
              login(idIn.value.trim(), pwIn.value);
            },
          ),
        ),
      );
    };

    // ── AG-S 틀 ──
    const go = (tab) => {
      S.tab = tab;
      S.form = null;
      S.modal = null;
      S.sel = null;
      S.row = null;
      S.stDD = false;
      render();
      if (tab === "all" && S.rows === null) search();
    };
    const shellView = () => {
      const cur = S.tab === "form" ? S.back : S.tab;
      const d = S.tab === "now" && S.sel ? S.details.get(S.sel) : null;
      const title =
        S.tab === "form"
          ? S.form.mode === "new"
            ? T.newRequest
            : tx("editTitle", { name: S.form.name })
          : cur === "now"
            ? T.tabNow
            : T.tabAll;
      const head = h(
        "div",
        { class: `day-page-head day-ag-head${d ? " has-sel" : ""}` },
        d
          ? h(
              "span",
              { class: "day-ag-head__back" },
              on(
                h(
                  "button",
                  {
                    type: "button",
                    class: "day-ag-nav",
                    "aria-label": T.tabNow,
                  },
                  ic("chevron-left"),
                ),
                "click",
                () => {
                  S.sel = null;
                  render();
                },
              ),
              h("span", { text: nameOf(curV(d)) }),
            )
          : null,
        h("span", { class: "day-ag-head__title", text: title }),
        S.tab !== "form"
          ? h(
              "div",
              { class: "day-page-head__right" },
              btn(
                "primary",
                "ss",
                [ic("plus-12"), T.newRequest],
                () => openForm("new"),
                "day-ag-new",
              ),
            )
          : null,
      );
      const view =
        S.tab === "form" ? formView() : S.tab === "all" ? allView() : nowView();
      return h(
        "div",
        { class: "day-app day-ag-app" },
        h(
          "nav",
          { class: "day-rail" },
          h(
            "span",
            { class: "day-rail__item", "aria-current": "page" },
            ic("calendar-days"),
            T.rail,
          ),
        ),
        h(
          "div",
          { class: "day-main day-ag-main" },
          h(
            "header",
            { class: "day-header day-ag-header" },
            h(
              "div",
              { class: "day-hospital day-ag-hd" },
              h("span", { text: str(auth.agency) }),
              h("i", { "aria-hidden": "true" }),
              h("span", { text: str(auth.hospital) }),
            ),
            h(
              "nav",
              { class: "day-tabs day-ag-tabs" },
              [
                ["now", T.tabNow],
                ["all", T.tabAll],
              ].map(([k, name]) =>
                on(
                  h("button", {
                    type: "button",
                    class: "day-tab",
                    "aria-current": k === cur ? "page" : null,
                    text: name,
                  }),
                  "click",
                  () => go(k),
                ),
              ),
            ),
            h(
              "div",
              { class: "day-header__tools" },
              btn("gray", "ss", T.logout, logout),
            ),
          ),
          head,
          h(
            "div",
            { class: "day-ag-content", "data-day-ag-scroll": "content" },
            view,
          ),
        ),
        rowModal(),
        modalView(),
      );
    };

    // ── 그리기 — 포커스 · 커서 · 스크롤을 지킨다 ──
    const render = () => {
      const a = document.activeElement;
      const keyed =
        a && root.contains(a) ? a.getAttribute("data-day-ag-key") : null;
      let caret = null;
      try {
        if (keyed && typeof a.selectionStart === "number")
          caret = [a.selectionStart, a.selectionEnd];
      } catch {
        caret = null;
      }
      const scrolls = {};
      for (const el of root.querySelectorAll("[data-day-ag-scroll]"))
        scrolls[el.getAttribute("data-day-ag-scroll")] = el.scrollTop;
      // 열린 콤보 목록은 다시 그려도 열린 채(30초 갱신 등 — 새 목록으로 다시 연다)
      const popId = openPop && root.contains(openPop.pop) ? openPop.pop.id : "";
      if (popId) closePop(false);
      acts.clear();
      root.replaceChildren(auth ? shellView() : loginView());
      const popAgain = popId
        ? root.querySelector(`[data-day-pop="${CSS.escape(popId)}"]`)
        : null;
      if (popAgain && !popAgain.disabled) togglePop(popAgain);
      for (const el of root.querySelectorAll("[data-day-ag-scroll]")) {
        const k = el.getAttribute("data-day-ag-scroll");
        if (k in scrolls) el.scrollTop = scrolls[k];
      }
      // 스레드 = 늘 맨 아래가 보이게(처음 열 때 · 줄이 늘 때 — 병원 3열과 같음)
      for (const tl of root.querySelectorAll("[data-day-ag-tl]")) {
        const id = tl.getAttribute("data-day-ag-tl");
        const n = tl.getAttribute("data-day-ag-n");
        if (S.tl[id] !== n) tl.scrollTop = tl.scrollHeight;
        S.tl[id] = n;
      }
      const el = keyed
        ? root.querySelector(`[data-day-ag-key="${CSS.escape(keyed)}"]`)
        : null;
      if (el) {
        el.focus({ preventScroll: true });
        if (caret && typeof el.setSelectionRange === "function")
          try {
            el.setSelectionRange(caret[0], caret[1]);
          } catch {
            /* 날짜 칸 등 커서가 없는 칸 */
          }
      } else if (!auth && !S.busy) {
        root
          .querySelector(
            `[data-day-ag-key="${S.login.id ? "login-pw" : "login-id"}"]`,
          )
          ?.focus();
      }
    };
    document.addEventListener("keydown", (e) => {
      if (!auth || !main.isConnected) return;
      if (e.key === "Escape") {
        if (S.modal) S.modal = null;
        else if (S.stDD) S.stDD = false;
        else if (S.row) {
          S.row = null;
          S.sel = null;
        } else return;
        render();
        return;
      }
      if (
        (e.key === "Enter" || e.key === " ") &&
        e.target?.matches?.(".day-ag-rcard, .day-ag-combo")
      ) {
        if (!main.contains(e.target)) return;
        e.preventDefault();
        e.target.click();
      }
    });
    // 상태 목록 = 바깥을 누르면 닫힘(다시 그리지 않고 · 같은 누름이 [검색] 등에 그대로 닿게 — 시안 v6)
    document.addEventListener("mousedown", (e) => {
      if (!S.stDD || e.target?.closest?.("[data-day-ag-stc]")) return;
      S.stDD = false;
      root.querySelector(".day-ag-dd")?.remove();
      const c = root.querySelector(".day-ag-combo");
      c?.classList.remove("is-open");
      c?.setAttribute("aria-expanded", "false");
    });
    if (auth) begin();
    else render();
  }

  // reservation_request = 예약 요청 스레드(DAY-SPEC-008 · SPEC-005 U-6) — 누르면 예약 현황 그 날짜 + 그 스레드 창
  const NOTIFY_KIND = [
    "doctor_call",
    "doctor_call_cancel",
    "reservation_request",
  ];
  let stopNotify = () => {};
  let notifyExpired = false;
  const startNotify = () => {
    stopNotify();
    const base = document.body?.getAttribute("data-day-notify");
    if (
      notifyExpired ||
      !base ||
      !("Notification" in window) ||
      !("EventSource" in window)
    )
      return;
    const seen = new Set();
    const shownByCall = new Map();
    let ready = false;
    const markSeen = (data) => {
      (data.items || []).forEach((i) => seen.add(String(i.id)));
      ready = true;
    };
    const closeCall = (callId) => {
      (shownByCall.get(callId) || []).forEach((n) => n.close());
      shownByCall.delete(callId);
    };
    const show = (item) => {
      const callId = item.target?.callId ? String(item.target.callId) : "";
      if (item.kind === "doctor_call_cancel" && callId) closeCall(callId);
      if (Notification.permission !== "granted") return;
      try {
        const n = new Notification(item.title || "", {
          body: item.body || "",
          tag: String(item.id),
        });
        if (item.kind === "doctor_call" && callId)
          shownByCall.set(callId, [...(shownByCall.get(callId) || []), n]);
        n.onclick = () => {
          window.focus();
          n.close();
          const requestId = item.target?.requestId;
          if (item.kind === "reservation_request" && requestId) {
            const q = new URLSearchParams({ request: String(requestId) });
            if (item.target?.date) q.set("date", String(item.target.date));
            window.location.assign(`/reservations?${q}`);
            return;
          }
          if (window.location.pathname !== "/board")
            window.location.assign("/board");
        };
      } catch {
        // Unsupported OS notification delivery does not affect the in-app inbox.
      }
    };
    const requests = createSingleFlight(
      () =>
        runtime.json(document, "notify-list", base, {
          credentials: "same-origin",
          headers: { Accept: "application/json" },
        }),
      (data) => {
        if (!ready) return markSeen(data);
        [...(data.items || [])].reverse().forEach((item) => {
          const id = String(item.id);
          if (seen.has(id)) return;
          seen.add(id);
          if (NOTIFY_KIND.includes(item.kind) && !item.readAt) show(item);
        });
      },
    );
    const closeSource = runtime.source(
      document,
      "notify-source",
      `${base}/stream`,
      {
        open: () => {
          ready = false;
          runtime.dispose(document, "notify-list");
          requests.restart();
        },
        notification: () => requests.run(),
        session_expired: () => {
          notifyExpired = true;
          stopNotify();
        },
      },
    );
    const unask = runtime.listen(
      document,
      "notify-permission",
      document,
      "click",
      () => {
        if (Notification.permission === "default")
          Notification.requestPermission()?.catch?.(() => {});
      },
      { once: true, capture: true },
    );
    stopNotify = () => {
      requests.stop();
      closeSource();
      runtime.dispose(document, "notify-list");
      runtime.cancel(document, "notify-list:timeout");
      unask();
    };
  };

  document.addEventListener("htmx:afterSwap", (e) => {
    const workspace = e.detail?.elt;
    const enteredWorkspace = workspace?.id === "workspace";
    const root = enteredWorkspace ? workspace : e.detail?.target || document;
    if (enteredWorkspace) {
      document.querySelectorAll("[data-day-rail-menu]").forEach((link) => {
        if (link.dataset.dayRailMenu === workspace.dataset.dayMenu)
          link.setAttribute("aria-current", "page");
        else link.removeAttribute("aria-current");
      });
      workspace.querySelector("#day-page")?.focus({ preventScroll: true });
    }
    init(root);
    // Keep older tabs from rendering fragments that need assets from a newer deployment.
    const loaded = document.querySelector(
      'meta[name="asset-version"]',
    )?.content;
    const swapped = root
      .querySelector?.("[data-day-asset-v]")
      ?.getAttribute("data-day-asset-v");
    if (loaded && swapped && swapped !== loaded) window.location.reload();
  });
  document.addEventListener("htmx:oobAfterSwap", (e) =>
    init(e.detail?.target || document),
  );
  // 「끼움」 갈고리 — htmx 교체 없이 화면이 직접 끼운 조각(원내 현황 바뀐 방 칸 · 사이드 · 시술실 관리 사이드 — 고침 5 B3 ③ ·
  // 개정 ⑥ B4)에도 통째 교체와 같은 초기화(n분 시계 등록 등 init) · 끼운 조각의 [autofocus] 에 커서(htmx 교체와 같음)
  const dayOnAdopt = (e) => {
    const el = e.target;
    if (!(el instanceof Element)) return;
    init(el);
    const auto = el.matches("[autofocus]")
      ? el
      : el.querySelector("[autofocus]");
    auto?.focus({ preventScroll: true });
  };
  document.addEventListener("day:adopt", dayOnAdopt);
  // ── 예약 상세 띄우기 진행(DAY-SPEC-007 고침 6 규칙 7) ─────────────────────────────
  // [data-day-res-dp-left] = 문진 QR 남은 시간 mm:ss(만료 시각까지 1초마다) · 0 이 되면 「시간이 지났어요」 대신 모달을 다시 받는다
  const DP_TICK_MS = 1000;
  const dpTick = () => {
    const now = Date.now();
    let left = 0;
    each(document, "[data-day-res-dp-left]", (span) => {
      const until = Date.parse(span.getAttribute("data-day-res-dp-left") || "");
      if (!Number.isFinite(until)) return;
      const sec = Math.max(0, Math.round((until - now) / 1000));
      const text = `${String(Math.floor(sec / 60)).padStart(2, "0")}:${String(sec % 60).padStart(2, "0")}`;
      if (span.textContent !== text) span.textContent = text;
      if (sec > 0) left++;
      else if (!span.hasAttribute("data-day-res-dp-ended")) {
        span.setAttribute("data-day-res-dp-ended", "");
        const modal = span.closest("[data-day-res-detail]");
        if (modal) resRefreshDetail(modal);
      }
    });
    if (left) runtime.defer(document, "res-dp-tick", dpTick, DP_TICK_MS);
  };
  document.addEventListener("htmx:afterSettle", () => {
    if (document.querySelector("[data-day-res-dp-left]")) dpTick();
  });
  // 고침 8 F3 · F5(규칙 2 · 7) — 팝오버 한 단계. 줄(링크 · 기기)을 고르면 그때 요청을 만들고 팝오버를 닫는다 · 응답 모달이 최신이라
  // 미뤄 둔 다시 받기는 버린다. 「링크 복사하기」 · 「링크 열기」 = 응답 모달의 [data-day-res-dp-link](기기 없는 열린 문진 요청의 qrUrl)를
  // 클립보드 · 새 탭으로 — 알림 글자 없음(OQ-D43) · 링크는 로그 · 토스트에 남기지 않는다
  let dpLinkTab = null; // 「링크 열기」 — 누를 때 연 빈 탭(응답 뒤에 열면 팝업 차단)
  // 「링크 복사하기」 — 누를 때 클립보드 쓰기를 시작하고 내용은 응답 링크 Promise 로(W-3 · Safari 는 사용자 동작 안에서만 받음).
  // ClipboardItem 이 없으면 응답 뒤 writeText 로 대신한다
  let dpLinkCopy = null; // { resolve(url), reject() }
  const dpCopyStart = () => {
    dpLinkCopy?.reject();
    dpLinkCopy = null;
    if (typeof ClipboardItem !== "function" || !navigator.clipboard?.write)
      return;
    const link = new Promise((resolve, reject) => {
      dpLinkCopy = { resolve, reject };
    });
    navigator.clipboard
      .write([
        new ClipboardItem({
          "text/plain": link.then(
            (url) => new Blob([url], { type: "text/plain" }),
          ),
        }),
      ])
      .catch(() => {});
    link.catch(() => {});
  };
  document.addEventListener("click", (e) => {
    const pick = resEl(e.target)?.closest("[data-day-res-dp-pick]");
    if (!pick || pick.disabled) return;
    if (pick.closest('[data-day-res-dp-link-act="open"]')) {
      dpLinkTab?.close();
      dpLinkTab = window.open("", "_blank");
    }
    if (pick.closest('[data-day-res-dp-link-act="copy"]')) dpCopyStart();
    if (openPop?.pop.contains(pick)) {
      resDetailWant = null;
      runtime.defer(document, "res-dp-pop-close", () => closePop(false), 0);
    }
  });
  const dpLinkAfterRequest = (e) => {
    // 응답이 #modal-root 를 통째로 바꿔 폼이 문서에서 떨어진 뒤에 온다 — e.detail.elt 는 #modal-root 일 수 있어 요청을 낸 요소(requestConfig.elt)로 고른다
    const form = resEl(e.detail?.requestConfig?.elt) || resEl(e.detail?.elt);
    if (!form?.matches?.("[data-day-res-dp-link-act]")) return;
    const act = form.getAttribute("data-day-res-dp-link-act");
    const tab = act === "open" ? dpLinkTab : null;
    if (act === "open") dpLinkTab = null;
    const copy = act === "copy" ? dpLinkCopy : null;
    if (act === "copy") dpLinkCopy = null;
    const html = e.detail?.successful ? e.detail.xhr?.responseText || "" : "";
    const url =
      new DOMParser()
        .parseFromString(html, "text/html")
        .querySelector("[data-day-res-dp-link]")
        ?.getAttribute("data-day-res-dp-link") || "";
    if (!url) {
      tab?.close();
      copy?.reject();
      return;
    }
    if (copy) copy.resolve(url);
    else if (act === "copy")
      navigator.clipboard?.writeText(url).catch(() => {});
    else if (tab) {
      tab.opener = null;
      tab.location.replace(url);
    } else window.open(url, "_blank", "noopener");
  };
  document.addEventListener("htmx:afterRequest", dpLinkAfterRequest);

  let booted = false;
  const boot = () => {
    if (booted) return;
    booted = true;
    init(document);
    const questionnaire = document.querySelector("[data-day-q]");
    if (questionnaire) startQuestionnaire(questionnaire);
    const agency = document.querySelector("[data-day-ag]");
    if (agency) startAgency(agency);
    startNotify();
    // SSE 확장이 끼운 토스트(sse-swap — kos_failed)는 htmx:afterSwap 이 오지 않을 수 있어 직접 본다
    const toasts = document.getElementById("day-toasts");
    if (toasts)
      runtime.observe(
        toasts,
        "toast-observer",
        toasts,
        (records) => {
          for (const record of records)
            for (const node of record.addedNodes) {
              if (!(node instanceof Element)) continue;
              if (node.matches("[data-day-toast]")) {
                // showToasts includes descendants; a just-added root is handled explicitly.
                const wrapper = { querySelectorAll: () => [node] };
                showToasts(wrapper);
              }
              showToasts(node);
            }
        },
        { childList: true },
      );
  };
  document.addEventListener("htmx:beforeCleanupElement", (e) => {
    const el = e.detail?.elt;
    if (!(el instanceof Element)) return;
    elapsed.drop(el);
    if (drag?.item === el) {
      drag = null;
      document.documentElement.classList.remove("is-day-dragging");
      refreshDeferred = true;
      flushRefresh();
    }
    runtime.release(el);
    if (el === tipOwner) hideTip();
    if (openPop && (el === openPop.pop || el === openPop.trigger))
      closePop(false);
  });
  document.addEventListener("visibilitychange", () => {
    if (document.hidden) elapsed.pause();
    else {
      elapsed.resume();
      fitMemos(document);
      flushRefresh();
    }
  });
  window.addEventListener("pagehide", () => {
    elapsed.pause();
    runtime.cancel(document, "board-refresh");
    stopNotify();
  });
  window.addEventListener("pageshow", (e) => {
    if (e.persisted) {
      elapsed.resume();
      startNotify();
      flushRefresh();
    }
  });
  if (document.readyState === "loading")
    document.addEventListener("DOMContentLoaded", boot, { once: true });
  else boot();
})();

/* Staff settings share the shell, combo boxes, HTMX dialog root and toast outlet. */
(() => {
  const editor = "[data-day-settings-editor]";
  const level = "[data-day-settings-level]";
  const roleLink = "[data-day-settings-role]";
  const leaveDialog = "#staff-settings-leave";
  const saving = "[data-day-settings-modal][data-day-settings-saving]";
  let opener;
  let leaveAction;

  const settingsRequestBusy = (source, busy) => {
    if (source?.matches?.("[data-day-settings-save]")) {
      source
        .closest("dialog")
        ?.toggleAttribute("data-day-settings-saving", busy);
    } else if (!source?.matches?.("[data-day-settings-editor]")) {
      return;
    }
    source.inert = busy;
    if (busy) source.setAttribute("aria-busy", "true");
    else source.removeAttribute("aria-busy");
  };

  const settingsHaveDraft = () =>
    Boolean(document.querySelector(`${editor} ${level}.is-changed`));

  const beforeSettingsUnload = (event) => {
    if (!settingsHaveDraft()) return;
    event.preventDefault();
    event.returnValue = true;
  };

  const markSettingsRole = (element, changed) => {
    element?.toggleAttribute("data-day-settings-dirty", changed);
    if (changed) element?.setAttribute("aria-description", "미저장 변경");
    else element?.removeAttribute("aria-description");
  };

  const updateDraft = (form) => {
    const changes = [];
    for (const row of form.querySelectorAll(level)) {
      const before = row.dataset.before;
      const after = row.querySelector("input").value;
      const changed = before !== after;
      row.dataset.level = after;
      row.classList.toggle("is-changed", changed);
      if (changed) {
        changes.push({
          role: row.dataset.role,
          key: row.dataset.key,
          before: before === "none" ? null : before,
          after: after === "none" ? null : after,
        });
      }
    }
    const changedRoles = new Set(changes.map(({ role }) => role));
    form.elements.changes.value = JSON.stringify(changes);
    form.querySelector("button[type=submit]").disabled = changes.length === 0;
    for (const link of form.querySelectorAll(roleLink))
      markSettingsRole(link, changedRoles.has(link.dataset.daySettingsRole));
    const summary = form.querySelector("[data-day-settings-change-count]");
    if (summary)
      summary.textContent = changes.length
        ? `${changedRoles.size}개 직무 · 권한 ${changes.length}개 변경`
        : "";
    if (changes.length)
      window.addEventListener("beforeunload", beforeSettingsUnload);
    else window.removeEventListener("beforeunload", beforeSettingsUnload);
  };

  const revealSettingsRole = (root) => {
    const cell = root?.querySelector(
      "[data-day-tab-panel]:not([hidden]) [data-day-settings-current]",
    );
    const scroller = cell?.closest("[data-day-settings-table-scroll]");
    if (!scroller || scroller.scrollWidth <= scroller.clientWidth) return;
    const label = cell.parentElement.firstElementChild.getBoundingClientRect();
    const role = cell.getBoundingClientRect();
    const visible = scroller.getBoundingClientRect();
    if (role.left < label.right) scroller.scrollLeft += role.left - label.right;
    else if (role.right > visible.right)
      scroller.scrollLeft += role.right - visible.right;
  };
  document.addEventListener("day:tab", (event) => {
    if (event.detail?.group !== "staff-role-permissions") return;
    const form = event.target.closest(editor);
    if (!form) return;
    form.elements.permission_group.value = event.detail.value;
    const location = new URL(window.location.href);
    location.searchParams.set("permission_group", event.detail.value);
    history.replaceState(history.state, "", location);
    revealSettingsRole(form);
  });
  document.addEventListener("DOMContentLoaded", () => {
    revealSettingsRole(document.querySelector(editor));
  });

  document.addEventListener("change", (event) => {
    const target = event.target;
    const detail = target.closest?.(
      "[data-day-staff-detail-form]:not([data-day-staff-languages-stale])",
    );
    if (detail) {
      const languages = Array.from(
        detail.querySelectorAll("input[type=checkbox]:checked"),
        (input) => input.name.slice("lang_".length),
      ).join(",");
      const roleChanged =
        detail.elements.role_before &&
        detail.elements.role.value &&
        detail.elements.role.value !== detail.elements.role_before.value;
      detail.querySelector("button[type=submit]").disabled =
        !roleChanged && languages === detail.elements.before_languages.value;
    }
    const row = target.closest?.(level);
    if (row) updateDraft(row.closest(editor));
  });

  document.addEventListener("click", (event) => {
    const target = event.target;
    const staffRow = target.closest?.("[data-day-settings-staff-row]");
    if (
      staffRow &&
      !target.closest("a, button, input") &&
      !window.getSelection()?.toString()
    )
      staffRow.querySelector("[data-day-settings-detail]")?.click();
  });

  const askSettingsLeave = (action) => {
    const dialog = document.querySelector(leaveDialog);
    if (!dialog || dialog.open) return;
    leaveAction = action;
    dialog.showModal();
  };

  const discardSettingsDraft = () => {
    for (const row of document.querySelectorAll(
      `${editor} ${level}.is-changed`,
    ))
      row
        .querySelector(
          `[role=option][data-value="${CSS.escape(row.dataset.before)}"]`,
        )
        ?.click();
    window.removeEventListener("beforeunload", beforeSettingsUnload);
  };

  const guardSettingsNavigation = (event) => {
    if (
      event.button !== 0 ||
      event.metaKey ||
      event.ctrlKey ||
      event.altKey ||
      event.shiftKey ||
      !settingsHaveDraft()
    )
      return;
    const link = event.target.closest?.("a[href]");
    if (
      !link ||
      link.matches(`${roleLink}, [data-day-settings-detail], [download]`) ||
      (link.target && link.target !== "_self") ||
      link.getAttribute("href").startsWith("#")
    )
      return;
    event.preventDefault();
    event.stopPropagation();
    askSettingsLeave(() => window.location.assign(link.href));
  };
  document.addEventListener("click", guardSettingsNavigation, true);

  const guardSettingsLogout = (event) => {
    const form = event.target;
    if (!form.matches?.('form[action="/logout"]') || !settingsHaveDraft())
      return;
    event.preventDefault();
    event.stopPropagation();
    askSettingsLeave(() => form.submit());
  };
  document.addEventListener("submit", guardSettingsLogout, true);
  document.addEventListener(
    "submit",
    (event) => {
      const form = event.target;
      if (
        !form.matches?.("[data-day-staff-assignment]") ||
        !settingsHaveDraft()
      )
        return;
      event.preventDefault();
      event.stopPropagation();
      askSettingsLeave(() => form.requestSubmit());
    },
    true,
  );

  const syncStaffSettingsTabs = (event) => {
    const list = event.detail.elt;
    if (list?.id !== "staff-settings-list") return;
    const query = list.dataset.daySettingsQuery;
    for (const tab of document.querySelectorAll(
      '.day-header .day-tabs a[href^="/settings/"]',
    ))
      tab.setAttribute(
        "href",
        query ? `${tab.pathname}?${query}` : tab.pathname,
      );
  };
  document.addEventListener("htmx:afterSwap", syncStaffSettingsTabs);

  document.addEventListener("htmx:beforeRequest", (event) => {
    const source = event.detail.elt;
    const list = source?.closest?.("#staff-settings-list");
    if (list && event.detail.target === list)
      list.querySelector("[data-day-settings-list-error]").hidden = true;
    if (
      source?.matches?.(
        "[data-day-settings-detail], [data-day-settings-editor], [data-day-staff-create]",
      )
    ) {
      if (!source.closest("dialog"))
        opener = source.matches(editor)
          ? source.querySelector("button[type=submit]")
          : source;
    }
    settingsRequestBusy(source, true);
  });

  const settingsAfterRequest = (event) =>
    settingsRequestBusy(event.detail.elt, false);
  document.addEventListener("htmx:afterRequest", settingsAfterRequest);

  document.addEventListener(
    "cancel",
    (event) => {
      if (event.target.matches?.(saving)) event.preventDefault();
    },
    true,
  );
  document.addEventListener(
    "click",
    (event) => {
      const target = event.target;
      if (target.matches?.(leaveDialog)) {
        target.close();
        return;
      }
      const discard = target.closest?.("[data-day-settings-discard]");
      if (discard) {
        const action = leaveAction;
        event.preventDefault();
        event.stopPropagation();
        discard.closest("dialog").close();
        if (action) {
          discardSettingsDraft();
          action();
        }
        return;
      }
      const dialog = target.closest?.(saving);
      if (
        dialog &&
        (target === dialog || target.closest("[data-close-dialog]"))
      ) {
        event.preventDefault();
        event.stopPropagation();
      }
    },
    true,
  );

  document.addEventListener("htmx:beforeSwap", (event) => {
    const { target, xhr } = event.detail;
    if (target?.id === "staff-settings-list" && xhr.status >= 400) {
      target.querySelector("[data-day-settings-list-error]").hidden = false;
      return;
    }
    if (xhr.getResponseHeader("X-Day-Settings-Review") === "1")
      event.detail.shouldSwap = true;
    if (
      target?.id === "modal-root" &&
      xhr.getResponseHeader("X-Day-Staff-Language-Conflict") === "1"
    ) {
      event.detail.shouldSwap = true;
      event.detail.isError = false;
    }
  });

  document.addEventListener(
    "close",
    (event) => {
      if (event.target.matches?.(leaveDialog) && !event.target.open)
        leaveAction = undefined;
      if (
        event.target.matches?.("[data-day-settings-modal]") &&
        opener?.isConnected
      ) {
        opener.focus();
        opener = undefined;
      }
    },
    true,
  );
  document.addEventListener("day:settings-saved", () => {
    opener = undefined;
    window.removeEventListener("beforeunload", beforeSettingsUnload);
    const form = document.querySelector(editor);
    form?.querySelector("h1")?.focus({ preventScroll: true });
    revealSettingsRole(form);
  });
})();

/* 설정 「시술실 관리」(DAY-SPEC-010 · 시안 settings-rooms-v4) — 화면 상태는 주소(#room-settings data-day-rs-url)가 정하고
 * 서버가 그린다. 여기는 도면 칸 자리 · 줄 높이 · 끌기(옮기기 · 크기 · 칩 놓기 · 겹침 막힘) · 순서 끌기 저장(G9 `day:sorted`) ·
 * 저장 안 한 값 확인(S11g · S12c) · 이름 빈칸 · 구역 줄이기 막힘(S10c) · 쓰기 실패 뒤 저장 전 값으로 다시 받기. */
(() => {
  const ROOT = "#room-settings";
  const GAP = 6;
  const PAD = 10;
  const MOVE = 5;
  // 캔버스(시안 v4 #S13 ~ #S16b) — 월드 칸 크기 · 배율 25 ~ 200% · 구역 상한 30 · 칸 화면 높이 56 미만 = 이름만
  const CELL_W = 120;
  const CELL_H = 84;
  const ZMIN = 0.25;
  const ZMAX = 2;
  const EDGE_MAX = 30;
  const LOD_H = 56;

  // 순수 규칙 — policies/room_settings.py 와 같은 규칙(1부터 · 칸 수)
  const rsBox = (value) => {
    const [x, y, w, h] = String(value).split(" ").map(Number);
    return { x, y, w, h };
  };
  const rsOverlaps = (a, b) =>
    a.x < b.x + b.w && b.x < a.x + a.w && a.y < b.y + b.h && b.y < a.y + a.h;
  const rsInside = (box, cols, rows) =>
    box.x >= 1 &&
    box.y >= 1 &&
    box.w >= 1 &&
    box.h >= 1 &&
    box.x + box.w - 1 <= cols &&
    box.y + box.h - 1 <= rows;
  const rsFits = (box, cols, rows, others) =>
    rsInside(box, cols, rows) &&
    !others.some((other) => rsOverlaps(other, box));
  // 구역 가로 · 세로 입력(OQ-RS-11) — 숫자가 아니면 처음 값 · 1 미만 = 1 · 상한 없음
  const rsGridValue = (raw, fallback) => {
    const n = parseInt(String(raw).trim(), 10);
    return Number.isFinite(n) ? Math.max(1, n) : fallback;
  };
  // S10c — 새 가로 × 세로 밖으로 나갈 놓인 방
  const rsOutside = (rooms, cols, rows) =>
    rooms.filter((room) => !rsInside(room, cols, rows)).map((room) => room.id);
  // 끌어 놓을 자리 — 크기 = 오른쪽 아래만(1칸 이상 · 도면 안) · 옮기기 · 놓기 = 넘치면 안쪽 끝으로 붙음
  const rsDropBox = (mode, box, cell, ox, oy, cols, rows) => {
    if (mode === "resize") {
      if (!cell) return { ...box };
      return {
        x: box.x,
        y: box.y,
        w: Math.max(1, Math.min(cols - box.x + 1, cell.x - box.x + 1)),
        h: Math.max(1, Math.min(rows - box.y + 1, cell.y - box.y + 1)),
      };
    }
    if (!cell) return null;
    const next = {
      x: Math.max(1, cell.x - ox),
      y: Math.max(1, cell.y - oy),
      w: box.w,
      h: box.h,
    };
    if (next.x + next.w - 1 > cols) next.x = Math.max(1, cols - next.w + 1);
    if (next.y + next.h - 1 > rows) next.y = Math.max(1, rows - next.h + 1);
    return next;
  };
  // 포인터 → 칸 — 화면에 그려진 도면(배율 k 반영 · 월드 칸 120 × 84 · 안쪽 여백 · 간격)
  const rsCellAt = (rect, px, py, cols, rows, k) => {
    if (
      px < rect.left ||
      px > rect.right ||
      py < rect.top ||
      py > rect.bottom + (CELL_H * k) / 2
    )
      return null;
    const x =
      Math.floor(
        (px - rect.left - (PAD - GAP / 2) * k) / ((CELL_W + GAP) * k),
      ) + 1;
    const y =
      Math.floor((py - rect.top - (PAD - GAP / 2) * k) / ((CELL_H + GAP) * k)) +
      1;
    return {
      x: Math.min(cols, Math.max(1, x)),
      y: Math.min(rows, Math.max(1, y)),
    };
  };
  // 가장자리 끌기(S14 · policies.room_settings.edge_resize 와 같은 규칙) — 한 칸씩 · 1 ~ 30 ·
  // 여러 칸을 한 번에 줄이다 방에 걸리면 막히는 지점(방 바로 앞)까지만 줄임(OQ-RS-24 · QA C2) ·
  // blocked = 바란 만큼 못 줄임 · bad = 걸린 방(빨간 테)
  const rsEdgeResize = (cols, rows, rooms, side, n) => {
    const horiz = side === "left" || side === "right";
    const base = horiz ? cols : rows;
    const wanted = Math.max(1, Math.min(EDGE_MAX, base + n)) - base;
    if (wanted >= 0) return { n: wanted, blocked: false, bad: [] };
    const cut = (r, d) =>
      side === "right"
        ? r.x + r.w - 1 > cols + d
        : side === "left"
          ? r.x + d < 1
          : side === "bottom"
            ? r.y + r.h - 1 > rows + d
            : r.y + d < 1;
    const bad = rooms.filter((r) => cut(r, wanted)).map((r) => r.id);
    let d = wanted;
    while (d < 0 && rooms.some((r) => cut(r, d))) d += 1;
    return { n: d, blocked: bad.length > 0, bad };
  };
  const rsPlanW = (cols) => 2 * PAD + cols * CELL_W + (cols - 1) * GAP + 2;
  const rsPlanH = (rows) => 2 * PAD + rows * CELL_H + (rows - 1) * GAP + 2;
  const rsClampK = (k) => Math.max(ZMIN, Math.min(ZMAX, k));
  // 맞춤 = 구역 패널이 캔버스에 다 들어오는 배율 · 가운데(처음 여는 화면)
  const rsFit = (width, height, cols, rows) => {
    const W = rsPlanW(cols);
    const H = rsPlanH(rows);
    const k = rsClampK(Math.min((width - 64) / W, (height - 64) / H));
    return { k, tx: (width - W * k) / 2, ty: (height - H * k) / 2 };
  };
  // 커서 기준 줌 — 커서 아래 점이 그대로
  const rsZoomAt = (view, x, y, factor) => {
    const k = rsClampK(view.k * factor);
    return {
      ...view,
      k,
      tx: x - (x - view.tx) * (k / view.k),
      ty: y - (y - view.ty) * (k / view.k),
    };
  };

  const page = () => document.querySelector(ROOT);
  const planOf = () => page()?.querySelector("[data-day-rs-plan]");
  const canvasOf = () => page()?.querySelector("[data-day-rs-canvas]");
  const sizeOf = (plan) => ({
    cols: Number(plan.dataset.cols),
    rows: Number(plan.dataset.rows),
    k: rsView?.k || 1,
  });
  const setAt = (el, box) => {
    el.style.gridColumn = `${box.x} / span ${box.w}`;
    el.style.gridRow = `${box.y} / span ${box.h}`;
  };

  // 보는 자리(배율 · 이동) — 같은 구역을 다시 받아도(저장 뒤 조각) 그대로 · 구역이 바뀌면 맞춤
  let rsView = null;
  const applyView = (shift = { x: 0, y: 0 }) => {
    const cv = canvasOf();
    const world = cv?.querySelector("[data-day-rs-world]");
    if (!cv || !world || !rsView) return;
    const { k, tx, ty } = rsView;
    world.style.transform = `translate(${tx + shift.x * k}px, ${ty + shift.y * k}px) scale(${k})`;
    cv.classList.toggle("day-rs-lod-name", CELL_H * k < LOD_H);
  };
  const fitView = () => {
    const cv = canvasOf();
    const plan = planOf();
    if (!cv || !plan) return;
    const { cols, rows } = sizeOf(plan);
    rsView = {
      zone: plan.dataset.dayRsPlan,
      ...rsFit(cv.clientWidth, cv.clientHeight, cols, rows),
    };
    applyView();
  };
  const zoomBy = (factor, cx, cy) => {
    const cv = canvasOf();
    if (!cv || !rsView) return;
    const r = cv.getBoundingClientRect();
    const x = (cx ?? r.left + r.width / 2) - r.left;
    const y = (cy ?? r.top + r.height / 2) - r.top;
    rsView = rsZoomAt(rsView, x, y, factor);
    applyView();
  };

  // 도면 — 칸 자리 · 월드 칸 크기(120 × 84) · 보는 자리
  const layoutRooms = () => {
    const plan = planOf();
    if (!plan) return;
    const { cols, rows } = sizeOf(plan);
    plan.style.gridTemplateColumns = `repeat(${cols}, ${CELL_W}px)`;
    plan.style.gridTemplateRows = `repeat(${rows}, ${CELL_H}px)`;
    for (const el of plan.querySelectorAll("[data-day-rs-at]")) {
      el.hidden = false;
      setAt(el, rsBox(el.dataset.dayRsAt));
    }
    for (const el of plan.querySelectorAll("[data-day-rs-preview]"))
      el.remove();
    plan.closest("[data-day-rs-zonep]")?.classList.remove("is-bad");
    if (!rsView || rsView.zone !== plan.dataset.dayRsPlan) fitView();
    else applyView();
  };

  // 저장 안 한 값 — 방 · 타입 상세 form(새 방 · 새 타입 = 늘)
  const formValue = (form) =>
    new URLSearchParams(new FormData(form)).toString();
  const detailForms = () => [
    ...document.querySelectorAll(`${ROOT} [data-day-rs-form]`),
  ];
  const rsDirty = (form) =>
    form.hasAttribute("data-day-rs-fresh") ||
    formValue(form) !== form._dayRsBase;
  const syncSave = (form) => {
    const save = form?.querySelector("[data-day-rs-save]");
    if (save) save.disabled = !rsDirty(form);
  };
  const hasDraft = () => detailForms().some(rsDirty);
  const listOrder = (list) =>
    [...list.querySelectorAll(":scope > [data-day-sort-item]")]
      .map((item) => item.dataset.daySortItem)
      .filter((id) => id !== "new");

  const armRooms = () => {
    const root = page();
    if (!root) return;
    for (const form of detailForms()) {
      form._dayRsBase = formValue(form);
      syncSave(form);
    }
    for (const list of root.querySelectorAll("[data-day-sort^='rs-']"))
      list._dayRsOrder = listOrder(list);
    layoutRooms();
  };

  // 개정 ⑥ B4 — 방 누르기(도면 칸 · 목록 줄 · 칩) · 사이드바 탭 = partial: 같은 구역이면 사이드만 갈아 끼우고 도면은 고른 칸
  // 표시만 고친다(캔버스 · 줌 · 위치 · 편집 선택 · 스크롤 그대로) · 구역이 바뀌면(구역 탭) 통째 교체 + 사이드 스크롤 유지.
  // 저장 뒤 · 되돌리기(reload) = 통째 교체(지금 그대로). partial 표시는 그 요청에만 싣는다(헤더 — 다른 요청 응답이 섞이지 않게)
  const RS_PARTIAL = "X-Day-Rs-Partial";
  const go = (url, partial = false) => {
    const root = page();
    if (!root || !url) return;
    window.htmx?.ajax("GET", url, {
      source: root,
      target: ROOT,
      swap: "outerHTML",
      ...(partial ? { headers: { [RS_PARTIAL]: "1" } } : {}),
    });
  };
  const reload = () => go(page()?.dataset.dayRsUrl);

  let leaveAction = null;
  let leaveCancel = null;
  const guard = (action, cancel) => {
    const dialog = document.getElementById("rs-leave");
    if (!hasDraft() || !dialog) return action();
    if (dialog.open) return undefined;
    leaveAction = action;
    leaveCancel = cancel || null;
    dialog.showModal();
    return undefined;
  };

  // 끌기 쓰기 — 숨은 form(공용 쓰기 속성)에 값을 채워 보낸다
  const write = (kind, values, list) => {
    const form = page()?.querySelector(`[data-day-rs-write="${kind}"]`);
    if (!form) return;
    for (const [name, value] of Object.entries(values))
      form.elements[name].value = String(value);
    for (const old of form.querySelectorAll("[data-day-rs-list]")) old.remove();
    if (list) {
      for (const id of list.ids) {
        const input = document.createElement("input");
        input.type = "hidden";
        input.name = list.name;
        input.value = id;
        input.setAttribute("data-day-rs-list", "");
        form.append(input);
      }
    }
    form.requestSubmit();
  };

  // ── 도면 끌기(S2 · S6 · S7 · S14 · S15 · S16) · 캔버스 팬 · 줌 ──
  let press = null;
  let drag = null;
  let spaceDown = false;
  const panelOf = () => page()?.querySelector("[data-day-rs-inactive]");
  const overPanel = (x, y) => {
    const el = panelOf();
    if (!el) return false;
    const b = el.getBoundingClientRect();
    return x >= b.left && x <= b.right && y >= b.top && y <= b.bottom;
  };
  // 끄는 방 고스트 — 커서를 따라오는 body 위 고정 요소(캔버스 잘림 밖 · 지금 배율 크기) · 패널 위면 칩
  const dropGhost = () => document.getElementById("day-rs-ghost")?.remove();
  const ghostCard = (d) => {
    if (d.mode !== "place") {
      const card = d.source.cloneNode(true);
      card.querySelector("[data-day-rs-handle]")?.remove();
      card.className = "day-card day-card--inbox day-rs-room";
      for (const name of [
        "data-day-rs-room",
        "data-day-rs-go",
        "data-day-rs-at",
        "tabindex",
        "role",
        "style",
      ])
        card.removeAttribute(name);
      return card;
    }
    const card = document.createElement("div");
    const head = document.createElement("div");
    const title = document.createElement("span");
    card.className = "day-card day-card--inbox day-rs-room";
    head.className = "day-card__head";
    title.className = "day-card__title";
    title.textContent = d.source.textContent.trim();
    head.append(title);
    card.append(head);
    return card;
  };
  const showGhost = (d, e, chip) => {
    let g = document.getElementById("day-rs-ghost");
    if (!g) {
      g = document.createElement("div");
      g.id = "day-rs-ghost";
      g.setAttribute("aria-hidden", "true");
      document.body.append(g);
    }
    const kind = chip ? "chip" : "card";
    if (g.dataset.kind !== kind) {
      g.dataset.kind = kind;
      g.replaceChildren();
      if (chip) {
        const span = document.createElement("span");
        span.className = "ms-chip is-active";
        span.textContent = d.name;
        g.append(span);
      } else g.append(ghostCard(d));
    }
    const k = rsView?.k || 1;
    if (chip) {
      g.className = "day-rs-ghost day-rs-ghost--chip";
      g.style.width = "";
      g.style.height = "";
      g.style.left = `${e.clientX - 12}px`;
      g.style.top = `${e.clientY - 14}px`;
      return;
    }
    const w = (d.box.w * CELL_W + (d.box.w - 1) * GAP) * k;
    const h = (d.box.h * CELL_H + (d.box.h - 1) * GAP) * k;
    g.className = "day-rs-ghost";
    g.style.width = `${w}px`;
    g.style.height = `${h}px`;
    g.style.left = `${e.clientX - d.gx * w}px`;
    g.style.top = `${e.clientY - d.gy * h}px`;
  };
  const clearDrag = (d) => {
    d.preview?.remove();
    d.source?.classList.remove("day-rs-lifted", "is-active");
    panelOf()?.classList.remove("is-drop");
  };
  const previewOf = (d) => {
    if (d.preview) return d.preview;
    const card = ghostCard(d);
    if (d.mode === "place") d.source.classList.add("is-active");
    else d.source.classList.add("day-rs-lifted");
    card.setAttribute("aria-hidden", "true");
    d.plan.append(card);
    d.preview = card;
    return card;
  };
  const showDrag = (d) => {
    if (!d.target) {
      d.preview?.setAttribute("hidden", "");
      return;
    }
    const card = previewOf(d);
    card.removeAttribute("hidden");
    card.className = `day-card day-card--inbox day-rs-room is-selected is-dragging${d.blocked ? " is-late day-rs-drop" : ""}`;
    setAt(card, d.target);
  };

  // 가장자리 끌기 미리보기 — 늘림 = 모눈 칸이 늘어남(왼쪽 · 위는 방 좌표 같이 · 화면에서 방은 제자리) ·
  // 줄임에 방이 걸리면 구역 패널 · 걸린 방 빨간 테 · 그대로
  const edgePreview = (d) => {
    const plan = d.plan;
    const { cols, rows } = d.size;
    const zonep = plan.closest("[data-day-rs-zonep]");
    for (const el of plan.querySelectorAll("[data-day-rs-preview]"))
      el.remove();
    unmark();
    zonep
      .querySelector(`[data-day-rs-edge="${d.side}"]`)
      ?.classList.add("is-on");
    const r = d.edge;
    zonep.classList.toggle("is-bad", r.blocked);
    if (r.blocked) {
      for (const el of plan.querySelectorAll("[data-day-rs-room]"))
        if (r.bad.includes(el.dataset.dayRsRoom))
          mark(el, ["is-selected", "is-late"]);
    }
    const n = r.n; // 막혀도 막히는 지점까지는 줄어든 모양(QA C2)
    const horiz = d.side === "left" || d.side === "right";
    const nc = cols + (horiz ? n : 0);
    const nr = rows + (horiz ? 0 : n);
    const dx = d.side === "left" ? n : 0;
    const dy = d.side === "top" ? n : 0;
    plan.style.gridTemplateColumns = `repeat(${nc}, ${CELL_W}px)`;
    plan.style.gridTemplateRows = `repeat(${nr}, ${CELL_H}px)`;
    const covered = new Set();
    for (const el of plan.querySelectorAll("[data-day-rs-at]")) {
      const b = rsBox(el.dataset.dayRsAt);
      const moved = { ...b, x: b.x + dx, y: b.y + dy };
      el.hidden = !rsInside(moved, nc, nr);
      if (el.hidden) continue;
      setAt(el, moved);
      for (let y = moved.y; y < moved.y + moved.h; y += 1)
        for (let x = moved.x; x < moved.x + moved.w; x += 1)
          covered.add(`${x} ${y}`);
    }
    for (let y = 1; y <= nr; y += 1)
      for (let x = 1; x <= nc; x += 1) {
        if (covered.has(`${x} ${y}`)) continue;
        const slot = document.createElement("div");
        slot.className = "day-rs-slot";
        slot.setAttribute("data-day-rs-preview", "");
        setAt(slot, { x, y, w: 1, h: 1 });
        plan.append(slot);
      }
    applyView({
      x: -dx * (CELL_W + GAP),
      y: -dy * (CELL_H + GAP),
    });
  };
  const edgeRestore = (d) => {
    unmark();
    d.plan
      .closest("[data-day-rs-zonep]")
      ?.querySelectorAll(".day-rs-edge.is-on")
      .forEach((el) => el.classList.remove("is-on"));
    layoutRooms();
  };

  const rsOnPointerdown = (e) => {
    if (e.button !== 0) return;
    const root = e.target.closest?.(ROOT);
    if (!root) return;
    press = { x: e.clientX, y: e.clientY };
    const plan = root.querySelector("[data-day-rs-plan]");
    if (
      !plan ||
      drag ||
      e.target.closest("dialog, [data-day-rs-form], [data-day-rs-zoom]")
    )
      return;
    const canvas = e.target.closest("[data-day-rs-canvas]");
    const edge = e.target.closest("[data-day-rs-edge]");
    if (edge) {
      drag = {
        mode: "edge",
        side: edge.dataset.dayRsEdge,
        plan,
        size: sizeOf(plan),
        sx: e.clientX,
        sy: e.clientY,
        live: false,
        edge: { n: 0, blocked: false, bad: [] },
      };
      return;
    }
    const room = e.target.closest("[data-day-rs-room]");
    if (canvas && (spaceDown || !room)) {
      // 빈 곳(배경 · 빈 칸) 끌기 · 스페이스 + 끌기 = 팬 — 끌지 않고 누르면 예전처럼(빈 칸 = 고름 풀기)
      drag = {
        mode: "pan",
        sx: e.clientX,
        sy: e.clientY,
        live: false,
        view: { ...rsView },
      };
      canvas.classList.add("is-panning");
      return;
    }
    const chip = e.target.closest("[data-day-rs-chip]");
    if (!room && !chip) return;
    const box = room ? rsBox(room.dataset.dayRsAt) : { x: 0, y: 0, w: 1, h: 1 };
    const { cols, rows, k } = sizeOf(plan);
    const cell = room
      ? rsCellAt(
          plan.getBoundingClientRect(),
          e.clientX,
          e.clientY,
          cols,
          rows,
          k,
        )
      : null;
    const rb = (room || chip).getBoundingClientRect();
    drag = {
      mode: e.target.closest("[data-day-rs-handle]")
        ? "resize"
        : room
          ? "move"
          : "place",
      id: room ? room.dataset.dayRsRoom : chip.dataset.dayRsChip,
      name:
        (room
          ? room.querySelector(".day-card__title")
          : chip
        )?.textContent.trim() || "",
      source: room || chip,
      plan,
      box,
      ox: cell ? cell.x - box.x : 0,
      oy: cell ? cell.y - box.y : 0,
      gx: room ? (e.clientX - rb.left) / rb.width : 0.5,
      gy: room ? (e.clientY - rb.top) / rb.height : 0.3,
      sx: e.clientX,
      sy: e.clientY,
      live: false,
      preview: null,
      target: null,
      blocked: false,
      toPanel: false,
    };
  };

  document.addEventListener("pointerdown", rsOnPointerdown);

  const rsOnPointermove = (e) => {
    const d = drag;
    if (!d) return;
    if (!d.live && Math.hypot(e.clientX - d.sx, e.clientY - d.sy) < MOVE)
      return;
    d.live = true;
    if (d.mode === "pan") {
      rsView = {
        ...d.view,
        tx: d.view.tx + e.clientX - d.sx,
        ty: d.view.ty + e.clientY - d.sy,
      };
      applyView();
      return;
    }
    if (d.mode === "edge") {
      const { cols, rows } = d.size;
      const k = rsView?.k || 1;
      const horiz = d.side === "left" || d.side === "right";
      const moved =
        d.side === "right"
          ? e.clientX - d.sx
          : d.side === "left"
            ? d.sx - e.clientX
            : d.side === "bottom"
              ? e.clientY - d.sy
              : d.sy - e.clientY;
      const n = Math.round(moved / ((horiz ? CELL_W : CELL_H) + GAP) / k);
      const rooms = [...d.plan.querySelectorAll("[data-day-rs-room]")].map(
        (el) => ({
          id: el.dataset.dayRsRoom,
          ...rsBox(el.dataset.dayRsAt),
        }),
      );
      d.edge = rsEdgeResize(cols, rows, rooms, d.side, n);
      edgePreview(d);
      return;
    }
    const { cols, rows, k } = sizeOf(d.plan);
    // 도면 방 → 「비활성 방」 패널 = 패널 테두리 강조 · 고스트 = 칩
    const toPanel = d.mode === "move" && overPanel(e.clientX, e.clientY);
    d.toPanel = toPanel;
    panelOf()?.classList.toggle("is-drop", toPanel);
    if (d.mode !== "resize") showGhost(d, e, overPanel(e.clientX, e.clientY));
    if (toPanel) {
      d.target = null;
      showDrag(d);
      return;
    }
    const cell = rsCellAt(
      d.plan.getBoundingClientRect(),
      e.clientX,
      e.clientY,
      cols,
      rows,
      k,
    );
    d.target = rsDropBox(d.mode, d.box, cell, d.ox, d.oy, cols, rows);
    const others = [
      ...d.plan.querySelectorAll("[data-day-rs-room], [data-day-rs-new]"),
    ]
      .filter((el) => el.dataset.dayRsRoom !== d.id)
      .map((el) => rsBox(el.dataset.dayRsAt));
    d.blocked = Boolean(d.target) && !rsFits(d.target, cols, rows, others);
    showDrag(d);
  };

  document.addEventListener("pointermove", rsOnPointermove);

  const rsEndDrag = (cancel) => {
    const d = drag;
    drag = null;
    if (!d || !d.live) return;
    // 도면 방 → 「비활성 방」 패널 = 비활성(자리 비움) — 놓는 순간 저장 · 상세 초안이 있으면 버리기 확인
    if (!cancel && d.toPanel)
      return guard(
        () => write("deactivate", { room_id: d.id }),
        () => clearDrag(d),
      );
    const t = d.target;
    const same =
      t &&
      d.mode !== "place" &&
      t.x === d.box.x &&
      t.y === d.box.y &&
      t.w === d.box.w &&
      t.h === d.box.h;
    // 겹침 · 도면 밖 · 그대로 = 반영 안 함(원래 자리 · 크기 — S7)
    if (cancel || !t || d.blocked || same) return clearDrag(d);
    // 놓는 순간 저장(D1) — 미리보기는 새 조각이 들어오거나 실패 뒤 다시 받을 때까지 둔다.
    // 상세에 저장 안 한 값이 있으면 버리기 확인(S11g · S12c) — [닫기] = 미리보기 지우고 안 보냄
    return guard(
      () => write("place", { room_id: d.id, x: t.x, y: t.y, w: t.w, h: t.h }),
      () => clearDrag(d),
    );
  };
  // 가장자리 놓음 — 늘림 · 줄임(막히지 않음) = 저장 · 왼쪽 · 위는 보는 자리를 밀어 방이 제자리 · 막힘 = 그대로
  const endEdge = (d, cancel) => {
    const r = d.edge;
    // 막혀도 막히는 지점까지 줄인 만큼은 저장(OQ-RS-24 · QA C2) · 한 칸도 못 줄이면 그대로
    if (cancel || !d.live || !r.n) return edgeRestore(d);
    const k = rsView?.k || 1;
    const commit = () => {
      if (rsView && d.side === "left") rsView.tx -= r.n * (CELL_W + GAP) * k;
      if (rsView && d.side === "top") rsView.ty -= r.n * (CELL_H + GAP) * k;
      write("edge", { edge: d.side, delta: r.n });
    };
    return guard(commit, () => edgeRestore(d));
  };
  const finish = (cancel) => {
    dropGhost();
    canvasOf()?.classList.remove("is-panning");
    panelOf()?.classList.remove("is-drop");
    const d = drag;
    if (d?.mode === "pan") {
      drag = null;
      return;
    }
    if (d?.mode === "edge") {
      drag = null;
      endEdge(d, cancel);
      return;
    }
    rsEndDrag(cancel);
  };
  const rsOnPointerup = () => finish(false);
  const rsOnPointercancel = () => finish(true);
  document.addEventListener("pointerup", rsOnPointerup);
  document.addEventListener("pointercancel", rsOnPointercancel);

  // 휠 · 트랙패드 핀치(ctrl + 휠) = 커서 기준 줌(25 ~ 200%)
  const rsOnWheel = (e) => {
    if (!e.target.closest?.(`${ROOT} [data-day-rs-canvas]`) || !rsView) return;
    e.preventDefault();
    zoomBy(
      Math.exp(-e.deltaY * (e.ctrlKey ? 0.01 : 0.0015)),
      e.clientX,
      e.clientY,
    );
  };
  document.addEventListener("wheel", rsOnWheel, { passive: false });
  // [−] [+] [맞춤] · 「비활성」 스위치
  const rsOnControlClick = (e) => {
    const zoom = e.target.closest?.(`${ROOT} [data-day-rs-zoom]`);
    if (zoom) {
      const how = zoom.dataset.dayRsZoom;
      if (how === "fit") fitView();
      else zoomBy(how === "in" ? 1.25 : 0.8);
      return;
    }
    const sw = e.target.closest?.(`${ROOT} [data-day-rs-switch]`);
    if (!sw) return;
    const on = sw.getAttribute("aria-checked") !== "true";
    sw.setAttribute("aria-checked", String(on));
    const input = sw.parentElement.querySelector("input[name=inactive]");
    if (input) input.value = on ? "1" : "0";
    syncSave(sw.closest("form"));
  };
  document.addEventListener("click", rsOnControlClick);
  // 스페이스 + 끌기 = 팬(방 위에서도)
  const rsOnSpace = (e) => {
    if (
      e.code !== "Space" ||
      e.target.closest?.("input, textarea, select, [contenteditable]")
    )
      return;
    const cv = canvasOf();
    if (!cv) return;
    spaceDown = e.type === "keydown";
    cv.classList.toggle("is-space", spaceDown);
    if (spaceDown && e.target === document.body) e.preventDefault();
  };
  document.addEventListener("keydown", rsOnSpace);
  document.addEventListener("keyup", rsOnSpace);

  // ── 누르기 — 고르기 · 탭 · 추가(저장 안 한 값이 있으면 버리기 확인) ──
  const toggleChip = (chip) => {
    const on = chip.getAttribute("aria-pressed") !== "true";
    chip.setAttribute("aria-pressed", String(on));
    chip.classList.toggle(chip.dataset.dayRsChipOn, on);
    chip.classList.toggle("day-rs-chip--off", !on);
    const input = chip.querySelector("input");
    if (input) input.disabled = !on;
    syncSave(chip.closest("form"));
  };
  const marked = new Set();
  const unmark = () => {
    for (const [el, names] of marked) el.classList.remove(...names);
    marked.clear();
  };
  const mark = (el, names) => {
    const added = names.filter((name) => !el.classList.contains(name));
    el.classList.add(...added);
    marked.add([el, added]);
  };

  const rsOnClick = (e) => {
    const root = e.target.closest?.(ROOT);
    if (!root) return;
    const moved =
      press && Math.hypot(e.clientX - press.x, e.clientY - press.y) >= MOVE;
    press = null;
    const zoneOpen = e.target.closest("[data-day-rs-zone-open]");
    if (zoneOpen) {
      // 열 때마다 지금 값(추가 = 빈 이름 · 8 × 9) — 시안 openZone
      const dialog = document.getElementById(
        zoneOpen.getAttribute("data-day-open-dialog"),
      );
      dialog?.querySelector("form")?.reset();
      for (const input of dialog?.querySelectorAll(".ms-input--error") ?? [])
        input.classList.remove("ms-input--error");
      return;
    }
    const chip = e.target.closest("[data-day-rs-form] .day-rs-chip");
    if (chip) return toggleChip(chip);
    const link = e.target.closest("[data-day-rs-go]");
    if (!link || link.closest(".day-pop, dialog") || moved) return;
    if (
      link.getAttribute("aria-selected") === "true" ||
      link.classList.contains("is-selected")
    )
      return;
    e.preventDefault();
    guard(() => go(link.dataset.dayRsGo, true));
  };

  document.addEventListener("click", rsOnClick);

  const rsOnKeydown = (e) => {
    const root = e.target.closest?.(ROOT);
    if (!root) return;
    const room = e.target.closest("[data-day-rs-room]");
    if (room && (e.key === "Enter" || e.key === " ")) {
      e.preventDefault();
      if (!room.classList.contains("is-selected"))
        guard(() => go(room.dataset.dayRsGo, true));
      return;
    }
    if (e.key !== "Escape") return;
    if (drag) {
      const d = drag;
      drag = null;
      return clearDrag(d);
    }
    // Esc = 고친 값 되돌림 · 새 방 · 새 타입 = 없던 일(S12b)
    const form = e.target.closest("[data-day-rs-form]");
    if (!form || document.querySelector(".day-pop:not([hidden])")) return;
    if (!rsDirty(form)) return;
    e.preventDefault();
    if (!form.hasAttribute("data-day-rs-fresh")) return reload();
    const away =
      form.dataset.dayRsForm === "room"
        ? root.querySelector("[data-day-rs-plan]")
        : root.querySelector("#rs-side-tab-types");
    return go(away?.dataset.dayRsGo);
  };

  document.addEventListener("keydown", rsOnKeydown);

  const rsOnInput = (e) => {
    const form = e.target.closest?.(`${ROOT} [data-day-rs-form]`);
    if (!form) return;
    e.target.closest("[data-day-rs-name]")?.classList.remove("ms-input--error");
    syncSave(form);
  };

  document.addEventListener("input", rsOnInput);
  const rsOnChange = (e) => {
    const form = e.target.closest?.(`${ROOT} [data-day-rs-form]`);
    if (!form) return;
    const { name, value } = e.target;
    if (name === "room_type_id" || name === "capacity")
      e.target
        .closest("[data-day-combo]")
        ?.querySelector("[data-day-combo-value]")
        ?.classList.toggle("is-placeholder", !value);
    // 룸 타입 아래 작은 글자 = 고른 타입 요약
    if (name === "room_type_id")
      for (const hint of form.querySelectorAll("[data-day-rs-summary]"))
        hint.hidden = hint.dataset.dayRsSummary !== value;
    // 종류를 바꾸면 그 종류의 줄이 나타나고 사라진다(혼합 = 둘 다)
    if (name === "occupant_kind")
      for (const row of form.querySelectorAll("[data-day-rs-kinds]"))
        row.hidden = !row.dataset.dayRsKinds.split(" ").includes(value);
    syncSave(form);
  };
  document.addEventListener("change", rsOnChange);

  // 저장 전 검사 — 이름 빈칸이면 빨간 테 · 아무것도 저장 안 함(S12b · S3) · 구역 줄이기 막힘(S10c)
  const rsOnSubmit = (e) => {
    const form = e.target;
    if (!form.closest?.(ROOT) || form.matches("[data-day-rs-write]")) return;
    const block = () => {
      e.preventDefault();
      e.stopPropagation();
    };
    if (form.matches("[data-day-rs-form]") && !rsDirty(form)) return block();
    const name = form.querySelector("input[name=title], input[name=name]");
    if (name && !name.value.trim()) {
      block();
      name.closest("[data-day-rs-name]")?.classList.add("ms-input--error");
      name.focus();
      return undefined;
    }
    const dialog = form.closest("[data-day-rs-zone]");
    if (!dialog) return undefined;
    const colsInput = form.elements.grid_cols;
    const rowsInput = form.elements.grid_rows;
    const cols = rsGridValue(colsInput.value, Number(colsInput.defaultValue));
    const rows = rsGridValue(rowsInput.value, Number(rowsInput.defaultValue));
    colsInput.value = String(cols);
    rowsInput.value = String(rows);
    unmark();
    if (dialog.id !== "rs-zone-edit") return undefined;
    const cells = [...(planOf()?.querySelectorAll("[data-day-rs-room]") ?? [])];
    const rooms = cells.map((el) => ({
      id: el.dataset.dayRsRoom,
      ...rsBox(el.dataset.dayRsAt),
    }));
    const out = rsOutside(rooms, cols, rows);
    colsInput.classList.toggle(
      "ms-input--error",
      rooms.some((r) => out.includes(r.id) && r.x + r.w - 1 > cols),
    );
    rowsInput.classList.toggle(
      "ms-input--error",
      rooms.some((r) => out.includes(r.id) && r.y + r.h - 1 > rows),
    );
    if (!out.length) return undefined;
    block();
    for (const el of cells)
      if (out.includes(el.dataset.dayRsRoom))
        mark(el, ["is-selected", "is-late"]);
    return undefined;
  };
  document.addEventListener("submit", rsOnSubmit, true);

  // ── 순서 끌기(S8 · S9) — 놓는 순간 전부 1..N 으로 저장 ──
  const rsOnDaySorted = (e) => {
    const list = e.target;
    const { group } = e.detail;
    if (!list.closest?.(ROOT) || !["rs-rooms", "rs-zones"].includes(group))
      return;
    const before = list._dayRsOrder ?? [];
    const order = listOrder(list);
    if (order.join() === before.join()) return;
    if (group === "rs-rooms")
      list
        .querySelectorAll(":scope > [data-day-sort-item] [data-day-rs-no]")
        .forEach((no, i) => {
          no.textContent = String(i + 1);
        });
    const restore = () => {
      for (const id of before)
        list.append(
          list.querySelector(
            `:scope > [data-day-sort-item="${CSS.escape(id)}"]`,
          ),
        );
      const fresh = list.querySelector(':scope > [data-day-sort-item="new"]');
      if (fresh) list.append(fresh);
    };
    guard(
      () =>
        group === "rs-rooms"
          ? write("rooms", {}, { name: "room_ids", ids: order })
          : write("zones", {}, { name: "zone_ids", ids: order }),
      restore,
    );
  };
  document.addEventListener("day:sorted", rsOnDaySorted);

  // 버리기 확인 — [버리기] = 하려던 것 · [닫기] = 그대로
  const rsOnDiscardClick = (e) => {
    const discard = e.target.closest?.("[data-day-rs-discard]");
    if (!discard) return;
    const action = leaveAction;
    leaveAction = null;
    leaveCancel = null;
    discard.closest("dialog").close();
    action?.();
  };
  document.addEventListener("click", rsOnDiscardClick);
  const rsOnClose = (e) => {
    if (e.target.id === "rs-leave") {
      const cancel = leaveCancel;
      leaveAction = null;
      leaveCancel = null;
      cancel?.();
    }
    if (e.target.matches?.("[data-day-rs-zone]")) unmark();
  };
  document.addEventListener("close", rsOnClose, true);

  // 쓰기가 화면 조각을 바꾸지 않았으면(결과 모달 · 400 · 409) 저장 전 값으로 다시 받는다
  const rsOnHtmxAfterrequest = (e) => {
    const elt = e.detail?.elt;
    const xhr = e.detail?.xhr;
    if (!(elt instanceof Element) || !elt.matches("form") || !xhr) return;
    if (!elt.closest(ROOT)) return;
    if (xhr.status >= 400 || xhr.getResponseHeader("HX-Retarget")) reload();
  };
  document.addEventListener("htmx:afterRequest", rsOnHtmxAfterrequest);
  // 사이드 스크롤 — 사이드 안 스크롤된 상자를 자리(자식 순번 경로)로 기억했다가 새 사이드에 같은 자리로
  const rsPath = (box, el) => {
    const path = [];
    for (let n = el; n && n !== box; n = n.parentElement)
      path.unshift([...n.parentElement.children].indexOf(n));
    return path;
  };
  const rsAt = (box, path) =>
    path.reduce((n, i) => (n ? n.children[i] : null), box);
  const rsSideScrolls = (root) => {
    const side = root?.querySelector("aside.day-res-side");
    if (!side) return [];
    return [side, ...side.querySelectorAll("*")]
      .filter((el) => el.scrollTop || el.scrollLeft)
      .map((el) => [rsPath(side, el), el.scrollTop, el.scrollLeft]);
  };
  const rsRestoreSide = (root, keep) => {
    const side = root?.querySelector("aside.day-res-side");
    if (!side) return;
    for (const [path, top, left] of keep) {
      const el = rsAt(side, path);
      if (el) [el.scrollTop, el.scrollLeft] = [top, left];
    }
  };
  const rsAdopt = (oldEl, newEl) => {
    const el = document.importNode(newEl, true);
    oldEl.replaceWith(el);
    window.htmx?.process(el);
    el.dispatchEvent(new CustomEvent("day:adopt", { bubbles: true })); // init · [autofocus](W3)
    return el;
  };
  const rsShape = (plan) =>
    [...(plan?.children || [])]
      .map(
        (el) =>
          `${el.dataset.dayRsAt || ""}:${el.dataset.dayRsRoom || ""}:${el.hasAttribute("data-day-rs-new")}`,
      )
      .join("|");
  const rsMerge = (root, html) => {
    const next = new DOMParser()
      .parseFromString(html, "text/html")
      .querySelector(ROOT);
    const asset = (el) =>
      el.querySelector("[data-day-asset-v]")?.getAttribute("data-day-asset-v");
    const oldPlan = root.querySelector("[data-day-rs-plan]");
    const newPlan = next?.querySelector("[data-day-rs-plan]");
    if (
      !next ||
      !oldPlan ||
      !newPlan ||
      asset(next) !== asset(root) ||
      ["dayRsPlan", "cols", "rows"].some(
        (k) => oldPlan.dataset[k] !== newPlan.dataset[k],
      )
    )
      return false;
    const keep = rsSideScrolls(root);
    // 도면 — 칸 구성이 같으면 고른 칸 표시(클래스 · 손잡이)만 · 다르면(새 방 자리) 도면 판만 갈아 끼움(바로 아래 armRooms 가 끼운 직후 자리)
    if (rsShape(oldPlan) === rsShape(newPlan)) {
      const nu = [...newPlan.children];
      [...oldPlan.children].forEach((el, i) => {
        if (el.className !== nu[i].className) el.className = nu[i].className;
        const kids = [...nu[i].childNodes];
        const same =
          kids.length === el.childNodes.length &&
          kids.every((n, j) => n.isEqualNode(el.childNodes[j]));
        if (!same)
          el.replaceChildren(...kids.map((n) => document.importNode(n, true)));
      });
      const back = newPlan.getAttribute("data-day-rs-go");
      if (back === null) oldPlan.removeAttribute("data-day-rs-go");
      else oldPlan.setAttribute("data-day-rs-go", back);
    } else rsAdopt(oldPlan, newPlan);
    for (const q of [".day-page-head", "[data-day-rs-inactive]"]) {
      const o = root.querySelector(q);
      const n = next.querySelector(q);
      if (o && n && o.outerHTML !== n.outerHTML) rsAdopt(o, n);
    }
    rsAdopt(
      root.querySelector("aside.day-res-side"),
      next.querySelector("aside.day-res-side"),
    );
    // 창 — 열린 창(버리기 확인 등)은 그대로 · 나머지는 새 것으로(타입 삭제 창은 고른 타입마다)
    const fresh = new Set();
    for (const d of next.querySelectorAll(`${ROOT} > dialog[id]`)) {
      fresh.add(d.id);
      const o = document.getElementById(d.id);
      if (o?.open) continue;
      if (o) rsAdopt(o, d);
      else {
        const el = document.importNode(d, true);
        root.append(el);
        window.htmx?.process(el);
        el.dispatchEvent(new CustomEvent("day:adopt", { bubbles: true }));
      }
    }
    for (const d of root.querySelectorAll(":scope > dialog[id]"))
      if (!fresh.has(d.id) && !d.open) d.remove();
    for (const k of ["data-day-rs-url", "data-day-rs-tab"])
      root.setAttribute(k, next.getAttribute(k) || "");
    rsRestoreSide(root, keep);
    armRooms();
    return true;
  };
  let rsSideKeep = null;
  const rsOnBeforeSwap = (e) => {
    const target = e.detail?.target;
    if (target?.id !== "room-settings") return;
    const partial = e.detail.requestConfig?.headers?.[RS_PARTIAL] === "1";
    if (!partial || !e.detail.shouldSwap || e.detail.isError) return;
    if (rsMerge(target, e.detail.serverResponse || "")) {
      e.detail.shouldSwap = false;
      const url = e.detail.xhr?.getResponseHeader("HX-Replace-Url");
      if (url) history.replaceState(history.state, "", url);
      return;
    }
    rsSideKeep = rsSideScrolls(target); // 구역 탭 — 도면도 바뀜 · 사이드 스크롤 유지
  };
  document.addEventListener("htmx:beforeSwap", rsOnBeforeSwap);
  // 개정 ⑥ B4 — 자리 놓기 = 끼운 직후 · 그리기 전(htmx:afterSwap — settle 뒤 htmx:load 가 아니라)
  const rsOnAfterSwap = (e) => {
    if (!(e.target.matches?.(ROOT) || e.target.querySelector?.(ROOT))) return;
    armRooms();
    if (rsSideKeep) rsRestoreSide(page(), rsSideKeep);
    rsSideKeep = null;
  };
  document.addEventListener("htmx:afterSwap", rsOnAfterSwap);
  window.addEventListener("resize", layoutRooms);
  if (document.readyState === "loading")
    document.addEventListener("DOMContentLoaded", armRooms, { once: true });
  else armRooms();
})();

/* 원내 현황(DAY-SPEC-011 · 시안 hospital-board-v2) — 화면 상태는 주소(#hospital-board-main data-day-hb-url)가 정하고 서버가 그린다.
 * 여기는 도면 칸 자리 · 칸 크기(도면 상자에 한 번에 들어오게 — 칸 폭 = 상자 폭 ÷ 열 수 · 128 ~ 240 · 방 있는 줄 높이 =
 * 남은 높이 ÷ 방 있는 줄 수 · 80 ~ 180 · 빈 줄 16 · 넘치면 도면 상자만 스크롤 · 칸 안이 넘치면 칸 안 스크롤 · 글자 크기 고정)와
 * SSE · 자리 비움 뒤 다시 받을 때 도면 · 사이드 스크롤 지키기(구역 · 탭 · 방을 바꿔 받을 때는 처음 자리). 칩은 예약 현황과 같은 처리. */
(() => {
  const HB = "#hospital-board-main";
  const HB_ROW_MIN = 80; // 방 칸 머리 + 고객 블록 2줄(그 밖은 칸 안 스크롤)
  const HB_ROW_MAX = 180; // 시안 ROW_H — 트윈 블록이 잘리지 않는 높이
  const HB_ROW_EMPTY = 16; // 방 없는 줄 = 복도 폭
  const HB_COL_MIN = 128; // 칸 폭 하한(결정 — 넘치면 도면 상자만 가로 스크롤)
  const HB_COL_MAX = 240; // 칸 폭 상한(넓은 화면에서 칸이 커지지 않게 — 사용자 피드백 12-08)
  const HB_GAP = 6;
  const HB_PAD = 10;

  const hbBox = (value) => {
    const [x, y, w, h] = String(value).split(" ").map(Number);
    return { x, y, w, h };
  };
  // 칸 폭 = 도면 상자 안쪽 폭 ÷ 열 수(128 ~ 240)
  const hbColWidth = (boxWidth, cols) =>
    Math.max(
      HB_COL_MIN,
      Math.min(
        HB_COL_MAX,
        Math.floor((boxWidth - 2 * HB_PAD - (cols - 1) * HB_GAP) / cols),
      ),
    );
  // 방 있는 줄 높이 = (상자 높이 − 여백 · 간격 · 빈 줄 16) ÷ 방 있는 줄 수(80 ~ 180)
  const hbRowHeight = (boxHeight, rows, usedRows) => {
    if (!usedRows) return HB_ROW_MAX;
    const free =
      boxHeight -
      2 * HB_PAD -
      (rows - 1) * HB_GAP -
      (rows - usedRows) * HB_ROW_EMPTY;
    return Math.max(
      HB_ROW_MIN,
      Math.min(HB_ROW_MAX, Math.floor(free / usedRows)),
    );
  };
  const hbRowTemplate = (rows, used, rowHeight) =>
    Array.from({ length: rows }, (_, i) =>
      used.has(i + 1) ? `${rowHeight}px` : `${HB_ROW_EMPTY}px`,
    ).join(" ");

  const hbPlace = (el) => {
    const b = hbBox(el.dataset.dayHbAt);
    el.style.gridColumn = `${b.x} / span ${b.w}`;
    el.style.gridRow = `${b.y} / span ${b.h}`;
  };
  const hbLayout = (root) => {
    const plan = root.querySelector?.("[data-day-hb-plan]");
    if (!plan) return;
    const box = plan.closest("[data-day-hb-board]") || plan.parentElement;
    const cols = Number(plan.dataset.cols);
    const rows = Number(plan.dataset.rows);
    const used = new Set(
      String(plan.dataset.dayHbRows || "")
        .split(" ")
        .filter(Boolean)
        .map(Number),
    );
    const col = hbColWidth(box.clientWidth, cols);
    plan.style.gridTemplateColumns = `repeat(${cols}, ${col}px)`;
    plan.style.gridTemplateRows = hbRowTemplate(
      rows,
      used,
      hbRowHeight(box.clientHeight, rows, used.size),
    );
    for (const el of plan.querySelectorAll("[data-day-hb-at]")) hbPlace(el);
  };

  // 다시 받기(SSE · 자리 비움 · 복귀)면 스크롤 그대로 — 구역 · 탭 · 방 · [닫기](data-day-hb-go)면 처음 자리
  const SCROLLS = [
    "[data-day-hb-board]",
    ".day-res-side .day-res-in",
    ".day-res-side .day-res-req__list",
  ];
  let hbKeep = null;
  const hbScrolls = (root) =>
    SCROLLS.map((q) => {
      const el = root.querySelector(q);
      return el ? [el.scrollLeft, el.scrollTop] : null;
    });
  const hbRestore = (root, keep) =>
    SCROLLS.forEach((q, i) => {
      const el = root.querySelector(q);
      if (el && keep[i]) [el.scrollLeft, el.scrollTop] = keep[i];
    });

  // 고침 5 B3 ② — 판 번호 건너뛰기: SSE 신호 판(본문) ≤ 가진 판(#hospital-board-main data-day-hb-version)이면 다시 받지 않는다
  // (연결 직후 · 재연결 · 같은 판 재신호). 본문 없음 · 가진 판 모름 = 받는다(시술 현황 signalDecision 과 같은 규칙)
  const hbSignalVersion = (detail) => {
    const ev =
      detail?.requestConfig?.triggeringEvent || detail?.triggeringEvent;
    const data = ev?.detail?.data;
    const text = data === undefined || data === null ? "" : String(data).trim();
    return text === "" ? null : Number(text);
  };
  const hbOnRefreshRequest = (e) => {
    const elt = e.detail?.elt;
    if (!(elt instanceof Element) || !elt.hasAttribute("data-day-hb-refresh"))
      return;
    const version = hbSignalVersion(e.detail);
    const have = Number(document.querySelector(HB)?.dataset.dayHbVersion || "");
    if (
      version !== null &&
      Number.isFinite(version) &&
      have > 0 &&
      version <= have
    )
      e.preventDefault();
  };
  document.addEventListener("htmx:beforeRequest", hbOnRefreshRequest);

  // 고침 5 B3 ③ — 받은 조각을 칸마다 견줌: 「n분」(day-elapsed 글자) · 고른 칸 표시(is-selected · is-focus) · 화면이 붙인
  // 자리(style) · htmx 진행 표시는 견주기에서 뺀다
  const HB_MARKS = ["is-selected", "is-focus"];
  const HB_SKIP = [
    ...HB_MARKS,
    "htmx-request",
    "htmx-added",
    "htmx-settling",
    "htmx-swapping",
  ];
  const hbSig = (el) => {
    if (!el) return "";
    const c = el.cloneNode(true);
    for (const n of [c, ...c.querySelectorAll("*")]) {
      HB_SKIP.forEach((m) => n.classList.remove(m));
      n.removeAttribute("style");
      if (n.classList.contains("day-elapsed")) n.textContent = "";
      if (n.getAttribute("class") === "") n.removeAttribute("class");
    }
    return c.outerHTML;
  };
  const hbRoomIds = (main) =>
    [...main.querySelectorAll("[data-day-hb-room]")]
      .map((el) => el.dataset.dayHbRoom)
      .join(" ");
  const hbPlanShape = (main) => {
    const plan = main.querySelector("[data-day-hb-plan]");
    return plan
      ? [plan.dataset.cols, plan.dataset.rows, plan.dataset.dayHbRows].join("|")
      : "";
  };
  const hbAssetV = (main) =>
    main
      .querySelector("[data-day-asset-v]")
      ?.getAttribute("data-day-asset-v") || "";
  const hbAdopt = (oldEl, newEl) => {
    const el = document.importNode(newEl, true);
    oldEl.replaceWith(el);
    window.htmx?.process(el);
    window.htmx?.trigger(el, "htmx:load");
    el.dispatchEvent(new CustomEvent("day:adopt", { bubbles: true })); // init · n분 시계(F1)
    return el;
  };
  // 도면 모양(열 · 줄 · 방 목록 · 순서)이 같으면 바뀐 방 칸 · 머리 · 사이드만 갈아 끼우고 true — 다르면 false(통째 교체)
  const hbMerge = (main, html) => {
    const next = new DOMParser()
      .parseFromString(html, "text/html")
      .querySelector(HB);
    if (
      !next ||
      hbAssetV(next) !== hbAssetV(main) ||
      hbPlanShape(next) !== hbPlanShape(main) ||
      hbRoomIds(next) !== hbRoomIds(main)
    )
      return false;
    const keep = hbScrolls(main);
    const fresh = new Map(
      [...next.querySelectorAll("[data-day-hb-room]")].map((el) => [
        el.dataset.dayHbRoom,
        el,
      ]),
    );
    for (const old of [...main.querySelectorAll("[data-day-hb-room]")]) {
      const nu = fresh.get(old.dataset.dayHbRoom);
      if (!nu || hbSig(nu) === hbSig(old)) continue;
      HB_MARKS.forEach((m) =>
        nu.classList.toggle(m, old.classList.contains(m)),
      );
      hbPlace(hbAdopt(old, nu)); // 끼운 직후 · 그리기 전에 자리(B3 ①)
    }
    for (const q of [".day-page-head", "#hospital-board-side"]) {
      const old = main.querySelector(q);
      const nu = next.querySelector(q);
      if (old && nu && hbSig(old) !== hbSig(nu)) hbAdopt(old, nu);
    }
    main.setAttribute("data-day-hb-url", next.dataset.dayHbUrl || "");
    main.setAttribute("data-day-hb-version", next.dataset.dayHbVersion || "");
    hbRestore(main, keep);
    return true;
  };

  const hbOnHtmxBeforeswap = (e) => {
    const target = e.detail?.target;
    if (target?.id !== "hospital-board-main") return;
    const elt = e.detail?.requestConfig?.elt;
    if (elt instanceof Element && elt.hasAttribute("data-day-hb-go")) {
      hbKeep = null;
      return;
    }
    if (
      elt instanceof Element &&
      elt.hasAttribute("data-day-hb-refresh") &&
      e.detail.shouldSwap &&
      !e.detail.isError &&
      hbMerge(target, e.detail.serverResponse || "")
    ) {
      hbKeep = null;
      e.detail.shouldSwap = false;
      return;
    }
    hbKeep = hbScrolls(target);
  };
  document.addEventListener("htmx:beforeSwap", hbOnHtmxBeforeswap);
  // 고침 5 B3 ① — 도면 자리 놓기 = 끼운 직후 · 그리기 전(htmx:afterSwap — settle 뒤 htmx:load 가 아니라). 같은 일에서 놓아
  // 놓기 전 모양(열 틀 없는 칸)이 한 번도 그려지지 않는다. outerHTML 이면 이벤트 대상이 옛 요소라 문서에서 다시 찾는다
  const hbOnAfterSwap = () => {
    const main = document.querySelector(HB);
    if (!main) return;
    hbLayout(main);
    const keep = hbKeep;
    hbKeep = null;
    if (keep) hbRestore(main, keep);
  };
  document.addEventListener("htmx:afterSwap", hbOnAfterSwap);
  // hb-fix-3 ② — 방 누르기 · 사이드 탭 · 닫기 = 사이드만 받음 · 고른 칸 테두리는 여기서 바로(도면 다시 안 그림)
  const hbSelect = (id) => {
    for (const el of document.querySelectorAll(`${HB} [data-day-hb-room]`))
      el.classList.toggle("is-selected", el.dataset.dayHbRoom === id);
  };
  const hbOnBeforeRequest = (e) => {
    const elt = e.detail?.elt;
    if (!(elt instanceof Element) || !elt.matches("[data-day-hb-side]")) return;
    hbSelect(elt.matches("[data-day-hb-room]") ? elt.dataset.dayHbRoom : null);
  };
  document.addEventListener("htmx:beforeRequest", hbOnBeforeRequest);
  // hb-fix-4 W3 — 방 칸 · 구역 탭 링크는 사이드 탭을 굳히지 않는다(사이드만 바꿔도 도면 링크는 그대로) ·
  // 주소에 tab 이 없으면 지금 사이드 탭(#hospital-board-side data-day-hb-tab)을 붙인다
  const hbOnConfigRequest = (e) => {
    const elt = e.detail?.elt;
    if (!(elt instanceof Element) || !elt.matches(`${HB} [data-day-hb-go]`))
      return;
    if (/[?&]tab=/.test(e.detail.path || "")) return;
    const tab = document.querySelector("#hospital-board-side")?.dataset
      .dayHbTab;
    if (tab) e.detail.parameters.tab = tab;
  };
  document.addEventListener("htmx:configRequest", hbOnConfigRequest);

  // hb-fix-3 ③ — 직원 카드(현재 위치) · 고객 카드(그 방) 누르기 = 도면 방 칸 강조 + 보이게 · 다른 구역이면 구역 탭 ·
  // 방 없는 카드는 반응 없음 · 상세 안 열림 · 다른 데 누르면 풀림 · 다시 받아도(SSE) 그 방 강조 유지
  let hbFocus = null;
  const hbApplyFocus = (scroll) => {
    const main = document.querySelector(HB);
    if (!main) return;
    let found = null;
    for (const el of main.querySelectorAll("[data-day-hb-room]")) {
      const on = Boolean(hbFocus) && el.dataset.dayHbRoom === hbFocus.room;
      el.classList.toggle("is-focus", on);
      if (on) found = el;
    }
    if (found && scroll)
      found.scrollIntoView({ block: "nearest", inline: "nearest" });
    return found;
  };
  const hbOnFocusClick = (e) => {
    const main = e.target.closest?.(HB);
    const card = e.target.closest?.("[data-day-hb-focus]");
    if (!main || !card || e.target.closest("button, a")) {
      if (main && hbFocus && !e.target.closest("button, a")) {
        hbFocus = null;
        hbApplyFocus(false);
      }
      return;
    }
    hbFocus = {
      room: card.dataset.dayHbFocus,
      zone: card.dataset.dayHbFocusZone,
      scroll: true,
    };
    if (hbApplyFocus(true)) {
      hbFocus.scroll = false;
      return;
    }
    // 다른 구역 — 그 구역 탭을 눌러 도면을 바꾼 뒤(htmx:load) 강조 · 스크롤
    main
      .querySelector(`[data-day-hb-zone="${CSS.escape(hbFocus.zone)}"]`)
      ?.click();
  };
  document.addEventListener("click", hbOnFocusClick);
  const hbOnFocusLoad = (e) => {
    const root = e.target;
    if (!hbFocus || !(root.matches?.(HB) || root.querySelector?.(HB))) return;
    if (hbApplyFocus(hbFocus.scroll)) hbFocus.scroll = false;
  };
  document.addEventListener("htmx:load", hbOnFocusLoad);

  const hbBoot = () => hbLayout(document);
  window.addEventListener("resize", hbBoot);
  if (document.readyState === "loading")
    document.addEventListener("DOMContentLoaded", hbBoot, {
      once: true,
    });
  else hbLayout(document);
})();
