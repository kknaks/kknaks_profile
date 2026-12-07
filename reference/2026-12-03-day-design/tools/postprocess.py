"""raw/<id>.html(실제 앱에서 받은 완성 DOM) → pages/<레일 폴더>/<id>.html(정적 · 서로 열림 · 외부 요청 0).

마지막에 layout.place 가 평면 결과를 사이드 레일(menu.py RAIL · TABS) 기준 폴더로 옮기고 상대 경로를 다시 쓴다.

    python3 <이 폴더>/postprocess.py --raw <work>/raw --out <산출물 폴더> --code <코드 워크트리>

- 에셋: /static/<파일>?v=… → ../assets/<파일>(코드 워크트리 backend/day/static 에서 바이트 그대로 복사).
- 화면 링크(href): 뜬 화면 파일로 바꾼다(아래 route_page). 대응 화면이 없으면 href="#" + data-orig-href.
- 사진 파일(/board/visits/…/photos/…/file) → ../assets/placeholder-photo.png(회색 자리표시).
- 세션 값: hx-headers 의 X-CSRF-Token · 문진 링크 토큰은 "static" 으로 비운다(이 실행의 임시 값이라도 남기지 않는다).
- hx-get/post 같은 HTMX 요청 속성은 그대로 둔다 — 정적 파일에서는 동작하지 않는다(README).
- assets/static-dialogs.js(정적 보기용 · 디자인 무관): 모달(<dialog open>)을 showModal() 로 다시 띄우고,
  뜬 화면 파일(.html) 링크는 HTMX 가로채기 없이 그 파일로 이동시킨다.
"""

import argparse
import hashlib
import json
import re
import shutil
from pathlib import Path

UUID = r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}"
ASSETS = ["medikit.css", "day.css", "day.js", "medikit.js", "htmx.min.js", "htmx-ext-sse.js",
          "PretendardVariable.woff2", "HTMX-LICENSE.txt", "HTMX-EXT-SSE-LICENSE.txt", "PRETENDARD-LICENSE.txt"]
STATIC_DIALOGS = """// 정적 보기용 도우미 — 디자인 · 문구와 무관.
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
"""


def route_page(path: str, query: str, t: dict[str, str], pages: set[str]) -> str | None:
    """앱 경로 → 뜬 화면 파일 이름(없으면 None)."""
    def has(name: str) -> str | None:
        return f"{name}.html" if name in pages else None

    if path in ("/", "/reservations"):
        if "request=" in query:
            for st in ("requested", "confirmed", "canceled", "closed"):
                if t.get(f"rq_{st}") and t[f"rq_{st}"] in query:
                    return has(f"res-request-{st}")
        return has("reservations")
    if path == "/board":
        return has("board-room") if "sort=room" in query else has("board")
    if path == "/customers":
        if "page=2" in query:
            return has("customers-page2")
        return has("customers-search") if "q=" in query and "q=&" not in query else has("customers")
    m = re.fullmatch(rf"/customers/({UUID})/chart(/.*)?", path)
    if m:
        cid = m.group(1)
        if "tab=pay" in query or (m.group(2) or "").startswith("/payments"):
            return has("chart-pay")
        if "tab=info" in query:
            return has("chart-info")
        if (m.group(2) or "").startswith("/catalog/purchase"):
            return has("chart-catalog-purchase")
        if (m.group(2) or "").startswith("/catalog/charge"):
            return has("chart-catalog-charge")
        return has("chart-visit-all") if cid == t.get("cust_pay") else has("chart-visit")
    return {
        "/login": has("login"), "/logout": has("login-logged-out"), "/privacy": has("privacy"),
        "/support": has("support"), "/agency": has("agency-login"), "/dev/kit": has("kit"),
        "/dev/kit/board": has("kit-board"), "/q": has("questionnaire"),
    }.get(path)


def convert(html: str, t: dict[str, str], pages: set[str]) -> str:
    html = re.sub(r'(src|href)="/static/([^"?]+)(\?[^"]*)?"', r'\1="../assets/\2"', html)
    html = re.sub(rf'(src|href)="/board/visits/{UUID}/photos/{UUID}/file"', r'\1="../assets/placeholder-photo.png"',
                  html)
    # 세션 값 비우기
    html = re.sub(r'(&quot;X-CSRF-Token&quot;:\s*&quot;)[^&]*(&quot;)', r"\1static\2", html)
    html = re.sub(r'(name="csrf_token"[^>]*value=")[^"]*"', r'\1static"', html)
    html = re.sub(r'(value=")[^"]*("[^>]*name="csrf_token")', r'\1static\2', html)
    html = re.sub(r'(/q\?(?:[^"\'<>\s]*&)?t=)[A-Za-z0-9_\-]+', r"\1static", html)
    html = re.sub(r'(/q#)[A-Za-z0-9_\-]+', r"\1static", html)

    def link(m: re.Match[str]) -> str:
        url = m.group(2)
        path, _, query = url.replace("&amp;", "&").partition("?")
        target = route_page(path, query, t, pages)
        if target:
            return f'{m.group(1)}="{target}"'
        return f'{m.group(1)}="#" data-orig-href="{url}"'

    html = re.sub(r'(href)="(/[^"]*)"', link, html)
    html = html.replace('<script defer="" src="../assets/day.js"></script>',
                        '<script defer="" src="../assets/day.js"></script>\n  '
                        '<script defer="" src="../assets/static-dialogs.js"></script>', 1)
    return html


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--raw", required=True, type=Path)
    ap.add_argument("--out", required=True, type=Path)
    ap.add_argument("--code", required=True, type=Path)
    args = ap.parse_args()
    t: dict[str, str] = {}
    for f in sorted(args.raw.glob("targets-*.json")):
        t.update(json.loads(f.read_text()))
    pages = {p.stem for p in args.raw.glob("*.html")}
    (args.out / "pages").mkdir(parents=True, exist_ok=True)
    assets = args.out / "assets"
    assets.mkdir(exist_ok=True)
    manifest = {}
    for name in ASSETS:
        src = args.code / "backend/day/static" / name
        shutil.copyfile(src, assets / name)
        manifest[name] = hashlib.sha256(src.read_bytes()).hexdigest()
    (assets / "static-dialogs.js").write_text(STATIC_DIALOGS)
    import sys

    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from fake import png  # noqa: E402  (저장소에 둔 것과 같은 회색 자리표시)

    (assets / "placeholder-photo.png").write_bytes(png())
    (assets / "SHA256SUMS.json").write_text(json.dumps(manifest, indent=1) + "\n")
    for f in sorted(args.raw.glob("*.html")):
        (args.out / "pages" / f.name).write_text(convert(f.read_text(), t, pages))
    from layout import place  # noqa: E402  (사이드 레일 기준 폴더로 — 경로 다시 쓰기 포함)

    placed = place(args.out, args.code)
    print(json.dumps({"pages": len(pages), "assets": len(manifest), **placed}))


if __name__ == "__main__":
    main()
