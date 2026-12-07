"""떠 있는 기준판 앱(serve.py)에서 화면 · 상태별 완성 DOM 을 받는다.

    .venv/bin/python <이 폴더>/capture.py --work <serve 의 work> --out <work>/raw [--only id,id] [--phase natural|shifted]

- 화면은 실제 브라우저(헤드리스 Chrome)에서 실제 링크 · 버튼을 눌러 연다. HX 조각 · 모달 · 탭이 페이지에
  끼워진 뒤의 document 를 그대로 저장한다(raw/<id>.html) · 같은 이름의 스크린샷(raw/<id>.png).
- 상태 목록은 states.py. 대상 id(방문 · 고객 · 요청)는 DB 에서 고른다(targets.py).
"""

import argparse
import asyncio
import json
import re
import sys
import traceback
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from cdp import Browser, Page  # noqa: E402
from states import STATES  # noqa: E402
from targets import load_targets  # noqa: E402


async def login_staff(page: Page, origin: str, cred: dict[str, str]) -> None:
    await page.goto(origin + "/login")
    await page.eval(
        "(() => { const f = document.querySelector('form[action=\"/login\"]');"
        f" f.email.value = {json.dumps(cred['email'])}; f.password.value = {json.dumps(cred['password'])};"
        " f.requestSubmit ? f.requestSubmit() : f.submit(); })()")
    for _ in range(100):
        await asyncio.sleep(0.1)
        if "/login" not in (await page.eval("location.pathname")):
            break
    await page.idle()


ENV: dict[str, str] = {}


def fill(s: str, t: dict[str, str]) -> str:
    return re.sub(r"\{(\w+)\}", lambda m: str(t.get(m.group(1), m.group(0))), s)


async def run_actions(page: Page, actions: list[tuple], t: dict[str, str]) -> None:
    for act in actions:
        kind, *args = act
        args = [fill(a, t) if isinstance(a, str) else a for a in args]
        if kind == "click":
            await page.click(args[0], index=args[1] if len(args) > 1 else 0)
        elif kind == "point":
            sel, fx, fy, *rest = args
            await page.point(sel, fx, fy, button=rest[0] if rest else "left")
        elif kind == "publish":
            # 앱의 판 신호 채널에 실제 메시지(예: kos_failed)를 보낸다 — 열린 화면의 SSE 가 받아 그린다
            import redis.asyncio as aioredis

            client = aioredis.from_url(ENV["REDIS_URL"])
            await client.publish(f"day:board:{t['hospital']}", fill(args[0], t))
            await client.aclose()
            await asyncio.sleep(1.5)
            await page.idle()
        elif kind == "js":
            await page.eval(args[0])
            await page.idle()
        elif kind == "wait":
            for _ in range(150):
                if await page.exists(args[0]):
                    break
                await asyncio.sleep(0.1)
            else:
                raise LookupError(f"timeout waiting {args[0]}")
            await page.idle()
        elif kind == "sleep":
            await asyncio.sleep(float(args[0]))
        elif kind == "idle":
            await page.idle(float(args[0]) if args else 0.8)
        else:
            raise ValueError(kind)


async def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--work", required=True, type=Path)
    ap.add_argument("--out", required=True, type=Path)
    ap.add_argument("--only", default="")
    ap.add_argument("--phase", default="natural")
    args = ap.parse_args()
    origin = json.loads((args.work / "run.json").read_text())["origin"]
    ENV.update(json.loads((args.work / "environment.json").read_text()))
    login = json.loads((args.work / "login.json").read_text())
    t = await load_targets(args.work, args.phase)
    (args.out).mkdir(parents=True, exist_ok=True)
    (args.out / f"targets-{args.phase}.json").write_text(json.dumps(t, ensure_ascii=False, indent=1))
    only = {s for s in args.only.split(",") if s}
    states = [s for s in STATES if s.get("phase", "natural") == args.phase and (not only or s["id"] in only)]
    browser = Browser()
    results = []
    try:
        staff = await Page.open(browser)
        await login_staff(staff, origin, login["staff"])
        for s in states:
            page = staff
            fresh = None
            try:
                if s.get("auth") in ("none", "agency", "limited"):
                    fresh = Browser()
                    page = await Page.open(fresh)
                    if s["auth"] == "limited":
                        await login_staff(page, origin, login["limited"])
                    if s["auth"] == "agency":
                        await page.goto(origin + "/agency")
                        await page.eval(AGENCY_LOGIN.format(**login["agency"]))
                        await asyncio.sleep(1.5)
                        await page.idle()
                await page.goto(origin + fill(s["url"], t), settle=float(s.get("settle", 0.8)))
                await run_actions(page, s.get("actions", []), t)
                if s.get("scroll_top", True):
                    await page.eval("window.scrollTo(0, 0)")
                (args.out / f"{s['id']}.html").write_text(await page.html())
                await page.screenshot(args.out / f"{s['id']}.png")
                results.append({"id": s["id"], "ok": True, "url": fill(s["url"], t)})
                print("ok  ", s["id"], flush=True)
            except Exception as exc:  # noqa: BLE001
                results.append({"id": s["id"], "ok": False, "error": f"{type(exc).__name__}: {exc}"})
                print("FAIL", s["id"], type(exc).__name__, exc, flush=True)
                traceback.print_exc(limit=1)
            finally:
                if fresh is not None:
                    await page.close()
                    fresh.close()
        await staff.close()
    finally:
        browser.close()
    prev = args.out / "results.json"
    merged = {r["id"]: r for r in (json.loads(prev.read_text()) if prev.exists() else [])}
    merged.update({r["id"]: r for r in results})
    prev.write_text(json.dumps(list(merged.values()), ensure_ascii=False, indent=1))


AGENCY_LOGIN = """(async () => {{
  const id = document.querySelector('input[name=login_id], input[name=loginId], input[autocomplete=username]');
  const pw = document.querySelector('input[type=password]');
  const set = (el, v) => {{ el.value = v; el.dispatchEvent(new Event('input', {{bubbles: true}})); }};
  set(id, {login_id!r}); set(pw, {password!r});
  (pw.form.querySelector('button[type=submit]') || pw.form.querySelector('button')).click();
}})()"""


if __name__ == "__main__":
    asyncio.run(main())
