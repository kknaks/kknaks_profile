"""장면마다 1440×900 캡처 → shots/<장면>-before.png · -after.png · D1 ↔ D2 크기 비교(px) → shots/measure.json

    python3 _shoot.py [장면 ...]

헤드리스 Chrome 은 기준판 tools/cdp.py 를 읽기만 해서 쓴다(기준판 수정 없음).
"""

import asyncio
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[3] / "reference/2026-12-03-day-design/tools"))
from cdp import Browser, Page  # noqa: E402

SCENES = ["A1", "A2", "A3", "B1", "C1", "C2", "D1", "D2", "D3", "D4", "D5", "D6", "D7",
          "H1", "H2", "H3", "H3b", "H3c", "H3d", "H4", "H5", "H5b", "H6", "H7", "H8"]

MEASURE = """(() => {
  const r = (el) => { if (!el) return null; const b = el.getBoundingClientRect(); return {x: +b.x.toFixed(2), y: +b.y.toFixed(2), w: +b.width.toFixed(2), h: +b.height.toFixed(2)}; };
  const d = document.querySelector('#reservation-detail');
  return {
    modal: r(d),
    left: r(d.querySelector('.day-res-dt__left')),
    head: r(d.querySelector('.day-res-dt__left .day-res-dt__h')),
    rows: [...d.querySelectorAll('.day-res-dt__left .day-res-dt__kv')].map((e) => [e.querySelector('.day-res-dt__k').textContent, r(e)]),
    memo: r(d.querySelector('.day-res-dt__mbox')),
    foot: r(d.querySelector('.day-res-dt__foot')),
  };
})()"""


async def main() -> None:
    want = sys.argv[1:] or SCENES
    out = HERE / "shots"
    out.mkdir(exist_ok=True)
    b = Browser(1440, 900)
    measure = {}
    try:
        p = await Page.open(b)
        for sc in want:
            for side in ("before", "after"):
                await p.goto((HERE / f"{sc}-{side}.html").as_uri(), settle=0.8)
                await asyncio.sleep(1.2)
                await p.screenshot(out / f"{sc}-{side}.png")
                if sc in ("D1", "D2"):
                    measure[f"{sc}-{side}"] = await p.eval(MEASURE)
        await p.close()
    finally:
        b.close()
    if measure:
        (out / "measure.json").write_text(json.dumps(measure, ensure_ascii=False, indent=1) + "\n")
    print("shot", want)


if __name__ == "__main__":
    asyncio.run(main())
