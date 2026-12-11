/* 관리 › 해피콜/리마인드 시안 — 가짜 데이터(manage-happycall-data.js)로 목록 · 등록 · 수정 모달이 실제로 동작한다.
 * 저장은 페이지 안 메모리 — 새로고침하면 처음으로. 주소 #empty = 0개 상태.
 * 인라인 스타일을 넣지 않는다(hidden 속성 · 클래스만). 콤보 · 입력 지우기 X 는 day.js 가 한다. */
(function () {
  "use strict";
  var ITEMS = window.HCS_ITEMS;
  var list = location.hash === "#empty" ? [] : window.HCS_LIST.map(copy);

  function copy(h) {
    return { kind: h.kind, name: h.name, desc: h.desc, days: h.days.slice(), items: h.items ? h.items.slice() : null, on: h.on };
  }
  function $(id) { return document.getElementById(id); }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
  var X = '<svg xmlns="http://www.w3.org/2000/svg" width="12" height="12" viewBox="0 0 24 24" class="day-ic" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M18 6L12 12M12 12L6 18M12 12L6 6M12 12L18 18"></path></svg>';
  var EMPTY = '<span class="day-empty-value">—</span>';

  /* ---------- 목록 ---------- */
  // 주기 글자: 이어지는 날짜는 a~b · 나머지는 「 · 」 — 해피콜 「방문 후 1일 · 7일」 / 리마인드 「방문 3일 전」
  function cycleText(h) {
    var d = h.days.slice().sort(function (a, b) { return a - b; });
    var parts = [];
    for (var i = 0; i < d.length; i++) {
      var j = i;
      while (j + 1 < d.length && d[j + 1] === d[j] + 1) j++;
      parts.push(j > i ? d[i] + "~" + d[j] + "일" : d[i] + "일");
      i = j;
    }
    return h.kind === "리마인드" ? "방문 " + parts.join(" · ") + " 전" : "방문 후 " + parts.join(" · ");
  }
  function targetText(h) { return h.items ? "선택한 진료항목 " + h.items.length + "개" : "모든 시술"; }
  function renderList() {
    $("hcs-rows").innerHTML = list.map(function (h, i) {
      return '<tr><td>' + esc(h.kind) + '</td><td class="hcs-name">' + esc(h.name) + '</td><td>' + esc(cycleText(h)) + '</td><td>' + esc(targetText(h)) +
        '</td><td>' + (h.on ? '<span class="day-badge day-badge--primary">사용</span>' : '<span class="day-badge day-badge--gray">미사용</span>') +
        '</td><td class="hcs-act"><button type="button" class="ms-btn ms-btn--gray ms-btn--ss" data-hcs-edit="' + i + '">수정</button></td></tr>';
    }).join("");
  }

  /* ---------- 모달 상태 ---------- */
  var dlg = $("hcs-modal");
  var M = { idx: -1, kind: "해피콜", days: [], picked: new Set(), q: "", field: "all", only: false };

  function setKind(kind) {
    M.kind = kind;
    $("hcs-kind-value").value = kind;
    dlg.querySelector("#hcs-kind").closest("[data-day-combo]").querySelector("[data-day-combo-value]").textContent = kind;
    dlg.querySelectorAll("#hcs-kind [role=option]").forEach(function (o) {
      o.setAttribute("aria-selected", String(o.getAttribute("data-value") === kind));
    });
  }
  function setField(f) { // 검색 옵션 콤보(day.js 콤보 꼴) 되돌리기
    M.field = f;
    var box = dlg.querySelector(".hcs-field");
    $("hcs-field-value").value = f;
    box.querySelectorAll("[role=option]").forEach(function (o) {
      var on = o.getAttribute("data-value") === f;
      o.setAttribute("aria-selected", String(on));
      if (on) box.querySelector("[data-day-combo-value]").textContent = o.textContent;
    });
  }
  function setSwitch(el, on) { el.setAttribute("aria-checked", String(on)); }
  function setView(only) {
    $("hcs-only").querySelectorAll("[data-hcs-view]").forEach(function (b) {
      b.setAttribute("aria-selected", String((b.getAttribute("data-hcs-view") === "picked") === only));
    });
  }
  function target() { var r = dlg.querySelector("input[name=hcs-target]:checked"); return r ? r.value : "all"; }

  /* 주기 — 입력 하나 「방문 후 [n]일 [추가]」(리마인드 「방문 [n]일 전」) + 아래 태그 「n일 ×」(리마인드 「n일 전 ×」) · 숫자 순 · 중복 없음 */
  function renderCycles() {
    var remind = M.kind === "리마인드";
    $("hcs-d1").textContent = remind ? "방문" : "방문 후";
    $("hcs-d2").textContent = remind ? "일 전" : "일";
    $("hcs-tags").innerHTML = M.days.map(function (d) {
      var t = remind ? "방문 " + d + "일 전" : "방문 후 " + d + "일 이후";
      return '<span class="day-badge day-badge--l day-badge--solid day-badge--gray hcs-tag" role="listitem">' + esc(t) +
        '<button type="button" class="day-res-bk__x hcs-x" data-hcs-del-day="' + d + '" aria-label="' + esc(t) + ' 삭제">' + X + '</button></span>';
    }).join("");
  }
  function addDay() {
    var inp = $("hcs-day");
    var v = inp.value === "" ? 0 : +inp.value;
    if (v > 0 && M.days.indexOf(v) < 0) {
      M.days.push(v);
      M.days.sort(function (a, b) { return a - b; });
      renderCycles();
    }
    if (v > 0) { inp.value = ""; inp.classList.remove("ms-input--error"); }
    inp.focus();
  }

  /* 찾기 — [검색 옵션 ▾][검색창] · 전체(기본) = 진료항목명(표기명 · 아래 줄) · 시술 · 기기 · 약물을 한 번에 · 나머지 = 그 칸만(부분 일치 · 대소문자 무시) · 「선택한 것만」 */
  var FIELD = { all: ["name", "sub", "proc", "device", "drug"], item: ["name", "sub"], proc: ["proc"], device: ["device"], drug: ["drug"] };
  var shown = [];
  function visibleItems() {
    var q = M.q.trim().toLowerCase();
    return ITEMS.filter(function (it) {
      if (M.only && !M.picked.has(it.id)) return false;
      if (!q) return true;
      return FIELD[M.field].some(function (f) { return it[f].toLowerCase().indexOf(q) >= 0; });
    });
  }
  function cell(v) { return v ? esc(v) : EMPTY; }
  function renderItems() {
    shown = visibleItems();
    $("hcs-items").innerHTML = shown.map(function (it) {
      return '<tr><td><input type="checkbox" class="ms-checkbox" data-hcs-item="' + it.id + '" aria-label="' + esc(it.name) + '"' + (M.picked.has(it.id) ? " checked" : "") + '></td>' +
        '<td><span class="hcs-item">' + esc(it.name) + '</span><span class="hcs-item-sub">' + esc(it.sub) + '</span></td>' +
        '<td>' + cell(it.proc) + '</td><td>' + cell(it.device) + '</td><td>' + cell(it.drug) + '</td><td>' + cell(it.unit) + '</td></tr>';
    }).join("");
    syncChecks();
  }
  // 개수 = 고른 것 전부 · 머리 전체 체크 = 지금 보이는 행 기준(일부면 indeterminate · 보이는 행 없으면 꺼짐)
  function syncChecks() {
    $("hcs-count").textContent = String(M.picked.size);
    var all = $("hcs-all");
    var on = shown.filter(function (it) { return M.picked.has(it.id); }).length;
    all.disabled = shown.length === 0;
    all.checked = shown.length > 0 && on === shown.length;
    all.indeterminate = on > 0 && on < shown.length;
  }
  function syncTarget() {
    $("hcs-find").hidden = target() !== "pick";
  }

  /* ---------- 열기 · 닫기 ---------- */
  function open(idx) {
    var h = idx >= 0 ? list[idx] : null;
    M.idx = idx;
    M.days = h ? h.days.slice().sort(function (a, b) { return a - b; }) : [];
    M.picked = new Set(h && h.items ? h.items : []);
    M.q = "";
    setField("all");
    M.only = !!(h && h.items); // 수정 = 등록된 것이 먼저 보이게 「선택한 것만」 켠 채
    $("hcs-modal-title").textContent = "해피콜/리마인드 " + (h ? "수정" : "등록");
    $("hcs-name").value = h ? h.name : "";
    $("hcs-name").classList.remove("ms-input--error");
    $("hcs-desc").value = h ? h.desc : "";
    setKind(h ? h.kind : "해피콜");
    setSwitch($("hcs-use"), h ? h.on : true);
    dlg.querySelectorAll("input[name=hcs-target]").forEach(function (r) { r.checked = r.value === (h && h.items ? "pick" : "all"); });
    var q = $("hcs-q");
    q.value = "";
    q.dispatchEvent(new Event("input", { bubbles: true })); // 입력 지우기 X 숨김(day.js)
    setView(M.only);
    $("hcs-day").value = "";
    $("hcs-day").classList.remove("ms-input--error");
    $("hcs-del").hidden = !h;
    renderCycles();
    renderItems();
    syncTarget();
    $("hcs-items").closest(".hcs-items-wrap").scrollTop = 0;
    dlg.showModal();
  }
  function close() { if (dlg.open) dlg.close(); }

  function save() {
    var name = $("hcs-name").value.trim();
    if (!name) {
      $("hcs-name").classList.add("ms-input--error");
      $("hcs-name").focus();
      return;
    }
    var days = M.days.slice();
    if (!days.length) { // 태그 0개 = 저장 안 함 · 입력 칸 빨간 테두리
      $("hcs-day").classList.add("ms-input--error");
      $("hcs-day").focus();
      return;
    }
    var h = {
      kind: M.kind,
      name: name,
      desc: $("hcs-desc").value.trim(),
      days: days,
      items: target() === "pick" ? ITEMS.filter(function (it) { return M.picked.has(it.id); }).map(function (it) { return it.id; }) : null,
      on: $("hcs-use").getAttribute("aria-checked") === "true",
    };
    if (M.idx >= 0) list[M.idx] = h; else list.push(h);
    renderList();
    close();
  }

  /* ---------- 이벤트 ---------- */
  document.addEventListener("click", function (e) {
    var t = e.target instanceof Element ? e.target : null;
    if (!t) return;
    if (t.closest("[data-hcs-add]")) return open(-1);
    var edit = t.closest("[data-hcs-edit]");
    if (edit) return open(+edit.getAttribute("data-hcs-edit"));
    if (!dlg.contains(t)) return;
    if (t.closest("[data-hcs-close]")) return close();
    if (t.closest("#hcs-save")) return save();
    if (t.closest("#hcs-del")) {
      list.splice(M.idx, 1);
      renderList();
      return close();
    }
    if (t.closest("#hcs-add-day")) return addDay();
    var del = t.closest("[data-hcs-del-day]");
    if (del) {
      var d = +del.getAttribute("data-hcs-del-day");
      M.days = M.days.filter(function (v) { return v !== d; });
      renderCycles();
      $("hcs-day").focus();
      return;
    }
    var vb = t.closest("[data-hcs-view]");
    if (vb) { M.only = vb.getAttribute("data-hcs-view") === "picked"; setView(M.only); renderItems(); return; }
    var sw = t.closest(".day-switch");
    if (sw) {
      var on = sw.getAttribute("aria-checked") !== "true";
      setSwitch(sw, on);
      return;
    }
  });

  // 바깥(배경) 누름 = 닫기 — 모달 상자 밖 좌표일 때만
  dlg.addEventListener("click", function (e) {
    if (e.target !== dlg) return;
    var r = dlg.getBoundingClientRect();
    if (e.clientX < r.left || e.clientX > r.right || e.clientY < r.top || e.clientY > r.bottom) close();
  });

  dlg.addEventListener("input", function (e) {
    var t = e.target;
    if (t.id === "hcs-name") t.classList.remove("ms-input--error");
    if (t.id === "hcs-q") { M.q = t.value; renderItems(); }
    if (t.id === "hcs-day") {
      var v = t.value.replace(/\D/g, "").slice(0, 2); // 숫자만
      if (v !== t.value) t.value = v;
    }
  });
  // 주기 입력에서 Enter = [추가]
  dlg.addEventListener("keydown", function (e) {
    if (e.target.id === "hcs-day" && e.key === "Enter") { e.preventDefault(); addDay(); }
  });

  dlg.addEventListener("change", function (e) {
    var t = e.target;
    if (t.id === "hcs-kind-value") { M.kind = t.value; renderCycles(); return; } // day.js 콤보가 hidden input change 를 보낸다
    if (t.id === "hcs-field-value") { M.field = t.value; return renderItems(); }
    if (t.name === "hcs-target") return syncTarget();
    if (t.id === "hcs-all") {
      shown.forEach(function (it) { if (t.checked) M.picked.add(it.id); else M.picked.delete(it.id); });
      dlg.querySelectorAll("[data-hcs-item]").forEach(function (b) { b.checked = t.checked; });
      return syncChecks();
    }
    if (t.hasAttribute("data-hcs-item")) {
      var id = +t.getAttribute("data-hcs-item");
      if (t.checked) M.picked.add(id); else M.picked.delete(id);
      syncChecks(); // 「선택한 것만」 중 푼 행은 다음 거르기까지 그대로 둔다(눌린 자리에서 사라지지 않게)
    }
  });

  window.addEventListener("hashchange", function () {
    list = location.hash === "#empty" ? [] : window.HCS_LIST.map(copy);
    close();
    renderList();
  });

  renderList();
})();
