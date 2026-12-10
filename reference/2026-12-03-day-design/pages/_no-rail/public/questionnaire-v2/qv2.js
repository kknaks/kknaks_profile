// 문진 /q 시안 v3 — 장면 그리기(정적 · 서버 없음 · 네트워크 0).
// 글자 = qv2-text.js(questionnaire_text.py 그대로 + email) · 양식 · 약관 = qv2-form.js(KOS DEMO 양식 2026-12-09).
// 질문 · 선택지 · 약관 글자 = KOS 양식 그대로. DAY 가 정하는 것 = 쪽 나눔 · 순서 · 강제(필수)뿐(F13).
// 동작 규칙 = 지금 코드(day.js startQuestionnaire): 단일 = 라디오 · 「없음」 배타 · 보충 글 · 필수 약관 · 휴대폰 있으면 국가번호 필수.
// v4: 메신저 = 맨 위 고르기 하나 + 줄 [이름 상자][아이디][×](F21 정정 · F28 · F22) · 보충 글 = [☑ 선택지] 상자 밖 오른쪽 ms-input(F25) ·
//     선택지 2개 질문 2열(F23 · F26) · 사용 가능한 언어 3열(F27) · 질문 패널(카드) 없음(F24).
// v3: 쪽 5(F17) · 선택지 1열(F16 · F18) · 메신저 = 고르기 + 줄(F15) ·
//     건강 8 · 사용 가능한 언어 필수(F19 · F20) · 달력 · 나라 이름 = 브라우저 Intl(v2-3).
// 가져온 부품(CENTURION_DAY dev 4a507d0c): 생년월일 달력(day.js resCalRender · resCalPickView · resBirthYmd) ·
// 고르기(reservations_book.html pick = day-combo) · 휴대폰 자동 「-」(day.js phoneFormat · phoneApply).
(function () {
  "use strict";
  const C = window.QV2_TEXT;
  const F = window.QV2_FORM;
  const root = document.querySelector("[data-qv2]");
  const params = new URLSearchParams(location.search);
  const SHOT = params.get("shot") === "1";

  const NONE = "없음";
  const T_EMAIL = "이메일";
  const T_MESSENGER = "사용 중인 메신저 (복수 선택 가능)";
  const T_VISIT = "방문 유형";
  const T_WANT = "원하시는 시술 (복수 선택 가능)";
  const T_BUDGET = "대략적인 시술 예산";
  const T_HISTORY = "과거 시술력 (복수 선택 가능)";
  const T_LANGS = "사용 가능한 언어";
  // 국가번호 목록 = 서버 DIALS(reservation_detail.py) 그대로 + 나라 코드(외국어 화면 = Intl.DisplayNames)
  const DIALS = [
    ["82", "+82 대한민국", "KR"], ["886", "+886 대만", "TW"], ["81", "+81 일본", "JP"], ["86", "+86 중국", "CN"],
    ["852", "+852 홍콩", "HK"], ["1", "+1 미국", "US"], ["61", "+61 호주", "AU"], ["1", "+1 캐나다", "CA"],
    ["54", "+54 아르헨티나", "AR"], ["57", "+57 콜롬비아", "CO"],
  ];
  const DIAL_LEN = { 82: 11, 886: 10, 81: 11, 86: 11, 852: 8, 1: 10, 61: 10 };
  // 가짜 이름(사람 값 아님)
  const NAMES = { ko: "김하늘", "zh-Hans": "王小雨" };
  const TOTAL = 4; // 1 기본 정보 · 2 시술 정보(+ 언어 · 통역) · 3 건강 정보[제출] · 4 끝(동의 = 시작 화면)

  // ── 양식 → DAY 쪽 ──
  const qs = [];
  F.pages.forEach((p, pi) =>
    p.questions.forEach((q) => {
      const answers = q.answers.map((a) => ({ ...a, id: String(a.answerId), isInput: a.inputType === "INPUT_BOX" }));
      qs.push({
        id: String(q.questionId),
        title: q.title,
        translsMap: q.translsMap,
        kosPage: pi,
        answers,
        single: answers.length > 0 && answers.every((a) => a.inputType.endsWith("SELECT_BOX")),
        input: answers.length === 1 && answers[0].isInput,
      });
    }),
  );
  const byTitle = (title) => qs.find((q) => q.title === title);
  // DAY 쪽 = 제목으로 묶음 · 표에 없는 질문 = KOS 쪽 번호로(F17: 시술 정보 = 원하시는 시술 + 예산)
  const PLACE = { [T_MESSENGER]: "basic", [T_VISIT]: "basic", [T_HISTORY]: "p3" }; // 과거 시술력 = 건강 쪽(확정 구성)
  const FALLBACK = ["basic", "p2", "p3", "p2"]; // KOS 「추가 정보」(언어 · 통역) = 시술 정보 쪽으로(사용자 12-09)
  const placeOf = (q) => PLACE[q.title] || FALLBACK[q.kosPage] || "p4";
  const shown = qs.filter((q) => q.title !== T_EMAIL); // KOS 「이메일」 질문은 화면에서 뺀다(F5)
  const onPage = (k) => shown.filter((q) => placeOf(q) === k);
  // DAY 가 강제하는 필수(F19 건강 8 · F20 사용 가능한 언어)
  const isReq = (q) => placeOf(q) === "p3" || q.title === T_LANGS;
  const kosPage = (i) => F.pages[i];
  const agreements = F.agreements.map((a) => ({ ...a, key: a.type }));

  // ── 장면 ──
  const blank = () => ({
    lang: "ko", step: "start", name: "", dob: "", gender: null, email: "",
    cc: "", phone: "", addr: "", addr2: "", picked: {}, texts: {}, agreed: {},
    tried: {}, pop: null, cal: null,
  });
  // 장면 값은 질문 · 선택지 제목으로 고른다(id 를 외우지 않음)
  const pickBy = (spec) => {
    const out = {};
    for (const [title, answers] of Object.entries(spec)) {
      const q = byTitle(title);
      out[q.id] = answers.map((t) => q.answers.find((a) => a.title === t).id);
    }
    return out;
  };
  const textBy = (spec) => {
    const out = {};
    for (const [[qt, at], v] of spec) out[byTitle(qt).answers.find((a) => a.title === at).id] = v;
    return out;
  };
  const filled = () => ({
    step: "basic", name: NAMES.ko, dob: "1992.04.17", gender: "FEMALE", email: "haneul.kim@example.com",
    cc: "82", phone: "01012345678",
    picked: pickBy({ [T_MESSENGER]: ["카카오톡", "라인"], [T_VISIT]: ["초진"] }),
    texts: textBy([[[T_MESSENGER, "카카오톡"], "haneul92"], [[T_MESSENGER, "라인"], "haneul_k"]]),
  });
  const health = (lang = "ko") => ({
    step: "p3",
    picked: pickBy({
      [T_HISTORY]: ["필러 시술"], "질환": ["고혈압", "기타"], "복용 약물": [NONE], "알레르기": [NONE],
      "임신 / 수유 중이신가요?": ["아니오"], "켈로이드 체질이신가요?": ["아니오"], "신체 내 금속장치": [NONE], "지혈 장애가 있으신가요?": ["아니오"],
    }),
    texts: textBy([[[T_HISTORY, "필러 시술"], "2025.03"], [["질환", "기타"], lang === "ja" ? "片頭痛" : "편두통"]]),
  });
  const extra = (agreed) => ({
    step: "p4",
    picked: pickBy({ [T_LANGS]: ["한국어", "기타"], "상담 시 통역이 필요하신가요?": ["아니오"] }),
    texts: textBy([[[T_LANGS, "기타"], "Français"]]),
    agreed: agreed ? Object.fromEntries(agreements.map((a) => [a.key, true])) : {},
  });
  const S = {
    S0a: { label: "S0a 시작 · 한국어", st: { step: "start" } },
    S0b: { label: "S0b 시작 · 简体中文 자동", st: { step: "start", lang: "zh-Hans" } },
    S1a: { label: "S1a 기본 빈 칸", st: { step: "basic" } },
    S1b: { label: "S1b 미리 채움 · 메신저 2줄", st: filled() },
    S1e: {
      label: "S1e 메신저 2줄",
      st: {
        step: "basic", name: NAMES.ko, dob: "1992.04.17", gender: "FEMALE", email: "haneul.kim@example.com",
        picked: pickBy({ [T_MESSENGER]: ["카카오톡", "라인"] }),
        texts: textBy([[[T_MESSENGER, "카카오톡"], "haneul92"], [[T_MESSENGER, "라인"], "haneul_k"]]),
      },
    },
    S1f: {
      label: "S1f 메신저 고르기 열림(고른 것 흐림)",
      st: {
        step: "basic", name: NAMES.ko, dob: "1992.04.17", gender: "FEMALE", email: "haneul.kim@example.com",
        picked: pickBy({ [T_MESSENGER]: ["카카오톡", "라인"] }),
        texts: textBy([[[T_MESSENGER, "카카오톡"], "haneul92"], [[T_MESSENGER, "라인"], "haneul_k"]]),
        pop: "messenger",
      },
    },
    S1g: { label: "S1g 머리 언어 고르기 열림", st: { step: "basic", pop: "lang" } },
    S1c: { label: "S1c 생년월일 달력", st: { step: "basic", name: NAMES.ko, dob: "1992.04.17", pop: "birth" } },
    S1d: { label: "S1d 필수 빠짐", st: { step: "basic", name: NAMES.ko, phone: "01012345678", tried: { basic: true } } },
    S2a: {
      label: "S2a 시술 정보 · 기타 입력",
      st: {
        step: "p2",
        picked: pickBy({ [T_WANT]: ["보톡스", "레이저", "기타"], [T_BUDGET]: ["100~200만원"] }),
        texts: textBy([[[T_WANT, "기타"], "여드름 흉터"]]),
      },
    },
    S2b: { label: "S2b 시술 정보 빈 상태(필수 아님)", st: { step: "p2" } },
    S3a: { label: "S3a 건강 · 기타 입력", st: health() },
    S3c: {
      label: "S3c 건강 · 기타 여러 곳",
      st: {
        step: "p3",
        picked: pickBy({
          [T_HISTORY]: ["6개월 내 시술", "필러 시술", "기타"], "질환": ["고혈압", "기타"], "복용 약물": ["기타"], "알레르기": ["기타"],
          "임신 / 수유 중이신가요?": ["아니오"], "켈로이드 체질이신가요?": ["아니오"], "신체 내 금속장치": [NONE], "지혈 장애가 있으신가요?": ["아니오"],
        }),
        texts: textBy([[[T_HISTORY, "6개월 내 시술"], "보톡스"], [[T_HISTORY, "필러 시술"], "2025.03"], [["질환", "기타"], "편두통"], [["알레르기", "기타"], "꽃가루"]]),
      },
    },
    S3b: { label: "S3b 건강 안 고르고 [다음]", st: { step: "p3", tried: { p3: true } } },
    S4a: { label: "S4a 시작 · 동의 모두 켬(시작 켜짐)", st: { step: "start", agreed: Object.fromEntries(agreements.map((x) => [x.key, true])) } },
    S4b: { label: "S4b 시술 정보 · 언어 · 통역 고름", st: { ...extra(true), step: "p2" } },
    S4c: { label: "S4c 언어 안 고르고 [다음]", st: { step: "p2", tried: { p2: true } } },
    S5: { label: "S5 끝", st: { step: "thanks" } },
    S6: { label: "S6 S1b English", st: { ...filled(), lang: "en" } },
    S6c: { label: "S6c English 달력", st: { ...filled(), lang: "en", pop: "birth" } },
    S7: { label: "S7 S3a 日本語", st: { ...health("ja"), lang: "ja" } },
  };
  const sceneId = S[params.get("s")] ? params.get("s") : "S0a";
  const st = Object.assign(blank(), JSON.parse(JSON.stringify(S[sceneId].st)));
  // 검사용 덮어쓰기(?lang= · ?pop=) — 외국어 달력 · 국가번호 목록 확인
  if (C.langs.includes(params.get("lang"))) st.lang = params.get("lang");
  if (["birth", "dial", "messenger"].includes(params.get("pop"))) st.pop = params.get("pop");

  // ── 글자 ──
  const nameShown = () => st.name || NAMES[st.lang] || NAMES.ko;
  const t = (k) => {
    const v = C.text[k] || {};
    return String(v[st.lang] ?? v.en ?? "").replace("{name}", nameShown());
  };
  const tr = (item, field, fallback) => {
    const v = ((((item || {}).translsMap || {})[field] || {}).translation || {})[st.lang];
    return typeof v === "string" && v.trim() ? v : fallback;
  };
  const agreeLabel = (a) => {
    const key = (C.agreementKey || {})[st.lang];
    const v = key && (((a.translsMap || {}).title || {}).translation || {})[key];
    return typeof v === "string" && v.trim() ? v : a.title;
  };
  // KOS 쪽 제목 「머리 >> 설명」 → [머리, 설명]
  const pageHead = (p) => {
    const [head, ...rest] = tr(p, "title", p.title).split(">>");
    return [head.trim(), rest.join(">>").trim()];
  };
  // v2-3 — 외국어 화면의 달력 · 나라 이름 = 브라우저 Intl(글자를 짓지 않음). 한국어 = dev 원본 글자 그대로
  const intlYm = (y, m) =>
    st.lang === "ko" ? `${y}년 ${m + 1}월` : new Intl.DateTimeFormat(st.lang, { year: "numeric", month: "long" }).format(new Date(y, m, 1));
  const intlMonth = (m) =>
    st.lang === "ko" ? `${m + 1}월` : new Intl.DateTimeFormat(st.lang, { month: "short" }).format(new Date(2000, m, 1));
  const intlWeekdays = () =>
    st.lang === "ko"
      ? ["일", "월", "화", "수", "목", "금", "토"]
      : Array.from({ length: 7 }, (_, i) => new Intl.DateTimeFormat(st.lang, { weekday: "narrow" }).format(new Date(2023, 0, 1 + i)));
  const dialLabel = ([code, label, region]) => {
    if (st.lang === "ko") return label;
    try {
      return `+${code} ${new Intl.DisplayNames([st.lang], { type: "region" }).of(region)}`;
    } catch {
      return label;
    }
  };

  // ── DOM ──
  const SVG = "http://www.w3.org/2000/svg";
  const ICONS = {
    // dev templates/icons.html 그대로
    "calendar-days": ["0 0 16 16", 1, "M5.33333 1.33333V3.33333M10.6667 1.33333V3.33333M2 6H14M5.33333 8.66667H5.34M8 8.66667H8.00667M10.6667 8.66667H10.6733M5.33333 11.3333H5.34M8 11.3333H8.00667M10.6667 11.3333H10.6733M3.33333 2H12.6667C13.403 2 14 2.59695 14 3.33333V12.6667C14 13.403 13.403 14 12.6667 14H3.33333C2.59695 14 2 13.403 2 12.6667V3.33333C2 2.59695 2.59695 2 3.33333 2Z"],
    "chevron-left": ["0 0 20 20", 1.5, "M12.5 15L7.5 10L12.5 5"],
    "chevron-right": ["0 0 20 20", 1.5, "M7.5 15L12.5 10L7.5 5"],
    "chevron-down-20": ["0 0 20 20", 1.5, "M5 7.5L10 12.5L15 7.5"],
    check: ["0 0 12 12", 1, "M10 3L4.5 8.5L2 6"],
    x: ["0 0 24 24", 2, "M18 6L12 12M12 12L6 18M12 12L6 6M12 12L18 18"],
  };
  const icon = (name, size) => {
    const [vb, sw, d] = ICONS[name];
    const s = document.createElementNS(SVG, "svg");
    for (const [k, v] of Object.entries({
      width: size, height: size, viewBox: vb, class: "day-ic", fill: "none", stroke: "currentColor",
      "stroke-width": sw, "stroke-linecap": "round", "stroke-linejoin": "round", "aria-hidden": "true",
    })) s.setAttribute(k, v);
    const p = document.createElementNS(SVG, "path");
    p.setAttribute("d", d);
    s.append(p);
    return s;
  };
  const el = (tag, cls, text) => {
    const n = document.createElement(tag);
    if (cls) n.className = cls;
    if (text !== undefined && text !== null) n.textContent = text;
    return n;
  };
  const btn = (cls, text) => {
    const b = el("button", cls, text);
    b.type = "button";
    return b;
  };
  const reqBadge = () => el("span", "ms-badge ms-badge--danger ms-badge--sm", t("required"));
  const lab = (text, req) => {
    const h = el("span", "day-q__lab");
    if (text) h.append(el("span", "", text)); // 글자 원천에 없는 언어 = 비움
    if (req) h.append(reqBadge());
    return h;
  };
  const input = (value, onInput, attrs = {}, error = false) => {
    const box = el("span", `ms-input${error ? " ms-input--error" : ""}`);
    const i = el("input");
    i.value = value;
    for (const [k, v] of Object.entries(attrs)) i.setAttribute(k, v);
    i.addEventListener("input", () => onInput(i.value, i));
    box.append(i);
    return box;
  };
  const field = (text, req, ...controls) => {
    const f = el("div", "day-q__field");
    f.append(lab(text, req), ...controls);
    return f;
  };
  const opt = (type, on, text, onChange, extra = "") => {
    const o = el("label", `day-q__opt${on ? " is-on" : ""}${extra}`);
    const c = el("input", type === "radio" ? "ms-radio" : "ms-checkbox");
    c.type = type;
    c.checked = on;
    c.addEventListener("change", onChange);
    o.append(c, el("span", "day-q__opt-t", text));
    return o;
  };
  // 보충 글(F25) — 여러 열 질문(사용 가능한 언어)의 「기타」 = 그 줄 전체 [☑ 기타][입력 칸] · 상자 밖
  const otherRow = (o, box) => {
    const row = el("div", "day-q__other");
    row.append(o, box);
    return row;
  };
  // 머리 언어 고르기 = DAY 고르기 부품(day-combo · 국가번호 · 메신저와 같음 · 사용자 12-09) — 브라우저 기본 select 안 씀
  const langSelect = () => {
    const items = C.langs.map((l) => ({ l, label: C.names[l], on: st.lang === l }));
    const box = combo("lang", items, C.names[st.lang], false, "Language", (it) => {
      st.lang = it.l;
    });
    box.classList.add("day-q__lang");
    return box;
  };
  const shell = (...children) => {
    const box = el("div", "day-q__shell");
    box.append(...children.filter(Boolean));
    root.replaceChildren(box);
  };
  const frame = (n, head, body, nextLabel, nextOk, onNext, onPrev) => {
    const top = el("div", "day-q__top");
    const row = el("div", "day-q__top-row");
    const step = el("span", "day-q__step");
    step.append(el("b", "", String(n)), document.createTextNode(` / ${TOTAL}`));
    row.append(step, langSelect());
    const bar = el("div", "day-q__bar");
    bar.setAttribute("role", "progressbar");
    bar.setAttribute("aria-valuemin", "0");
    bar.setAttribute("aria-valuemax", String(TOTAL));
    bar.setAttribute("aria-valuenow", String(n));
    const fill = el("div", "day-q__bar-fill");
    fill.style.width = `${Math.round((n / TOTAL) * 100)}%`;
    bar.append(fill);
    top.append(row, bar);
    let headBox = null;
    if (head) {
      headBox = el("div", "day-q__head");
      headBox.append(el("h1", "day-q__title", head[0]));
      if (head[1]) headBox.append(el("p", "day-q__lead", head[1]));
    }
    const main = el("div", "day-q__body");
    main.append(...body);
    const foot = el("div", "day-q__foot");
    const prev = btn("ms-btn ms-btn--outline ms-btn--l day-q__prev", t("prev"));
    prev.addEventListener("click", onPrev);
    const next = btn("ms-btn ms-btn--primary ms-btn--l day-q__next", nextLabel);
    next.disabled = !nextOk;
    next.addEventListener("click", onNext);
    foot.append(prev, next);
    shell(top, headBox, main, foot);
  };

  // ── 규칙(지금 코드 그대로) ──
  const isPicked = (q, a) => (st.picked[q.id] || []).includes(a.id);
  const toggle = (q, a) => {
    const cur = st.picked[q.id] || [];
    const had = cur.includes(a.id);
    if (q.single) return (st.picked[q.id] = had ? [] : [a.id]);
    if (had) return (st.picked[q.id] = cur.filter((x) => x !== a.id));
    const none = new Set(q.answers.filter((x) => x.title === NONE).map((x) => x.id));
    st.picked[q.id] = [...cur.filter((x) => (a.title === NONE ? false : !none.has(x))), a.id];
  };
  const answered = (q) => (st.picked[q.id] || []).length > 0;

  // 휴대폰 = dev day.js phoneFormat 그대로(국가번호별 「-」 · 저장은 숫자만)
  const phoneDigits = (value) => String(value ?? "").replace(/\D/g, "");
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
  const phoneKorea = (d) => {
    const head = d.startsWith("02") ? 2 : d.startsWith("0") ? 3 : d.startsWith("2") ? 1 : 2;
    if (d.length <= head) return d;
    if (d.length <= head + 3) return `${d.slice(0, head)}-${d.slice(head)}`;
    const mid = d.length <= head + 7 ? 3 : 4;
    return `${d.slice(0, head)}-${d.slice(head, head + mid)}-${d.slice(head + mid, head + mid + 4)}${d.slice(head + mid + 4)}`;
  };
  const phoneFormat = (dial, value) => {
    const d = phoneDigits(value);
    const zero = d.startsWith("0");
    switch (phoneDigits(dial)) {
      case "82": return phoneKorea(d);
      case "886": return phoneSplit(d, zero ? [4, 3, 3] : [3, 3, 3]);
      case "81": return phoneSplit(d, zero ? [3, 4, 4] : [2, 4, 4]);
      case "86": return phoneSplit(d, [3, 4, 4]);
      case "852": return phoneSplit(d, [4, 4]);
      case "1": return phoneSplit(d, [3, 3, 4]);
      case "61": return phoneSplit(d, zero ? [4, 3, 3] : [3, 3, 3]);
      default: return d;
    }
  };
  // 칠 때마다 다시 묶고 커서를 숫자 자리에 둔다(dev phoneApply 그대로)
  const phoneApply = (inputEl) => {
    const raw = inputEl.value;
    const caret = typeof inputEl.selectionStart === "number" ? inputEl.selectionStart : raw.length;
    const before = phoneDigits(raw.slice(0, caret)).length;
    const out = phoneFormat(st.cc, raw);
    if (out === raw) return;
    inputEl.value = out;
    let pos = 0;
    for (let n = 0; pos < out.length && n < before; pos++) if (/\d/.test(out[pos])) n++;
    try {
      inputEl.setSelectionRange(pos, pos);
    } catch {
      /* 커서가 없는 칸 */
    }
  };
  // 자리 표시 = 그 국가번호 묶음 꼴(한국 = 예약 등록 칸 「010-0000-0000」과 같음)
  const phoneHint = (cc) => (cc === "82" ? "010-0000-0000" : DIAL_LEN[cc] ? phoneFormat(cc, "0".repeat(DIAL_LEN[cc])) : "");

  // 생년월일 = dev day.js resBirthYmd 그대로(YYYY.MM.DD · YYYY-MM-DD · YYYYMMDD → YYYY-MM-DD)
  const ymd = (d) => `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, "0")}-${String(d.getDate()).padStart(2, "0")}`;
  const birthYmd = (text) => {
    const d = String(text || "").replace(/\D/g, "");
    if (d.length !== 8) return "";
    const at = new Date(+d.slice(0, 4), +d.slice(4, 6) - 1, +d.slice(6, 8));
    return Number.isNaN(at.getTime()) || ymd(at) !== `${d.slice(0, 4)}-${d.slice(4, 6)}-${d.slice(6, 8)}` ? "" : ymd(at);
  };

  const missing = () => ({
    name: st.name.trim() === "",
    dob: birthYmd(st.dob) === "",
    gender: st.gender === null,
    email: st.email.trim() === "",
    cc: phoneDigits(st.phone) !== "" && st.cc === "",
  });
  const missingQs = (k) => onPage(k).filter((q) => isReq(q) && !answered(q));
  const agreeOk = () => agreements.filter((a) => a.required === true).every((a) => st.agreed[a.key]);

  // ── 부품: 생년월일 칸 + 달력(dev birth_button · birth_popover · resCalRender) ──
  function birthField(error) {
    const wrap = el("span", `ms-input day-res-birth${error ? " ms-input--error" : ""}`);
    wrap.setAttribute("data-day-res-birth", "");
    const i = el("input");
    i.value = st.dob;
    i.setAttribute("placeholder", "YYYY.MM.DD");
    i.setAttribute("inputmode", "numeric");
    i.setAttribute("autocomplete", "bday");
    i.setAttribute("data-day-res-birth-in", "");
    i.addEventListener("input", () => (st.dob = i.value));
    const b = btn("day-res-birth__btn");
    b.setAttribute("aria-label", t("dob") || "생년월일");
    b.setAttribute("aria-expanded", st.pop === "birth" ? "true" : "false");
    b.append(icon("calendar-days", 20));
    b.addEventListener("click", (e) => {
      e.stopPropagation();
      st.pop = st.pop === "birth" ? null : "birth";
      st.cal = null;
      draw();
    });
    wrap.append(i, b);
    return wrap;
  }
  function birthPop() {
    const now = new Date();
    if (!st.cal) {
      const v = birthYmd(st.dob);
      const d = v ? new Date(+v.slice(0, 4), +v.slice(5, 7) - 1, 1) : now;
      st.cal = { y: d.getFullYear(), m: d.getMonth(), view: "day" };
    }
    const { y, m, view } = st.cal;
    const picked = birthYmd(st.dob);
    const pop = el("div", "day-pop day-pop--static day-res-cal day-q__pop");
    pop.setAttribute("role", "dialog");
    pop.addEventListener("click", (e) => e.stopPropagation());
    const cap = el("div", "day-res-cal__cap");
    const prev = btn("day-res-cal__nav day-res-cal__nav--prev");
    prev.append(icon("chevron-left", 20));
    const next = btn("day-res-cal__nav day-res-cal__nav--next");
    next.append(icon("chevron-right", 20));
    prev.hidden = next.hidden = view !== "day";
    const step = (n) => () => {
      const d = new Date(y, m + n, 1);
      st.cal = { y: d.getFullYear(), m: d.getMonth(), view: "day" };
      draw();
    };
    prev.addEventListener("click", step(-1));
    next.addEventListener("click", step(1));
    const ym = btn("day-res-cal__ym", intlYm(y, m));
    ym.addEventListener("click", () => {
      st.cal.view = view === "day" ? "year" : "day";
      draw();
    });
    cap.append(prev, ym, next);
    pop.append(cap);
    if (view === "day") {
      const grid = el("div", "day-res-cal__grid");
      for (const w of intlWeekdays()) grid.append(el("span", "day-res-cal__wd", w));
      const first = new Date(y, m, 1);
      const days = new Date(y, m + 1, 0).getDate();
      const cells = Math.ceil((first.getDay() + days) / 7) * 7;
      for (let i = 0; i < cells; i += 1) {
        const d = new Date(y, m, 1 - first.getDay() + i);
        const value = ymd(d);
        const b = btn("day-res-cal__day", String(d.getDate()));
        b.classList.toggle("is-out", d.getMonth() !== m);
        b.classList.toggle("is-on", value === picked);
        b.disabled = value > ymd(now); // 오늘 뒤는 못 고름
        b.addEventListener("click", () => {
          st.dob = value.replaceAll("-", ".");
          st.pop = null;
          st.cal = null;
          draw();
        });
        grid.append(b);
      }
      pop.append(grid);
    } else {
      const list = el("div", `day-res-cal__pick${view === "year" ? " is-year" : ""}`);
      const items = view === "year" ? Array.from({ length: now.getFullYear() - 1899 }, (_, i) => 1900 + i) : Array.from({ length: 12 }, (_, i) => i);
      for (const v of items) {
        const b = btn("day-res-cal__ym-o", view === "year" ? String(v) : intlMonth(v));
        b.classList.toggle("is-on", view === "year" ? v === y : v === m);
        if (view === "month") b.disabled = y > now.getFullYear() || (y === now.getFullYear() && v > now.getMonth());
        b.addEventListener("click", () => {
          st.cal = view === "year" ? { y: v, m, view: "month" } : { y, m: v, view: "day" };
          draw();
        });
        list.append(b);
      }
      pop.append(list);
      if (view === "year") requestAnimationFrame(() => list.querySelector(".is-on")?.scrollIntoView({ block: "center" }));
    }
    return pop;
  }

  // ── 부품: 고르기(dev reservations_book.html pick = day-combo) — 국가번호 · 메신저 ──
  // 메신저 브랜드 아이콘 — 20px · <title> 없음(글자 비교 그대로)
  function brandIcon(title) {
    const ic = (window.QV2_SNS_ICONS || {})[title];
    if (!ic) return el("span", "day-q__sns day-q__sns--blank"); // 「없음」 = 아이콘 자리만(글자 줄 맞춤)
    const ns = "http://www.w3.org/2000/svg";
    const svg = document.createElementNS(ns, "svg");
    svg.setAttribute("viewBox", "0 0 24 24");
    svg.setAttribute("width", "20");
    svg.setAttribute("height", "20");
    svg.setAttribute("aria-hidden", "true");
    svg.setAttribute("class", "day-q__sns");
    const path = document.createElementNS(ns, "path");
    path.setAttribute("d", ic.d);
    path.setAttribute("fill", ic.color);
    svg.append(path);
    return svg;
  }
  function combo(popId, items, valueText, error, ariaLabel, onPick, placeholder = "") {
    const box = el("div", "day-combo");
    const trig = btn(`day-combo__trigger${error ? " ms-input--error" : ""}`);
    trig.setAttribute("aria-haspopup", "listbox");
    trig.setAttribute("aria-expanded", st.pop === popId ? "true" : "false");
    if (ariaLabel) trig.setAttribute("aria-label", ariaLabel);
    trig.append(el("span", `day-combo__value${valueText ? "" : " is-placeholder"}`, valueText || placeholder), icon("chevron-down-20", 16));
    trig.addEventListener("click", (e) => {
      e.stopPropagation();
      st.pop = st.pop === popId ? null : popId;
      draw();
    });
    box.append(trig);
    if (st.pop === popId) {
      const list = el("div", "day-pop day-pop--static day-combo__list day-q__pop");
      list.setAttribute("role", "listbox");
      for (const it of items) {
        const o = btn("day-combo__opt");
        o.setAttribute("role", "option");
        o.setAttribute("aria-selected", it.on ? "true" : "false");
        o.disabled = !!it.disabled;
        if (it.brand) o.append(brandIcon(it.brand));
        o.append(el("span", "", it.label), icon("check", 16));
        o.addEventListener("click", (e) => {
          e.stopPropagation();
          st.pop = null;
          onPick(it);
          draw();
        });
        list.append(o);
      }
      box.append(list);
    }
    return box;
  }
  function dialPick(error) {
    const chosen = DIALS.find(([, label]) => label === st.ccLabel) || DIALS.find(([code]) => code === st.cc);
    const items = DIALS.map((d) => ({ d, label: dialLabel(d), on: chosen === d }));
    return combo("dial", items, chosen ? dialLabel(chosen) : "", error, t("countryCode") || "국가 번호", (it) => {
      st.cc = it.d[0];
      st.ccLabel = it.d[1];
    });
  }
  // 메신저(F21 정정 12-09 · F22) — 맨 위 고르기 하나 [선택해주세요 ▾](예약 등록 pick 과 같은 day-combo) →
  // 고르면 아래에 줄 추가: [메신저 이름 상자] [아이디 ms-input] [×] — 이름 상자와 입력 칸은 따로(F25 와 같은 원칙).
  // 이미 고른 메신저 = 고르기에서 흐림(못 고름) · × = 그 줄 빼기 · 「없음」 = 줄 전부 지움
  function messengerField(q) {
    const cur = st.picked[q.id] || [];
    const noneA = q.answers.find((a) => a.title === NONE);
    const noneOn = !!noneA && cur.includes(noneA.id);
    const items = q.answers.map((x) => ({
      a: x,
      label: tr(x, "title", x.title),
      brand: x.title,
      on: x.id === noneA?.id && noneOn,
      disabled: x.title !== NONE && cur.includes(x.id),
    }));
    const pick = combo("messenger", items, noneOn ? tr(noneA, "title", NONE) : "", false, tr(q, "title", q.title), (it) => {
      if (it.a.title === NONE) {
        st.picked[q.id] = [it.a.id]; // 「없음」 = 줄 전부 지움
        for (const a of q.answers) delete st.texts[a.id];
        return;
      }
      st.picked[q.id] = [...cur.filter((id) => id !== noneA?.id), it.a.id];
    }, t("select"));
    pick.setAttribute("data-messenger-pick", "");
    const f = field(tr(q, "title", q.title), false, pick);
    f.classList.add("day-q__field--pop");
    const list = el("div", "day-q__ct-list");
    for (const a of q.answers.filter((x) => x.title !== NONE && cur.includes(x.id))) {
      const r = el("div", "day-q__ct");
      r.setAttribute("data-msg-row", a.id);
      const ph = a.isSubText ? tr(a, "subText", a.subText || "") : "";
      const x = btn("day-q__ct-x");
      x.setAttribute("aria-label", "×");
      x.append(icon("x", 16));
      x.addEventListener("click", (e) => {
        e.stopPropagation();
        st.picked[q.id] = (st.picked[q.id] || []).filter((id) => id !== a.id);
        delete st.texts[a.id];
        draw();
      });
      r.append(
        (() => { const n = el("span", "day-q__ct-name"); n.append(brandIcon(a.title), el("span", "", tr(a, "title", a.title))); return n; })(),
        input(st.texts[a.id] || "", (v) => (st.texts[a.id] = v), ph ? { placeholder: ph } : {}),
        x,
      );
      list.append(r);
    }
    if (list.childElementCount) f.append(list);
    return f;
  }

  // ── 질문 — 선택지 2개 = 2열(F23 · F26) · 사용 가능한 언어 = 3열(F27) · 그 밖 1열 · 보충 글 = 상자 밖 오른쪽 입력(F25) ──
  const colsOf = (q) => (q.title === T_LANGS ? " day-q__choices--3" : q.answers.length === 2 ? " day-q__choices--2" : "");
  // 보충 글이 있는 1열 질문(정정 12-09) = 격자 두 열: [선택지 상자 · 모두 같은 폭 = 그 질문 가장 긴 글자][입력 칸 · 모두 같은 시작 · 같은 끝].
  // 안 고른 줄 · 「없음」 도 같은 폭 · 오른쪽 비움. 자리 글 = KOS subText 만(없으면 비움)
  const hasSubCol = (q) => colsOf(q) === "" && q.answers.some((a) => a.isSubText);
  // 건강 복수 선택 질문(F30 · 과거 시술력 제외 = 코디 답 A) = 격자: 「없음」 맨 위 한 줄 · 일반 = 격자 · 「기타」 = 마지막 행 단독
  // [기타 = 한 칸 폭][입력 = 그 행 나머지]. 열 수 = 태블릿 질환 4 · 복용 약물 3 · 알레르기 4 · 금속장치 4 / 휴대폰 2
  const ETC = "기타";
  // 열 수 [태블릿, 휴대폰] — 과거 시술력도 격자(정정 12-09 · 답 A 취소) · 사용 가능한 언어 = 3열 둘 다(F27)
  const GRID_COLS = { [T_LANGS]: [3, 3] }; // 시술 · 예산 = 1열(외국어 줄바꿈 · 사용자 12-09)
  const gridOf = (q) => GRID_COLS[q.title] || null; // 예산(하나 고르기)도 격자(사용자 12-09)
  // 격자 질문: 「없음」 맨 위 한 줄 → 일반 선택지 격자 → 고른 보충 글 선택지 줄 [이름 상자][입력](메신저와 같은 구조) →
  // 「기타」 마지막 행 [기타 = 한 칸][고르면 입력 = 그 행 나머지]. 이름 상자 · 기타 = 한 칸 폭 · 입력 = 2열 시작 ~ 끝(세로 정렬)
  function gridOptions(q, error, list) {
    const mk = (a) =>
      opt(q.single ? "radio" : "checkbox", isPicked(q, a), tr(a, "title", a.title), () => {
        toggle(q, a);
        draw();
      }, `${error ? " is-error" : ""}${a.title === ETC && q.title !== T_HISTORY ? " day-q__opt--etc" : ""}`); // 「없음」 = 다른 칸과 같은 한 칸(사용자 12-09)
    const box = (a) => {
      const ph = tr(a, "subText", a.subText || "");
      const b = input(st.texts[a.id] || "", (v) => (st.texts[a.id] = v), ph ? { placeholder: ph } : {});
      b.setAttribute("data-other", "");
      return b;
    };
    const none = q.answers.filter((a) => a.title === NONE);
    // 과거 시술력 = 선택지가 전부 보충 글이라 「기타」도 한 줄에(없음 ~ 기타 5칸 1행) · 고른 것 전부 아래 [이름][입력] 줄(사용자 12-09)
    const etcInRow = q.title === T_HISTORY;
    const etc = etcInRow ? [] : q.answers.filter((a) => a.title === ETC);
    const reg = q.answers.filter((a) => a.title !== NONE && (etcInRow || a.title !== ETC));
    for (const a of [...none, ...reg]) list.append(mk(a));
    for (const a of reg.filter((x) => x.isSubText && isPicked(q, x))) {
      const name = el("span", "day-q__ct-name day-q__subname", tr(a, "title", a.title));
      list.append(name, box(a));
    }
    for (const a of etc) {
      list.append(mk(a));
      if (a.isSubText && isPicked(q, a)) list.append(box(a));
    }
    return list;
  }
  function options(q, error) {
    const cols = gridOf(q);
    const sub = !cols && hasSubCol(q);
    const list = el("div", `day-q__choices${cols ? " day-q__choices--grid" : colsOf(q)}${sub ? " day-q__choices--sub" : ""}`);
    if (cols) {
      list.style.setProperty("--q-cols", String(cols[0]));
      list.style.setProperty("--q-cols-m", String(cols[1]));
      list.setAttribute("data-cols", cols.join("/"));
      return gridOptions(q, error, list);
    }
    for (const a of q.answers) {
      const on = isPicked(q, a);
      const o = opt(q.single ? "radio" : "checkbox", on, tr(a, "title", a.title), () => {
        toggle(q, a);
        draw();
      }, `${error ? " is-error" : ""}${cols && a.title === NONE ? " day-q__opt--none" : ""}${cols && a.title === ETC ? " day-q__opt--etc" : ""}`);
      const ph = tr(a, "subText", a.subText || "");
      const box = on && a.isSubText ? input(st.texts[a.id] || "", (v) => (st.texts[a.id] = v), ph ? { placeholder: ph } : {}) : null;
      if (box) box.setAttribute("data-other", "");
      if (cols) list.append(...[o, box].filter(Boolean)); // 격자: 「기타」 입력 = 그 행 2열부터 끝까지
      else if (sub) {
        // 입력 없는 줄 = 상자가 가로 전체(오른쪽 빈 여백 없음) · 입력 있는 줄 = [상자][입력]
        if (box) o.classList.add("day-q__opt--with-input");
        list.append(...[o, box].filter(Boolean));
      }
      else if (box) list.append(otherRow(o, box));
      else list.append(o);
    }
    return list;
  }
  // 질문 = 제목 + 선택지(감싸는 패널 없음 · F24) · 질문 사이 = 간격 + 얇은 선
  function question(q, error) {
    const box = el("section", `day-q__q${error ? " is-error" : ""}`);
    const h = el("h2", "day-q__qtitle");
    h.append(el("span", "", tr(q, "title", q.title)));
    if (isReq(q)) h.append(reqBadge());
    box.append(h);
    if (q.input) {
      const a = q.answers[0];
      box.append(input(st.texts[a.id] || "", (v) => (st.texts[a.id] = v)));
    } else box.append(options(q, error));
    return box;
  }
  const questions = (k) => {
    const miss = st.tried[k] ? new Set(missingQs(k)) : new Set();
    // 건강 쪽 = 복수 선택 질문 먼저 · 이지선다(예/아니오)는 맨 아래로(정정 12-09)
    const qs = k === "p3" ? [...onPage(k).filter((q) => !q.single), ...onPage(k).filter((q) => q.single)] : onPage(k);
    return qs.map((q) => question(q, miss.has(q)));
  };

  // 이름 — 외국어 화면은 「여권 영문명으로」 안내를 칸 이름 밑에 늘 보인다(미리 채움이 있어도 · 사용자 12-09). 한국어 화면은 없음
  function nameField(error) {
    const f = field(t("name"), true);
    if (st.lang !== "ko") f.append(el("span", "day-q__hint", t("namePassport")));
    f.append(input(st.name, (v) => (st.name = v), { autocomplete: "name" }, error));
    return f;
  }
  // ── 1 기본 정보 ──
  function basic() {
    const m = st.tried.basic ? missing() : {};
    const gender = el("div", "day-q__field");
    gender.append(lab(t("gender"), true));
    const g = el("div", "day-q__choices day-q__choices--2"); // 선택지 2개 = 2열(F23)
    for (const v of ["FEMALE", "MALE"])
      g.append(
        opt("radio", st.gender === v, t(v === "FEMALE" ? "female" : "male"), () => {
          st.gender = v;
          draw();
        }, m.gender ? " is-error" : ""),
      );
    gender.append(g);
    const dob = field(t("dob"), true, birthField(m.dob));
    dob.classList.add("day-q__field--pop");
    if (st.pop === "birth") dob.append(birthPop());
    const must = el("section", "day-q__sec"); // 패널 없음(F24) · 필수/선택 = 배지로만
    must.append(
      nameField(m.name),
      dob,
      gender,
      field(t("email"), true, input(st.email, (v) => (st.email = v), { type: "email", autocomplete: "email", inputmode: "email" }, m.email)),
    );
    // 선택: 국가번호 + 휴대폰 → 메신저(F6 · F15) → 주소 · 상세 주소
    const dial = field(t("countryCode"), false, dialPick(m.cc));
    dial.classList.add("day-q__field--pop");
    const phone = field(
      t("phone"),
      false,
      input(phoneFormat(st.cc, st.phone), (v, i) => {
        phoneApply(i);
        st.phone = phoneDigits(i.value);
      }, { type: "tel", inputmode: "numeric", autocomplete: "tel-national", "data-day-phone": "", ...(phoneHint(st.cc) ? { placeholder: phoneHint(st.cc) } : {}) }),
    );
    const phoneRow = el("div", "day-q__row day-q__row--phone"); // 국가번호 좁게 · 휴대폰 넓게(사용자 12-09)
    phoneRow.setAttribute("data-day-phone-box", "[data-day-phone-dial]");
    phoneRow.append(dial, phone);
    const optional = el("section", "day-q__sec");
    optional.append(phoneRow);
    const messenger = onPage("basic").find((q) => q.title === T_MESSENGER);
    if (messenger) optional.append(messengerField(messenger));
    optional.append(
      field(t("address"), false, input(st.addr, (v) => (st.addr = v), { autocomplete: "address-line1" })),
      field(t("addressDetail"), false, input(st.addr2, (v) => (st.addr2 = v), { autocomplete: "address-line2" })),
    );
    const rest = onPage("basic").filter((q) => q !== messenger).map((q) => question(q, false)); // 방문 유형(F8)
    frame(1, [t("basic"), ""], [must, optional, ...rest], t("next"), true, () => {
      st.tried.basic = true;
      if (Object.values(missing()).some(Boolean)) return draw();
      go("p2");
    }, () => go("start"));
  }

  const go = (step) => {
    st.step = step;
    st.pop = null;
    draw();
    window.scrollTo(0, 0);
  };
  const ORDER = ["start", "basic", "p2", "p3", "thanks"]; // 동의 = 시작 화면 · 건강 정보 = [제출]
  const nextOf = (s) => ORDER[ORDER.indexOf(s) + 1];
  const prevOf = (s) => ORDER[ORDER.indexOf(s) - 1];
  // 필수가 비면 그 카드 빨강 · 그 쪽에 머문다(기본 정보와 같은 방식 · 결정 C)
  const guard = (k, onOk) => () => {
    st.tried[k] = true;
    if (missingQs(k).length) return draw();
    onOk();
  };

  // 동의 묶음 — 시작 화면에 인사 · 언어와 함께(사용자 12-09 · 개인정보 받기 전에 동의)
  function agreeBlock() {
    const g2 = el("section", "day-q__group");
    const g2h = el("div", "day-q__group-head");
    g2h.append(el("h2", "day-q__group-title", t("agree")));
    const card = el("div", "day-q__agree-box"); // 패널 없음(F24)
    const all = agreements.every((a) => st.agreed[a.key]);
    card.append(
      opt("checkbox", all, t("agreeAll"), () => {
        for (const a of agreements) st.agreed[a.key] = !all;
        draw();
      }, " day-q__opt--all"),
    );
    const list = el("div", "day-q__agree-list");
    for (const a of agreements) {
      const row = el("label", "day-q__agree");
      const c = el("input", "ms-checkbox");
      c.type = "checkbox";
      c.checked = !!st.agreed[a.key];
      c.addEventListener("change", () => {
        st.agreed[a.key] = c.checked;
        draw();
      });
      row.append(c, el("span", "day-q__agree-t", agreeLabel(a)));
      if (a.required === true) row.append(reqBadge());
      list.append(row);
    }
    card.append(list);
    g2.append(g2h, card);
    return g2;
  }

  function draw() {
    document.documentElement.lang = st.lang;
    if (st.step === "start") {
      const intro = el("div", "day-q__intro-box");
      intro.append(el("h1", "day-q__hello", t("hello")), el("p", "day-q__intro", t("intro")));
      const langs = el("div", "day-q__langs");
      const g = el("div", "day-q__opts day-q__opts--two");
      for (const l of C.langs)
        g.append(opt("radio", st.lang === l, C.names[l], () => {
          st.lang = l;
          draw();
        }));
      langs.append(g);
      const foot = el("div", "day-q__foot");
      const b = btn("ms-btn ms-btn--primary ms-btn--l ms-btn--block", t("start"));
      b.disabled = !agreeOk(); // 필수 동의 전엔 꺼짐
      b.addEventListener("click", () => go("basic"));
      foot.append(b);
      const spacer = el("div", "");
      spacer.style.flex = "1";
      const agree = el("div", "day-q__langs day-q__start-agree");
      agree.append(agreeBlock());
      return shell(intro, langs, agree, spacer, foot);
    }
    if (st.step === "basic") return basic();
    if (st.step === "p2" || st.step === "p3") {
      // 2 시술 정보(원하시는 시술 + 예산 · KOS 쪽 1) · 3 건강 정보(KOS 쪽 2) — 머리 = KOS 쪽 제목 · 설명 그대로
      const n = ORDER.indexOf(st.step);
      const head = pageHead(kosPage(st.step === "p2" ? 1 : 2));
      return frame(n, head, questions(st.step), st.step === "p3" ? t("submit") : t("next"), true, guard(st.step, () => go(nextOf(st.step))), () => go(prevOf(st.step)));
    }
    // 끝
    const c = el("div", "day-q__center");
    const mark = el("span", "day-q__done", "✓");
    mark.setAttribute("aria-hidden", "true");
    c.append(mark, el("h1", "day-q__hello", t("thanks")), el("p", "day-q__intro", t("thanksSub")));
    return shell(c);
  }

  document.addEventListener("click", () => {
    if (st.pop) {
      st.pop = null;
      draw();
    }
  });

  // 검사(?check=1): 보충 글 선택지를 전부 고른 뒤 부품 자리 수 · 메신저 동작(실제 클릭)
  if (params.get("check") === "1") {
    const res = { subText: 0, otherRows: 0, inputInsideOpt: 0, panels: 0, twoCol: 0, twoQs: 0, threeCol: 0 };
    const save = JSON.stringify(st);
    for (const k of ["basic", "p2", "p3", "p4"]) {
      Object.assign(st, JSON.parse(save), { step: k, picked: {}, texts: {} });
      for (const q of onPage(k)) {
        if (q.title === T_MESSENGER) continue;
        if (q.answers.length === 2) res.twoQs += 1;
        const subs = q.answers.filter((a) => a.isSubText);
        const take = q.single ? subs.slice(0, 1) : subs;
        res.subText += take.length;
        st.picked[q.id] = take.map((a) => a.id);
      }
      draw();
      for (const qbox of root.querySelectorAll(".day-q__q")) {
        const ins = [...qbox.querySelectorAll("[data-other]")];
        res.otherRows += ins.filter((i) => {
          const o = i.previousElementSibling;
          return o && o.matches(".day-q__opt, .day-q__subname") && Math.abs(o.getBoundingClientRect().top - i.getBoundingClientRect().top) < 8;
        }).length;
        const g = qbox.querySelector(".day-q__choices--grid");
        if (g) {
          res.gridQs = (res.gridQs || 0) + 1;
          const reg = [...g.querySelectorAll(":scope > .day-q__opt:not(.day-q__opt--none):not(.day-q__opt--etc)")];
          const etc = g.querySelector(".day-q__opt--etc");
          const inps = [...g.querySelectorAll("[data-other]")];
          const names = [...g.querySelectorAll(".day-q__subname")];
          const w = new Set([...reg, etc, ...names].filter(Boolean).map((o) => Math.round(o.getBoundingClientRect().width)));
          const lastTop = Math.max(...reg.map((o) => o.getBoundingClientRect().top));
          const etcAlone = !etc || etc.getBoundingClientRect().top > lastTop + 4;
          const inpAt2 = inps.every((inp) => reg[1] && Math.abs(inp.getBoundingClientRect().left - reg[1].getBoundingClientRect().left) < 2 && Math.abs(inp.getBoundingClientRect().right - g.getBoundingClientRect().right) < 2);
          if (names.length) res.subNameRows = (res.subNameRows || 0) + names.length;
          if (w.size === 1 && etcAlone && inpAt2) res.gridOk = (res.gridOk || 0) + 1;
        }
        const opts = [...qbox.querySelectorAll(".day-q__choices--sub > .day-q__opt")];
        if (opts.length) {
          res.subQs = (res.subQs || 0) + 1;
          const w = new Set(opts.map((o) => Math.round(o.getBoundingClientRect().width)));
          const l = new Set(ins.map((i) => Math.round(i.getBoundingClientRect().left)));
          const r = new Set(ins.map((i) => Math.round(i.getBoundingClientRect().right)));
          if (w.size === 1 && l.size <= 1 && r.size <= 1) res.alignedQs = (res.alignedQs || 0) + 1;
        }
      }
      res.inputInsideOpt += root.querySelectorAll(".day-q__opt input:not([type=checkbox]):not([type=radio]), .day-q__opt .ms-input").length;
      res.panels += root.querySelectorAll(".day-q__card").length;
      res.twoCol += root.querySelectorAll(".day-q__body .day-q__q .day-q__choices--2").length;
      res.threeCol += root.querySelectorAll('.day-q__choices--grid[data-cols="3/3"]').length;
    }
    Object.assign(st, JSON.parse(save), { step: "basic", picked: {}, texts: {} });
    draw();
    res.genderTwoCol = root.querySelectorAll(".day-q__sec .day-q__choices--2").length;
    // 메신저(정정 구조): 맨 위 고르기 하나 → 줄 [이름 상자][입력][×]
    const mq = byTitle(T_MESSENGER);
    const rows = () => [...root.querySelectorAll("[data-msg-row]")];
    const pickM = (title) => {
      st.pop = "messenger";
      draw();
      const o = [...root.querySelectorAll("[data-messenger-pick] .day-combo__opt")].find((b) => b.textContent === title);
      if (o && !o.disabled) o.click();
      return o;
    };
    const names = () => rows().map((r) => r.querySelector(".day-q__ct-name").textContent).join(",");
    const m = { start: rows().length };
    pickM("카카오톡");
    pickM("라인");
    m.afterTwo = names();
    m.selects = root.querySelectorAll(".day-q__field .day-combo").length - 1; // 국가번호 빼고 = 메신저 고르기 수
    m.rowShape = rows().every((r) => {
      const [n, i, x] = r.children;
      const same = Math.abs(n.getBoundingClientRect().top - i.getBoundingClientRect().top) < 8;
      return n.matches(".day-q__ct-name") && !n.querySelector("input") && i.matches(".ms-input") && x.matches(".day-q__ct-x") && same && !n.contains(i);
    });
    m.selectInRows = root.querySelectorAll(".day-q__ct .day-combo").length;
    const dup = pickM("카카오톡");
    m.dupBlocked = !!(dup && dup.disabled) && names() === m.afterTwo;
    st.pop = null;
    draw();
    root.querySelector(".day-q__ct .day-q__ct-x").click();
    m.afterX = names();
    pickM("위챗");
    m.beforeNone = names();
    pickM(NONE);
    m.afterNone = rows().length + ":" + root.querySelector("[data-messenger-pick] .day-combo__value").textContent;
    m.subTextAnswers = mq.answers.filter((a) => a.isSubText).length;
    res.messenger = m;
    document.body.setAttribute("data-check", JSON.stringify(res));
    Object.assign(st, JSON.parse(save));
  }
  if (!SHOT) {
    const nav = el("nav", "day-q__scenes");
    for (const [id, s] of Object.entries(S)) {
      const a = el("a", "", s.label);
      a.href = `?s=${id}`;
      if (id === sceneId) a.setAttribute("aria-current", "true");
      nav.append(a);
    }
    root.parentNode.insertBefore(nav, root);
  }
  draw();
  document.body.setAttribute("data-scene", sceneId);
  document.body.setAttribute("data-placed", JSON.stringify(Object.fromEntries(["basic", "p2", "p3", "p4"].map((k) => [k, onPage(k).length]))));
  document.body.setAttribute("data-badges", String(["basic", "p2", "p3", "p4"].reduce((n, k) => n + (k === "basic" ? 4 : onPage(k).filter(isReq).length), 0)));
  if (SHOT) document.body.setAttribute("data-h", String(document.documentElement.scrollHeight));
})();
