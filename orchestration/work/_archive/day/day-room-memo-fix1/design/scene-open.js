// 정적 보기용 도우미 — 디자인 · 문구와 무관(기준판 assets/static-dialogs.js 와 같은 성격 · fix3 scene-open.js 에서 「누르기」만).
// 장면 파일이 <html data-scene-click> 로 적은 단추를 불러온 뒤 한 번 누른다 — day.js 의 실제 팝오버 동작을 그대로 부른다.
(() => {
  const root = document.documentElement;
  const run = () => {
    const click = root.getAttribute("data-scene-click");
    if (click) document.querySelector(click)?.click();
  };
  window.addEventListener("load", () => setTimeout(run, 1500));
})();
