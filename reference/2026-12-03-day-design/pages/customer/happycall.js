/* 고객 관리(해피콜) 시안 — 가짜 데이터로 검색 · 발송 체크가 반응한다(정적 파일용 · 디자인 무관) */
(() => {
  const addDays = (iso, n) => {
    const d = new Date(iso + "T00:00:00Z");
    d.setUTCDate(d.getUTCDate() + n);
    return d.toISOString().slice(0, 10);
  };
  // 한 줄 = 고객(방문) · 해피콜 날짜. 방문에 걸린 해피콜(켜진 것만)의 주기를 날짜로 펼쳐 같은 날끼리 묶는다(이름 순서 = 설정 순서)
  const settings = window.HC_SETTINGS.filter((h) => h.on);
  const rows = [];
  window.HC_VISITS.forEach((v) => {
    const byDate = new Map();
    settings.filter((h) => v.calls.includes(h.name)).forEach((h) =>
      h.cycles.forEach(([kind, a, b]) => {
        for (let n = a; n <= (kind === "daily" ? b : a); n++) {
          const due = addDays(v.visit, n);
          if (!byDate.has(due)) byDate.set(due, []);
          if (!byDate.get(due).includes(h.name)) byDate.get(due).push(h.name);
        }
      }),
    );
    [...byDate].sort(([a], [b]) => a.localeCompare(b)).forEach(([due, types]) =>
      rows.push({ ...v, due, types, sent: v.sent[due] || null, id: rows.length }),
    );
  });
  const dot = (iso) => iso.replaceAll("-", ".");
  const stamp = (dt) => dt.slice(5, 10).replace("-", ".") + " " + dt.slice(11, 16);
  const esc = (s) => s.replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" })[c]);

  const tree = (items) =>
    items
      .map(([p, opts]) =>
        `<div class="hc-prod">${esc(p)}</div>` +
        opts.map((o, i) => `<div class="hc-opt"><span aria-hidden="true">${i === opts.length - 1 ? "└" : "├"}</span>${esc(o)}</div>`).join(""),
      )
      .join("");
  const sentCell = (r) =>
    r.sent
      ? `<label class="hc-sent"><input type="checkbox" class="ms-checkbox" data-hc-row="${r.id}" checked><span>${esc(r.sent[0])}<small>${stamp(r.sent[1])}</small></span></label>`
      : `<label class="hc-sent"><input type="checkbox" class="ms-checkbox" data-hc-row="${r.id}" aria-label="발송 여부"></label>`;
  // 날수 뱃지 = 방문일에서 며칠 지났나(오늘 − 방문일 · 병원 날짜 · 저장 안 함). 색은 연락기한(스냅샷 · 화면엔 안 보임)과 비교:
  //  기한 전 = 회색 · 기한 당일 = 파랑 · 기한 지남 = 빨강
  const days = (a, b) => Math.round((Date.parse(b + "T00:00:00Z") - Date.parse(a + "T00:00:00Z")) / 864e5);
  const dayBadge = (r) => {
    if (r.sent) return ""; // 발송한 줄 = 날수 뱃지 없음
    const n = days(r.visit, window.HC_TODAY);
    const over = days(r.due, window.HC_TODAY);
    const tone = over > 0 ? "red" : over === 0 ? "primary" : "gray";
    return `<span class="day-badge day-badge--${tone} day-badge--solid">D+${n}</span>`;
  };
  const rowHtml = (r) => `<tr data-hc-tr="${r.id}">
      <td><a class="cc-list-link" role="button" tabindex="0" data-hc-cs="${r.id}"><span class="day-cust hc-cust"><span class="hc-cust__l1"><span class="day-cust__name">${esc(r.ko)}</span>${r.nat ? `<span class="day-divider-v day-divider-v--sm" aria-hidden="true"></span><span class="hc-cust__nat">${esc(r.nat)}</span>` : ""}</span>${r.en ? `<span class="day-cust__local">${esc(r.en)}</span>` : ""}</span></a></td>
      <td><div class="hc-types">${r.types.map((t) => `<span class="day-badge day-badge--primary day-badge--solid">${esc(t)}</span>`).join("")}</div></td>
      <td><div class="hc-visit"><span class="hc-due">${dot(r.visit)}</span>${dayBadge(r)}</div></td>
      <td class="hc-items">${tree(r.items)}</td>
      <td>${r.cs ? esc(r.cs) : "—"}</td>
      <td>${esc(r.fn)}</td>
      <td>${sentCell(r)}</td>
    </tr>`;

  const form = document.getElementById("hc-filters");
  const tbody = document.getElementById("hc-rows");
  const wrap = document.getElementById("hc-table-wrap");
  const empty = document.getElementById("hc-empty");
  const val = (name) => form.elements[name]?.value || "";

  // 기한 지남 = 미발송 + 연락기한(그 줄의 해피콜 날짜)이 오늘보다 앞 — 목록 D+n 빨강과 같은 기준
  const isOver = (r) => !r.sent && r.due < window.HC_TODAY;
  let overOnly = false; // 기간 요약 「기한 지남」 눌림(필터 칸에 없는 조건 · 발송 여부 = 미발송과 같이)
  let shown = [];       // 지금 목록에 보이는 줄 — 기간 요약은 이것만 센다

  const render = () => {
    const start = val("start"), end = val("end") || start;
    if (overOnly && val("sent") !== "미발송") overOnly = false;
    const q = val("product").trim().toLowerCase();
    const cs = val("counselor"), sent = val("sent"), type = val("type");
    const hit = rows
      // 기간 비어 있음 = 오늘 목록(연락기한이 오늘인 것만 — 못 한 건 쌓이지 않게) · 기간을 넣으면 방문일로 찾는다
      .filter((r) => (start ? start <= r.visit && r.visit <= end : r.due === window.HC_TODAY))
      .filter((r) => !q || r.items.some(([p, o]) => [p, ...o].some((t) => t.toLowerCase().includes(q))))
      .filter((r) => type === "전체" || r.types.includes(type))
      .filter((r) => cs === "전체" || r.cs === cs)
      .filter((r) => sent === "전체" || (sent === "발송") === !!r.sent)
      .filter((r) => !overOnly || isOver(r))
      .sort((a, b) => a.visit.localeCompare(b.visit) || a.due.localeCompare(b.due) || a.id - b.id);
    tbody.innerHTML = hit.map(rowHtml).join("");
    wrap.hidden = !hit.length;
    empty.hidden = !!hit.length;
    shown = hit;
    summary(start, end);
  };

  // 기간 요약 사이드(6판) — 모양은 예약 현황 사이드(day-res-side) 그대로 · 목록에 보이는 줄(필터 전부 적용 뒤)을 센다 · 줄 = 고객 · 날짜
  //  머리 = 기간(day-res-notice__head) · 흰 영역 = 숫자 넷(누르면 걸러짐) · 회색 영역 = 미발송 카드(day-rq-card · 기한 지남 먼저 → 방문일 순)
  const sumPeriod = document.getElementById("hc-sum-period");
  const sumStats = document.getElementById("hc-sum-stats");
  const sumUnsent = document.getElementById("hc-sum-unsent");
  const sumCards = document.getElementById("hc-sum-cards");
  const WD = ["일", "월", "화", "수", "목", "금", "토"];
  const wd = (iso) => WD[new Date(iso + "T00:00:00Z").getUTCDay()];
  // 예약 카드 아이콘 그대로(기존 아이콘에 전화 없음)
  const cardIc = `<i class="day-rq-card__ic" aria-hidden="true"><svg xmlns="http://www.w3.org/2000/svg" width="12" height="12" viewBox="0 0 16 16" class="day-ic" fill="none" stroke="currentColor" stroke-width="1" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5.33333 1.33333V3.33333M10.6667 1.33333V3.33333M2 6H14M5.33333 8.66667H5.34M8 8.66667H8.00667M10.6667 8.66667H10.6733M5.33333 11.3333H5.34M8 11.3333H8.00667M10.6667 11.3333H10.6733M3.33333 2H12.6667C13.403 2 14 2.59695 14 3.33333V12.6667C14 13.403 13.403 14 12.6667 14H3.33333C2.59695 14 2 13.403 2 12.6667V3.33333C2 2.59695 2.59695 2 3.33333 2Z"></path></svg></i>`;
  // 통계만(누르지 않음) — 숫자 넷 + 해피콜별(전체 / 발송) + 상담실장별 미발송
  const stat = (name, n, over = false) =>
    `<div class="hc-sum__stat"><span>${name}</span><b${over ? ' class="hc-sum__over"' : ""}>${n}</b></div>`;
  // 가로 막대 — SVG 속성으로 폭(인라인 스타일 금지) · 바탕 = 회색 · 채움 = 클래스 색
  // 가로 막대 — 폭은 SVG 속성(%) · 늘이지 않아 양 끝이 반원으로 둥글다(인라인 스타일 금지)
  const bar = (v, max, cls = "") => {
    const w = max ? Math.round((v / max) * 100) : 0;
    return `<svg class="hc-sum__bar" width="100%" height="8" aria-hidden="true"><rect class="hc-sum__bar-bg" x="0" y="0" width="100%" height="8" rx="4" ry="4"></rect>${w ? `<rect class="hc-sum__bar-fg ${cls}" x="0" y="0" width="${w}%" height="8" rx="4" ry="4"></rect>` : ""}</svg>`;
  };
  const line = (name, n, v, max, cls) =>
    `<div class="hc-sum__line"><div class="hc-sum__line-t"><span>${esc(name)}</span><b>${n}</b></div>${bar(v, max, cls)}</div>`;
  // 발송률 도넛 — 둘레 100 으로 맞춘 원(stroke-dasharray 속성)
  const donut = (pct) =>
    `<div class="hc-sum__donut"><svg viewBox="0 0 36 36" aria-hidden="true"><circle class="hc-sum__ring-bg" cx="18" cy="18" r="15.915" fill="none" stroke-width="4"></circle><circle class="hc-sum__ring-fg" cx="18" cy="18" r="15.915" fill="none" stroke-width="4" stroke-linecap="round" stroke-dasharray="${pct} ${100 - pct}" stroke-dashoffset="25"></circle></svg><div class="hc-sum__donut-t"><b>${pct}%</b><span>발송</span></div></div>`;
  const card = (r) => {
    const badge = isOver(r)
      ? '<span class="day-badge day-badge--red day-badge--solid">기한 지남</span>'
      : r.due === window.HC_TODAY ? '<span class="day-badge day-badge--primary day-badge--solid">오늘</span>' : "";
    return `<div class="day-rq-card" data-hc-card="${r.id}">
      <button type="button" class="day-rq-card__main" data-hc-go="${r.id}">${cardIc}
        <span class="day-rq-card__c">
          <span class="day-rq-card__t"><b>${esc(r.ko)}</b>${badge}</span>
          <span class="day-rq-card__l">${dot(r.visit).slice(5)} (${wd(r.visit)}) / ${r.types.map(esc).join(" · ")}</span>
        </span>
      </button>
    </div>`;
  };
  function summary(start = val("start"), end = val("end") || start) {
    if (!sumStats) return; // 사이드를 주석 처리했을 때
    const day = (iso) => `${dot(iso)} (${wd(iso)})`;
    sumPeriod.textContent = start ? `${day(start).slice(5)} ~ ${day(end).slice(5)}` : day(window.HC_TODAY);
    const all = shown.length;
    const sentN = shown.filter((r) => r.sent).length;
    const overN = shown.filter(isOver).length;
    // 구분별(해피콜 · 리마인드) — 켜진 설정 이름마다 전체 / 발송 · 0 도 보임(구분 자리가 보이게)
    const byKind = (kind) => (window.HC_SETTINGS || []).filter((h) => h.on && (h.kind || "해피콜") === kind).map((h) => {
      const rs = shown.filter((r) => r.types.includes(h.name));
      return [h.name, rs.length, rs.filter((r) => r.sent).length];
    });
    const kindBlock = (kind) => {
      const xs = byKind(kind);
      return xs.length ? `<div class="hc-sum__block"><h4 class="hc-sum__title">${kind}별 (전체 / 발송)</h4>${xs.map(([n, a, b]) => line(n, `${a} / ${b}`, b, a, "")).join("")}</div>` : "";
    };
    const pct = all ? Math.round((sentN / all) * 100) : 0;
    sumStats.innerHTML =
      `<div class="hc-sum__top">${donut(pct)}<div class="hc-sum__grid">${stat("전체", all)}${stat("발송", sentN)}${stat("미발송", all - sentN)}${stat("기한 지남", overN, overN > 0)}</div></div>` +
      kindBlock("해피콜") + kindBlock("리마인드");
    const unsent = shown
      .filter((r) => !r.sent)
      .sort((a, b) => isOver(b) - isOver(a) || a.visit.localeCompare(b.visit) || a.due.localeCompare(b.due) || a.id - b.id);
    sumUnsent.textContent = unsent.length;
    sumCards.innerHTML = unsent.map(card).join("");
  }

  // 콤보 값 바꾸기 — [지우기]와 같은 방식(숨은 값 · 보이는 글자 · aria-selected)
  const setCombo = (name, value) => {
    const c = form.elements[name].closest("[data-day-combo]");
    const opt = [...c.querySelectorAll("[role=option]")].find((o) => o.dataset.value === value);
    form.elements[name].value = value;
    c.querySelector("[data-day-combo-value]").textContent = opt.textContent.trim();
    c.querySelectorAll("[role=option]").forEach((o) => o.setAttribute("aria-selected", String(o === opt)));
  };
  // 카드 누르면 목록 그 줄로 스크롤 + 강조(카드 · 줄 둘 다 is-on)
  sumCards?.addEventListener("click", (e) => {
    const b = e.target.closest("[data-hc-go]");
    if (!b) return;
    const id = b.dataset.hcGo;
    document.querySelectorAll(".is-on[data-hc-card], tr.is-on[data-hc-tr]").forEach((x) => x.classList.remove("is-on"));
    b.closest("[data-hc-card]").classList.add("is-on");
    const tr = tbody.querySelector(`[data-hc-tr="${id}"]`);
    if (!tr) return;
    tr.classList.add("is-on");
    tr.scrollIntoView({ block: "center", behavior: "smooth" });
  });

  // 발송 체크 = 로그인 직원 + 지금 시각 · 풀면 지움 — 줄 하나 = 그 날짜의 해피콜 전부(데이터는 해피콜마다 같은 값)
  tbody.addEventListener("change", (e) => {
    const box = e.target.closest("[data-hc-row]");
    if (!box) return;
    const r = rows[+box.dataset.hcRow];
    if (box.checked) {
      const now = new Date();
      const p = (n) => String(n).padStart(2, "0");
      r.sent = [window.HC_ME, `${window.HC_TODAY} ${p(now.getHours())}:${p(now.getMinutes())}`];
    } else r.sent = null;
    const tr = box.closest("tr");
    tr.outerHTML = rowHtml(r);
    summary();
  });

  // 목록 고객 이름 = 오른쪽 사이드 탭 「상세」(8판 · 원내 현황 방 누르기와 같은 동작)
  //  시안 한정: 정적 도우미(static-dialogs.js)가 `.html` 링크를 먼저 가로채 이동시켜 href 없는 같은 모양 링크(role=button)로 둔다
  tbody.addEventListener("click", (e) => {
    const a = e.target.closest("[data-hc-cs]");
    if (a) openDetail(+a.dataset.hcCs);
  });
  tbody.addEventListener("keydown", (e) => {
    const a = e.target.closest("[data-hc-cs]");
    if (!a || (e.key !== "Enter" && e.key !== " ")) return;
    e.preventDefault();
    openDetail(+a.dataset.hcCs);
  });

  form.addEventListener("submit", (e) => {
    e.preventDefault();
    render();
  });
  document.getElementById("hc-reset").addEventListener("click", (e) => {
    e.preventDefault();
    overOnly = false;
    form.elements.start.value = form.elements.end.value = "";
    label(); band();
    form.elements.product.value = "";
    form.elements.product.dispatchEvent(new Event("input", { bubbles: true }));
    form.querySelectorAll("[data-day-combo]").forEach((c) => {
      const first = c.querySelector("[role=option]");
      const input = c.querySelector("input[type=hidden]");
      input.value = first.dataset.value;
      c.querySelector("[data-day-combo-value]").textContent = first.textContent.trim();
      c.querySelectorAll("[role=option]").forEach((o) => o.setAttribute("aria-selected", String(o === first)));
    });
    render();
  });

  // 방문일 기간 — 고객 달력(cc-calendar)이 오늘 뒤 · 다음 달을 막는 건 원래 동작 그대로(방문일은 지난 날짜)
  const grid = form.querySelector("[data-cc-calendar-grid]");

  // 기간 고르기(지난 기간 찾기 · 선택) — 시안 스크립트가 맡는다(끌기 · 띠는 코드의 고객 달력에 없음 · 시안에서 더함)
  //  · 끌기: 시작일에서 누른 채 끌어 놓은 날까지 = 기간
  //  · 두 번 누르기: 시작일 → 종료일(같은 날 두 번 = 그 하루)
  //  · 시작일만 있는 동안 · 끄는 동안은 가리키는 날까지 띠로 미리 칠한다
  //  띠는 끊김 없이 잇는다(시작 칸 = 오른쪽 반 · 끝 칸 = 왼쪽 반)
  const calendar = form.querySelector("[data-cc-date-fields]");
  const S = form.elements.start, E = form.elements.end;
  function label() {
    form.querySelector("[data-cc-range-label]").textContent =
      `${S.value ? dot(S.value) : "시작일 선택"} ~ ${E.value ? dot(E.value) : "종료일 선택"}`;
  }
  function band(hover) {
    const start = S.value, end = E.value || (start ? hover || "" : "");
    const [a, z] = start && end ? [start, end].sort() : [start, start];
    const fixed = !!E.value;
    grid.querySelectorAll("[data-cc-day]").forEach((b) => {
      const d = b.dataset.ccDay;
      b.classList.remove("hc-preview", "hc-band-start", "hc-band-end", "cc-in-range");
      b.setAttribute("aria-pressed", String(!!d && (d === S.value || d === E.value)));
      if (!start || a === z) return;
      if (a < d && d < z) b.classList.add(fixed ? "cc-in-range" : "hc-preview");
      if (d === a) b.classList.add("hc-band-start");
      if (d === z) b.classList.add("hc-band-end");
    });
  }
  const finish = (a, z) => {
    [S.value, E.value] = [a, z].sort();
    label(); band();
    calendar.open = false;
  };
  let drag = null; // { from, wasPending }
  const dayOf = (e) => e.target.closest?.("[data-cc-day]")?.dataset.ccDay;
  grid.style.userSelect = "none";
  grid.addEventListener("mousedown", (e) => {
    const d = dayOf(e);
    if (!d) return;
    e.preventDefault();
    const wasPending = !!S.value && !E.value;
    if (!wasPending) { S.value = d; E.value = ""; label(); }
    drag = { from: d, wasPending };
    band(d);
  });
  grid.addEventListener("mouseover", (e) => band(dayOf(e)));
  grid.addEventListener("mouseleave", () => band());
  document.addEventListener("mouseup", (e) => {
    if (!drag) return;
    const d = grid.contains(e.target) ? dayOf(e) : null;
    const { from, wasPending } = drag;
    drag = null;
    if (!d) return band();
    if (d !== S.value) return finish(S.value, d);       // 끌어서 놓음 · 두 번째 누름
    if (wasPending && d === from) return finish(d, d);  // 같은 날 두 번 = 그 하루
    band();                                             // 첫 누름 — 종료일 기다림
  });
  // day.js 의 날짜 click(고객 달력 고르기)은 막는다 — 위에서 맡음
  grid.addEventListener("click", (e) => {
    const d = dayOf(e);
    if (!d) return;
    e.stopPropagation();
    if (e.detail !== 0) return; // 마우스는 위 mousedown · mouseup 이 맡았다
    // 키보드(Enter · Space) — 두 번 누르기
    if (S.value && !E.value) return finish(S.value, d);
    S.value = d; E.value = ""; label(); band();
  }, true);
  new MutationObserver(() => band()).observe(grid, { childList: true });

  // 팝오버 — 한 번에 하나 · 칸에 붙어 움직인다(코드: 드롭다운은 창에 고정 · 달력은 #cc-list-filters 에서만 바깥 누르면 닫힘 → 시안에서 맞춤)
  //  · 바깥을 누르거나 드롭다운을 열면 달력을 닫는다(드롭다운은 바깥 누르면 day.js 가 닫음 — 달력 열기도 바깥)
  document.addEventListener("click", (e) => {
    if (calendar.open && !calendar.contains(e.target)) calendar.open = false;
  }, true);
  //  · 스크롤하면 열린 드롭다운을 칸 바로 아래로 다시 붙인다 · 칸이 목록 영역 밖으로 나가면 같이 가린다(달력과 같게)
  const scroller = document.getElementById("happycall-list");
  const follow = () => {
    form.querySelectorAll(".day-combo__list:not([hidden])").forEach((pop) => {
      const trigger = form.querySelector(`[aria-controls="${pop.id}"]`);
      const r = trigger.getBoundingClientRect(), box = scroller.getBoundingClientRect();
      pop.style.top = `${r.bottom + 6}px`;
      pop.style.left = `${r.left}px`;
      pop.style.visibility = r.bottom + 6 < box.top || r.bottom > box.bottom ? "hidden" : "";
    });
  };
  scroller.addEventListener("scroll", follow, { passive: true });
  form.addEventListener("click", () => form.querySelectorAll(".day-combo__list").forEach((p) => (p.style.visibility = "")), true);

  // 사이드 「상세」(8판) — 원내 현황 사이드 「상세」(hospital_board_side.html · hospital_board_detail.html · inhouse_card.html) 마크업 · 클래스 그대로.
  //  머리 = 고객 이름 + [닫기] · 소제목(카드 밖) 고객 → 연락 → 직원 메모 → 시술 내역 · 카드 안 = 왼쪽 회색 라벨 · 오른쪽 값(day-res-in-card__kv) · 빈 값 = 「—」(day-hb-none)
  //  원천 칸만(happycall-data.js HC_CUSTOMERS) · 특이사항 · 주민번호 · 여권번호 없음
  const sideTabs = document.querySelector('[data-day-tabs="hc-side"]');
  const sumTab = document.getElementById("hc-side-tab-sum");
  const detPanel = document.getElementById("hc-side-panel-detail");
  const CUST = window.HC_CUSTOMERS || {};
  const DASH = '<span class="day-hb-none">없음</span>'; // 상세 사이드 빈 값 = 「없음」(사용자 12-11)
  const age = (birth) => {
    const [y, m, d] = birth.split("-").map(Number);
    const [ty, tm, td] = window.HC_TODAY.split("-").map(Number);
    return ty - y - (tm < m || (tm === m && td < d) ? 1 : 0);
  };
  const vdate = (iso) => `${dot(iso).slice(2)} (${wd(iso)})`; // 고객 차트 방문기록과 같은 꼴(26.12.05 (토))
  const tel = (p) => (p && p[1] ? `${esc(p[0])} ${esc(p[1])}` : "");
  // 줄 = 라벨 | 값 — 값이 html(배지 등)이면 day-hb-right(원내 현황 「직원」 줄과 같은 꼴)
  const kv = (k, v) => `<span class="day-res-in-card__kv"><span>${k}</span><b>${v || DASH}</b></span>`;
  const kvR = (k, v) => `<span class="day-res-in-card__kv"><span>${k}</span><span class="day-hb-right">${v || DASH}</span></span>`;
  const funnelOf = (r, c) => {
    const f = r.fn || c.funnel || ""; // 방문 유입 없으면 고객 유입 → 에이전시 funnel 이면 에이전시 이름
    const ag = (window.HC_AGENCIES || []).find((x) => x.funnel === f);
    return ag ? `<span class="day-badge day-badge--solid day-badge--gray">에이전시</span>${esc(ag.name)}` : esc(f);
  };
  const detailHtml = (r) => {
    const c = CUST[r.ko] || {};
    const sex = [c.gender, c.birth ? `만 ${age(c.birth)}세` : ""].filter(Boolean).join(" · ");
    const chart = [c.chart ? esc(c.chart) : "", c.isNew == null ? "" : c.isNew ? "초진" : "재진"].filter(Boolean).join(" · ");
    const staff = [c.doctor ? `원장 ${esc(c.doctor)}` : "", c.counselor ? `실장 ${esc(c.counselor)}` : ""].filter(Boolean).join(" · ");
    // 고객 = inhouse_card(filtered=false · room_line=false) 꼴 — 이름 + 국적(__sub) · 영문(__full) · kv 묶음(__kvs)
    const cust = `<div class="day-res-in-card">
      <span class="day-res-in-card__t"><b class="day-res-in-card__name">${esc(r.ko)}${r.nat ? `<span class="day-res-in-card__sub">${esc(r.nat)}</span>` : ""}</b></span>
      ${r.en && r.en !== r.ko ? `<span class="day-res-in-card__full">${esc(r.en)}</span>` : ""}
      <span class="day-res-in-card__kvs">${kv("성별 · 나이", sex)}${kv("차트", chart)}${kvR("유입", funnelOf(r, c))}${kv("담당", staff)}</span>
    </div>`;
    const lang = [c.lang ? esc(c.lang) : "", r.interp ? `통역 ${esc(r.interp)}` : ""].filter(Boolean).join(" · ");
    // 수신 동의 = 줄 둘 · 값은 뱃지(동의 = 파랑 · 미동의 = 빨강) · 값 없으면 「—」
    const ag = (v) => v == null ? "" : v ? '<span class="day-badge day-badge--primary day-badge--solid">동의</span>' : '<span class="day-badge day-badge--red day-badge--solid">미동의</span>';
    const contact = `<div class="day-res-in-card day-hb-sec"><span class="day-hb-kv0">
      ${kv("전화", tel(c.phone))}${kv("보조", tel(c.phone2))}${kv("SNS", c.sns ? `${esc(c.sns[0])} · ${esc(c.sns[1])}` : "")}${kv("이메일", c.email ? esc(c.email) : "")}${kv("언어", lang)}${kv("마케팅 수신", ag(c.mkt))}${kv("정보성 수신", ag(c.info))}
    </span></div>`;
    // 직원 메모 — 고객 차트와 같은 순서(중요 먼저 → 최신) · 줄 = 본문(원내 현황 오더 메모 day-hb-memo) / 작성자 · 시각(day-hb-doc) · 중요 = ★
    const memos = (c.memos || []).slice().sort((x, y) => y[1] - x[1] || y[3].localeCompare(x[3]));
    const memo = `<div class="day-res-in-card day-hb-sec">${memos.length ? memos.map(([body, imp, author, at]) => `<div class="day-hb-proc">
        <p class="day-hb-memo">${imp ? "★ " : ""}${esc(body)}</p>
        <span class="day-hb-doc">${esc(author)} · ${dot(at.slice(0, 10))} ${at.slice(11, 16)}</span>
      </div>`).join("") : '<span class="day-hb-none">직원 메모가 없어요</span>'}</div>`;
    // 시술 내역 — 지난 방문(history) + 이 고객의 해피콜 방문 · 최신 위 · 방문 = day-hb-proc(날짜 줄 + 오른쪽 태그 · 아래 상품 – 옵션)
    const byDate = new Map((c.history || []).map(([d, items]) => [d, items]));
    window.HC_VISITS.filter((v) => v.ko === r.ko).forEach((v) => byDate.set(v.visit, v.items));
    const visits = [...byDate].sort(([x], [y]) => y.localeCompare(x));
    const procs = (items) => items.flatMap(([p, opts]) => opts.map((o) => `${p} – ${o}`))
      .map((t) => `<span class="day-res-in-card__kv"><span class="day-hb-pn" title="${esc(t)}"><b>${esc(t)}</b></span></span>`).join("");
    const visit = `<div class="day-res-in-card day-hb-sec">${visits.length ? visits.map(([d, items]) => `<div class="day-hb-proc">
        <span class="day-res-in-card__kv"><span>${vdate(d)}</span>${d === r.visit ? '<span class="day-hb-right"><em class="day-res-dt__tag is-on">이번 방문</em></span>' : ""}</span>
        ${procs(items)}
      </div>`).join("") : DASH}</div>`;
    return `<section class="day-res-req day-hb-detail" aria-label="고객 상세">
  <h3 class="day-res-req__title day-hb-det-title"><span>방문 상세</span><button type="button" class="ms-btn ms-btn--gray ms-btn--ss" data-hc-det-close>닫기</button></h3>
  <div class="day-res-req__list">
    <p class="day-hb-det-sub">고객</p>${cust}
    <p class="day-hb-det-sub">연락</p>${contact}
    <p class="day-hb-det-sub">직원 메모</p>${memo}
    <p class="day-hb-det-sub">시술 내역</p>${visit}
  </div>
</section>`;
  };
  // 탭 「상세」 — 고객을 누르면 생기고 골라진다(day.js 탭 G2 가 패널을 바꾼다) · 「기간 요약」이나 [닫기] = 사라지고 기간 요약으로
  function openDetail(id) {
    const r = rows[id];
    if (!r || !detPanel) return;
    detPanel.innerHTML = detailHtml(r);
    let tab = document.getElementById("hc-side-tab-detail");
    if (!tab) {
      sideTabs.insertAdjacentHTML("beforeend", '<button type="button" class="day-tab" role="tab" data-day-tab="detail" id="hc-side-tab-detail" aria-controls="hc-side-panel-detail" aria-selected="false" tabindex="-1">상세</button>');
      tab = document.getElementById("hc-side-tab-detail");
    }
    if (tab.getAttribute("aria-selected") !== "true") tab.click();
    detPanel.querySelector(".day-res-req__list").scrollTop = 0;
  }
  const closeDetail = () => {
    document.getElementById("hc-side-tab-detail")?.remove();
    detPanel.innerHTML = "";
    detPanel.hidden = true;
  };
  sideTabs?.addEventListener("day:tab", (e) => { if (e.detail.value === "sum") closeDetail(); });
  detPanel?.addEventListener("click", (e) => { if (e.target.closest("[data-hc-det-close]")) sumTab.click(); });

  render();
})();
