"""장면마다 캡처 → shots/<장면>-before.png · -after.png · 크기 측정 → shots/measure.json

    python3 _shoot.py [장면 ...]

헤드리스 Chrome 은 기준판 tools/cdp.py 를 읽기만 해서 쓴다(기준판 수정 없음).
창 = 1440 × H. H = 1300(기본 · 모달 전체가 스크롤 없이 보이게 → <장면>-before.png) · SHOT_H=900 이면 <장면>-before-900.png(노트북 화면 · 왼쪽 칸 스크롤).
"""

import asyncio
import json
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[3] / "reference/2026-12-03-day-design/tools"))
from cdp import Browser, Page  # noqa: E402

SCENES = ["M1", "M2", "M3", "M4", "M5", "M6", "M7a", "M7b", "M8"]
H = int(os.environ.get("SHOT_H", "1300"))

MEASURE = """(() => {
  const r = (el) => { if (!el) return null; const b = el.getBoundingClientRect(); return {x: Math.round(b.x), y: Math.round(b.y), w: Math.round(b.width), h: Math.round(b.height)}; };
  const d = document.querySelector('#reservation-detail');
  const L = d.querySelector('.day-res-dt__left');
  const res = [...L.querySelectorAll('.day-res-dt__sec')].find((s) => s.querySelector('h4')?.textContent === '예약 정보');
  return {
    modal: r(d), left: r(L), left_scroll: L.scrollHeight, left_client: L.clientHeight,
    memo_sec: r(d.querySelector('[data-scene-memo]')),
    res_sec: r(res),
    mbox: r(d.querySelector('.day-res-dt__mbox')),
  };
})()"""


async def main() -> None:
    want = sys.argv[1:] or SCENES
    out = HERE / "shots"
    out.mkdir(exist_ok=True)
    mpath = out / f"measure-{H}.json"
    measure = json.loads(mpath.read_text()) if mpath.exists() else {}
    b = Browser(1440, H)
    try:
        p = await Page.open(b)
        for sc in want:
            for side in ("before", "after"):
                await p.goto((HERE / f"{sc}-{side}.html").as_uri(), settle=0.8)
                await asyncio.sleep(1.8)
                # data-scene-click(팝오버 열기) — day.js 가 뜬 뒤 실제 단추를 누른다
                await p.eval("(() => { const s = document.documentElement.getAttribute('data-scene-click'); const b = s && document.querySelector(s); if (b && b.getAttribute('aria-expanded') !== 'true') b.click(); })()")
                await asyncio.sleep(0.6)
                suffix = "" if H == 1300 else f"-{H}"
                await p.screenshot(out / f"{sc}-{side}{suffix}.png")
                measure[f"{sc}-{side}"] = await p.eval(MEASURE)
        await p.close()
    finally:
        b.close()
    mpath.write_text(json.dumps(measure, ensure_ascii=False, indent=1) + "\n")
    print("shot", want, H)


if __name__ == "__main__":
    asyncio.run(main())
