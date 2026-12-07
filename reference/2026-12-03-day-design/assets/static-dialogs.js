// 정적 보기용 도우미 — 디자인 · 문구와 무관.
// 1) 캡처 때 열려 있던 모달(<dialog open>)을 다시 모달로 띄운다.
// 2) 뜬 화면 파일(.html)을 가리키는 링크는 HTMX(hx-get) 가로채기 없이 그 파일로 이동한다(file:// 에서는 요청이 안 된다).
document.addEventListener("DOMContentLoaded", () => {
  document.querySelectorAll("dialog[open]").forEach((d) => {
    try { d.close(); d.showModal(); } catch (e) { /* 이미 모달 */ }
  });
});
window.addEventListener("click", (e) => {
  const a = e.target instanceof Element ? e.target.closest("a[href$='.html']") : null;
  if (!a || e.defaultPrevented || e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey) return;
  e.preventDefault();
  e.stopImmediatePropagation();
  location.href = a.href;
}, true);
