"""산출물 검사 — 화면 수 · 상대 링크/에셋 · 실값 누출 · 비밀값.

    python3 <이 폴더>/check.py --site <산출물 폴더> [--leaks <임시>/leak-values.json] [--secrets <serve work>]

- 링크: pages/*.html · index.html 의 href/src(http · mailto · # · data: 제외)가 실제 파일을 가리키는지.
- 누출: leak_values.py 목록의 값이 산출물 어느 파일에든 나오면 건수(값은 출력하지 않는다 — 종류 · 파일만).
- 비밀값: 이 실행의 비밀번호 · 키 · DB 접속값(work/login.json · environment.json) 그대로, 토큰 모양 글.
"""

import argparse
import json
import re
from pathlib import Path
from urllib.parse import unquote, urlsplit

TEXT_EXT = {".html", ".json", ".md", ".py", ".sh", ".css", ".js", ".txt"}
SKIP_VALUE = re.compile(r"^(\d{1,3}|[A-Za-z]{1,3}|true|false|null|KR|JP|CN|TW|US)$")


def files(site: Path) -> list[Path]:
    return [p for p in site.rglob("*") if p.is_file() and p.suffix in TEXT_EXT and "_check" not in p.parts]


def check_links(site: Path) -> dict[str, object]:
    broken = []
    pages = sorted((site / "pages").rglob("*.html")) + [site / "index.html"]
    for page in pages:
        html = page.read_text()
        for attr, url in re.findall(r'\b(href|src)="([^"]*)"', html):
            if not url or url.startswith(("#", "http:", "https:", "mailto:", "data:", "javascript:", "tel:")):
                continue
            if url.startswith("/"):
                broken.append(f"{page.relative_to(site)}: absolute {attr}={url[:60]}")
                continue
            target = (page.parent / unquote(urlsplit(url).path)).resolve()
            if not target.exists():
                broken.append(f"{page.relative_to(site)}: {attr}={url[:60]}")
    for css in (site / "assets").glob("*.css"):
        for url in re.findall(r'url\("?([^")]+)"?\)', css.read_text()):
            if not url.startswith("data:") and not (css.parent / url).exists():
                broken.append(f"{css.name}: url({url[:40]})")
    flat = len(list((site / "pages").glob("*.html")))
    return {"pages_checked": len(pages), "flat_pages_left": flat, "broken": broken}


def check_leaks(site: Path, leaks: Path) -> dict[str, object]:
    values = json.loads(leaks.read_text())
    corpus = {p: p.read_text(errors="ignore") for p in files(site)}
    hits: dict[str, dict[str, int]] = {}
    total = 0
    checked = 0
    excluded = json.loads(values.pop("_excluded", ["{}"])[0])
    for kind, vals in values.items():
        for v in vals:
            if SKIP_VALUE.match(v) or len(v) < 2:
                continue
            pats = [v]
            if kind == "chart_number":
                pats = [f"NO.{v}<", f'data-cc-copy="{v}"', f'"chart_number": "{v}"']
            elif kind == "birth_date":  # 생년월일 자리에서만(같은 날짜의 방문 · 판매 기간과 구분)
                d = v.replace("-", ".")
                pats = [f"{d}(만", f"{d} (만", f'"birth_date": "{v}"', f"{d} / "]
            elif kind == "license_number":  # 짧은 숫자 — 그 칸 자리에서만
                pats = [f'"license_number": "{v}"']
            elif kind in ("phone_number", "additional_phone_number"):
                if len(re.sub(r"\D", "", v)) < 7:
                    continue
            checked += 1
            for p, text in corpus.items():
                if any(x in text for x in pats):
                    hits.setdefault(kind, {})
                    rel = str(p.relative_to(site))
                    hits[kind][rel] = hits[kind].get(rel, 0) + 1
                    total += 1
    return {"values_checked": checked, "excluded_as_product_text": excluded, "hits": total, "by_kind": {k: sum(v.values()) for k, v in hits.items()},
            "files": {k: sorted(v)[:10] for k, v in hits.items()}}


def check_secrets(site: Path, work: Path | None) -> dict[str, object]:
    corpus = {p: p.read_text(errors="ignore") for p in files(site)}
    literal: list[str] = []
    if work:
        for name in ("login.json", "environment.json"):
            f = work / name
            if f.exists():
                def walk(x: object) -> None:
                    if isinstance(x, dict):
                        for k, v in x.items():
                            if isinstance(v, str) and re.search(r"pass|key|secret|token|url", k, re.I) and len(v) >= 12:
                                literal.append(v)
                            walk(v)
                walk(json.loads(f.read_text()))
    shapes = {
        "fernet_ciphertext": r"gAAAAA[A-Za-z0-9_\-]{40,}",
        "bearer": r"Bearer\s+[A-Za-z0-9._\-]{20,}",
        "private_key": r"-----BEGIN [A-Z ]*PRIVATE KEY-----",
        "csrf_value": r"X-CSRF-Token&quot;:\s*&quot;(?!static&quot;)[^&]{8,}",
        "postgres_url": r"postgres(?:ql)?(?:\+asyncpg)?://[^\s\"']*:[^\s\"'@]+@",
        "redis_url_pw": "redis" + r"://:[^@\s\"']+@",  # 글을 나눠 이 파일 자체가 걸리지 않게
        "azure_key": "Account" + "Key=|" + "sig" + r"=[A-Za-z0-9%]{20,}",
        "q_token": r"/q\?t=(?!static)[A-Za-z0-9_\-]{12,}",
    }
    found = {}
    for name, pat in shapes.items():
        n = sum(len(re.findall(pat, t)) for t in corpus.values())
        if n:
            found[name] = n
    lit = sum(1 for v in literal for t in corpus.values() if v in t)
    return {"shape_hits": found, "literal_hits": lit, "literal_checked": len(literal)}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--site", required=True, type=Path)
    ap.add_argument("--leaks", type=Path)
    ap.add_argument("--secrets", type=Path)
    args = ap.parse_args()
    report = {"links": check_links(args.site), "secrets": check_secrets(args.site, args.secrets)}
    if args.leaks:
        report["leaks"] = check_leaks(args.site, args.leaks)
    print(json.dumps(report, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
