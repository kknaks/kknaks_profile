"""pages/ 를 사이드 레일(기능) 기준 폴더로 나눈다 — postprocess.py 의 마지막 단계 · relayout 둘 다 이것을 쓴다.

    python3 <이 폴더>/layout.py --site <산출물 폴더> --code <코드 워크트리>   # 평면 pages/*.html → 폴더

- 레일 · 헤더 탭 정본 = 코드 `backend/day/menu.py` 의 `RAIL` · `TABS`(키의 `_` → `-` 를 폴더 이름으로).
- 화면마다 폴더는 그 화면의 실제 `aria-current` 레일(`data-day-rail-menu`) · 헤더 탭(nav[aria-label=화면])으로 정한다.
  레일 밖 화면(로그인 · 공개 · 에이전시 · dev 견본)은 `_no-rail/<묶음>`.
- 파일 이름은 그대로. 옮긴 뒤 에셋(`../assets/…`) · 화면 사이 링크(`<id>.html`)를 새 상대 경로로 다시 쓴다.
- 화면이 없는 메뉴 폴더에도 README.md 한 줄(앞으로 시안이 들어갈 자리).
"""

import argparse
import ast
import json
import os
import re
from pathlib import Path

NO_RAIL = "_no-rail"
# 레일 밖 묶음 — 이름 앞부분으로(이 화면들은 aria-current 레일이 없거나 dev 견본이다)
NO_RAIL_GROUPS = (
    ("kit", ("kit",)),  # dev 견본 — 셸은 시술 현황을 흉내 내지만 업무 화면이 아니다
    ("agency", ("agency-",)),
    ("auth", ("login", "forbidden")),
    ("public", ("privacy", "support", "questionnaire")),
)
NO_RAIL_NOTE = {
    "auth": "로그인 · 권한 없음 — 레일 밖(로그인 전 · 권한 없음 셸)",
    "public": "공개 안내 · 고객 문진 — 로그인 없이 여는 화면",
    "agency": "에이전시 전용 셸(`/agency`, day.js 가 그리는 화면)",
    "kit": "dev 컴포넌트 견본(`/dev/kit`) — 업무 화면 아님",
}


def menu(code: Path) -> tuple[list[tuple[str, str]], list[tuple[str, str]]]:
    """menu.py 의 RAIL · TABS 를 그대로 읽는다(키 · 이름)."""
    tree = ast.parse((code / "backend/day/menu.py").read_text())
    found = {}
    for node in tree.body:
        target = node.target if isinstance(node, ast.AnnAssign) else (
            node.targets[0] if isinstance(node, ast.Assign) else None)
        if isinstance(target, ast.Name) and target.id in ("RAIL", "TABS"):
            found[target.id] = [(e.elts[0].value, e.elts[1].value) for e in node.value.elts]
    return found["RAIL"], found["TABS"]


def folder_name(key: str) -> str:
    return key.replace("_", "-")


def rail_and_tab(html: str) -> tuple[str | None, str | None]:
    m = re.search(r'<a[^>]*data-day-rail-menu="([^"]+)"[^>]*aria-current="page"', html) or \
        re.search(r'<a[^>]*aria-current="page"[^>]*data-day-rail-menu="([^"]+)"', html)
    rail = m.group(1) if m else None
    tab = None
    nav = re.search(r'<nav[^>]*aria-label="화면"[^>]*>(.*?)</nav>', html, re.S)
    if nav:
        t = re.search(r'aria-current="page"[^>]*>\s*([^<]+?)\s*<', nav.group(1))
        tab = t.group(1) if t else None
    return rail, tab


def folder_for(page_id: str, html: str, rail_keys: list[str], tabs: list[tuple[str, str]]) -> tuple[str, str]:
    """(폴더 상대 경로, 판정 근거)."""
    for group, prefixes in NO_RAIL_GROUPS:
        if page_id.startswith(prefixes):
            return f"{NO_RAIL}/{group}", "레일 밖"
    rail, tab = rail_and_tab(html)
    if rail not in rail_keys:
        return f"{NO_RAIL}/other", "aria-current 레일 없음"
    if rail == "status":
        for key, label in tabs:
            if tab == label:
                return f"status/{folder_name(key)}", f"레일 status · 헤더 탭 {label}"
        return "status", "레일 status · 헤더 탭 없음"
    return folder_name(rail), f"레일 {rail}"


def all_folders(rail: list[tuple[str, str]], tabs: list[tuple[str, str]]) -> list[tuple[str, str]]:
    """레일 순서대로 (폴더, 이름) — 현황은 헤더 탭 하위 폴더까지."""
    out = []
    for key, label in rail:
        out.append((folder_name(key), label))
        if key == "status":
            out += [(f"status/{folder_name(k)}", f"{label} · {lab}") for k, lab in tabs]
    out.append((NO_RAIL, "레일 밖"))
    out += [(f"{NO_RAIL}/{g}", NO_RAIL_NOTE[g]) for g in ("auth", "public", "agency", "kit")]
    return out


def locate(site: Path) -> dict[str, str]:
    """id → pages/ 기준 상대 경로(폴더/이름.html)."""
    return {p.stem: p.relative_to(site / "pages").as_posix() for p in sorted((site / "pages").rglob("*.html"))}


def rewrite(html: str, here: str, where: dict[str, str]) -> str:
    """here = 이 파일의 pages/ 기준 경로. 평면 기준 링크(`x.html` · `../assets/`)를 새 위치 기준으로."""
    up = "../" * here.count("/")  # pages/ 까지
    html = html.replace('="../assets/', f'="{up}../assets/')

    def link(m: re.Match[str]) -> str:
        name = m.group(2)
        pid = name[:-5]
        if pid not in where:
            return m.group(0)
        rel = os.path.relpath(where[pid], os.path.dirname(here) or ".")
        return f'{m.group(1)}="{rel}"'

    return re.sub(r'\b(href)="([A-Za-z0-9_.-]+\.html)"', link, html)


def place(site: Path, code: Path) -> dict[str, object]:
    """평면 pages/*.html 을 폴더로 옮기고 경로를 다시 쓴다. 이미 폴더에 있는 파일은 건드리지 않는다."""
    rail, tabs = menu(code)
    rail_keys = [k for k, _ in rail]
    pages = site / "pages"
    flat = sorted(pages.glob("*.html"))
    where = {p.stem: p.name for p in flat}
    decided = {}
    for p in flat:
        folder, why = folder_for(p.stem, p.read_text(), rail_keys, tabs)
        where[p.stem] = f"{folder}/{p.name}"
        decided[p.stem] = {"folder": folder, "why": why}
    where.update({k: v for k, v in locate(site).items() if "/" in v})
    for p in flat:
        here = where[p.stem]
        target = pages / here
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(rewrite(p.read_text(), here, where))
        p.unlink()
    labels = dict(all_folders(rail, tabs))
    for folder, label in all_folders(rail, tabs):
        d = pages / folder
        d.mkdir(parents=True, exist_ok=True)
        n = len(list(d.glob("*.html")))
        note = (f"# {label}\n\n레일 메뉴 「{label}」(`backend/day/menu.py`) 자리 — "
                + (f"화면 {n}장.\n" if n else "d3a54894 에 웹 화면이 없다(링크 없는 메뉴). 앞으로 시안이 들어갈 자리.\n"))
        if folder.startswith(NO_RAIL + "/"):
            note = f"# {label}\n\n레일 밖 화면 — {n}장.\n"
        if folder == NO_RAIL:
            note = "# 레일 밖\n\n사이드 레일이 없거나 레일 메뉴가 아닌 화면 — 하위 폴더.\n"
        if folder == "status":
            note = f"# {label}\n\n헤더 탭 세 개로 나뉜다 — 하위 폴더.\n"
        (d / "README.md").write_text(note)
    (site / "pages" / "layout.json").write_text(
        json.dumps({"folders": [f for f, _ in all_folders(rail, tabs)], "labels": labels, "pages": decided},
                   ensure_ascii=False, indent=1) + "\n")
    return {"moved": len(flat), "folders": len(labels)}


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--site", required=True, type=Path)
    ap.add_argument("--code", required=True, type=Path)
    a = ap.parse_args()
    print(json.dumps(place(a.site, a.code), ensure_ascii=False))
