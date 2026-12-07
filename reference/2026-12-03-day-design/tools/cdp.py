"""헤드리스 Chrome 을 DevTools 프로토콜로 몬다 — 설치 없이 websockets 만 쓴다."""

import asyncio
import base64
import itertools
import json
import os
import shutil
import subprocess
import tempfile
import time
import urllib.request
from pathlib import Path
from typing import Any

import websockets

CHROME = os.environ.get(
    "CHROME_BIN", "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")


class Browser:
    def __init__(self, width: int = 1440, height: int = 900) -> None:
        self.width, self.height = width, height
        self.profile = Path(tempfile.mkdtemp(prefix="day-design-chrome-"))
        self.proc = subprocess.Popen(
            [CHROME, "--headless=new", "--remote-debugging-port=0", f"--user-data-dir={self.profile}",
             f"--window-size={width},{height}", "--no-first-run", "--no-default-browser-check",
             "--disable-extensions", "--disable-background-networking", "--disable-sync",
             "--metrics-recording-only", "--disable-component-update", "--hide-scrollbars",
             "--proxy-server=http://127.0.0.1:9", "--proxy-bypass-list=127.0.0.1;localhost",
             "--allow-file-access-from-files", "about:blank"],
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        port_file = self.profile / "DevToolsActivePort"
        for _ in range(200):
            if port_file.exists() and port_file.read_text().strip():
                break
            time.sleep(0.05)
        self.port = int(port_file.read_text().split()[0])

    def new_page(self) -> str:
        req = urllib.request.Request(f"http://127.0.0.1:{self.port}/json/new?about:blank", method="PUT")
        opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
        return json.loads(opener.open(req).read())["webSocketDebuggerUrl"]

    def close(self) -> None:
        self.proc.terminate()
        try:
            self.proc.wait(timeout=10)
        except subprocess.TimeoutExpired:
            self.proc.kill()
        shutil.rmtree(self.profile, ignore_errors=True)


class Page:
    def __init__(self, ws: Any, width: int, height: int) -> None:
        self.ws = ws
        self.ids = itertools.count(1)
        self.pending: dict[int, asyncio.Future[Any]] = {}
        self.events: list[dict[str, Any]] = []
        self.width, self.height = width, height
        self.reader = asyncio.create_task(self._read())

    @classmethod
    async def open(cls, browser: Browser) -> "Page":
        ws = await websockets.connect(browser.new_page(), max_size=256 * 1024 * 1024, proxy=None)
        page = cls(ws, browser.width, browser.height)
        await page.send("Page.enable")
        await page.send("Runtime.enable")
        await page.send("Emulation.setDeviceMetricsOverride", width=browser.width, height=browser.height,
                        deviceScaleFactor=1, mobile=False)
        await page.send("Emulation.setTimezoneOverride", timezoneId="Asia/Seoul")
        return page

    async def _read(self) -> None:
        async for raw in self.ws:
            msg = json.loads(raw)
            if "id" in msg and msg["id"] in self.pending:
                fut = self.pending.pop(msg["id"])
                if "error" in msg:
                    fut.set_exception(RuntimeError(msg["error"]))
                else:
                    fut.set_result(msg.get("result"))
            elif "method" in msg:
                self.events.append(msg)

    async def send(self, method: str, **params: Any) -> Any:
        i = next(self.ids)
        fut: asyncio.Future[Any] = asyncio.get_running_loop().create_future()
        self.pending[i] = fut
        await self.ws.send(json.dumps({"id": i, "method": method, "params": params}))
        return await asyncio.wait_for(fut, 60)

    async def eval(self, expression: str) -> Any:
        res = await self.send("Runtime.evaluate", expression=expression, awaitPromise=True,
                              returnByValue=True, userGesture=True)
        if res.get("exceptionDetails"):
            raise RuntimeError(f"JS error: {res['exceptionDetails'].get('exception', {}).get('description') or res['exceptionDetails']}")
        return res["result"].get("value")

    async def goto(self, url: str, settle: float = 0.6) -> None:
        self.events.clear()
        await self.send("Page.navigate", url=url)
        for _ in range(300):
            await asyncio.sleep(0.05)
            if any(e["method"] == "Page.loadEventFired" for e in self.events):
                break
        await self.idle(settle)

    async def idle(self, settle: float = 0.5, timeout: float = 15) -> None:
        """htmx 요청 · fetch 가 끝나고 DOM 이 잠잠해질 때까지."""
        try:
            await self._install_idle()
        except RuntimeError:
            await asyncio.sleep(0.3)
            await self._install_idle()
        end = time.monotonic() + timeout
        while time.monotonic() < end:
            try:
                st = await self.eval("window.__dd ? ({n: window.__dd.n, q: Date.now() - window.__dd.t, "
                                     "r: document.readyState}) : null")
            except RuntimeError:
                st = None
            if st is None:
                await asyncio.sleep(0.2)
                try:
                    await self._install_idle()
                except RuntimeError:
                    pass
                continue
            if st["n"] <= 0 and st["q"] >= settle * 1000 and st["r"] == "complete":
                return
            await asyncio.sleep(0.1)

    async def _install_idle(self) -> None:
        await self.eval("""(() => { if (window.__dd) return; window.__dd = {n: 0, t: Date.now()};
          new MutationObserver(() => { window.__dd.t = Date.now(); }).observe(document, {subtree: true, childList: true, attributes: true, characterData: true});
          const f = window.fetch; window.fetch = (...a) => { window.__dd.n++; return f(...a).finally(() => { window.__dd.n--; window.__dd.t = Date.now(); }); };
          document.addEventListener('htmx:beforeRequest', () => { window.__dd.n++; });
          document.addEventListener('htmx:afterRequest', () => { window.__dd.n--; window.__dd.t = Date.now(); });
        })()""")

    async def click(self, selector: str, settle: float = 0.6, index: int = 0) -> None:
        ok = await self.eval(f"""(() => {{ const el = document.querySelectorAll({json.dumps(selector)})[{index}];
            if (!el) return false; el.scrollIntoView({{block: 'center'}}); el.click(); return true; }})()""")
        if not ok:
            raise LookupError(f"no element: {selector}[{index}]")
        await self.idle(settle)

    async def point(self, selector: str, fx: float = 0.5, fy: float = 0.5, button: str = "left",
                    index: int = 0, settle: float = 0.6) -> None:
        """실제 마우스 입력 — 요소 안의 (fx, fy) 지점(1 이하 = 비율 · 1 초과 = px)."""
        r = await self.eval(f"""(() => {{ const el = document.querySelectorAll({json.dumps(selector)})[{index}];
            if (!el) return null; el.scrollIntoView({{block: 'nearest'}}); const b = el.getBoundingClientRect();
            return {{x: b.left, y: b.top, w: b.width, h: b.height}}; }})()""")
        if not r:
            raise LookupError(f"no element: {selector}[{index}]")
        x = r["x"] + (fx * r["w"] if fx <= 1 else fx)
        y = r["y"] + (fy * r["h"] if fy <= 1 else fy)
        for kind in ("mouseMoved", "mousePressed", "mouseReleased"):
            await self.send("Input.dispatchMouseEvent", type=kind, x=x, y=y, button=button,
                            buttons=0 if kind == "mouseMoved" else (2 if button == "right" else 1),
                            clickCount=0 if kind == "mouseMoved" else 1)
        await self.idle(settle)

    async def exists(self, selector: str) -> bool:
        return bool(await self.eval(f"!!document.querySelector({json.dumps(selector)})"))

    async def html(self) -> str:
        return await self.eval("'<!DOCTYPE html>\\n' + document.documentElement.outerHTML")

    async def screenshot(self, path: Path, full: bool = False) -> None:
        params: dict[str, Any] = {"format": "png"}
        if full:
            h = await self.eval("Math.max(document.documentElement.scrollHeight, document.body.scrollHeight)")
            params["clip"] = {"x": 0, "y": 0, "width": self.width, "height": min(int(h), 6000), "scale": 1}
            params["captureBeyondViewport"] = True
        data = await self.send("Page.captureScreenshot", **params)
        path.write_bytes(base64.b64decode(data["data"]))

    async def close(self) -> None:
        self.reader.cancel()
        await self.ws.close()
