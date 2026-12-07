"""index.html · README.md 의 화면 전수표를 만든다 — 라우트 · 템플릿은 코드에서 직접 센다.

    python3 <이 폴더>/build_docs.py --site <산출물 폴더> --code <코드 워크트리> --raw <work>/raw [--meta meta.json]

- 라우트: backend/day/routers/*.py(api/ 제외)의 GET 데코레이터 전부(ast).
- 템플릿: backend/day/templates/*.html · partials/*.html 전부.
- 각 행 → 그 라우트 · 템플릿을 그린 pages/ 파일(states.py 의 route · template 칸), 없으면 NO_PAGE 의 사유.
"""

import argparse
import ast
import html
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from layout import NO_RAIL, all_folders, locate, menu  # noqa: E402
from states import STATES  # noqa: E402

WHERE: dict[str, str] = {}  # id → pages/ 기준 경로(레일 폴더/이름.html)

PREFIX = {"kit.py": "/dev/kit", "kit_board.py": "/dev/kit/board"}
# 화면이 아닌 GET · 정적에서 뜰 수 없는 것 — 사유
NO_PAGE_ROUTE = {
    "/": "로그인 상태에 따라 /reservations 또는 /login 으로 보내는 redirect(화면 없음)",
    "/board/stream": "SSE 신호 흐름(화면 없음) — 받은 토스트는 board-toast-kos-failed",
    "/reservations/stream": "SSE 신호 흐름(화면 없음) — 받은 토스트는 res-toast-kos-failed",
    "/board/visits/{visit_id}/photos/{photo_id}/file": "사진 파일 응답 — 정적은 assets/placeholder-photo.png",
    "/customers/{customer_id}/chart/catalog/purchase/requests/{identifier}":
        "KOS 수납 등록 뒤 상태 확인 조각 — KOS 쓰기(금지)가 있어야 생긴다",
}
NO_PAGE_TEMPLATE = {
    "icons.html": "아이콘 매크로(모든 화면에 인라인 SVG 로 들어 있음)",
    "ui.html": "공용 매크로(모든 화면에 들어 있음)",
    "base.html": "공용 틀(모든 화면)",
    "partials/login_card.html": "로그인 카드 — login*",
    "partials/customer_catalog_handoff.html": "상품 선택 뒤 KOS 수납 넘김 — KOS 쓰기(금지)가 있어야 열린다",
    "partials/customer_payment_reply.html": "수납 다시 확인(POST) 응답 — KOS 읽기(금지)",
    "partials/customer_memo_reply.html": "직원 메모 저장(POST) 응답 조각 — 저장 뒤 목록은 chart-memo-* 와 같다",
    "partials/customer_visit_memo_reply.html": "방문 메모 저장 응답 — 열린 편집은 chart-visit-memo",
    "partials/customer_payment_overview.html": "고객 차트 사이드바 수납 요약 — chart-* 에 들어 있음",
    "partials/reservations_book_dup.html": "같은 고객 경고 — 등록 저장(POST)이 같은 고객을 찾을 때만",
    "partials/reservations_notice.html": "공지 저장(PUT) 응답 조각 — 보기 상태는 reservations",
    "partials/board_toast_error.html": "조작 거절(4xx) 응답 토스트 — 업무 규칙에 막히는 쓰기를 해야 생긴다",
    "partials/toast_only.html": "공용 오류 토스트(쓰기 거절 응답)",
    "partials/kit_echo.html": "견본 CSRF 되돌림(POST)",
    "partials/forbidden_page.html": "HX 요청의 권한 없음 조각 — 전체 화면은 forbidden",
}


def routes(code: Path) -> list[dict[str, str]]:
    out = []
    for p in sorted((code / "backend/day/routers").glob("*.py")):
        src = p.read_text()
        tree = ast.parse(src)
        consts = {n.targets[0].id: n.value.value for n in tree.body if isinstance(n, ast.Assign)
                  and isinstance(n.targets[0], ast.Name) and isinstance(n.value, ast.Constant)
                  and isinstance(n.value.value, str)}
        for f in ast.walk(tree):
            if not isinstance(f, (ast.FunctionDef, ast.AsyncFunctionDef)):
                continue
            for d in f.decorator_list:
                if isinstance(d, ast.Call) and isinstance(d.func, ast.Attribute) and d.func.attr == "get":
                    a = d.args[0] if d.args else None
                    path = a.value if isinstance(a, ast.Constant) else consts.get(getattr(a, "id", ""), "")
                    path = PREFIX.get(p.name, "") + path if p.name in PREFIX else path
                    body = ast.get_source_segment(src, f) or ""
                    tpls = sorted(set(re.findall(r'"((?:partials/)?[\w]+\.html)"', body)))
                    out.append({"file": p.name, "path": path or PREFIX.get(p.name, ""), "func": f.name,
                                "templates": " · ".join(tpls)})
    return out


def norm(path: str) -> str:
    return re.sub(r"\{[^}]+\}", "{}", path.split("?")[0].split("(")[0].strip())


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--site", required=True, type=Path)
    ap.add_argument("--code", required=True, type=Path)
    ap.add_argument("--raw", type=Path, help="capture 결과(results.json) — 없으면 실패 사유 칸을 비운다")
    ap.add_argument("--meta", type=Path)
    args = ap.parse_args()
    meta = json.loads(args.meta.read_text()) if args.meta and args.meta.exists() else {}
    WHERE.update(locate(args.site))
    have = set(WHERE)
    res_file = args.raw / "results.json" if args.raw else None
    results = {r["id"]: r for r in json.loads(res_file.read_text())} if res_file and res_file.exists() else {}
    rail, tabs = menu(args.code)
    folders = all_folders(rail, tabs)
    states = [s for s in STATES]

    # 라우트 표
    route_rows = []
    for r in routes(args.code):
        key = norm(r["path"])
        pages = [s["id"] for s in states if s["id"] in have and any(
            norm(x.replace("GET ", "")) == key for x in re.split(r"\s*·\s*|,", s["route"]))]
        if not pages and key in {norm(k) for k in NO_PAGE_ROUTE}:
            reason = next(v for k, v in NO_PAGE_ROUTE.items() if norm(k) == key)
        else:
            reason = ""
        route_rows.append((r["file"], r["path"], r["templates"], pages, reason))

    # 템플릿 표
    tdir = args.code / "backend/day/templates"
    templates = sorted([p.name for p in tdir.glob("*.html")] + [f"partials/{p.name}" for p in (tdir / "partials").glob("*.html")])
    tmpl_rows = []
    for t in templates:
        base = t.split("/")[-1]
        pages = [s["id"] for s in states if s["id"] in have and re.search(rf"(^|[\s·/]){re.escape(base)}", s["template"])]
        if not pages and t == "base.html":
            pages = []
        reason = NO_PAGE_TEMPLATE.get(t, "")
        if not pages and not reason:
            # 다른 조각 안에서 쓰이면(import · include) 그 화면에 들어 있다
            users = [u.name for u in tdir.rglob("*.html") if base in u.read_text() and u.name != base]
            reason = f"다른 템플릿 안에서 그려짐({', '.join(sorted(users)[:3])})" if users else "사유 미상"
        tmpl_rows.append((t, pages, reason))

    # 화면 · 상태 표
    state_rows = []
    for s in states:
        ok = s["id"] in have
        r = results.get(s["id"], {})
        folder = WHERE[s["id"]].rsplit("/", 1)[0] if ok else ""
        state_rows.append((s["screen"], s["route"], s["template"], s["state"], s["id"], ok, s.get("phase", "natural"),
                           r.get("error", ""), folder))

    write_readme(args.site, route_rows, tmpl_rows, state_rows, meta, folders)
    write_index(args.site, state_rows, meta, folders)
    missing_r = [r for r in route_rows if not r[3] and not r[4]]
    missing_t = [t for t in tmpl_rows if not t[1] and t[2] == "사유 미상"]
    print(json.dumps({"states": len(state_rows), "pages": sum(1 for s in state_rows if s[5]),
                      "routes": len(route_rows), "routes_without_page_or_reason": [r[1] for r in missing_r],
                      "templates": len(tmpl_rows), "templates_without_page_or_reason": [t[0] for t in missing_t]},
                     ensure_ascii=False))


def link(pid: str) -> str:
    return f"[{pid}](pages/{WHERE.get(pid, pid + '.html')})"


def write_readme(site: Path, route_rows, tmpl_rows, state_rows, meta, folders) -> None:
    L = []
    w = L.append
    w("# DAY 웹 화면 기준판 — 정적 HTML · 가짜 데이터\n")
    w(f"- 기준 코드: `CENTURION_DAY` **dev `{meta.get('sha', 'd3a54894')}`** 의 실제 템플릿 · CSS · JS 로 렌더 "
      "(다시 그리지 않음 · 에셋은 바이트 그대로 — `assets/SHA256SUMS.json`).")
    w(f"- 뜬 날: {meta.get('captured_at', '')} · 화면 상태 {sum(1 for s in state_rows if s[5])}장 · 범위 = 웹만(Flutter 앱 제외).")
    w("- 데이터: dev DB(`day_dev`) 를 **읽기 전용으로** 떠서 격리 PostgreSQL 에 넣고, 사람을 가리키거나 자유 입력인 값을 "
      "**전부 가짜로** 바꾼 뒤(구조 · 길이 · 건수는 그대로) 실제 앱을 띄워 받은 화면이다. 시술명 · 상품명 · 금액 · 시각 · "
      "상태 · 지점명 · 방 · 직무 같은 업무 사전 값은 그대로다. 사진 · 펜차트 · 첨부는 회색 자리표시 이미지.")
    w(f"- 시술 현황판 날짜: 판은 「오늘」만 그려서, `phase=shifted` 화면은 모든 시각 · 날짜 칸을 **{meta.get('shift_days', '?')}일** "
      "민 뒤에 떴다(사진이 있는 최근 30일 중 시술 대기 · 진행 · 완료 방문과 호출이 가장 많은 날 → 오늘). "
      "시:분과 칸 사이 관계는 그대로. `phase=natural` 화면은 날짜를 밀지 않았다.")
    w("- KOS 는 부르지 않았다(주소 env 없음 · 밖으로 나가는 HTTP 차단). 로그인은 실제 /login 폼 → DAY 인증 · 세션 · 권한 그대로, "
      "외부 직원 인증 포트만 저장소의 검증용 double 방식으로 바꿨다. 쓰기 큐 발송 · KOS 문진 읽기도 저장소 테스트 double.\n")
    w("## 보는 법\n")
    w("- `index.html` 을 브라우저로 연다(파일 그대로 · 서버 불필요 · 외부 네트워크 요청 0). 화면 사이 링크(왼쪽 레일 · 상단 탭 · "
      "고객 행 · 정렬 등)는 `pages/` 의 대응 화면으로 바꿔 두었다(폴더를 넘나드는 상대 경로). 레일 「현황」은 예약 현황 첫 화면, "
      "「고객」은 고객 목록 첫 화면으로 간다. 대응 화면이 없는 링크는 `href=\"#\"` + `data-orig-href`.")
    w("- **HTMX 요청(hx-get · hx-post …) · SSE · fetch 는 정적 파일에서 동작하지 않는다** — 버튼을 눌러 새 조각을 받는 동작은 "
      "없고, 상태마다 열린 화면을 한 장씩 떠 두었다. 같은 문서 안에서 끝나는 동작(탭 · 팝오버 열고 닫기 등)은 day.js 그대로 동작할 수 있다.")
    w("- `assets/static-dialogs.js`(정적 보기용 · 디자인 무관): 캡처 때 열린 `<dialog open>` 을 다시 모달로 띄우고, "
      "뜬 화면 파일(.html)을 가리키는 링크는 HTMX(`hx-get`) 가로채기 없이 그 파일로 이동시킨다(file:// 에선 요청이 안 되므로).")
    w("- 세션 값(CSRF 토큰 · 문진 링크 토큰)은 `static` 으로 비웠다. 고객 행 링크는 같은 종류의 대표 화면(chart-*)으로 이어진다.\n")
    w("## 폴더\n")
    w("```\nREADME.md      이 문서 — 화면 전수표 · 다시 뜨는 법\nindex.html     전체 화면 목록 — 레일 순서(기존 DS 클래스만)\n"
      "pages/<레일 폴더>/*.html   화면 · 상태별 한 장(아래 「레일 폴더」)\nassets/        medikit.css · day.css · day.js · medikit.js · htmx · htmx-ext-sse · "
      "Pretendard · 라이선스 · placeholder-photo.png · static-dialogs.js\n"
      "data/natural/*.json   가짜 fixture — 날짜 그대로 화면(natural)에 나온 행과 자식 행 + 설정 테이블 표본(§6)\n"
      "data/shifted/*.json   가짜 fixture — 판 날짜로 민 화면(shifted)에 나온 행과 자식 행\n"
      "tools/         다시 뜨는 스크립트(비밀값 0)\n_check/        헤드리스 브라우저 스크린샷(정적 파일을 file:// 로 연 것) · 검사 결과\n```\n")
    w("## 레일 폴더\n")
    w("`pages/` 는 사이드 레일 메뉴 기준이다 — 정본 = 코드 `backend/day/menu.py` 의 `RAIL`(폴더 이름 = 키) · 현황의 헤더 탭 = `TABS`"
      "(키의 `_` → `-`). 화면마다 폴더는 그 화면의 실제 `aria-current` 레일 · 헤더 탭으로 정했다(`tools/layout.py` · "
      "결과 `pages/layout.json`). 레일 밖 화면은 `_no-rail/`. 화면이 없는 메뉴 폴더에는 README.md 한 줄만 있다.\n")
    w("```\npages/")
    count = {}
    for row in state_rows:
        if row[5]:
            count[row[8]] = count.get(row[8], 0) + 1
    for folder, label in folders:
        depth = folder.count("/")
        n = count.get(folder, 0)
        tail = f"{n}장" if n else ("하위 폴더" if folder in ("status", NO_RAIL) else "화면 없음(README 한 줄)")
        w(f"{'  ' * (depth + 1)}{folder.split('/')[-1] + '/':<22} {label} — {tail}")
    w("```\n")
    w("판정 메모 — 이름과 다르게 놓인 것: `reservations-here` · `res-today-shifted` 는 예약 현황 화면 오른쪽 패널의 "
      "「원내 현황」 탭이고 헤더 탭은 「예약 현황」이 현재(헤더 「원내 현황」은 링크 없는 메뉴) → `status/reservation-board`. "
      "`board-chart-customer`(시술 차트에서 연 고객 차트)는 레일 현황 · 헤더 「시술 현황」 그대로 → `status/procedure-board`. "
      "`kit*` 는 셸이 시술 현황을 흉내 내지만 dev 견본이라 `_no-rail/kit`.\n")
    w("## 1. 화면 · 상태 전수표\n")
    w("| 레일 | 화면 | 라우트 | 템플릿 | 상태 | 파일 | phase |")
    w("|---|---|---|---|---|---|---|")
    for screen, route, tpl, state, pid, ok, phase, err, folder in state_rows:
        f = link(pid) if ok else f"없음 — {err or '캡처 실패'}"
        w(f"| `{folder}` | {screen} | `{route}` | {tpl} | {state} | {f} | {phase} |")
    w("\n## 2. GET 화면 라우트 전수(`backend/day/routers/*.py`, api 제외 · ast 로 셈)\n")
    w("| 파일 | 경로 | 라우트가 직접 부르는 템플릿 | 뜬 화면 | 화면 없음 사유 |")
    w("|---|---|---|---|---|")
    for file, path, tpls, pages, reason in route_rows:
        w(f"| {file} | `{path}` | {tpls} | {' '.join(link(p) for p in pages[:6])}{' …' if len(pages) > 6 else ''} | {reason} |")
    w("\n## 3. 템플릿 전수(`templates/*.html` · `partials/*.html`)\n")
    w("| 템플릿 | 들어 있는 화면 | 비고 |")
    w("|---|---|---|")
    for t, pages, reason in tmpl_rows:
        w(f"| `{t}` | {' '.join(link(p) for p in pages[:5])}{' …' if len(pages) > 5 else ''} | {'' if pages else reason} |")
    w("\n## 4. 범위 밖 · 주의\n")
    w("- **펜차트**: d3a54894 에 웹 템플릿이 없다(ext API `routers/api/ext_pen_chart.py` 만) — 뜰 화면 없음. "
      "시술전후사진은 `board-chart-photos`.")
    w("- 원장 호출 · 수락 · 시술 시작 같은 **쓰기 뒤 화면**은 KOS 반영이 끼어 뜨지 않았다. 쓰기 큐 결과(실패 토스트)는 앱의 "
      "실제 신호 채널에 `kos_failed` 를 보내 열린 화면이 받은 그대로 떴다.")
    w("- `forbidden`: dev 데이터엔 예약 보기 권한이 없는 직무가 없어, 격리 DB 에서만 한 직무의 `reservation` 보기 권한 행을 지우고 "
      "그 직무 직원으로 로그인해 `/reservations` 를 열었다.")
    w("- 병원 선택 · 기기 선택 로그인 단계는 연결 병원이 하나뿐이라 생기지 않는다.")
    w("- 에이전시 화면은 day.js 가 그리는 화면이라 로그인 · 클릭 뒤의 DOM 을 떴다(`agency-*`).")
    w("- 이 폴더의 값은 전부 가짜다. 실값 누출 검사 결과는 `_check/check.json`.\n")
    w("## 5. 다시 뜨는 법\n")
    w("코드 워크트리(위 sha)에서 `uv sync --frozen` 뒤, dev DB 터널(`ssh -f -N day-db`)을 열고:\n")
    w("```sh\nPGSERVICE=day-dev tools/run_all.sh <코드 워크트리> <임시 폴더>\n```\n")
    w("순서: `dump_dev.sh`(읽기 전용 덤프 → 임시 폴더) → `serve.py`(격리 PostgreSQL · Redis · migration · 복원 → "
      "`anonymize.py` → 덤프 삭제 → 실제 앱 기동) → `capture.py --phase natural` → `export_data.py` → `export_settings.py` → `shift_days.py` → "
      "`capture.py --phase shifted` → `export_data.py` → 앱 · 컨테이너 정리 → `postprocess.py`(마지막에 `layout.py` 로 레일 폴더 · 경로 다시 쓰기) → `build_docs.py` → "
      "`shoot_static.py`(스크린샷) → `leak_values.py` + `check.py`(검사) → 실값 목록 삭제. 접속값은 libpq 서비스 · `~/.pgpass` "
      "에서만 읽고, 이 폴더 · 스크립트에 비밀값은 없다.")
    # §6 설정 표본 — 문안은 tools/settings_section.md, 행 수는 data/natural/_counts.json
    sec = (Path(__file__).resolve().parent / "settings_section.md").read_text()
    counts = json.loads((site / "data/natural/_counts.json").read_text())
    w("\n" + re.sub(r"\{(\w+)\}", lambda m: str(counts.get(m.group(1), 0)), sec))
    (site / "README.md").write_text("\n".join(L) + "\n")


def write_index(site: Path, state_rows, meta, folders) -> None:
    """레일 순서(현황 → 예약 → 고객 → 시술 → 매출 → 설정 → 레일 밖) · 화면 없는 메뉴도 칸은 보인다."""
    e = html.escape
    by_folder: dict[str, list] = {}
    for row in state_rows:
        if row[5]:
            by_folder.setdefault(row[8], []).append(row)
    parts = []
    for folder, label in folders:
        if folder in ("status", NO_RAIL):
            parts.append(f'<section class="day-legal__section"><h2 class="day-legal__heading">{e(label)}</h2></section>')
            continue
        rows = by_folder.get(folder, [])
        heading = f'{e(label)} <code>pages/{e(folder)}/</code>'
        if not rows:
            parts.append(f'<section class="day-legal__section"><h2 class="day-legal__heading">{heading}</h2>'
                         f'<p class="day-legal__text">화면 없음 — 앞으로 시안이 들어갈 자리</p></section>')
            continue
        trs = "".join(
            f'<tr><td><a class="day-legal__link" href="pages/{e(WHERE[r[4]])}">{e(r[3])}</a></td>'
            f"<td>{e(r[0])}</td><td><code>{e(r[1])}</code></td></tr>" for r in rows)
        parts.append(f'<section class="day-legal__section"><h2 class="day-legal__heading">{heading}</h2>'
                     f'<div class="ms-table-wrap"><table class="ms-table"><thead><tr><th>상태</th><th>화면</th>'
                     f"<th>라우트</th></tr></thead><tbody>{trs}</tbody></table></div></section>")
    total = sum(len(v) for v in by_folder.values())
    doc = f"""<!DOCTYPE html>
<html lang="ko" data-product="crm">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>DAY 화면 기준판</title>
  <link rel="stylesheet" href="assets/medikit.css">
  <link rel="stylesheet" href="assets/day.css">
</head>
<body>
<main class="day-legal">
  <article class="day-legal__card">
    <h1 class="day-legal__title">DAY 화면 기준판 · dev {e(meta.get('sha', 'd3a54894'))}</h1>
    <p class="day-legal__text">실제 템플릿 · CSS · JS 로 렌더한 정적 HTML · 데이터는 전부 가짜 · {total}장 · 사이드 레일 순서. 설명은 README.md.</p>
    {''.join(parts)}
  </article>
</main>
</body>
</html>
"""
    (site / "index.html").write_text(doc)


if __name__ == "__main__":
    main()
