"""정적 pages/<레일 폴더>/*.html 을 file:// 로 열어 스크린샷 — 렌더 확인(_check/). 네트워크 요청이 file:// 밖으로 나가면 기록한다.

    .venv/bin/python <이 폴더>/shoot_static.py --site <산출물 폴더> --out <산출물>/_check --pages a,b,c
"""

import argparse
import asyncio
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from cdp import Browser, Page  # noqa: E402


async def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--site", required=True, type=Path)
    ap.add_argument("--out", required=True, type=Path)
    ap.add_argument("--pages", required=True)
    args = ap.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    b = Browser()
    report = {}
    try:
        p = await Page.open(b)
        await p.send("Network.enable")
        for name in args.pages.split(","):
            p.events.clear()
            page = next((args.site / "pages").rglob(f"{name}.html"))  # 레일 폴더 안
            await p.goto(page.resolve().as_uri(), settle=1.0)
            await asyncio.sleep(0.5)
            await p.screenshot(args.out / f"{name}.png")
            urls = [e["params"]["request"]["url"] for e in p.events if e["method"] == "Network.requestWillBeSent"]
            failed = [e["params"].get("errorText") for e in p.events if e["method"] == "Network.loadingFailed"]
            report[name] = {"external": sorted({u for u in urls if not u.startswith(("file:", "data:"))}),
                            "requests": len(urls), "failed": len(failed)}
        await p.close()
    finally:
        b.close()
    (args.out / "static-render.json").write_text(json.dumps(report, ensure_ascii=False, indent=1) + "\n")
    print(json.dumps(report, ensure_ascii=False))


if __name__ == "__main__":
    asyncio.run(main())
