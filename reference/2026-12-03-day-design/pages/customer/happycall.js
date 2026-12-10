/* 고객 관리(해피콜) 시안 — 가짜 데이터로 검색 · 발송 체크가 반응한다(정적 파일용 · 디자인 무관) */
(() => {
  const rows = window.HC_ROWS.map((r, i) => ({ ...r, id: i }));
  const addDays = (iso, n) => {
    const d = new Date(iso + "T00:00:00Z");
    d.setUTCDate(d.getUTCDate() + n);
    return d.toISOString().slice(0, 10);
  };
  rows.forEach((r) => (r.due = addDays(r.visit, window.HC_DAYS)));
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
      <td><a class="cc-list-link" href="chart-visit.html"><span class="day-cust"><span class="day-cust__name">${esc(r.ko)}</span>${r.en ? `<span class="day-cust__local">${esc(r.en)}</span>` : ""}</span></a></td>
      <td><div class="hc-visit"><span class="day-badge day-badge--primary day-badge--solid">해피콜</span></div></td>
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

  const render = () => {
    const start = val("start"), end = val("end") || start;
    const q = val("product").trim().toLowerCase();
    const cs = val("counselor"), sent = val("sent");
    const hit = rows
      // 기간 비어 있음 = 오늘 목록(연락기한이 오늘인 것만 — 못 한 건 쌓이지 않게) · 기간을 넣으면 방문일로 찾는다
      .filter((r) => (start ? start <= r.visit && r.visit <= end : r.due === window.HC_TODAY))
      .filter((r) => !q || r.items.some(([p, o]) => [p, ...o].some((t) => t.toLowerCase().includes(q))))
      .filter((r) => cs === "전체" || r.cs === cs)
      .filter((r) => sent === "전체" || (sent === "발송") === !!r.sent)
      .sort((a, b) => a.visit.localeCompare(b.visit) || a.id - b.id);
    tbody.innerHTML = hit.map(rowHtml).join("");
    wrap.hidden = !hit.length;
    empty.hidden = !!hit.length;
  };

  // 발송 체크 = 로그인 직원 + 지금 시각 · 풀면 지움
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
  });

  form.addEventListener("submit", (e) => {
    e.preventDefault();
    render();
  });
  document.getElementById("hc-reset").addEventListener("click", (e) => {
    e.preventDefault();
    form.elements.start.value = form.elements.end.value = "";
    label(); band();
    form.elements.product.value = "";
    form.elements.product.dispatchEvent(new Event("input", { bubbles: true }));
    form.querySelectorAll("[data-day-combo]").forEach((c) => {
      const first = c.querySelector("[role=option]");
      const input = c.querySelector("input[type=hidden]");
      if (c.contains(form.elements.type)) return;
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

  render();
})();
