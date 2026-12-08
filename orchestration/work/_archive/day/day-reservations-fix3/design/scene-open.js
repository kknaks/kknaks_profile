// 정적 보기용 도우미 — 디자인 · 문구와 무관(기준판 assets/static-dialogs.js 와 같은 성격).
// 장면 파일이 <html data-scene-*> 로 적은 「열린 상태」를 불러온 뒤 한 번 재현한다 — day.js 의 실제 동작(누름 · 우클릭 · 마우스 이동)을 그대로 부른다.
//   data-scene-click  = 누를 단추 선택자(콤보 · 방 고르기 팝오버 열기)
//   data-scene-ctx    = 우클릭할 카드 선택자(카드 안 40% 지점)
//   data-scene-sub    = 우클릭 뒤 [동행 추가] 하위 메뉴에 넣을 <template data-scene-sub> (지금 판 — 조각은 file:// 에서 못 받으므로)
//   data-scene-hover  = 「열 제목|분」 — 그 열 · 그 시각 칸 위로 마우스를 올린다(빈 칸 [+])
(() => {
  const root = document.documentElement;
  const run = () => {
    const click = root.getAttribute("data-scene-click");
    if (click) document.querySelector(click)?.click();
    const ctx = root.getAttribute("data-scene-ctx");
    if (ctx) {
      const card = document.querySelector(ctx);
      if (card) {
        const b = card.getBoundingClientRect();
        const x = b.left + b.width * 0.5;
        const y = b.top + b.height * 0.4;
        card.dispatchEvent(new MouseEvent("contextmenu", { bubbles: true, cancelable: true, clientX: x, clientY: y, button: 2 }));
        if (root.hasAttribute("data-scene-sub")) {
          const row = document.querySelector('[data-day-res-ctx-do="companion"]');
          const sub = document.querySelector("[data-day-res-ctx-sub]");
          const tpl = document.querySelector("template[data-scene-sub]");
          if (row && sub && tpl) {
            row.setAttribute("aria-expanded", "true");
            sub.style.top = `${row.offsetTop}px`;
            sub.replaceChildren(tpl.content.cloneNode(true));
            sub.hidden = false;
            if (sub.getBoundingClientRect().right > window.innerWidth - 8) sub.classList.add("is-left");
          }
        }
      }
    }
    const hover = root.getAttribute("data-scene-hover");
    if (hover) {
      const [title, min] = hover.split("|");
      const col = [...document.querySelectorAll("[data-day-res-col]")].find((c) => c.getAttribute("data-day-res-col-title") === title);
      const sched = col?.closest("[data-day-res-sched]");
      if (col && sched) {
        const start = Number(sched.getAttribute("data-axis-start"));
        const b = col.getBoundingClientRect();
        const x = b.left + 40;
        const y = b.top + ((Number(min) - start) / 30) * 70 + 35;
        const t = document.elementFromPoint(x, y) || col;
        t.dispatchEvent(new MouseEvent("mousemove", { bubbles: true, clientX: x, clientY: y }));
      }
    }
  };
  window.addEventListener("load", () => setTimeout(run, 400));
})();
