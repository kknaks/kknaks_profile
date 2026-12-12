/* 관리 · 직원 스케줄 — 시안(2026-12-11 · 수정 14). 정적 · 가짜 데이터(schedule-data.js).
   보기 = 잔디 하나. 장면 = 주소 #V1(조회) · #R1(등록 · 코디 팀장 기안) · #R2(등록 · 총괄 조정) · #R3(등록 · 충돌 해결) · #C. 기본 = #V1.
   「보는 사람」 셀렉트 = 시안 조작용. 원장 줄 = 총괄 직접 기안. 등록의 새 달 = 빈 칸(확정 때 종일).
   칠하기 · 팝오버 · 충돌 고르기는 바뀐 칸만 고친다(표를 다시 그리지 않음).
   (design-cal-1 · 2026-12-12) 조회 = page-head 탭 「캘린더 | 직무별」(기본 직무별) · 캘린더 = #V1-cal(반차 색 점 — 사용자 12-12 안 B 확정 · design-cal-2).
   (design-cal-2 · 사용자 12-12) 조회 기본 탭 = 캘린더(주소 없이 열면 #V1-cal · #V1 = 직무별) · 캘린더를 열면 오늘(가짜 TODAY) 칸이 보이게 스크롤 + 오늘 표시.
   dev 상태에 맞춤 — 조회 칩 = 「확정」 + 마지막 저장 시각(번호 없음) · 구분 6 · 복지 반차 = 병원이 등록한 유형(뱃지 글자 「오전복반」 · 「오후복반」). */
(function () {
  "use strict";
  var D = window.SC_DATA;
  var ROLES = Object.keys(D.roles);
  var TEAMS = ["counselor", "coordinator", "nurse", "skin"]; /* 팀 제출(버전)이 있는 직무. 원장 = 총괄 기안 */
  var WD = ["월", "화", "수", "목", "금", "토", "일"];
  var TODAY = "2026-12-18"; /* 시안 가짜 오늘(금) — 1월 등록 장면의 제출 시각(12-16 ~ 12-18)과 맞춤 · 실제 앱 = 병원 시간대 오늘 */

  /* 근무 유형 — 근무 설정(C) 값. grp: on = 종일 · am = 오전 반차 계열(오후 근무) · pm = 오후 반차 계열(오전 근무) · off = 쉼
     cat = 구분 6(출근 · 오전 반차 · 오후 반차 · 휴무 · 대체 휴무 · 휴가 — dev 구분 6) · 복지 반차 = 기본이 아닌 병원 등록 유형(구분 = 오전 / 오후 반차)
     badge = 뱃지 글자(물감 · 팝오버 · 상세 칩) — 등록 유형은 문구(예 「오전복반」) */
  var KINDS = [
    { name: "종일", start: "10:00", end: "20:00", work: true, grp: "on", cat: "출근", short: ["종일"] },
    { name: "오전 반차", start: "15:00", end: "20:00", work: true, grp: "am", cat: "오전 반차", short: ["오전", "반차"] },
    { name: "오후 반차", start: "10:00", end: "15:00", work: true, grp: "pm", cat: "오후 반차", short: ["오후", "반차"] },
    { name: "오전 복지 반차", start: "15:00", end: "20:00", work: true, grp: "am", cat: "오전 반차", badge: "오전복반", short: ["오전", "복반"] },
    { name: "오후 복지 반차", start: "10:00", end: "15:00", work: true, grp: "pm", cat: "오후 반차", badge: "오후복반", short: ["오후", "복반"] },
    { name: "휴무", start: "", end: "", work: false, grp: "off", cat: "휴무", short: ["휴무"] },
    { name: "대체 휴무", start: "", end: "", work: false, grp: "off", cat: "대체 휴무", short: ["대휴"] },
    { name: "휴가", start: "", end: "", work: false, grp: "off", cat: "휴가", short: ["휴가"] }
  ];
  var KIND = {};
  KINDS.forEach(function (k) { KIND[k.name] = k; if (!k.badge) k.badge = k.name; });
  var NOTE = { "오전반차": "오전 반차", "오후반차": "오후 반차", "오전복반": "오전 복지 반차", "오후복반": "오후 복지 반차" };

  /* 같이 볼 팀 — 근무 설정 값(schedule-data.js share · 보는 사람마다 고른 팀). 화면 패널 구성은 이 값 하나로 정한다 */
  var SHARE = D.share;

  var VIEWERS = {
    chief: { role: null, title: "총괄실장", name: "강총괄" },
    counselor: { role: "counselor", title: "실장 팀장", name: "조수아" },
    coordinator: { role: "coordinator", title: "코디 팀장", name: "오하린" },
    nurse: { role: "nurse", title: "간호 팀장", name: "송윤슬" },
    skin: { role: "skin", title: "관리 팀장", name: "강봄이" }
  };

  function pad(n) { return (n < 10 ? "0" : "") + n; }
  function iso(y, m, d) { return y + "-" + pad(m) + "-" + pad(d); }
  function dim(y, m) { return new Date(y, m, 0).getDate(); }
  function wdi(y, m, d) { return (new Date(y, m - 1, d).getDay() + 6) % 7; } /* 월 = 0 */
  function key(role, name) { return role + "|" + name; }
  function ck(date, k) { return date + "|" + k; }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
  /* 빈 칸("") = 확정 때 종일 → 출근으로 센다 */
  function works(kind) { return kind === "" || !!(kind && KIND[kind].work); }
  function copy(o) { var r = {}; for (var k in o) r[k] = o[k]; return r; }

  /* ---------- 달 · 칸 표 ---------- */
  function grid(y, m, roster) { return { y: y, m: m, n: dim(y, m), roster: roster, cell: {} }; }
  function get(G, date, k) { var v = G.cell[ck(date, k)]; return v == null ? "" : v; }
  function set(G, date, role, name, kind) { G.cell[ck(date, key(role, name))] = kind; }
  function clone(G) { var g = { y: G.y, m: G.m, n: G.n, roster: G.roster, cell: copy(G.cell) }; if (G.changed) g.changed = G.changed; return g; }
  function rosterCopy() { var r = {}; ROLES.forEach(function (x) { r[x] = D.roster[x].slice(); }); return r; }

  /* 2026년 12월 — 확정된 달(조회 · 빈 칸 없음). 출근자 = days[], 쉬는 사람 = roster − 출근자(휴무) */
  function buildDecember() {
    var roster = rosterCopy();
    D.days.forEach(function (day) {
      ROLES.forEach(function (r) { day[r].forEach(function (p) { if (roster[r].indexOf(p.name) < 0) roster[r].push(p.name); }); });
    });
    var G = grid(2026, 12, roster);
    G.changed = {};
    D.days.forEach(function (day) {
      ROLES.forEach(function (r) {
        var on = {};
        day[r].forEach(function (p) { on[p.name] = NOTE[p.note] || "종일"; });
        /* 명단 밖 출근자(알바원장)는 나온 날 말고 휴무 */
        roster[r].forEach(function (name) { set(G, day.date, r, name, on[name] || "휴무"); });
      });
    });
    [["2026-12-03", "nurse", "송윤슬", "휴가"], ["2026-12-10", "counselor", "조수아", "대체 휴무"],
     ["2026-12-17", "coordinator", "안보람", "휴가"], ["2026-12-22", "doctor", "강태윤", "대체 휴무"]
    ].forEach(function (x) { set(G, x[0], x[1], x[2], x[3]); });
    /* 조회에서 바꾼 칸(표시만) — 출근 수는 그대로인 변경 */
    [["2026-12-11", "counselor", "장채원", "휴가"], ["2026-12-14", "coordinator", "오하린", "오전 반차"],
     ["2026-12-18", "nurse", "최하늘", "대체 휴무"]
    ].forEach(function (x) { G.changed[ck(x[0], key(x[1], x[2]))] = true; set(G, x[0], x[1], x[2], x[3]); });
    return G;
  }

  /* 2027년 1월 — 각 팀 v1 + 총괄 기안(원장). 새 달 = 빈 칸, 쉬는 칸 · 반차 칸만 칠함 */
  function buildJanuaryV1() {
    var G = grid(2027, 1, rosterCopy());
    for (var d = 1; d <= G.n; d++) ROLES.forEach(function (r) { G.roster[r].forEach(function (name) { set(G, iso(2027, 1, d), r, name, ""); }); });
    /* 칠한 칸 = schedule-data.js jan(사람당 쉬는 날 · 반차 — 실제 패턴만큼) */
    Object.keys(D.jan).forEach(function (k) {
      var p = k.split("|"), cells = D.jan[k];
      Object.keys(cells).forEach(function (d) { set(G, iso(2027, 1, +d), p[0], p[1], cells[d]); });
    });
    return G;
  }

  var DEC = buildDecember();
  var JAN_V1 = buildJanuaryV1();
  function applyList(G, role, list) { var g = clone(G); list.forEach(function (x) { set(g, x[0], role, x[1], x[2]); }); return g; }
  /* 총괄 조정 — 초안의 간호 줄에서 총괄이 바꾼 칸("" = 빈 칸으로 되돌림) */
  var CHIEF_ADJ = [["2027-01-11", "박새봄", ""], ["2027-01-27", "이다솜", "휴무"], ["2027-01-12", "송윤슬", "대체 휴무"], ["2027-01-26", "정은솔", "휴가"]];
  /* R1 — 코디 팀장이 v1 뒤에 「휴무」 물감으로 칠한 칸 */
  var COORD_PAINT = [["2027-01-21", "신소율", "휴무"], ["2027-01-22", "신소율", "휴무"], ["2027-01-19", "권가온", "휴무"]];
  /* 간호 v2 = v1 + 바꾼 칸 */
  var NURSE_V2 = [["2027-01-18", "최하늘", "휴무"], ["2027-01-19", "최하늘", "휴무"], ["2027-01-19", "정은솔", "휴무"],
    ["2027-01-25", "김초롱", "오후 반차"], ["2027-01-11", "박새봄", "휴가"], ["2027-01-27", "이다솜", "오전 반차"], ["2027-01-26", "정은솔", "휴가"]];
  var V2 = applyList(JAN_V1, "nurse", NURSE_V2);
  var DRAFT_R2 = applyList(JAN_V1, "nurse", CHIEF_ADJ);

  /* 3방향 병합 — 기준 = 팀 앞 제출본 · 총괄 = 지금 초안 · 팀 = 새 제출본. 빈 칸도 하나의 값 */
  function merge(base, chief, team, role) {
    var out = { cell: copy(chief.cell), auto: {}, conflict: {} };
    for (var d = 1; d <= base.n; d++) {
      var date = iso(base.y, base.m, d);
      base.roster[role].forEach(function (name) {
        var k = key(role, name), b = get(base, date, k), c = get(chief, date, k), t = get(team, date, k);
        if (t === b || c === t) return;
        if (c === b) { out.cell[ck(date, k)] = t; out.auto[ck(date, k)] = true; return; }
        out.conflict[ck(date, k)] = { base: b, chief: c, team: t };
      });
    }
    return out;
  }

  var VERS0 = {
    counselor: [{ v: 1, at: "2026.12.17 11:30" }],
    coordinator: [{ v: 1, at: "2026.12.17 10:12" }],
    nurse: [{ v: 1, at: "2026.12.16 18:05" }],
    skin: [{ v: 1, at: "2026.12.17 15:20" }]
  };

  /* ---------- 상태 ---------- */
  var S;
  function fresh(scene) {
    var st = { scene: scene, tab: "V", viewer: "chief", paint: null, pop: null, sel: null, merged: null, vers: JSON.parse(JSON.stringify(VERS0)), editing: {} };
    /* 조회 — 확정본 = 근무표 하나(버전 없음) · 보기 / 수정 중. decBase = 마지막 저장본(수정 중 빨간 점 기준 · [취소] 때 되돌림)
       savedAt = 마지막 저장 시각(그 달 근무표 행 created_at 최대 — 가짜) · view = 조회 보기 탭(job 직무별 · cal 캘린더) */
    st.dec = clone(DEC); st.decBase = clone(DEC); st.vEdit = false; st.detail = null;
    st.savedAt = "2026.12.05 10:40"; st.view = "cal"; /* 조회 기본 = 캘린더(사용자 12-12) */
    if (scene === "V1" || scene === "V1-edit") st.view = "job";
    st.draft = clone(DRAFT_R2);
    st.subm = {}; st.team = {}; st.dirty = {};
    TEAMS.forEach(function (r) { st.subm[r] = clone(JAN_V1); st.team[r] = clone(JAN_V1); st.dirty[r] = {}; });
    if (scene === "V1") st.detail = "2026-12-09";
    if (scene === "V1-edit") {
      /* 총괄 · 조회 수정 중 — 칠한 칸 몇 개(마지막 확정본과 다름 = 빨간 점) */
      st.vEdit = true; st.paint = "휴가";
      [["2026-12-15", "counselor", "조수아", "휴가"], ["2026-12-16", "counselor", "조수아", "휴가"], ["2026-12-15", "nurse", "송윤슬", "오전 반차"], ["2026-12-19", "coordinator", "오하린", "휴무"]]
        .forEach(function (x) { set(st.dec, x[0], x[1], x[2], x[3]); });
    }
    if (scene === "R1-submitted") { st.tab = "R"; st.viewer = "coordinator"; } /* 코디 팀장 · 제출 완료(잠김) */
    if (scene === "R1") {
      /* 코디 팀장 · 수정 중(v1 뒤 칠한 칸) */
      st.tab = "R"; st.viewer = "coordinator"; st.paint = "휴무"; st.editing.coordinator = true;
      COORD_PAINT.forEach(function (x) { paintCell(st, "coordinator", x[0], key("coordinator", x[1]), x[2]); });
    }
    if (scene === "R2") { st.tab = "R"; st.pop = { date: "2027-01-12", k: key("coordinator", "서예린") }; }
    if (scene === "R3") {
      st.tab = "R";
      st.vers.nurse.push({ v: 2, at: "2026.12.18 09:40" });
      st.subm.nurse = clone(V2); st.team.nurse = clone(V2);
      st.merged = merge(JAN_V1, DRAFT_R2, V2, "nurse");
      st.draft.cell = st.merged.cell;
      st.pop = { date: "2027-01-27", k: key("nurse", "이다솜") };
    }
    if (scene === "R1-pending") {
      /* 실장 팀장 · 같이 볼 팀(코디)이 아직 한 번도 안 낸 상태 */
      st.tab = "R"; st.viewer = "counselor"; st.vers.coordinator = [];
      st.subm.coordinator = clone(JAN_V1);
      for (var c in st.subm.coordinator.cell) if (c.indexOf("|coordinator|") > 0) st.subm.coordinator.cell[c] = "";
    }
    return st;
  }
  function paintCell(st, role, date, k, kind) {
    st.team[role].cell[ck(date, k)] = kind;
    if (kind === get(st.subm[role], date, k)) delete st.dirty[role][ck(date, k)];
    else st.dirty[role][ck(date, k)] = true;
  }
  function V() { return VIEWERS[S.viewer]; }
  function openConflicts() { return S.merged ? Object.keys(S.merged.conflict).filter(function (c) { return !S.merged.conflict[c].picked; }) : []; }
  function autos() { return S.merged ? Object.keys(S.merged.auto) : []; }


  /* ---------- 화면 규칙 — 같이 볼 팀 = [내 팀] + [고른 팀들] ----------
     다른 팀이 있으면 출근 인원 패널 → 내 팀 패널 → 고른 팀 패널(설정 순서). 없으면 내 팀 패널 하나.
     총괄도 같은 부품 · 같은 규칙(내 팀 = 원장). 편집 권한은 사람 기준(팀장 = 자기 팀 · 총괄 = 전부) */
  function ownRole() { return V().role || "doctor"; }
  function view() {
    var v = V(), own = ownRole();
    var roles = [own].concat((SHARE[S.viewer] || []).filter(function (r) { return r !== own; }));
    var panels = roles.map(function (r) {
      var G, edit;
      if (S.tab === "V") { G = S.dec; edit = !v.role && S.vEdit; }
      else if (!v.role) { G = S.draft; edit = true; }
      else { G = r === own ? S.team[r] : S.subm[r]; edit = r === own && teamState(r) !== "submitted"; }
      return { role: r, G: G, edit: edit };
    });
    var M = S.tab === "V" ? S.dec : JAN_V1;
    return { y: M.y, m: M.m, n: M.n, panels: panels, ref: panels.length > 1 };
  }
  function panelOf(vw, role) { for (var i = 0; i < vw.panels.length; i++) if (vw.panels[i].role === role) return vw.panels[i]; return null; }
  function roster(role) { return (S.tab === "V" ? S.dec : JAN_V1).roster[role]; }
  function canEdit(role) { var p = panelOf(view(), role); return !!(p && p.edit); }

  function weeks(n, y, m) {
    var out = [], cur = null;
    for (var d = 1; d <= n; d++) { if (!cur || wdi(y, m, d) === 0) { cur = { from: d, to: d }; out.push(cur); } cur.to = d; }
    return out;
  }
  function attendCount(G, date, role) { return roster(role).filter(function (n) { return works(get(G, date, key(role, n))); }).length; }

  /* 출근 인원 — 인원(총계 · 화면에 나온 팀마다) · 언어(출근자 중 그 언어 통역 가능한 사람 수 · 여러 언어 가능자는 언어마다 센다)
     언어 값 = DAY staff.interpreting_languages(D.interpreting_languages · ja · en · zh · yue — 한국어 없음).
     줄 = 화면에 나온 직원들의 언어를 합친 목록(있는 언어만 · enum 순서) · 줄 글자 = 한 글자 약칭 */
  var LANG_ORDER = ["ja", "en", "zh", "yue"];
  var LANG_SHORT = { ja: "일", en: "영", zh: "중", yue: "광" };
  var LANG_FULL = { ja: "일본어", en: "영어", zh: "중국어", yue: "광동어" }; /* 상세 요약 표 머리 — 이름 전체(사용자 피드백) */
  function langsOf(vw) {
    var has = {};
    vw.panels.forEach(function (p) { roster(p.role).forEach(function (n) { (D.interpreting_languages[key(p.role, n)] || []).forEach(function (l) { has[l] = true; }); }); });
    return LANG_ORDER.filter(function (l) { return has[l]; });
  }
  function refOf(vw, date) {
    var out = { total: 0 }; LANG_ORDER.forEach(function (l) { out[l] = 0; });
    vw.panels.forEach(function (p) {
      var n = 0;
      roster(p.role).forEach(function (name) {
        var k = key(p.role, name);
        if (!works(get(p.G, date, k))) return;
        n++; (D.interpreting_languages[k] || []).forEach(function (l) { if (l in out) out[l]++; });
      });
      out[p.role] = n; out.total += n;
    });
    return out;
  }

  function dateLabel(date) { var y = +date.slice(0, 4), m = +date.slice(5, 7), d = +date.slice(8, 10); return y + "." + pad(m) + "." + pad(d) + " (" + WD[wdi(y, m, d)] + ")"; }
  function dateShort(date) { var y = +date.slice(0, 4), m = +date.slice(5, 7), d = +date.slice(8, 10); return m + "/" + d + " (" + WD[wdi(y, m, d)] + ")"; }
  function dayCls(y, m, d) { var w = wdi(y, m, d); return w === 5 ? " is-sat" : w === 6 ? " is-sun" : ""; }
  function tag(kind) { return kind ? '<span class="day-badge sc-k--' + KIND[kind].grp + '">' + esc(KIND[kind].badge) + "</span>" : '<span class="day-badge sc-k--none"></span>'; }
  function q(sel) { return document.querySelector(sel); }
  function qa(sel) { return Array.prototype.slice.call(document.querySelectorAll(sel)); }
  function cellSel(date, k) { return '.sc-row[data-sc-date="' + date + '"][data-sc-key="' + k + '"]'; }
  function lastVer(role) { var l = S.vers[role]; return l && l.length ? l[l.length - 1] : null; }
  /* 팀장 상태 — 작성 중(한 번도 안 냄) · 제출 완료(잠김) · 수정 중([수정] 뒤) */
  function teamState(role) { return !lastVer(role) ? "draft" : S.editing[role] ? "editing" : "submitted"; }
  function locked() { return S.tab === "R" && !!V().role && teamState(V().role) === "submitted"; }

  /* ---------- 헤더 둘째 줄(흰 · day-page-head) · 회색 위 물감 패널 ---------- */
  var ARROW_L = '<svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 20 20" class="day-ic" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12.5 15L7.5 10L12.5 5"></path></svg>';
  var ARROW_R = '<svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 20 20" class="day-ic" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7.5 15L12.5 10L7.5 5"></path></svg>';

  function renderWho() {
    var v = V();
    q("[data-day-header-staff]").innerHTML = esc(v.name) + '<span class="day-opt__job">' + esc(v.title) + "</span>";
    q("[data-sc-viewer]").value = S.viewer;
    qa("[data-sc-tab]").forEach(function (a) {
      if (a.getAttribute("data-sc-tab") === S.tab) a.setAttribute("aria-current", "page"); else a.removeAttribute("aria-current");
    });
  }

  function renderHead() {
    var el = q("[data-sc-head]"), bar = q("[data-sc-bar]");
    var v = V(), vw = view(), month = vw.y + "년 " + vw.m + "월";
    bar.hidden = S.tab !== "R" && !S.vEdit;
    if (S.tab === "V") {
      /* 조회 — 보기: 탭 「캘린더 | 직무별」 · 확정 + 마지막 저장 시각 · [수정](총괄만) / 수정 중: [취소] [저장]
         탭 = 기준판 정렬 탭(.day-seg — 시술 현황 page-head 「시술대기 순 | 방별 순」과 같은 자리 · 같은 부품) · 수정 중에는 직무별만(칠하기는 잔디) */
      var seg = '<div class="day-seg" role="tablist" aria-label="보기" data-sc-views="">' + [["cal", "캘린더"], ["job", "직무별"]].map(function (x) {
        return '<button type="button" class="day-seg__item" role="tab" data-sc-view="' + x[0] + '" aria-selected="' + (S.view === x[0]) + '">' + x[1] + "</button>";
      }).join("") + "</div>";
      var vr = S.vEdit
        ? '<button type="button" class="ms-btn ms-btn--gray ms-btn--ss" data-sc-vcancel="">취소</button><button type="button" class="ms-btn ms-btn--primary ms-btn--ss" data-sc-vsave="">저장</button>'
        : seg + '<span class="day-badge day-badge--l day-badge--solid day-badge--primary" data-sc-conf="">확정</span><span class="day-opt__status" data-sc-saved="">' + esc(S.savedAt) + "</span>" +
          (v.role ? "" : '<button type="button" class="ms-btn ms-btn--primary ms-btn--ss" data-sc-vedit="">수정</button>');
      el.innerHTML = '<span>스케줄 조회</span><span class="day-divider-v" aria-hidden="true"></span>' +
        '<div class="day-date-nav"><button type="button" class="day-date-nav__arrow" aria-label="' + (vw.m - 1) + '월">' + ARROW_L + "</button>" +
        '<span class="day-res-date">' + month + "</span>" +
        '<button type="button" class="day-date-nav__arrow" aria-label="' + (vw.m % 12 + 1) + '월">' + ARROW_R + "</button></div>" +
        '<div class="day-page-head__right">' + vr + "</div>";
      bar.innerHTML = S.vEdit ? paintPanel(false) : "";
      return;
    }
    var right;
    if (v.role) {
      right = locked()
        ? '<button type="button" class="ms-btn ms-btn--primary ms-btn--ss" data-sc-edit="">수정</button>'
        : '<button type="button" class="ms-btn ms-btn--gray ms-btn--ss" data-sc-save="">임시저장</button>' +
          '<button type="button" class="ms-btn ms-btn--primary ms-btn--ss" data-sc-submit="">확정 제출</button>';
    } else {
      /* 총괄 — [임시저장] [확정]. 충돌이 남으면 [확정]만 꺼짐 */
      right = '<button type="button" class="ms-btn ms-btn--gray ms-btn--ss" data-sc-save="">임시저장</button>' +
        '<button type="button" class="ms-btn ms-btn--primary ms-btn--ss" data-sc-confirm=""' + (openConflicts().length ? " disabled" : "") + ">확정</button>";
    }
    el.innerHTML = '<span>스케줄 등록</span><span class="day-divider-v" aria-hidden="true"></span><span class="day-res-date">' + month + "</span>" +
      '<div class="day-page-head__right">' + right + "</div>";

    var html = "";
    if (!v.role && S.merged) {
      html += '<div class="ms-banner ms-banner--danger sc-banner" data-sc-banner="">' +
        "<span>" + esc(D.roles.nurse) + " v" + lastVer("nurse").v + " 제출</span>" +
        '<span class="day-divider-v" aria-hidden="true"></span><span>자동 반영 <b data-sc-n-auto="">' + autos().length + "</b></span>" +
        '<span class="day-divider-v" aria-hidden="true"></span><span>충돌 <b data-sc-n-conflict="">' + openConflicts().length + "</b></span>" +
        '<button type="button" class="ms-btn ms-btn--gray ms-btn--ss sc-banner__btn" data-sc-go-conflict="">충돌 해결</button></div>';
    }
    html += paintPanel(locked());
    bar.innerHTML = html;
  }
  /* 물감 패널 — 왼쪽 · 흰 판 · 「선택」 + 근무 유형. 고른 물감 = 진하게. 제출 완료(잠김)면 꺼짐(disabled) */
  function paintPanel(off) {
    return '<div class="sc-panel' + (off ? " is-off" : "") + '" role="toolbar" aria-label="선택"' + (off ? ' aria-disabled="true"' : "") + '><span class="sc-panel__label">선택</span>' + KINDS.map(function (k) {
      return '<button type="button" class="day-badge day-badge--l sc-paint sc-k--' + k.grp + '" data-sc-paint="' + esc(k.name) + '" aria-pressed="' + (!off && S.paint === k.name) + '"' + (off ? " disabled" : "") + ">" + esc(k.badge) + "</button>";
    }).join("") + "</div>";
  }

  /* ---------- 패널(카드 한 장 = 머리 · 날짜 머리 · 묶음 머리 · 사람 줄) ---------- */
  function cellHtml(kind) {
    if (!kind) return '<span class="sc-cell sc-cell--none" data-sc-kind=""></span>';
    var k = KIND[kind];
    return '<span class="sc-cell sc-k--' + k.grp + '" title="' + esc(kind) + '" data-sc-kind="' + esc(kind) + '">' +
      k.short.map(function (s) { return "<span>" + esc(s) + "</span>"; }).join("") + "</span>";
  }
  function rowClass(date, k, edit) {
    var c = ck(date, k), out = "sc-row", role = k.split("|")[0];
    if (!edit) out += " is-ro";
    if (S.tab === "V" && S.vEdit && get(S.dec, date, k) !== get(S.decBase, date, k)) out += " is-changed"; /* 조회 수정 중 — 마지막 확정본과 다른 칸 */
    if (S.tab === "R" && V().role && role === V().role && S.dirty[role][c]) out += " is-changed";
    if (S.tab === "R" && !V().role && S.merged) {
      if (S.merged.auto[c]) out += " is-auto";
      if (S.merged.conflict[c] && !S.merged.conflict[c].picked) out += " is-conflict";
    }
    var sel = S.pop;
    if (sel && sel.date === date && sel.k === k) out += " is-cell";
    return out;
  }
  function popHtml(date, k) {
    var p = panelOf(view(), k.split("|")[0]), now = get(p.G, date, k), cf = S.merged && S.merged.conflict[ck(date, k)];
    if (cf && !cf.picked) {
      return '<div class="day-pop day-pop--static day-menu sc-pop" data-sc-pop="conflict">' +
        '<div class="sc-pop__row"><span class="day-opt__name">처음 제출 v1</span>' + tag(cf.base) + "</div>" +
        '<label class="day-opt"><input type="radio" class="day-opt__radio" name="sc-cf" value="chief" checked><span class="day-opt__text"><span class="day-opt__name">총괄 조정</span></span>' + tag(cf.chief) + "</label>" +
        '<label class="day-opt"><input type="radio" class="day-opt__radio" name="sc-cf" value="team"><span class="day-opt__text"><span class="day-opt__name">' + esc(D.roles.nurse) + " v" + lastVer("nurse").v + "</span></span>" + tag(cf.team) + "</label>" +
        '<button type="button" class="ms-btn ms-btn--primary ms-btn--ss sc-pop__apply" data-sc-apply="">적용</button></div>';
    }
    return '<div class="day-pop day-pop--static day-menu sc-pop" data-sc-pop="kind">' + KINDS.map(function (kd) {
      return '<label class="day-opt" data-sc-pick="' + esc(kd.name) + '"><input type="radio" class="day-opt__radio" name="sc-pick"' + (kd.name === now ? " checked" : "") + ">" +
        '<span class="sc-dot sc-k--' + kd.grp + '" aria-hidden="true"></span><span class="day-opt__text"><span class="day-opt__name">' + esc(kd.badge) + "</span></span></label>";
    }).join("") + "</div>";
  }
  function headCells(vw, selDate) {
    var html = '<div class="day-res-corner"></div>';
    for (var d = 1; d <= vw.n; d++) {
      var date = iso(vw.y, vw.m, d);
      html += '<div class="day-res-col-head sc-head' + dayCls(vw.y, vw.m, d) + (date === selDate ? " is-col" : "") + '" data-sc-head-date="' + date + '">' +
        '<span class="day-res-col-head__title">' + d + '</span><span class="day-res-col-head__cap">' + WD[wdi(vw.y, vw.m, d)] + "</span></div>";
    }
    return html;
  }
  /* 패널 머리 상태 칩 — 원장(총괄 직접 · 이름만) · 버전 + 제출 + 시각 · 미제출 · 확정(조회) */
  function chips(role) {
    if (S.tab === "V") return '<span class="day-badge day-badge--l day-badge--solid day-badge--primary" data-sc-state="confirmed">확정</span>'; /* 번호 없음(확정 버전 없음) */
    if (TEAMS.indexOf(role) < 0) return "";
    var lv = lastVer(role);
    /* 수정 중 칩은 본인(그 팀 팀장) 화면에만 — 총괄 · 같이 볼 팀은 마지막 제출본만 본다 */
    var editing = V().role === role && teamState(role) === "editing";
    return lv
      ? '<span class="day-badge day-badge--l day-badge--solid day-badge--primary" data-sc-state="submitted">v' + lv.v + "</span>" +
        '<span class="day-badge day-badge--l day-badge--outline day-badge--primary">제출 완료</span><span class="day-opt__status">' + esc(lv.at) + "</span>" +
        (editing ? '<span class="day-badge day-badge--l day-badge--solid day-badge--yellow" data-sc-state="editing">수정 중</span>' : "")
      : '<span class="day-badge day-badge--l day-badge--outline day-badge--gray" data-sc-state="pending">미제출</span>';
  }
  function panelHtml(vw, p, sel, colDate) {
    var selDate = colDate || (sel ? sel.date : ""), d;
    var html = '<div class="day-res-sched sc-grass sc-n' + vw.n + '">' + headCells(vw, selDate);
    var axis = '<span class="day-res-time is-past sc-axis sc-axis--grp"><b>' + esc(D.roles[p.role]) + "</b> " + roster(p.role).length + "</span>";
    roster(p.role).forEach(function (name) { axis += '<span class="day-res-time sc-axis" data-sc-axis="' + p.role + '">' + esc(name) + "</span>"; });
    html += '<div class="day-res-times">' + axis + "</div>";
    for (d = 1; d <= vw.n; d++) {
      var dt = iso(vw.y, vw.m, d);
      var col = '<div class="sc-row sc-row--grp" data-sc-count="' + p.role + '" data-sc-gdate="' + dt + '">' + attendCount(p.G, dt, p.role) + "</div>";
      roster(p.role).forEach(function (name) {
        var k = key(p.role, name), on = sel && dt === sel.date && sel.k === k;
        col += '<div class="' + rowClass(dt, k, p.edit) + '" data-sc-date="' + dt + '" data-sc-key="' + esc(k) + '">' +
          cellHtml(get(p.G, dt, k)) + (on ? popHtml(dt, k) : "") + "</div>";
      });
      html += '<div class="day-res-col sc-col' + (dt === selDate ? " is-col" : "") + '" data-sc-col-date="' + dt + '">' + col + "</div>";
    }
    return cardHtml(p.role, "", '<h3 class="day-res-req__title">' + esc(D.roles[p.role]) + "</h3>" + chips(p.role), html);
  }
  /* 패널 카드 — 머리(이름 · 칩 · 오른쪽 끝 접기/펴기) + 표. 접으면 머리 한 줄만(보기만 — 출근 인원 숫자는 그대로) */
  var CHEV = '<span class="day-acc__chev"><svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 20 20" class="day-ic" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 7.5L10 12.5L15 7.5"></path></svg></span>';
  function cardHtml(id, cls, head, grid) {
    var folded = !!(S.folded && S.folded[id]);
    return '<div class="sc-card' + cls + (folded ? " is-folded" : "") + '" data-sc-panel="' + id + '"><div class="sc-card__head">' + head +
      '<button type="button" class="day-date-nav__arrow sc-fold" data-sc-fold="' + id + '" aria-expanded="' + !folded + '" aria-controls="sc-body-' + id + '">' + CHEV + "</button></div>" +
      '<div class="sc-scroll" data-sc-scroll="" id="sc-body-' + id + '">' + grid + "</div></div></div>";
  }
  /* 출근 인원 패널 — 인원 · 언어 두 묶음(날짜 열은 팀 패널과 같은 격자) */
  function refRows(vw) {
    return { "인원": [["total", "총계"]].concat(vw.panels.map(function (p) { return [p.role, D.roles[p.role]]; })), "언어": langsOf(vw).map(function (l) { return [l, LANG_SHORT[l]]; }) };
  }
  function refHtml(vw, selDate) {
    var groups = refRows(vw), names = Object.keys(groups), d;
    var html = '<div class="day-res-sched sc-grass sc-n' + vw.n + '">' + headCells(vw, selDate);
    var axis = "";
    names.forEach(function (g) {
      axis += '<span class="day-res-time is-past sc-axis sc-axis--grp"><b>' + g + "</b></span>";
      groups[g].forEach(function (x) { axis += '<span class="day-res-time sc-axis">' + esc(x[1]) + "</span>"; });
    });
    html += '<div class="day-res-times">' + axis + "</div>";
    for (d = 1; d <= vw.n; d++) {
      var date = iso(vw.y, vw.m, d), r = refOf(vw, date), col = "";
      names.forEach(function (g) {
        col += '<div class="sc-row sc-row--grp"></div>';
        groups[g].forEach(function (x) { col += '<div class="sc-row sc-row--stat" data-sc-ref="' + date + "|" + x[0] + '">' + r[x[0]] + "</div>"; });
      });
      html += '<div class="day-res-col sc-col' + (date === selDate ? " is-col" : "") + '" data-sc-col-date="' + date + '">' + col + "</div>";
    }
    return cardHtml("ref", " sc-card--ref", '<h3 class="day-res-req__title">출근 인원</h3>', html);
  }

  /* ---------- 캘린더(조회 보기 · #V1-cal) ----------
     월 달력(월요일 시작 = 오른쪽 출근일 주차와 같은 주) · 요일 머리 토 파랑 · 일 빨강(잔디 날짜 머리 규칙) · 칸 = 날짜 + 직무 묶음(화면 패널 순서 = 원장 · 실장 · 코디 · 간호 · 관리)
     묶음 = 머리(팀 이름 + 출근 수) + 이름 ` | ` 나열(한 줄 3명 · 넘으면 다음 줄) + 직급 아이콘. 출근자 셈 = works()(출근 인원 · 상세와 같은 셈 · 쉼 3종 뺌 · 빈 칸 = 종일 · 반차 포함)
     반차 표시(사용자 12-12 확정 · 안 B) = 반차인 사람 이름 옆 근무 유형 색 점(잔디 칸 글자 토큰) · 호버 = 그 사람 그날 근무 유형 이름(기준판 툴팁 data-tip)
     직급 아이콘 셋(design-cal-2): 원장 계열 = star · 총괄실장 · 팀장 = users · 부팀장 = user-round · 호버 = 직급 글자 */
  /* 직급 아이콘 — 기준판 아이콘 세트(templates/icons.html · 인라인 SVG) 에서 고름 · 색 = 기준판 톤(day-ic--brand) · 이름 = 직무 뱃지 글자(aria-label · 툴팁) */
  var RANK_IC = {
    "대표원장": ["0 0 24 24", 1.5, '<path d="M12 3.5l2.6 5.3 5.9.9-4.25 4.1 1 5.8L12 16.9l-5.25 2.7 1-5.8L3.5 9.7l5.9-.9z"></path>'],
    "총괄원장": ["0 0 24 24", 1.5, '<path d="M12 3.5l2.6 5.3 5.9.9-4.25 4.1 1 5.8L12 16.9l-5.25 2.7 1-5.8L3.5 9.7l5.9-.9z"></path>'],
    "총괄실장": ["0 0 24 24", 2, '<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"></path><circle cx="9" cy="7" r="4"></circle><path d="M22 21v-2a4 4 0 0 0-3-3.87"></path><path d="M16 3.13a4 4 0 0 1 0 7.75"></path>'],
    "팀장": ["0 0 24 24", 2, '<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"></path><circle cx="9" cy="7" r="4"></circle><path d="M22 21v-2a4 4 0 0 0-3-3.87"></path><path d="M16 3.13a4 4 0 0 1 0 7.75"></path>'],
    "부팀장": ["0 0 16 16", 1, '<path d="M8 8.66667C9.84095 8.66667 11.3333 7.17428 11.3333 5.33333C11.3333 3.49238 9.84095 2 8 2C6.15905 2 4.66667 3.49238 4.66667 5.33333C4.66667 7.17428 6.15905 8.66667 8 8.66667ZM8 8.66667C9.41449 8.66667 10.771 9.22857 11.7712 10.2288C12.7714 11.229 13.3333 12.5855 13.3333 14M8 8.66667C6.58551 8.66667 5.22896 9.22857 4.22876 10.2288C3.22857 11.229 2.66667 12.5855 2.66667 14"></path>']
  };
  function rankOf(k) {
    var r = (D.kos_role || {})[k] || "", lead = (D.team_lead || {})[k];
    return r === "OWNER" ? "대표원장" : r === "총괄원장" ? "총괄원장" : r === "총괄실장" ? "총괄실장" : /부팀장$/.test(r) ? "부팀장" : /팀장$/.test(r) ? "팀장" : lead || "";
  }
  function rankIcon(k) {
    var t = rankOf(k), ic = RANK_IC[t];
    if (!ic) return "";
    return '<span class="sc-cal__ic" data-tip="' + t + '" data-sc-rank="' + t + '"><svg xmlns="http://www.w3.org/2000/svg" width="12" height="12" viewBox="' + ic[0] + '" class="day-ic day-ic--brand" fill="none" stroke="currentColor" stroke-width="' + ic[1] +
      '" stroke-linecap="round" stroke-linejoin="round" role="img" aria-label="' + t + '">' + ic[2] + "</svg></span>";
  }
  function calHtml(vw) {
    var head = WD.map(function (w, i) { return '<div class="sc-cal__wd' + (i === 5 ? " is-sat" : i === 6 ? " is-sun" : "") + '">' + w + "</div>"; }).join("");
    var cells = "", lead = wdi(vw.y, vw.m, 1), total = Math.ceil((lead + vw.n) / 7) * 7;
    for (var i = 0; i < total; i++) {
      var d = i - lead + 1;
      if (d < 1 || d > vw.n) { cells += '<div class="sc-cal__day is-out" aria-hidden="true"></div>'; continue; }
      var date = iso(vw.y, vw.m, d), w = wdi(vw.y, vw.m, d);
      cells += '<div class="sc-cal__day' + (date === S.detail ? " is-col" : "") + '" role="button" tabindex="0" data-sc-cal-date="' + date + '" data-sc-col-date="' + date + '" aria-label="' + dateLabel(date) + '">' +
        (date === TODAY
          ? '<span class="sc-cal__date day-res-cal__day is-today is-on" data-sc-today="">' + d + "</span>" /* 오늘 = 기준판 날짜 고르기 「오늘 · 고른 날」 칸(day-res-cal__day is-today is-on) 그대로 */
          : '<span class="sc-cal__date' + (w === 5 ? " is-sat" : w === 6 ? " is-sun" : "") + '">' + d + "</span>") +
        vw.panels.map(function (p) {
          var names = roster(p.role).filter(function (n) { return works(get(p.G, date, key(p.role, n))); });
          if (!names.length) return "";
          var lines = [];
          for (var j = 0; j < names.length; j += 3) lines.push(names.slice(j, j + 3));
          return '<div class="sc-cal__grp" data-sc-cal-role="' + p.role + '"><span class="sc-cal__team">' + esc(D.roles[p.role]) + "<b>" + names.length + "</b></span>" +
            lines.map(function (ln) {
              return '<span class="sc-cal__line">' + ln.map(function (n) {
                var k = key(p.role, n), kind = get(p.G, date, k), g = kind ? KIND[kind].grp : "on";
                var dot = g === "am" || g === "pm" ? '<span class="sc-cal__dot sc-k--' + g + '" data-tip="' + esc(KIND[kind].badge) + '" role="img" aria-label="' + esc(KIND[kind].badge) + '" data-sc-cal-half="' + esc(kind) + '"></span>' : "";
                return '<span class="sc-cal__name" data-sc-cal-name="' + esc(k) + '">' + esc(n) + rankIcon(k) + dot + "</span>";
              }).join('<span class="sc-cal__sep" aria-hidden="true">|</span>') + "</span>";
            }).join("") + "</div>";
        }).join("") + "</div>";
    }
    return '<div class="sc-card sc-cal" data-sc-panel="cal" "><div class="sc-cal__grid">' + head + cells + "</div></div>";
  }

  function renderPanels() {
    var el = q("[data-sc-body]"), vw = view();
    el.classList.toggle("sc-main--cal", S.tab === "V" && S.view === "cal" && !S.vEdit);
    if (S.tab === "V" && S.view === "cal" && !S.vEdit) {
      el.innerHTML = calHtml(vw);
      /* 오늘에 포커스 — 오늘 칸이 본문 안에 다 보이게 스크롤(요일 머리 아래 · 가능하면 가운데). 그 달에 오늘이 없으면 맨 위 */
      var td = el.querySelector('[data-sc-cal-date="' + TODAY + '"]');
      el.scrollTop = 0;
      if (td) {
        var cr = td.getBoundingClientRect(), br = el.getBoundingClientRect(), hd = 32;
        var want = cr.top - br.top - hd - Math.max(0, (br.height - hd - cr.height) / 2);
        if (cr.bottom > br.bottom || cr.top < br.top + hd) el.scrollTop = Math.max(0, want);
      }
      return;
    }
    var sel = S.pop, colDate = sel ? sel.date : S.detail;
    /* 카드 = 손 CSS(.sc-card · 움직임 없음 · 높이 = 내용). 넘치면 본문(.sc-main)만 세로 스크롤 */
    var html = (vw.ref ? refHtml(vw, colDate || "") : "") + vw.panels.map(function (p) { return panelHtml(vw, p, sel, colDate); }).join("");
    el.innerHTML = html;
    var scrolls = qa("[data-sc-body] .sc-scroll");
    if (scrolls.length > 1) {
      /* 좌우 스크롤 같이 — 한 패널을 밀면 나머지도 같은 scrollLeft(패널 수와 무관) */
      var lock = false;
      scrolls.forEach(function (a) {
        a.addEventListener("scroll", function () {
          if (lock) return; lock = true;
          scrolls.forEach(function (b) { if (b !== a && b.scrollLeft !== a.scrollLeft) b.scrollLeft = a.scrollLeft; });
          lock = false;
        });
      });
    }
    var on = el.querySelector(".sc-row.is-cell"), main = el;
    if (S.merged && !S.scrolled) {
      var np = el.querySelector('[data-sc-panel="nurse"]');
      if (np) main.scrollTop = np.offsetTop - 8;
      S.scrolled = true;
    }
    if (on) {
      var r = on.getBoundingClientRect(), b = main.getBoundingClientRect();
      if (r.bottom > b.bottom - 8 || r.top < b.top) main.scrollTop += r.top - b.top - b.height / 2;
      var sc = on.closest(".sc-scroll"), rr = on.getBoundingClientRect(), bb = sc.getBoundingClientRect();
      if (rr.right > bb.right - 8) sc.scrollLeft += rr.right - bb.right + 8;
    }
  }

  /* ---------- 바뀐 칸만 고치기 ---------- */
  function updateCell(date, k) {
    var vw = view(), role = k.split("|")[0], p = panelOf(vw, role), row = q(cellSel(date, k));
    if (!p || !row) return;
    row.className = rowClass(date, k, p.edit);
    var cell = row.querySelector(".sc-cell"), tmp = document.createElement("div");
    tmp.innerHTML = cellHtml(get(p.G, date, k));
    row.replaceChild(tmp.firstChild, cell);
    var gc = q('.sc-row--grp[data-sc-gdate="' + date + '"][data-sc-count="' + role + '"]');
    if (gc) gc.textContent = attendCount(p.G, date, role);
    if (vw.ref) {
      var r = refOf(vw, date);
      qa('[data-sc-ref^="' + date + '|"]').forEach(function (c) { c.textContent = r[c.getAttribute("data-sc-ref").split("|")[1]]; });
    }
    if (S.detail === date) renderSide(); /* 상세가 그 날짜면 오른쪽만 다시 */
    var pr = q('[data-sc-person-row="' + k + '"]');
    if (pr) {
      var ws = weeks(vw.n, vw.y, vw.m), sum = 0, tds = pr.querySelectorAll("[data-sc-week]");
      ws.forEach(function (w, i) {
        var c = 0; for (var d = w.from; d <= w.to; d++) if (works(get(p.G, iso(vw.y, vw.m, d), k))) c++;
        sum += c; tds[i].textContent = c;
      });
      pr.querySelector("[data-sc-month-days] b").textContent = sum;
    }
  }
  function toggleCol(date, on) {
    qa('[data-sc-head-date="' + date + '"], [data-sc-col-date="' + date + '"]').forEach(function (x) { x.classList.toggle("is-col", on); });
  }
  function setSelection(next) {
    var prev = S.pop;
    S.pop = next;
    [prev, next].forEach(function (s) {
      if (!s) return;
      var row = q(cellSel(s.date, s.k)); if (!row) return;
      var old = row.querySelector(".sc-pop"); if (old) row.removeChild(old);
      row.className = rowClass(s.date, s.k, !row.classList.contains("is-ro"));
    });
    if (prev && prev.date !== S.detail) toggleCol(prev.date, false);
    if (next) {
      toggleCol(next.date, true);
      var row = q(cellSel(next.date, next.k)), tmp = document.createElement("div"); tmp.innerHTML = popHtml(next.date, next.k); row.appendChild(tmp.firstChild);
    }
  }

  /* ---------- 근무 설정(work-settings.html) ---------- */
  function renderSettings() {
    var rows = [["chief", "총괄실장", ROLES]].concat(TEAMS.map(function (r) { return [r, D.roles[r], TEAMS.filter(function (x) { return x !== r; })]; }));
    q("[data-sc-settings]").innerHTML = '<h1 class="ms-t-title-sm flex items-center gap-2" tabindex="-1">근무 설정</h1>' +
      '<section class="cc-section mb-3"><h2>근무 유형 <small>' + KINDS.length + "</small></h2>" +
      '<div class="ms-table-wrap"><table class="ms-table cc-list-table sc-kinds" aria-label="근무 유형">' +
      "<thead><tr><th>근무 유형</th><th>시작</th><th>끝</th><th>출근</th><th></th></tr></thead><tbody>" +
      KINDS.map(function (k) {
        return '<tr data-sc-kind-row="' + esc(k.name) + '"><td>' + esc(k.name) + "</td><td>" + k.start + "</td><td>" + k.end + "</td>" +
          "<td>" + (k.work ? '<span class="day-badge day-badge--solid day-badge--primary">출근</span>' : "") + "</td>" +
          '<td><span class="sc-sample">' + cellHtml(k.name) + "</span></td></tr>";
      }).join("") + "</tbody></table></div></section>" +
      '<section class="cc-section mb-3"><h2>같이 볼 팀</h2>' +
      '<div class="ms-table-wrap"><table class="ms-table cc-list-table sc-share" aria-label="같이 볼 팀">' +
      "<thead><tr><th></th><th>같이 볼 팀</th></tr></thead><tbody>" +
      rows.map(function (x) {
        return '<tr data-sc-share-row="' + x[0] + '"><td>' + esc(x[1]) + '</td><td><div class="sc-share__chips">' + x[2].map(function (t) {
          var on = (SHARE[x[0]] || []).indexOf(t) >= 0;
          return '<button type="button" class="day-badge day-badge--l ' + (on ? "day-badge--solid day-badge--primary" : "day-badge--outline day-badge--gray") + '" aria-pressed="' + on + '" data-sc-share="' + x[0] + "|" + t + '">' + esc(D.roles[t]) + "</button>";
        }).join("") + "</div></td></tr>";
      }).join("") + "</tbody></table></div></section>";
  }

  /* ---------- 오른쪽 ---------- */
  /* 오른쪽 탭 — 원내 현황 사이드 꼴(day-res-side__tabs > day-tabs) · 「상세」는 날짜를 고르면 생기고 그 탭이 열린다 */
  function sideTabs(title) {
    return '<div class="day-res-side__tabs"><div class="day-tabs" role="tablist">' +
      '<button type="button" class="day-tab" role="tab" aria-selected="' + !S.detail + '"' + (S.detail ? ' data-sc-detail-close=""' : "") + ">" + esc(title) + "</button>" +
      (S.detail ? '<button type="button" class="day-tab" role="tab" aria-selected="true">상세</button>' : "") + "</div></div>";
  }
  /* 출근일 — 열 머리 = 주차(월요일 시작). 날짜 범위는 기준판 툴팁(data-tip) */
  function sumTable(vw, panels, selKey) {
    var ws = weeks(vw.n, vw.y, vw.m);
    var head = "<thead><tr><th></th>" + ws.map(function (w, i) { return '<th data-tip="' + (w.from === w.to ? w.from : w.from + "~" + w.to) + '">' + (i + 1) + "주차</th>"; }).join("") + '<th class="ms-right">출근일</th></tr></thead>';
    return '<table class="ms-table sc-sum">' + head + panels.map(function (p) {
      return '<tbody><tr class="sc-sum__role"><td colspan="' + (ws.length + 2) + '"><h3 class="day-res-req__title">' + esc(D.roles[p.role]) + "<b>" + roster(p.role).length + "</b></h3></td></tr>" +
        roster(p.role).map(function (name) {
          var k = key(p.role, name), sum = 0;
          var pw = ws.map(function (w) { var c = 0; for (var d = w.from; d <= w.to; d++) if (works(get(p.G, iso(vw.y, vw.m, d), k))) c++; sum += c; return c; });
          return '<tr data-sc-person-row="' + esc(k) + '"' + (k === selKey ? ' class="is-sel"' : "") + "><td>" + esc(name) + "</td>" +
            pw.map(function (n) { return '<td data-sc-week="">' + n + "</td>"; }).join("") + '<td class="ms-right" data-sc-month-days=""><b>' + sum + "</b></td></tr>";
        }).join("") + "</tbody>";
    }).join("") + "</table>";
  }
  /* 상세 — 고른 날짜의 직군별 출근자(원내 현황 오른쪽 「상세」 · 「직원」 꼴 그대로: day-res-req day-hb-detail · day-hb-grp · day-res-in-card day-hb-srow).
     출근(빈 칸 · 종일 · 반차 · 복지 반차)만 · 빈 칸은 종일로(확정 때 종일) · 칩 = 잔디 칸과 같은 색 · 시각 = 근무 설정 시작–끝 */
  /* 직무 뱃지 — KOS 역할 → 뱃지(대표원장 · 총괄원장 · 총괄실장 · 팀장 · 부팀장). 평직원 없음 */
  function jobBadge(k) {
    var t = rankOf(k); /* 캘린더 직급 아이콘과 같은 판정 */
    return t ? '<span class="day-badge day-badge--solid day-badge--gray" data-sc-job="' + t + '">' + t + "</span>" : "";
  }
  /* 상세 맨 위 요약 — 표 두 개(머리 = 직무 · 언어 이름 · 내용 = 숫자 · 가운데 정렬): 총원 | 직군별(화면 패널 팀) · 외국어(출근 인원 패널 언어 줄과 같은 규칙) */
  function detailSum(vw, date) {
    var r = refOf(vw, date);
    function table(cols, label) {
      return '<p class="day-hb-det-sub sc-detail__subtitle">' + label + '</p><table class="ms-table sc-detail__sumtbl" aria-label="' + label + '"><thead><tr>' + cols.map(function (c) { return "<th>" + esc(c[1]) + "</th>"; }).join("") +
        "</tr></thead><tbody><tr>" + cols.map(function (c) { return '<td data-sc-sum="' + c[0] + '">' + r[c[0]] + "</td>"; }).join("") + "</tr></tbody></table>";
    }
    var langs = langsOf(vw);
    return '<div class="day-res-in-card sc-detail__card sc-detail__sum" data-sc-detail-sum="">' +
      table([["total", "총원"]].concat(vw.panels.map(function (p) { return [p.role, D.roles[p.role]]; })), "출근 인원") +
      (langs.length ? table(langs.map(function (l) { return [l, LANG_FULL[l]]; }), "통역 인원") : "") + "</div>";
  }
  function detailHtml(vw, date) {
    return '<section class="day-res-req day-hb-detail" aria-label="상세" data-sc-detail="' + date + '">' +
      '<h3 class="day-res-req__title day-hb-det-title"><span>' + dateLabel(date) + '</span><button type="button" class="ms-btn ms-btn--gray ms-btn--ss" data-sc-detail-close="">닫기</button></h3>' +
      '<div class="day-res-req__list sc-detail">' + detailSum(vw, date) + vw.panels.map(function (p) {
        var rows = roster(p.role).filter(function (n) { return works(get(p.G, date, key(p.role, n))); });
        return '<div class="day-hb-grp" data-sc-detail-role="' + p.role + '"><h3 class="day-res-req__title">' + esc(D.roles[p.role]) + "<b>" + rows.length + "</b></h3>" +
          /* 직군당 카드 하나 · 한 사람 한 줄 — 원내 현황 상세 「직원」 카드 꼴(day-res-in-card · day-hb-kv0 · day-res-in-card__kv · day-hb-left / day-hb-right) */
          '<div class="day-res-in-card sc-detail__card"><span class="day-hb-kv0">' + rows.map(function (n) {
            var kind = get(p.G, date, key(p.role, n)) || "종일", k = KIND[kind];
            return '<span class="day-res-in-card__kv sc-detail__row"><span class="day-hb-left">' + esc(n) + jobBadge(key(p.role, n)) + '</span><span class="day-hb-right">' +
              '<span class="day-badge sc-k--' + k.grp + '" data-sc-detail-kind="' + esc(kind) + '">' + esc(k.badge) + '</span><span class="day-opt__status sc-detail__time">' + k.start + "–" + k.end + "</span></span></span>";
          }).join("") + "</span></div></div>";
      }).join("") + "</div></section>";
  }
  function versionList(role) {
    return '<section class="sc-side__grp" data-sc-versions=""><h3 class="day-res-req__title">제출<b>' + S.vers[role].length + "</b></h3>" +
      '<div class="sc-vers">' + S.vers[role].slice().reverse().map(function (x) {
        return '<div class="sc-ver"><span class="day-badge day-badge--solid day-badge--primary">v' + x.v + '</span><span class="day-opt__status">' + esc(x.at) + "</span></div>";
      }).join("") + "</div></section>";
  }
  function conflictList() {
    var all = Object.keys(S.merged.conflict), left = openConflicts(), lv = lastVer("nurse");
    return '<section class="sc-side__grp" data-sc-conflicts=""><h3 class="day-res-req__title">충돌<b data-sc-n-left="">' + left.length + '</b><span class="day-opt__job">/ ' + all.length + "</span></h3>" +
      '<div class="sc-cfs">' + all.map(function (c) {
        var x = S.merged.conflict[c], p = c.split("|");
        return '<div class="sc-cf" data-sc-cf="' + esc(c) + '"><div class="sc-cf__who"><b>' + esc(p[2]) + '</b><span class="day-opt__status">' + dateShort(p[0]) + "</span></div>" +
          '<div class="sc-cf__vals">' + tag(x.chief) + '<span class="day-opt__status">↔</span>' + tag(x.team) + "</div>" +
          '<div class="day-seg sc-cf__seg"><button type="button" class="day-seg__item" data-sc-cf-pick="chief" aria-selected="' + (x.picked === "chief") + '">총괄</button>' +
          '<button type="button" class="day-seg__item" data-sc-cf-pick="team" aria-selected="' + (x.picked === "team") + '">v' + lv.v + "</button></div></div>";
      }).join("") + "</div>" +
      '<div class="sc-cf__all"><button type="button" class="ms-btn ms-btn--gray ms-btn--ss" data-sc-cf-all="chief">전부 총괄 것</button>' +
      '<button type="button" class="ms-btn ms-btn--gray ms-btn--ss" data-sc-cf-all="team">전부 v' + lv.v + "</button></div></section>";
  }
  function renderSide() {
    var el = q("[data-sc-side]"), vw = view(), v = V(), title = "출근일", inner;
    /* 출근일 표 = 팀장은 자기 팀(잠김이어도) · 총괄은 전부 */
    var own = vw.panels.filter(function (p) { return !v.role || p.role === ownRole(); });
    if (S.tab === "V") inner = sumTable(vw, own, null);
    else if (v.role) inner = sumTable(vw, own, null) + versionList(v.role);
    else if (S.merged) { title = "충돌"; inner = conflictList(); }
    else inner = sumTable(vw, own, null);
    el.setAttribute("aria-label", S.detail ? "상세" : title);
    el.innerHTML = sideTabs(title) + (S.detail ? '<div class="day-tab-panel sc-side__panel" role="tabpanel">' + detailHtml(vw, S.detail) + "</div>" : '<div class="sc-side__in">' + inner + "</div>");
  }
  function updateConflictUi() {
    q("[data-sc-n-conflict]").textContent = openConflicts().length;
    q("[data-sc-confirm]").disabled = openConflicts().length > 0;
    renderSide();
  }

  function render() {
    document.body.setAttribute("data-sc-scene", S.scene || "");
    renderWho(); renderHead(); renderPanels(); renderSide();
  }
  function sceneOf() {
    if (S.tab === "V") return S.viewer === "chief" ? (S.vEdit ? "V1-edit" : S.view === "cal" ? "V1-cal" : "V1") : null;
    if (S.viewer === "coordinator" && lastVer("coordinator")) return teamState("coordinator") === "editing" ? "R1" : "R1-submitted";
    if (S.viewer === "counselor" && !S.vers.coordinator.length) return "R1-pending";
    if (S.viewer === "chief") return S.merged ? "R3" : "R2";
    return null;
  }
  function sync() { S.scene = sceneOf(); history.replaceState(null, "", S.scene ? "#" + S.scene : location.pathname); render(); }
  function load() {
    var h = (location.hash || "").replace("#", "");
    if (h === "C") { location.replace("work-settings.html"); return; } /* 근무 설정은 레일 「설정」 아래 새 화면 */
    if (h === "V1-cal-b") { h = "V1-cal"; history.replaceState(null, "", "#V1-cal"); } /* 안 B 확정(design-cal-2) — 옛 주소는 캘린더로 */
    var sc = ["V1", "V1-cal", "V1-edit", "R1", "R1-submitted", "R1-pending", "R2", "R3"].indexOf(h) >= 0 ? h : "V1-cal"; /* 주소 없음 = 캘린더(사용자 12-12) */
    if (sc !== h) history.replaceState(null, "", "#" + sc);
    S = fresh(sc); render();
  }

  /* ---------- 같은 문서 안 동작 ---------- */
  function openDetail(date) {
    var prev = S.detail; S.detail = date;
    if (prev && prev !== date && !(S.pop && S.pop.date === prev)) toggleCol(prev, false);
    if (date) toggleCol(date, true);
    renderSide();
  }
  function setCell(date, k, kind) {
    var role = k.split("|")[0];
    if (!canEdit(role)) return false;
    if (S.tab === "V") S.dec.cell[ck(date, k)] = kind;
    else if (V().role) paintCell(S, role, date, k, kind); else S.draft.cell[ck(date, k)] = kind;
    updateCell(date, k);
    return true;
  }
  function resolve(c, pick) {
    var x = S.merged.conflict[c]; x.picked = pick;
    S.draft.cell[c] = pick === "chief" ? x.chief : x.team;
    var p = c.split("|"); updateCell(p[0], p[1] + "|" + p[2]);
  }
  function editableRow(el) { return el && !el.classList.contains("is-ro") && canEdit(el.getAttribute("data-sc-key").split("|")[0]); }

  /* 칠하기 규칙 — 빈 칸 → 물감 · 다른 값 → 덮어씀 · 같은 값 → 빈 칸.
     끌어 칠하기 = 처음 누른 칸이 모드를 정함(같은 값이면 같은 값 칸만 비움 · 아니면 지나간 칸 전부 칠함) */
  function valueAt(row) { return row.querySelector(".sc-cell").getAttribute("data-sc-kind"); }
  var drag = null, preview = null;
  function clearPreview() { if (preview) { preview.className = preview.className.replace(/ sc-pv--\w+/g, ""); preview = null; } }
  function showPreview(row) {
    clearPreview();
    if (!S.paint || !editableRow(row)) return;
    var grp = valueAt(row) === S.paint ? "none" : KIND[S.paint].grp;
    row.className += " sc-pv--" + grp; preview = row;
  }
  function stroke(row) {
    var v = valueAt(row), date = row.getAttribute("data-sc-date"), k = row.getAttribute("data-sc-key");
    if (drag.mode === "clear") { if (v === S.paint) setCell(date, k, ""); }
    else if (v !== S.paint) setCell(date, k, S.paint);
  }
  document.addEventListener("mousedown", function (e) {
    var row = e.target.closest(".sc-grass .sc-row[data-sc-key]");
    if (row && S.paint && !e.target.closest(".sc-pop") && editableRow(row)) {
      clearPreview();
      drag = { mode: valueAt(row) === S.paint ? "clear" : "paint" };
      stroke(row); e.preventDefault();
    }
  });
  document.addEventListener("mouseover", function (e) {
    var row = e.target.closest(".sc-grass .sc-row[data-sc-key]");
    if (drag) { if (row && editableRow(row)) stroke(row); return; }
    if (row) showPreview(row); else clearPreview();
  });
  document.addEventListener("mouseup", function () { drag = null; });

  document.addEventListener("click", function (e) {
    var t;
    if ((t = e.target.closest("[data-sc-tab]"))) {
      e.preventDefault(); S.tab = t.getAttribute("data-sc-tab"); S.pop = null; S.paint = S.tab === "R" && S.viewer === "coordinator" ? S.paint : null;
      S.detail = null; S.vEdit = false; S.dec = clone(S.decBase); S.view = "cal"; /* 조회로 오면 기본 = 캘린더 */
      sync(); return;
    }
    if ((t = e.target.closest("[data-sc-fold]"))) {
      /* 접기 / 펴기 — 그 카드 class 만 바꾼다(다시 그리지 않음 · 다른 패널 스크롤 · 열 그대로) */
      var fid = t.getAttribute("data-sc-fold"), open = t.getAttribute("aria-expanded") !== "true";
      S.folded = S.folded || {}; S.folded[fid] = !open;
      t.setAttribute("aria-expanded", String(open));
      t.closest(".sc-card").classList.toggle("is-folded", !open);
      if (open) { var sc0 = qa("[data-sc-body] .sc-scroll").filter(function (x) { return x !== t.closest(".sc-card").querySelector(".sc-scroll"); })[0]; if (sc0) t.closest(".sc-card").querySelector(".sc-scroll").scrollLeft = sc0.scrollLeft; }
      return;
    }
    if ((t = e.target.closest("[data-sc-save]"))) return; /* 임시저장 — 저장만(버전 · 화면 변화 없음) */
    if ((t = e.target.closest("[data-sc-paint]"))) {
      if (t.disabled) return;
      var pk = t.getAttribute("data-sc-paint"); S.paint = S.paint === pk ? null : pk;
      qa("[data-sc-paint]").forEach(function (b) { b.setAttribute("aria-pressed", String(b.getAttribute("data-sc-paint") === S.paint)); });
      if (S.paint && S.pop) setSelection(null);
      return;
    }
    if ((t = e.target.closest("[data-sc-pick]")) && S.pop) { var at = S.pop; setSelection(null); setCell(at.date, at.k, t.getAttribute("data-sc-pick")); return; }
    if ((t = e.target.closest("[data-sc-apply]")) && S.pop) {
      var r = q('[name="sc-cf"]:checked'), at2 = S.pop;
      setSelection(null); resolve(ck(at2.date, at2.k), r ? r.value : "chief"); updateConflictUi(); return;
    }
    if ((t = e.target.closest("[data-sc-cf-pick]"))) { resolve(t.closest("[data-sc-cf]").getAttribute("data-sc-cf"), t.getAttribute("data-sc-cf-pick")); if (S.pop) setSelection(null); updateConflictUi(); return; }
    if ((t = e.target.closest("[data-sc-cf-all]"))) { var pa = t.getAttribute("data-sc-cf-all"); Object.keys(S.merged.conflict).forEach(function (c) { resolve(c, pa); }); if (S.pop) setSelection(null); updateConflictUi(); return; }
    if ((t = e.target.closest("[data-sc-go-conflict]"))) {
      var first = openConflicts()[0]; if (first) { var qq = first.split("|"); setSelection({ date: qq[0], k: qq[1] + "|" + qq[2] }); }
      return;
    }
    if ((t = e.target.closest("[data-sc-view]"))) {
      /* 조회 보기 탭 — 캘린더 | 직무별(상세 날짜 그대로) */
      var nv = t.getAttribute("data-sc-view"); if (nv === S.view) return;
      S.view = nv; sync(); return;
    }
    if ((t = e.target.closest("[data-sc-cal-date]"))) { openDetail(t.getAttribute("data-sc-cal-date")); return; }
    if ((t = e.target.closest("[data-sc-detail-close]"))) { openDetail(null); return; }
    if ((t = e.target.closest("[data-sc-head-date]"))) { openDetail(t.getAttribute("data-sc-head-date")); return; }
    if ((t = e.target.closest("[data-sc-vedit]"))) { S.vEdit = true; S.paint = null; S.view = "job"; sync(); return; } /* 수정 = 잔디(직무별)에서 */
    if ((t = e.target.closest("[data-sc-vcancel]"))) { S.dec = clone(S.decBase); S.vEdit = false; S.paint = null; S.pop = null; sync(); return; }
    if ((t = e.target.closest("[data-sc-vsave]"))) {
      /* [저장] → 근무표에 바꾼 칸만 · 마지막 저장 시각 갱신 · 보기(버전 없음) */
      S.savedAt = "2026.12.18 15:30"; S.decBase = clone(S.dec); S.vEdit = false; S.paint = null; S.pop = null; sync(); return;
    }
    if ((t = e.target.closest("[data-sc-submit]"))) {
      /* [확정 제출] → 버전 +1 · 제출 완료(잠김) */
      var role = V().role, l = S.vers[role]; l.push({ v: (l.length ? l[l.length - 1].v : 0) + 1, at: "2026.12.18 09:40" });
      S.subm[role] = clone(S.team[role]); S.dirty[role] = {}; S.editing[role] = false; S.paint = null;
      sync(); return;
    }
    if ((t = e.target.closest("[data-sc-edit]"))) {
      /* [수정] → 수정 중(마지막 제출본에서 이어 칠함) */
      S.editing[V().role] = true; sync(); return;
    }
    if (e.target.closest(".sc-pop")) return;
    var cell = e.target.closest(".sc-grass .sc-row[data-sc-key]");
    if (!cell) return;
    var at3 = { date: cell.getAttribute("data-sc-date"), k: cell.getAttribute("data-sc-key") };
    var editing = S.tab === "R" || S.vEdit;
    /* 조회 보기 · 잠김 · 읽기만 칸 = 그 날짜 상세 */
    if (!editing || !editableRow(cell)) { openDetail(at3.date); return; }
    if (S.paint) return; /* 물감 든 칸 클릭 = 칠하기(mousedown) */
    /* 물감 안 든 칸 클릭 = 상세(그 날짜) · 총괄이면 팝오버도 */
    openDetail(at3.date);
    if (!V().role) setSelection(S.pop && S.pop.date === at3.date && S.pop.k === at3.k ? null : at3);
  });
  /* 툴팁 — 기준판 G3 툴팁(day.js [data-tip] → .day-tip 하나 · 아래 가운데 · 화면 안으로 · 다음 프레임에 is-on) 과 같은 동작.
     이 시안 html 은 <html data-day-mounted> 로 저장돼 dev day.js 가 처음에 return 해서 기준판 툴팁이 켜지지 않는다 → 같은 부품(.day-tip)을 여기서 띄운다.
     위치 left · top 은 day.js 와 같이 JS 로 넣는다(HTML style= 아님). 실제 앱은 day.js 가 그대로 띄운다(data-tip 만 있으면 됨) */
  var tipBox = null, tipAt = null;
  function hideScTip() { if (tipBox) tipBox.classList.remove("is-on"); if (tipAt) tipAt.removeAttribute("aria-describedby"); tipAt = null; }
  function showScTip(owner) {
    var text = owner.getAttribute("data-tip"); if (!text) return;
    if (!tipBox) { tipBox = document.createElement("div"); tipBox.className = "day-tip"; tipBox.setAttribute("role", "tooltip"); tipBox.id = "day-tip"; document.body.appendChild(tipBox); }
    hideScTip(); tipAt = owner;
    tipBox.textContent = text;
    var r = owner.getBoundingClientRect(), w = tipBox.offsetWidth;
    tipBox.style.left = Math.min(Math.max(8, r.left + r.width / 2 - w / 2), window.innerWidth - w - 8) + "px";
    tipBox.style.top = (r.bottom + 10) + "px";
    owner.setAttribute("aria-describedby", "day-tip");
    requestAnimationFrame(function () { if (tipAt === owner) tipBox.classList.add("is-on"); });
  }
  {
    document.addEventListener("pointerover", function (e) {
      var owner = e.target.closest && e.target.closest("[data-tip]");
      if (owner && owner !== tipAt) showScTip(owner); else if (!owner && tipAt) hideScTip();
    });
    document.addEventListener("scroll", hideScTip, true);
  }
  document.addEventListener("keydown", function (e) {
    var t = e.target.closest && e.target.closest("[data-sc-cal-date]");
    if (t && (e.key === "Enter" || e.key === " ")) { e.preventDefault(); openDetail(t.getAttribute("data-sc-cal-date")); }
  });
  document.addEventListener("change", function (e) {
    if (!e.target.matches("[data-sc-viewer]")) return;
    S.viewer = e.target.value; S.pop = null; S.paint = null;
    if (S.tab === "V") { S.vEdit = false; S.dec = clone(S.decBase); }
    sync();
  });

  if (q("[data-sc-settings]")) { renderSettings(); return; }
  window.addEventListener("hashchange", load);
  load();
})();
