/* 원내 현황 공용 부품(design-55 — 시안 원본 hospital-board-v2 와 비교 파일 제안 열이 같은 코드):
 *   block(c) = 도면 방 칸 고객 블록 · card(c, attrs) = 고객 탭 / 예약 현황 원내 현황 카드 · panel(...) = 관리실 상세
 * 관리실 상세 = 고객 여정 기록표(조회 전용 · design-49)
 * hospital-board-v2.html S3 와 customer-card-compare.html #rooms ③ 제안이 같이 쓴다(비교 파일은 생성 때 이 파일을 그대로 넣음).
 * 원내 현황 전용 조회 부품 한 벌(hb-j 접두) — 기준판 토큰 · 글자 크기 · 배지(day-badge)만 쓴다. 누를 것 없음(닫기 제외).
 * 고객마다 섹션 넷 = 고객 · 상담 · 시술 · 직원(제목 = 카드 밖 · design-50). 시각 로그 없음 — 시간은 지금 상태 옆 n분 · 호출 n분만(design-51). 강조 = 이름 · 시술 이름 · 지금 상태만. */
(() => {
  const CSS = `
.hb-j { display: contents; } /* 섹션 제목 · 카드 = 바깥 목록(day-res-req__list · 간격 8)의 줄로 바로 — ② 와 같은 간격(design-50) */
.hb-j__sep { margin: 4px 0 0; border-top: 1px dashed var(--ms-gray-300); } /* 트윈 = 고객 사이 점선 */
/* 카드 = 고객 탭 ③ 카드(day-res-in-card) 그대로 — 아래는 그 카드의 지금 시안 덧붙임 값 복사(hospital-board-v2 .hb-sub · .hb-min)와 줄 꼴 보정만(design-51 · ref-room-detail-card.png) */
.hb-j__sec.day-res-in-card:hover { border-color: var(--ms-gray-300); } /* 조회 전용 = 호버 테두리 끔 */
.hb-j__sub { margin-left: 4px; color: var(--day-text-tertiary); font-size: 12px; font-weight: 400; }
.hb-j__min { flex: none; align-self: center; color: var(--day-text-tertiary); font-size: 12px; line-height: 1.3; font-variant-numeric: tabular-nums; }
.hb-j__kv0 { display: flex; flex-direction: column; gap: 2px; } /* 카드 맨 위 라벨-값 줄 묶음(구분선 없음) */
.hb-j__kvs { padding-top: 4px; border-top: 1px solid var(--ms-gray-200); } /* 구분선 아래 = day-res-in-card__kvs 값 그대로 */
.hb-j__memo { margin: 0; color: var(--day-text-secondary); font-size: 12px; line-height: 1.5; white-space: pre-wrap; overflow-wrap: anywhere; }
/* 시술 줄(design-52) = 카드 안 라벨-값 꼴 · 줄 사이 얇은 구분선 · 왼쪽 이름 말줄임 */
.hb-j__proc { display: flex; flex-direction: column; gap: 2px; }
.hb-j__proc + .hb-j__proc { padding-top: 4px; border-top: 1px solid var(--ms-gray-200); }
.day-res-in-card__kv > span.hb-j__pn { display: flex; align-items: baseline; gap: 6px; min-width: 0; color: var(--day-text-primary); }
.hb-j__pn > b { min-width: 0; overflow: hidden; font-weight: 500; text-overflow: ellipsis; }
.hb-j__pn > em { flex: none; color: var(--day-text-tertiary); font-style: normal; font-variant-numeric: tabular-nums; }
.hb-j__doc { display: flex; align-items: center; gap: 4px; color: var(--day-text-tertiary); font-size: 12px; line-height: 1.3; } /* 그 아래 회색 [원장] 이름 */
.day-res-in-card__kv > span.hb-j__left { display: flex; align-items: center; gap: 4px; color: var(--day-text-primary); } /* 직원 줄 왼쪽 = [직무] 이름 */
.day-res-in-card__kv > span.hb-j__right { display: flex; flex: none; align-items: center; gap: 4px; color: var(--day-text-primary); } /* 오른쪽 = 값 자리(기준판 kv > span flex:1 을 끔) */
.hb-j__none { color: var(--day-text-tertiary); font-size: 12px; }
/* 도면 방 칸 고객 블록(block · design-46 규칙) — 바깥 .hb-cust · .hb-cust__n · .hb-min 줄 꼴은 화면 쪽 칸 규칙 */
.hb-cust.hb-rule { gap: 3px; }
.hb-rule .hb-rule__st { color: var(--day-res-c); }
.hb-cust.hb-rule p.hb-rule__row { flex-wrap: wrap; gap: 2px 6px; }
.hb-rule .hb-rule__n { flex: none; color: var(--day-text-primary); }
/* 고객 머리 한 벌(design-59) — 방 칸 블록 머리와 같은 줄 · 같은 글자 크기(방 칸 .hb-cust p · __n · .hb-min 값 그대로)를 칸 밖(고객 탭 카드 · 방 상세 고객 카드)에서도 */
.hb-j__full { margin-top: -4px; overflow: hidden; color: var(--day-text-tertiary); font-size: 12px; line-height: 1.3; text-overflow: ellipsis; white-space: nowrap; } /* 카드 2줄 영문 성명(design-60) */
.hb-head { display: flex; flex: none; flex-direction: column; gap: 3px; }
.hb-head p { display: flex; align-items: center; gap: 4px; min-width: 0; margin: 0; font-size: 12px; line-height: 1.3; white-space: nowrap; }
.hb-head .hb-cust__n { overflow: hidden; color: var(--day-text-tertiary); }
.hb-head .hb-cust__n > b { color: var(--day-text-primary); font-weight: 500; }
.hb-head .hb-cust__n > span { overflow: hidden; text-overflow: ellipsis; }
.hb-head .hb-min { flex: none; color: var(--day-text-tertiary); font-size: 12px; line-height: 1.3; font-variant-numeric: tabular-nums; }
`;
  if (!document.getElementById("hb-journey-css")) { const st = document.createElement("style"); st.id = "hb-journey-css"; st.textContent = CSS; document.head.appendChild(st); }

  const esc = (t) => String(t ?? "").replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
  const won = (n) => `${Number(n || 0).toLocaleString("ko-KR")} 원`;
  const ST = { reception: ["접수", "reception"], consultation_waiting: ["상담 대기", "consultation-waiting"], consultation: ["상담 진행", "consultation"], procedure_waiting: ["시술 대기", "procedure-waiting"], procedure: ["시술 진행", "procedure"], procedure_done: ["귀가 대기", "procedure-done"] };
  // 시술 줄 상태 = 시술 현황 줄 글자(ui.html proc_row) · 배지 색 = 기준판 배지 색
  const PST = { wait: ["준비중", "day-badge--gray"], called: ["호출", "day-badge--primary"], accepted: ["준비중", "day-badge--gray"], progress: ["진행", "day-badge--proc"], done: ["완료", "day-badge--gone"] }; // 상태 넷만(design-51) — 수락 완료(아직 시작 전) = 준비중
  const job = (j) => `<span class="day-badge day-badge--solid day-badge--gray">${esc(j)}</span>`;
  const kv = (l, v, cls = "") => `<span class="day-res-in-card__kv${cls ? " " + cls : ""}">${l}${v}</span>`;
  // 섹션 제목 = 카드 밖 위 — ② 변경안 제목 부품 그대로(hb-det-sub) · 카드 = day-res-in-card(design-50 · 51)
  const sec = (title, inner) => `<p class="hb-det-sub">${title}</p><div class="day-res-in-card hb-j__sec">${inner || '<span class="hb-j__none">—</span>'}</div>`;
  const callBadge = (m) => `<span class="day-badge day-badge--solid day-badge--primary">호출 ${m}분</span>`;
  const staffTxt = (c) => [c.counselor && `${c.counselor} 실장`, ...c.doctors.map((d) => `${d} 원장`)].filter(Boolean).join(" · ");

  /* 직원이 지금 이 방(이 고객)에서 하는 일(design-53) — 「근무 중」 없음. 하는 일 없으면 null(배지 없이 [직무] 이름만)
     원장 = 진행 중 시술 담당이면 시술 중 n분 · 상담 진행이면 상담 중 n분 / 실장 = 상담 진행이면 상담 중 n분
     간호 · 관리 등 = 시술 대기 = 준비 중 · 시술 진행 = 시술 중 n분 · n = 지금 상태 지난 분 */
  function activity(c, p) {
    const procs = (c.journey && c.journey.procs) || [];
    if (p.job === "원장") return procs.some((x) => x.st === "progress" && x.doc === p.name) ? `시술 중 ${c.min}분` : c.step === "consultation" ? `상담 중 ${c.min}분` : null;
    if (p.job === "실장") return c.step === "consultation" ? `상담 중 ${c.min}분` : null;
    return c.step === "procedure" ? `시술 중 ${c.min}분` : null; // 시술 대기 = 붙은 사람 없음(design-55)
  }
  /* 지금 방에 붙은 사람(design-55 · 사용자 확정) — 방 칸 · 방 상세 직원 공용
     상담 대기 = [실장] 배정 상담사 · 상담 진행 = [실장] + 원장 상담이면 [원장] · 시술 대기 = 없음(호출 원장 · 준비 간호 안 보임)
     시술 진행 = 붙은 사람([원장] 시술 원장 · [간호]/[피부관리] 시작한 사람 · 둘 다면 둘 다 = present) · 귀가 대기 · 접수 = 없음 */
  function attached(c) {
    if (c.step === "consultation_waiting") return c.counselor ? [{ job: "실장", name: c.counselor }] : [];
    if (c.step === "consultation") return [c.counselor && { job: "실장", name: c.counselor }, ...c.doctors.map((d) => ({ job: "원장", name: d }))].filter(Boolean);
    if (c.step === "procedure") return c.present || [];
    return [];
  }
  const actBadge = (c, p) => { const a = activity(c, p); return a ? `<span class="day-badge day-badge--solid day-badge--gray">${a}</span>` : ""; };
  function journey(c, room, o) {
    const J = c.journey || {};
    // 고객 = 고객 탭 ③ 카드 그대로(머리 줄 이름 + 성명 · 수납 필요 · 상태 · n분 / 방 / 국적 / 구분선 · 상담 · 총 합계 · 수납 필요 · 수납 완료)
    const badge = c.due > 0 ? '<span class="day-badge day-badge--red day-badge--outline">수납 필요</span>' : "";
    const cust = `<span class="day-res-in-card__t"><b class="day-res-in-card__name">${esc(c.kname)}<span class="hb-j__sub">${esc(c.full)}</span></b>${badge}<span class="day-res-in-card__st day-res-c--${ST[c.step][1]}">${ST[c.step][0]}</span><span class="hb-j__min">${c.min}분</span></span>` +
      `<span class="day-res-in-card__l">${esc([room, c.nat].filter(Boolean).join(" / "))}</span>` +
      (c.step === "reception" ? "" : `<span class="day-res-in-card__kvs">${kv("<span>상담</span>", `<b>${esc(staffTxt(c) || "미정")}</b>`)}${kv("<span>총 합계</span>", `<b>${won(c.amount)}</b>`)}${kv("<span>수납 필요</span>", `<b${c.due > 0 ? ' class="is-due"' : ""}>${won(c.due)}</b>`)}${kv("<span>수납 완료</span>", `<b>${won((c.amount || 0) - (c.due || 0))}</b>`)}</span>`);
    // 상담 = 실장 · 원장(상담했으면) 라벨-값 줄 / 구분선 아래 오더 메모 글
    const t = J.t || {};
    const top = (c.counselor ? kv("<span>실장</span>", `<b>${esc(c.counselor)}</b>`) : "") + (t.dc ? c.doctors.map((d) => kv("<span>원장</span>", `<b>${esc(d)}</b>`)).join("") : "");
    const con = (top ? `<span class="hb-j__kv0">${top}</span>` : "") + (J.memo ? `<span class="${top ? "day-res-in-card__kvs hb-j__kvs" : ""}"><p class="hb-j__memo">${esc(J.memo)}</p></span>` : "");
    // 시술 = 상담 · 직원과 같은 카드 꼴(design-52 · 표 버림) — 오늘 받는 시술만(예약 상세 「오늘 ✓」 줄 · x.today !== false). 남은 시술 먼저 · 완료 아래
    //   줄 = 왼쪽 상품명 – 진료항목(볼드 · 말줄임) + 회차 n/m회(회색) · 오른쪽 상태 배지(예약 상세 상태 글자 시술 전 / 시술 중 / 시술 종료) · 그 아래 회색 [원장] 이름 · 줄 사이 얇은 구분선
    const today = (J.procs || []).filter((x) => x.today !== false);
    const ps = today.filter((x) => x.st !== "done").concat(today.filter((x) => x.st === "done"));
    const TAG = (x) => x.st === "progress" ? ["시술 중", true] : x.st === "done" ? ["시술 종료", false] : ["시술 전", true];
    const pname = (x) => x.med && x.med !== x.n ? `${x.n} – ${x.med}` : x.n;
    const pr = ps.map((x) => { const [tg, on] = TAG(x);
      return `<div class="hb-j__proc"><span class="day-res-in-card__kv"><span class="hb-j__pn" title="${esc(pname(x))}"><b>${esc(pname(x))}</b>${x.rt ? `<em>${x.rc}/${x.rt}회</em>` : ""}</span><span class="hb-j__right"><em class="day-res-dt__tag${on ? " is-on" : ""}">${tg}</em></span></span>` +
        (x.doc ? `<span class="hb-j__doc">${job("원장")}${esc(x.doc)}</span>` : "") + "</div>"; }).join("");
    // 직원 = 줄마다 왼쪽 [직무] 이름 · 오른쪽 상태 배지(호출 원장 = 호출 n분)
    const left = (j, n) => `<span class="hb-j__left">${job(j)}${esc(n)}</span>`;
    const rows = attached(c).map((p) => kv(left(p.job, p.name), `<span class="hb-j__right">${actBadge(c, p)}</span>`)); // 붙은 사람 + 하는 일(design-55 · 호출 · 준비 중 없음)
    const stf = rows.length ? `<span class="hb-j__kv0">${rows.join("")}</span>` : "";
    return `<div class="hb-j"><p class="hb-det-sub">고객</p>${headCard(c, room, ' data-hb-cust-head=""')}${sec("상담", con)}${sec("시술", pr)}${sec("직원", stf)}</div>`;
  }

  /* 도면 방 칸 고객 블록(사용자 확정 12-08 · hb-fix-1 ⑥ · 구현 hospital_board_plan.html 과 같은 순서):
     이름 볼드 | 국적 회색 / 영문 성명 / [수납 필요](있을 때 · 고객 탭 카드와 같은 판정 payment_due) / 상태 큰 배지 + n분 / 지금 방에 붙은 사람 [직무] 이름(한 줄 한 명 · 호출 표시 없음) */
  /* 고객 머리 한 벌(design-59 · 사용자): 방 칸 블록 · 고객 탭 카드 · 방 상세 고객 카드 세 곳이 같은 줄 */
  const headLines = (c) => `<p class="hb-cust__n"><b>${esc(c.kname)}</b><span>${esc(c.nat)}</span></p><p class="hb-cust__n"><span>${esc(c.full)}</span></p>` +
      (c.due > 0 ? '<p><span class="day-badge day-badge--red day-badge--outline">수납 필요</span></p>' : "") +
      `<p><span class="day-badge day-badge--l day-badge--solid hb-rule__st day-res-c--${ST[c.step][1]}">${ST[c.step][0]}</span><span class="hb-min">${c.min}분</span></p>`;
  /* 카드 = 고객 머리 + 방 줄(접수 = 예약 시각 / 방) + 구분선 + 상담 · 총 합계 · 수납 필요 · 수납 완료(접수 없음) — 고객 탭 · 예약 현황 원내 현황 · 방 상세 고객 카드 공용 */
  function headCard(c, room = c.room, attrs = "") {
    const l = [c.step === "reception" ? c.reserved : null, room].filter(Boolean).join(" / ");
    // design-60 정정(사용자 확정): 배지 자리는 원래대로(1줄 오른쪽 [수납 필요] [상태] n분) · 이름 줄만 방 칸과 같게 = 이름(볼드) | 국적(회색) / 2줄 영문 성명(회색) / 3줄 방(국적 빠짐)
    const pay = c.due > 0 ? '<span class="day-badge day-badge--red day-badge--outline">수납 필요</span>' : "";
    return `<div class="day-res-in-card"${attrs}><span class="day-res-in-card__t"><b class="day-res-in-card__name">${esc(c.kname)}<span class="hb-j__sub">${esc(c.nat)}</span></b>${pay}<span class="day-res-in-card__st day-res-c--${ST[c.step][1]}">${ST[c.step][0]}</span><span class="hb-j__min">${c.min}분</span></span>` +
      `<span class="hb-j__full">${esc(c.full)}</span>` + (l ? `<span class="day-res-in-card__l">${esc(l)}</span>` : "") +
      (c.step === "reception" ? "" : `<span class="day-res-in-card__kvs">${kv("<span>상담</span>", `<b>${esc(staffTxt(c) || "미정")}</b>`)}${kv("<span>총 합계</span>", `<b>${won(c.amount)}</b>`)}${kv("<span>수납 필요</span>", `<b${c.due > 0 ? ' class="is-due"' : ""}>${won(c.due)}</b>`)}${kv("<span>수납 완료</span>", `<b>${won((c.amount || 0) - (c.due || 0))}</b>`)}</span>`) + "</div>";
  }
  function block(c) {
    return `<div class="hb-cust hb-rule">${headLines(c)}` +
      attached(c).map((x) => `<p class="hb-rule__row">${job(x.job)}<span class="hb-rule__n">${esc(x.name)}</span></p>`).join("") + "</div>";
  }
  /* 고객 탭 · 예약 현황 원내 현황 카드(기존 inhouse_card + 덧붙인 칸 · design-36 ~ 41): 이름 + 성명 · 수납 필요(수납 완료 배지 없음) · 상태 · n분 / (접수면 예약 시각 /) 방 / 국적 / 상담 · 총 합계 · 수납 필요 · 수납 완료(상담 단계부터 늘) */
  function card(c, attrs = "") {
    const badge = c.due > 0 ? '<span class="day-badge day-badge--red day-badge--outline">수납 필요</span>' : "";
    const l = [c.step === "reception" ? c.reserved : null, c.room, c.nat].filter(Boolean).join(" / ");
    return `<div class="day-res-in-card"${attrs}><span class="day-res-in-card__t"><b class="day-res-in-card__name">${esc(c.kname)}<span class="hb-j__sub">${esc(c.full)}</span></b>${badge}<span class="day-res-in-card__st day-res-c--${ST[c.step][1]}">${ST[c.step][0]}</span><span class="hb-j__min">${c.min}분</span></span>` +
      `<span class="day-res-in-card__l">${esc(l)}</span>` +
      (c.step === "reception" ? "" : `<span class="day-res-in-card__kvs">${kv("<span>상담</span>", `<b>${esc(staffTxt(c) || "미정")}</b>`)}${kv("<span>총 합계</span>", `<b>${won(c.amount)}</b>`)}${kv("<span>수납 필요</span>", `<b${c.due > 0 ? ' class="is-due"' : ""}>${won(c.due)}</b>`)}${kv("<span>수납 완료</span>", `<b>${won((c.amount || 0) - (c.due || 0))}</b>`)}</span>`) + "</div>";
  }
  /* 관리실 상세 패널 */
  function panel(room, cs, o = {}) {
    cs = [...cs].sort((a, b) => b.min - a.min);
    const used = o.used ?? (cs.length && cs.every((c) => c.step === "procedure_done") ? "" : '<span class="day-badge day-badge--primary day-badge--solid">사용 중</span>');
    return `<section class="day-res-req" aria-label="관리실 상세"><h3 class="day-res-req__title hb-det-title"><span>${esc(room)}</span>${used}<button type="button" class="ms-btn ms-btn--gray ms-btn--ss" ${o.closeAttr || ""}>닫기</button></h3>` +
      `<div class="day-res-req__list">${cs.map((c) => journey(c, room, o)).join('<div class="hb-j__sep"></div>')}${o.hold ? `<div class="hb-slot" style="margin: 0">점유 중 · ${esc(o.hold)}</div>` : ""}</div></section>`;
  }
  window.HB_JOURNEY = { panel, journey, activity, actBadge, attached, block, card, headCard, headLines };
})();
