/* 관리 · 직원 스케줄 — 시안용 정적 동작(가짜 데이터 · 저장 없음).
 * 데이터: manage-schedule-data.js (window.MG_DATA = fake-schedule-2026-12.json 그대로).
 * 장면: <body data-mg-scene="S1..S5"> 또는 주소 #S1..#S5. */
(function () {
  "use strict";
  var D = window.MG_DATA;
  var ROLES = ["doctor", "counselor", "coordinator", "nurse", "skin"];
  var WD = ["월", "화", "수", "목", "금", "토", "일"];
  var FULL = "휴무";
  var KINDS = [{ name: FULL, when: "종일" }].concat(D.holidayKinds);
  var KIND = {};
  KINDS.forEach(function (k) { KIND[k.name] = k; });

  function rosterOf(role) { return D.roster[role]; }
  function key(role, name) { return role + "|" + name; }
  function pad(n) { return (n < 10 ? "0" : "") + n; }
  function iso(y, m, d) { return y + "-" + pad(m) + "-" + pad(d); }
  function dim(y, m) { return new Date(y, m, 0).getDate(); }
  function wdi(y, m, d) { return (new Date(y, m - 1, d).getDay() + 6) % 7; } // 월=0
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
  function isHalf(kind) { return KIND[kind] && KIND[kind].when !== "종일"; }

  /* ---------- 상태 ---------- */
  var S = {
    y: 2027, m: 1,
    off: {},          // "YYYY-MM-DD" -> { "role|name": kind }
    bad: {},          // 미리보기 — "YYYY-MM-DD" -> [{role, text, part}]
    preview: false,
    kind: FULL,
    view: "work",     // "work" 출근 기준 · "off" 휴무 기준 — 같은 데이터(출근 = 전체 − 휴무)
    person: null,     // "role|name"
    sel: null,        // 고른 날짜(휴무 기준에서만)
    q: "",            // 입력칸 글자
    hi: 0,            // 후보 중 고른 것
    added: {},        // 날짜별 넣은 순서(Backspace 로 빼기)
    pick: null,       // 2단계 — 고른 사람 {role, name}
    role: "doctor",   // 고른 칸에서 입력 중인 직군
    khi: 0,           // 하위 메뉴(이유) 중 고른 것
    open: false,      // 사람 목록 안(고른 줄 있음)
    shown: false,     // 목록이 보이나(열림 · 미리보기)
    horiz: false,     // 직전 동작이 ←→ 날짜 이동이었나
    col: null,        // 출근 기준(근무표)에서 고른 날짜
    cell: null        // 고른 칸의 사람 "role|name"
  };

  function dayOff(date) { return S.off[date] || (S.off[date] = {}); }

  /* 12월 — 데이터 그대로: 휴무 = roster − 출근자, 출근자 note 가 휴일종류면 반만 쉼 */
  function loadDecember(target) {
    D.days.forEach(function (day) {
      var o = target[day.date] = {};
      ROLES.forEach(function (role) {
        var work = {};
        day[role].forEach(function (p) {
          work[p.name] = true;
          if (p.note && KIND[p.note]) o[key(role, p.name)] = p.note;
        });
        rosterOf(role).forEach(function (p) {
          if (!work[p.name]) o[key(role, p.name)] = FULL;
        });
      });
    });
  }

  /* 1월 장면용 가짜 휴무(S2 · S3) */
  /* 1월 장면용 휴무 몇 건 — 이름은 데이터 명단에서(가짜 · 실제 어느 쪽이든) */
  function nm(role, i) { return rosterOf(role)[i].name; }
  function loadJanuarySample() {
    var o = dayOff("2027-01-05");
    o[key("doctor", nm("doctor", 0))] = FULL;
    o[key("counselor", nm("counselor", 1))] = FULL;
    o[key("nurse", nm("nurse", 0))] = "오후복반";
    o[key("skin", nm("skin", 1))] = "대휴";
  }

  /* 엑셀 올리기 미리보기 — 12월 + 읽지 못한 2건: 명단 밖 이름 1 · 휴일종류 표 밖 메모 1(데이터에서 찾음) */
  function loadPreview() {
    S.y = 2026; S.m = 12; S.off = {}; loadDecember(S.off);
    S.preview = true; S.bad = {};
    S.bad["2026-12-06"] = [{ role: "doctor", text: (window.MG_DATA && window.MG_DATA._guestName) || "알바원장", part: "name" }];  /* 공지에만 있고 KOS 계정에 없는 이름 */
    D.days.some(function (day) {
      return ROLES.some(function (role) {
        return day[role].some(function (p) {
          if (!p.note || KIND[p.note] || /\d/.test(p.note)) return false;
          (S.bad[day.date] = S.bad[day.date] || []).push({ role: role, text: p.name + "(" + p.note + ")", name: p.name, kindText: p.note, part: "kind" });
          return true;
        });
      });
    });
  }

  /* ---------- 계산 ---------- */
  function workingCount(date, role) {
    var o = S.off[date] || {}, n = 0;
    rosterOf(role).forEach(function (p) {
      var k = o[key(role, p.name)];
      if (!k || isHalf(k)) n++;
    });
    return n;
  }
  function weeks(y, m) {
    var out = [], cur = null, n = dim(y, m);
    for (var d = 1; d <= n; d++) {
      if (!cur || wdi(y, m, d) === 0) { cur = { from: d, to: d }; out.push(cur); }
      cur.to = d;
    }
    return out;
  }
  function personWeeks(role, name) {
    return weeks(S.y, S.m).map(function (w) {
      var n = 0;
      for (var d = w.from; d <= w.to; d++) {
        var k = (S.off[iso(S.y, S.m, d)] || {})[key(role, name)];
        if (!k || isHalf(k)) n++;
      }
      return n;
    });
  }

  /* ---------- 그리기 ---------- */
  function offBadge(role, name, kind) {
    var sel = S.person === key(role, name);
    var cls = "day-badge ";
    if (sel) cls += "day-badge--solid day-badge--primary" + (isHalf(kind) ? " day-badge--outline" : "");
    else if (isHalf(kind)) cls += "day-badge--outline day-badge--primary";
    else cls += "day-badge--solid day-badge--gray";
    var label = kind === FULL ? name : name + "(" + kind + ")";
    return '<span class="' + cls + '" data-mg-off="' + esc(key(role, name)) + '" data-mg-kind="' + esc(kind) + '">' + esc(label) + "</span>";
  }

  function workBadge(role, name, kind) {
    var sel = S.person === key(role, name);
    var half = kind && isHalf(kind);
    var cls = "day-badge " + (sel ? "day-badge--solid day-badge--primary" + (half ? " day-badge--outline" : "")
      : half ? "day-badge--outline day-badge--primary" : "day-badge--solid day-badge--gray");
    var label = half ? name + "(" + kind + ")" : name;
    return '<span class="' + cls + '" data-mg-on="' + esc(key(role, name)) + '">' + esc(label) + "</span>";
  }

  function renderView() {
    document.querySelectorAll("[data-mg-view]").forEach(function (b) {
      b.setAttribute("aria-selected", String(b.getAttribute("data-mg-view") === S.view));
    });
  }

  function renderKinds() {
    var el = document.querySelector("[data-mg-kinds]");
    if (!el) return;
    el.innerHTML = '<span class="mg-kinds__label">휴일종류</span>' + KINDS.map(function (k) {
      return '<button type="button" class="ms-chip" aria-pressed="' + (S.kind === k.name) + '" data-mg-kind-pick="' + esc(k.name) + '">' +
        esc(k.name) + '<span class="mg-chip__when">' + esc(k.when) + "</span></button>";
    }).join("");
  }

  function renderMonth() {
    document.querySelector("[data-mg-month]").textContent = S.y + "년 " + S.m + "월";
  }

  function renderPreview() {
    var el = document.querySelector("[data-mg-preview]");
    if (!S.preview) { el.hidden = true; el.innerHTML = ""; return; }
    el.hidden = false;
    var items = [];
    Object.keys(S.bad).sort().forEach(function (date) {
      S.bad[date].forEach(function (b) {
        var y = +date.slice(0, 4), m = +date.slice(5, 7), d = +date.slice(8, 10);
        items.push('<span class="day-badge day-badge--l day-badge--solid day-badge--red" data-mg-bad="' + b.part + '">' +
          esc(date + " (" + WD[wdi(y, m, d)] + ") " + D.roles[b.role] + " " + b.text) + "</span>");
      });
    });
    el.innerHTML = '<div class="mg-preview__list">' + items.join("") + "</div>" +
      '<div class="mg-preview__foot">' +
      '<button type="button" class="ms-btn day-btn--filled-gray ms-btn--s" data-mg-preview-cancel="">취소</button>' +
      '<button type="button" class="ms-btn ms-btn--primary ms-btn--s" data-mg-preview-apply="">적용</button></div>';
  }

  /* 입력 후보 — 「이름」 또는 「이름 이유」. 이름은 직원 명단(KOS 직원)에서만, 이유는 휴일종류에서만 */
  function candidates(q, only) {
    q = (q || "").replace(/[()]/g, " ").trim();
    var parts = q ? q.split(/\s+/) : [""], nq = parts[0], kq = parts.slice(1).join("");
    var people = [];
    ROLES.forEach(function (role) {
      if (only && role !== only) return;
      rosterOf(role).forEach(function (p) {
        var i = p.name.indexOf(nq);
        if (i >= 0) people.push({ role: role, name: p.name, rank: i });
      });
    });
    people.sort(function (a, b) { return a.rank - b.rank; });
    var out = [];
    people.forEach(function (p) {
      if (!kq) { out.push({ role: p.role, name: p.name, kind: null }); return; }
      KINDS.forEach(function (k) { if (k.name.indexOf(kq) === 0) out.push({ role: p.role, name: p.name, kind: k.name }); });
    });
    return out;
  }

  /* 사람 목록(1단계) — 사람 줄 오른쪽에 이유 하위 메뉴(2단계, S.pick)가 펼쳐진다 */
  function people() { return candidates(S.q, S.role); }
  function stepList() {
    if (S.pick) return KINDS.map(function (k) { return { role: S.pick.role, name: S.pick.name, kind: k.name }; });
    return people();
  }
  function pop(attr) {
    var el = document.querySelector("[" + attr + "]");
    if (!el) {
      el = document.createElement("div");
      el.className = "day-pop mg-suggest"; el.setAttribute("role", "menu"); el.setAttribute(attr, "");
      document.body.appendChild(el);
    }
    return el;
  }
  function opt(attr, i, on, label, status, sub) {
    return '<label class="day-opt" ' + attr + '="' + i + '"><input type="radio" class="day-opt__radio" tabindex="-1"' + (on ? " checked" : "") + ">" +
      '<span class="day-opt__text"><span class="day-opt__name">' + esc(label) + "</span></span>" +
      (status ? '<span class="day-opt__status">' + esc(status) + "</span>" : "") +
      (sub ? '<span class="day-opt__status" aria-hidden="true">›</span>' : "") + "</label>";
  }

  function renderSuggest() {
    var box = pop("data-mg-suggest"), sub = pop("data-mg-sub");
    var input = document.querySelector('[data-mg-in="' + S.role + '"]');
    if (!input) { box.hidden = true; sub.hidden = true; return; }
    /* ① 단계에서도 그 직군 목록을 미리보기로 띄운다(고른 줄 표시 없음) — Enter · 글자로 들어간다 */
    if (!S.shown && !S.open) { box.hidden = true; sub.hidden = true; input.parentElement.classList.remove("ms-input--error"); return; }
    var preview = !S.open;
    var list = people();
    if (S.hi >= list.length) S.hi = Math.max(0, list.length - 1);
    var wrap = input.parentElement;
    wrap.classList.toggle("ms-input--error", !!S.q.trim() && !list.length);
    box.hidden = !list.length;
    var o = S.off[S.sel] || {};
    box.innerHTML = list.map(function (c, i) {
      var label = c.kind ? c.name + "(" + c.kind + ")" : c.name;
      return opt("data-mg-cand", i, !preview && i === S.hi, label, !c.kind && o[key(c.role, c.name)], !c.kind);
    }).join("");
    /* 목록은 입력칸 오른쪽에(칸을 덮지 않게), 넘치면 왼쪽에 */
    var r = wrap.getBoundingClientRect(), cell = wrap.closest(".mg-cell").getBoundingClientRect();
    var w = box.offsetWidth, h = box.offsetHeight;
    var left = cell.right + 4;
    if (left + w > window.innerWidth - 8) left = cell.left - w - 4;
    var top = r.top;
    if (top + h > window.innerHeight - 8) top = Math.max(8, window.innerHeight - 8 - h);
    box.style.left = left + "px"; box.style.top = top + "px";
    /* 하위 메뉴 — 고른 사람 줄의 오른쪽 */
    if (preview || !S.pick || box.hidden) { sub.hidden = true; return; }
    var row = box.querySelector('[data-mg-cand="' + S.hi + '"]');
    var cur = (S.off[S.sel] || {})[key(S.pick.role, S.pick.name)];
    sub.innerHTML = KINDS.map(function (k, i) { return opt("data-mg-kind", i, i === S.khi, k.name, k.name === cur ? "✓" : "", false); }).join("");
    sub.hidden = false;
    var rr = (row || box).getBoundingClientRect(), b = box.getBoundingClientRect();
    var left = b.right + 2;
    if (left + sub.offsetWidth > window.innerWidth - 8) left = b.left - sub.offsetWidth - 2;
    var top = rr.top - 4;
    if (top + sub.offsetHeight > window.innerHeight - 8) top = Math.max(8, window.innerHeight - 8 - sub.offsetHeight);
    sub.style.left = left + "px"; sub.style.top = top + "px";
  }

  /* 출근 기준 = 근무표 — 행 직원(직무별) × 열 날짜. 칸: 출근 블록 · 반만 출근 반쪽 블록 · 휴무 빈칸 */
  /* 출근 기준 = 근무표 — 예약 현황 판 부품 그대로(day-res-sched · day-res-corner · day-res-col-head · day-res-times · day-res-col)
   * 왼쪽 축 = 직원(직무 묶음), 열 = 날짜. 칸: 출근 블록 · 반만 출근 반쪽 블록 · 휴무 빈칸 */
  function renderGrid(el) {
    el.className = "day-res-sched mg-sched";
    var n = dim(S.y, S.m), d;
    el.style.setProperty("--day-res-cols", "repeat(" + n + ", minmax(28px, 1fr)) 84px");
    var html = '<div class="day-res-corner"></div>';
    for (d = 1; d <= n; d++) {
      var w = wdi(S.y, S.m, d), date = iso(S.y, S.m, d);
      html += '<div class="day-res-col-head mg-head' + (w === 5 ? " is-sat" : w === 6 ? " is-sun" : "") + (S.col === date ? " is-col" : "") +
        '" data-mg-col="' + date + '"><span class="day-res-col-head__title">' + d + '</span><span class="day-res-col-head__cap">' + WD[w] + "</span></div>";
    }
    html += '<div class="day-res-col-head mg-head"><span class="day-res-col-head__title">월 근무일</span></div>';
    /* 왼쪽 축 */
    var axis = "";
    ROLES.forEach(function (role) {
      axis += '<span class="day-res-time is-past mg-axis mg-axis--grp"><b>' + esc(D.roles[role]) + "</b> " + rosterOf(role).length + "</span>";
      rosterOf(role).forEach(function (p) { axis += '<span class="day-res-time mg-axis" title="' + esc(p.kosRole || "") + '">' + esc(p.name) + "</span>"; });
    });
    html += '<div class="day-res-times">' + axis + "</div>";
    /* 날짜 열 */
    var sums = {};
    for (d = 1; d <= n; d++) {
      var dt = iso(S.y, S.m, d), o = S.off[dt] || {}, col = "";
      ROLES.forEach(function (role) {
        col += '<div class="mg-row mg-row--grp"></div>';
        rosterOf(role).forEach(function (p) {
          var k = key(role, p.name), kind = o[k], on = !kind || isHalf(kind);
          if (on) sums[k] = (sums[k] || 0) + 1;
          col += '<div class="mg-row' + (S.col === dt && S.cell === k ? " is-cell" : "") + '" data-mg-cell="' + esc(k) + '" data-mg-r="' + role + '" data-mg-w="' + (on ? 1 : 0) + '"' + (kind && on ? ' title="' + esc(kind) + '"' : "") + ">" +
            (on ? '<i class="mg-blk' + (kind ? (KIND[kind].when === "오전" ? " is-am" : " is-pm") : "") + '"></i>' : "") + "</div>";
        });
      });
      html += '<div class="day-res-col mg-col' + (S.col === dt ? " is-col" : "") + '" data-mg-col="' + dt + '">' + col + "</div>";
    }
    /* 월 근무일 열 */
    var sc = "";
    ROLES.forEach(function (role) {
      sc += '<div class="mg-row mg-row--grp"></div>';
      rosterOf(role).forEach(function (p) { sc += '<div class="mg-row mg-sum">' + (sums[key(role, p.name)] || 0) + "</div>"; });
    });
    html += '<div class="day-res-col mg-col">' + sc + "</div>";
    el.innerHTML = html;
  }

  function renderCalendar() {
    var el = document.querySelector("[data-mg-cal]");
    el.parentElement.classList.toggle("is-board", S.view === "work");
    if (S.view === "work") { renderGrid(el); renderSuggest(); return; }
    el.className = "mg-cal"; el.style.removeProperty("--day-res-cols");
    var html = WD.map(function (w) { return '<span class="day-res-cal__wd">' + w + "</span>"; }).join("");
    var first = wdi(S.y, S.m, 1), n = dim(S.y, S.m);
    for (var i = 0; i < first; i++) html += '<div class="mg-cell is-out" aria-hidden="true"></div>';
    for (var d = 1; d <= n; d++) {
      var date = iso(S.y, S.m, d), o = S.off[date] || {};
      var sel = S.view === "off" && S.sel === date;
      html += '<div class="mg-cell' + (sel ? " is-on" : "") + '" data-mg-date="' + date + '">' +
        '<span class="mg-cell__d">' + d + "</span>";
      ROLES.forEach(function (role) {
        var total = rosterOf(role).length, work = workingCount(date, role);
        var chips = "";
        rosterOf(role).forEach(function (p) {
          var k = o[key(role, p.name)];
          if (S.view === "off") { if (k) chips += offBadge(role, p.name, k); }
          else if (!k || isHalf(k)) chips += workBadge(role, p.name, k);
        });
        (S.bad[date] || []).forEach(function (b) {
          if (b.role !== role || S.view !== "off") return;
          chips += b.part === "kind"
            ? '<span class="day-badge day-badge--solid day-badge--red" data-mg-bad="kind"><span>' + esc(b.name) + '(<u>' + esc(b.kindText) + "</u>)</span></span>"
            : '<span class="day-badge day-badge--solid day-badge--red" data-mg-bad="name"><u>' + esc(b.text) + "</u></span>";
        });
        if (S.view === "work") {
          /* 출근 기준 — 직무 머리(이름 · 출근 수) 아래에 출근한 직원 이름 */
          var names = rosterOf(role).filter(function (p) { var k = o[key(role, p.name)]; return !k || isHalf(k); }).map(function (p) {
            var k = o[key(role, p.name)];
            return k ? '<span class="day-badge day-badge--outline day-badge--primary" title="' + esc(k) + '">' + esc(p.name) + "</span>"
              : '<span class="day-badge day-badge--solid day-badge--gray mg-grp__name">' + esc(p.name) + "</span>";
          }).join("");
          html += '<div class="mg-grp" data-mg-role="' + role + '"><div class="mg-grp__head"><span>' + esc(D.roles[role]) + "</span>" +
            '<span class="day-badge day-badge--l day-badge--solid day-badge--primary" data-mg-count="' + work + "/" + total + '">' + work + "</span></div>" +
            '<div class="mg-grp__names">' + names + "</div></div>";
          return;
        }
        html += '<div class="mg-role" data-mg-role="' + role + '">' +
          '<span class="mg-role__name">' + esc(D.roles[role]) + "</span>" +
          (S.view === "work" ? '<span class="mg-role__n" data-mg-count="' + work + "/" + total + '">' + work + "</span>" : "") +
          (sel ? '<span class="ms-input ms-input--m day-input--ss mg-cell__in">' + chips + '<input type="text" autocomplete="off" aria-label="' + esc(D.roles[role]) +
            '" data-mg-in="' + role + '" value="' + (S.role === role ? esc(S.q) : "") + '"></span>'
            : '<span class="mg-role__off">' + chips + "</span>") +
          "</div>";
      });
      html += "</div>";
    }
    var tail = (7 - ((first + n) % 7)) % 7;
    for (var t = 0; t < tail; t++) html += '<div class="mg-cell is-out" aria-hidden="true"></div>';
    el.innerHTML = html;
    renderSuggest();
    var input = el.querySelector('[data-mg-in="' + S.role + '"]');
    if (input) { input.focus(); input.setSelectionRange(input.value.length, input.value.length); }
  }

  /* 아래 — 고른 칸(그 사람 · 그날) 근무 바꾸기: 출근 + 휴무 + 휴일종류. 누르면 바로 바뀐다 */
  function renderCellEdit() {
    if (!S.cell) return "";
    var role = S.cell.split("|")[0], name = S.cell.split("|")[1];
    var now = (S.off[S.col] || {})[S.cell] || "";
    var opts = [{ name: "", label: "출근" }].concat(KINDS.map(function (k) { return { name: k.name, label: k.name }; }));
    return '<section class="mg-side__edit"><h3 class="day-res-req__title">' + esc(name) + '<span class="day-opt__job">' + esc(D.roles[role]) + "</span></h3>" +
      '<div class="mg-side__opts">' + opts.map(function (o) {
        return '<label class="day-opt" data-mg-set="' + esc(o.name) + '"><input type="radio" class="day-opt__radio" name="mg-set"' + (o.name === now ? " checked" : "") + ">" +
          '<span class="day-opt__text"><span class="day-opt__name">' + esc(o.label) + "</span></span>" +
          (o.name && KIND[o.name].when !== "종일" ? '<span class="day-opt__status">' + esc(KIND[o.name].when) + "</span>" : "") + "</label>";
      }).join("") + "</div></section>";
  }

  function renderSide() {
    var el = document.querySelector("[data-mg-side]");
    /* 출근 기준에서 날짜를 고르면 그날 직무별 출근자. 그 밖에는 빈 화면 */
    if (S.view !== "work" || !S.col) { el.innerHTML = ""; return; }
    var y = +S.col.slice(0, 4), m = +S.col.slice(5, 7), dd = +S.col.slice(8, 10), o = S.off[S.col] || {};
    /* 예약 현황 오른쪽 패널처럼: 탭 「출근 현황」 → 아래 날짜 줄(공지 날짜와 같은 모양) */
    el.innerHTML = '<div class="day-res-side__tabs"><div class="day-tabs day-tabs--header" role="tablist"><button type="button" class="day-tab" role="tab" aria-selected="true">출근 현황</button></div></div>' +
      '<div class="mg-side__in"><p class="day-res-notice__date">' + y + "." + pad(m) + "." + pad(dd) + " (" + WD[wdi(y, m, dd)] + ")</p>" +
      ROLES.map(function (role) {
        var names = rosterOf(role).filter(function (p) { var k = o[key(role, p.name)]; return !k || isHalf(k); }).map(function (p) {
          var k = o[key(role, p.name)];
          return k ? '<span class="day-badge day-badge--l day-badge--outline day-badge--primary">' + esc(p.name + "(" + k + ")") + "</span>"
            : '<span class="day-badge day-badge--l day-badge--solid day-badge--primary">' + esc(p.name) + "</span>";
        }).join("");
        return '<section class="mg-side__grp"><h3 class="day-res-req__title">' + esc(D.roles[role]) + "<b>" + workingCount(S.col, role) + "</b></h3>" +
          '<div class="mg-grp__names">' + names + "</div></section>";
      }).join("") + renderCellEdit() + "</div>";
    return;
    var ws = weeks(S.y, S.m);
    var head = '<thead><tr><th></th><th colspan="' + ws.length + '">주별 근무일</th><th class="ms-right">월 근무일</th></tr>' +
      "<tr><th></th>" + ws.map(function (w) {
        return "<th>" + (w.from === w.to ? w.from : w.from + "~" + w.to) + "</th>";
      }).join("") + "<th></th></tr></thead>";
    var body = ROLES.map(function (role) {
      var rows = rosterOf(role).map(function (p) {
        var k = key(role, p.name), pw = personWeeks(role, p.name);
        var sum = pw.reduce(function (a, b) { return a + b; }, 0);
        var sel = S.person === k;
        return '<tr data-mg-person-row="' + esc(k) + '"' + (sel ? ' aria-selected="true"' : "") + ">" +
          '<td><button type="button" class="day-badge day-badge--l' + (sel ? " day-badge--solid day-badge--primary" : "") +
          '" aria-pressed="' + sel + '" data-mg-person="' + esc(k) + '">' + esc(p.name) + "</button></td>" +
          pw.map(function (n) { return '<td data-mg-week="">' + n + "</td>"; }).join("") +
          '<td class="ms-right" data-mg-month-days=""><b>' + sum + "</b></td></tr>";
      }).join("");
      return '<tbody><tr class="mg-side__role"><td colspan="' + (ws.length + 2) + '"><h3 class="day-res-req__title">' +
        esc(D.roles[role]) + "<b>" + rosterOf(role).length + "</b></h3></td></tr>" + rows + "</tbody>";
    }).join("");
    el.innerHTML = '<table class="ms-table mg-side__table">' + head + body + "</table>";
  }

  function render() {
    renderMonth(); renderView(); renderKinds(); renderPreview(); renderCalendar(); renderSide();
  }

  /* ---------- 입력 — 키보드 ---------- */
  function lastAdded(date) {
    var list = S.added[date] || [];
    while (list.length && !(S.off[date] || {})[list[list.length - 1]]) list.pop();
    return list.length ? list[list.length - 1] : null;
  }
  /* Enter · 클릭: 1단계면 사람 → 2단계로, 2단계거나 이유까지 친 경우면 넣기 */
  /* 사람 줄에서 Enter · → · 마우스 = 하위 메뉴 열기, 하위 메뉴에서 Enter · 클릭 = 넣기 */
  function openSub() {
    var c = people()[S.hi];
    if (!c || c.kind) return false;
    S.pick = { role: c.role, name: c.name };
    var cur = (S.off[S.sel] || {})[key(c.role, c.name)];
    S.khi = Math.max(0, KINDS.findIndex(function (k) { return k.name === cur; }));
    renderSuggest(); return true;
  }
  function choose() {
    if (!S.sel) return false;
    if (S.pick) {
      var cur = (S.off[S.sel] || {})[key(S.pick.role, S.pick.name)], kn = KINDS[S.khi].name;
      return commit({ role: S.pick.role, name: S.pick.name, kind: cur === kn ? null : kn });  /* 지금 이유를 다시 고르면 해제 */
    }
    var c = people()[S.hi];
    if (!c) return false;
    if (!c.kind) { openSub(); return false; }
    return commit(c);
  }
  /* 넣으면 「목록 열림 · 직전 ↑↓」 상태로 돌아온다 — 같은 직군 다음 사람을 바로 */
  function commit(c) {
    var k = key(c.role, c.name);
    if (c.kind === null) { delete dayOff(S.sel)[k]; }      /* 이미 쉬는 사람을 Enter = 휴무 해제 */
    else { dayOff(S.sel)[k] = c.kind; (S.added[S.sel] = S.added[S.sel] || []).push(k); }
    S.q = ""; S.hi = 0; S.pick = null; S.khi = 0; S.open = false; S.shown = true; S.horiz = false;
    return true;
  }
  /* 사람 목록 안에서 Enter — 쉬는 사람이면 해제, 아니면 「휴무」. 이름+이유를 쳐서 고른 줄이면 그 이유 */
  function enterPerson() {
    var c = people()[S.hi];
    if (!c || !S.sel) return false;
    if (c.kind) return commit(c);
    var now = (S.off[S.sel] || {})[key(c.role, c.name)];
    return commit({ role: c.role, name: c.name, kind: now ? null : FULL });
  }
  function moveSel(delta) {
    var n = dim(S.y, S.m);
    var d = S.sel ? +S.sel.slice(8, 10) + delta : 1;
    if (d < 1 || d > n) return;
    S.sel = iso(S.y, S.m, d); S.q = ""; S.hi = 0; S.pick = null; S.open = false; S.shown = true; S.horiz = true;
    render();
  }
  /* 직군 줄 위아래 — 칸 끝을 넘으면 위 · 아래 주의 같은 요일 칸으로(엑셀 행처럼) */
  function moveRole(delta) {
    var ri = ROLES.indexOf(S.role) + delta;
    if (ri >= 0 && ri < ROLES.length) { S.role = ROLES[ri]; S.q = ""; S.open = false; S.pick = null; S.shown = true; S.horiz = false; render(); return; }
    var d = +S.sel.slice(8, 10) + (delta > 0 ? 7 : -7);
    if (d < 1 || d > dim(S.y, S.m)) return;
    S.role = delta > 0 ? ROLES[0] : ROLES[ROLES.length - 1];
    moveSel(d - +S.sel.slice(8, 10));
    S.horiz = false;
  }

  /* 마우스를 실제로 움직였을 때만 하위 메뉴를 연다 — 목록을 다시 그릴 때 생기는 가짜 mouseover 로는 열지 않는다 */
  var mx = -1, my = -1;
  document.addEventListener("mousemove", function (e) {
    if (e.clientX === mx && e.clientY === my) return;
    mx = e.clientX; my = e.clientY;
    var row = e.target.closest && e.target.closest("[data-mg-cand]");
    if (!row) return;
    var i = +row.getAttribute("data-mg-cand");
    if (S.pick && S.hi === i) return;
    S.hi = i; S.pick = null; S.open = true; openSub();
  });
  document.addEventListener("mousedown", function (e) {
    if (e.target.closest && e.target.closest("[data-mg-suggest],[data-mg-sub]")) e.preventDefault(); /* 입력칸 포커스 유지 */
  });

  document.addEventListener("focusin", function (e) {
    var r = e.target.getAttribute && e.target.getAttribute("data-mg-in");
    if (r && r !== S.role) { S.role = r; S.q = e.target.value; S.hi = 0; S.pick = null; S.open = false; S.shown = true; S.horiz = false; renderSuggest(); }
  });

  document.addEventListener("input", function (e) {
    if (!e.target.hasAttribute("data-mg-in")) return;
    S.q = e.target.value; S.hi = 0; S.pick = null; S.open = true; S.shown = true; S.horiz = false; renderSuggest(); /* 글자 = 검색 → 사람 목록 안 */
  });

  /* 키 = Enter · Esc · 방향키(+ 글자 = 검색). 상태: 목록 접힘 / 목록 열림(미리보기) / 사람 목록 안 / 이유 메뉴.
   * 「목록 열림」에서 ←→ 만 직전 동작으로 갈린다 — 직전이 ←→(날짜 이동)면 계속 날짜 이동, 아니면 ← 접기 · → 목록 안으로. */
  document.addEventListener("keydown", function (e) {
    if (S.view !== "off" || e.isComposing) return;
    var K = e.key;
    if (!/^(Arrow(Up|Down|Left|Right)|Enter|Escape)$/.test(K)) return;
    e.preventDefault();
    if (!S.sel) { if (/^Arrow/.test(K)) moveSel(0); return; }
    var V = K === "ArrowUp" ? -1 : K === "ArrowDown" ? 1 : 0;
    if (S.pick) {                                             /* 이유 메뉴 */
      if (V) { S.khi = (S.khi + (V > 0 ? 1 : KINDS.length - 1)) % KINDS.length; renderSuggest(); }
      else if (K === "ArrowLeft" || K === "Escape") { S.pick = null; renderSuggest(); }
      else if (K === "Enter") { if (choose()) render(); }
      return;
    }
    if (S.open) {                                             /* 사람 목록 안 */
      var list = people();
      if (V) { if (list.length) { S.hi = (S.hi + (V > 0 ? 1 : list.length - 1)) % list.length; renderSuggest(); } }
      else if (K === "ArrowRight") openSub();
      else if (K === "Enter") { var c = list[S.hi]; if (c && c.kind) { if (commit(c)) render(); } else openSub(); }
      else { S.open = false; S.q = ""; S.horiz = false; render(); }   /* ← · Esc = 목록 나오기(열림 상태로) */
      return;
    }
    if (S.shown) {                                            /* 목록 열림(미리보기) */
      if (V) { moveRole(V); return; }
      if (K === "ArrowLeft" || K === "ArrowRight") {
        if (S.horiz) { moveSel(K === "ArrowLeft" ? -1 : 1); return; }
        if (K === "ArrowLeft") { S.shown = false; renderSuggest(); }
        else { S.open = true; S.hi = 0; renderSuggest(); }
        return;
      }
      if (K === "Enter") { S.open = true; S.hi = 0; renderSuggest(); return; }
      if (K === "Escape") { S.shown = false; renderSuggest(); return; }
    }
    /* 목록 접힘 */
    if (V) { moveRole(V); return; }
    if (K === "ArrowLeft" || K === "ArrowRight") { moveSel(K === "ArrowLeft" ? -1 : 1); return; }
    if (K === "Enter") { S.shown = true; S.horiz = false; renderSuggest(); return; }
    if (K === "Escape") { S.sel = null; S.q = ""; render(); }
  });

  document.addEventListener("click", function (e) {
    var t = e.target.closest("[data-mg-set],[data-mg-col],[data-mg-view],[data-mg-cand],[data-mg-kind],[data-mg-date],[data-mg-step],[data-mg-preview-apply],[data-mg-preview-cancel]");
    if (!t) {
      /* 목록 · 이유 메뉴 · 달력 칸 밖을 누르면 다 닫고 날짜 선택도 푼다(Esc 와 같다) */
      if (S.sel && !e.target.closest("[data-mg-suggest],[data-mg-sub]")) { S.sel = null; S.q = ""; S.pick = null; render(); }
      return;
    }
    if (t.hasAttribute("data-mg-set")) {
      var v = t.getAttribute("data-mg-set");
      if (v) dayOff(S.col)[S.cell] = v; else delete dayOff(S.col)[S.cell];
      render(); return;
    }
    if (t.hasAttribute("data-mg-col")) {
      var cd = t.getAttribute("data-mg-col"), cellEl = e.target.closest("[data-mg-cell]");
      var ck = cellEl ? cellEl.getAttribute("data-mg-cell") : null;
      if (S.col === cd && S.cell === ck) { S.col = null; S.cell = null; } else { S.col = cd; S.cell = ck; }
      render(); return;
    }
    if (t.hasAttribute("data-mg-view")) { S.view = t.getAttribute("data-mg-view"); render(); return; }
    if (t.hasAttribute("data-mg-cand")) { S.hi = +t.getAttribute("data-mg-cand"); S.pick = null; if (choose()) render(); else { var i = document.querySelector('[data-mg-in="' + S.role + '"]'); if (i) i.focus(); } return; }
    if (t.hasAttribute("data-mg-kind")) { S.khi = +t.getAttribute("data-mg-kind"); if (choose()) render(); return; }
    if (t.hasAttribute("data-mg-date")) {
      if (S.view !== "off") return;
      var date = t.getAttribute("data-mg-date");
      var rr = e.target.closest("[data-mg-role]");
      var role = rr ? rr.getAttribute("data-mg-role") : S.role;
      if (S.sel !== date || S.role !== role || !S.shown) {
        S.sel = date; S.role = role; S.q = ""; S.hi = 0; S.pick = null; S.open = false; S.shown = true; S.horiz = false; render(); /* 누르면 목록 열림 */
      }
      return;
    }
    if (t.hasAttribute("data-mg-step")) {
      var step = +t.getAttribute("data-mg-step");
      S.m += step; if (S.m < 1) { S.m = 12; S.y--; } if (S.m > 12) { S.m = 1; S.y++; }
      S.sel = null; S.q = ""; render(); return;
    }
    if (t.hasAttribute("data-mg-preview-apply")) { S.preview = false; S.bad = {}; render(); return; }
    if (t.hasAttribute("data-mg-preview-cancel")) {
      S.preview = false; S.bad = {};
      Object.keys(S.off).forEach(function (d) { if (d.indexOf(S.y + "-" + pad(S.m)) === 0) delete S.off[d]; });
      render(); return;
    }
  });

  window.addEventListener("resize", renderSuggest);
  document.querySelector(".mg-scroll").addEventListener("scroll", renderSuggest);

  /* ---------- 장면 ---------- */
  var hash = (location.hash || "").replace("#", "").split("-");
  var scene = hash[0] || document.body.getAttribute("data-mg-scene") || "S1";
  S.view = (scene === "S2" || scene === "S3" || scene === "S5") ? "off" : "work";
  if (hash[1] === "off" || hash[1] === "work") S.view = hash[1];
  loadDecember(S.off);  /* 12월 = 실제 근무표 — 어느 장면에서 열어도 ◀▶ 로 가면 들어 있다 */
  if (scene === "S2") { loadJanuarySample(); S.sel = "2027-01-05"; S.role = "counselor"; S.hi = 1; S.open = true; S.shown = true; }
  else if (scene === "S3") { loadJanuarySample(); S.sel = "2027-01-12"; S.role = "doctor"; S.hi = 3; S.pick = { role: "doctor", name: nm("doctor", 3) }; S.khi = 4; S.open = true; S.shown = true; }
  else if (scene === "S4") { S.y = 2026; S.m = 12; if (S.view === "work") { S.col = "2026-12-09"; S.cell = key("counselor", (rosterOf("counselor").filter(function (p) { return p.noticeName === "총괄" || p.name === "총괄"; })[0] || rosterOf("counselor")[0]).name); } }
  else if (scene === "S5") { loadPreview(); }
  document.body.setAttribute("data-mg-scene", scene);
  render();

  window.MG = { state: S, weeks: weeks, workingCount: workingCount, personWeeks: personWeeks, roles: ROLES, candidates: candidates };
})();
