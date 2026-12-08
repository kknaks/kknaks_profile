"""§8 검증 — 장면 파일의 클래스 · style 속성을 기준판과 대조 → shots/check.json"""
import json, re
from collections import Counter
from pathlib import Path
HERE = Path(__file__).resolve().parent
REF = HERE.parents[3] / "reference/2026-12-03-day-design"
css = (REF / "assets/day.css").read_text() + (REF / "assets/medikit.css").read_text()
ref_html = "".join(p.read_text() for p in (REF / "pages").rglob("*.html"))
def classes(h): return Counter(c for m in re.findall(r'class="([^"]*)"', h) for c in m.split())
known = set(classes(ref_html)) | set(re.findall(r'\.([a-zA-Z][\w-]*)', css))
BASE = {"A": "res-book-new.html", "B": "reservations.html", "C": "res-ctx.html"}
out = {"scenes": {}, "new_classes": {}, "new_styles": {}}
for f in sorted(HERE.glob("[A-D][0-9]-*.html")):
    h = f.read_text()
    out["scenes"][f.name] = (HERE / "shots" / (f.stem + ".png")).exists()
    nc = sorted(c for c in classes(h) if c not in known)
    if nc: out["new_classes"][f.name] = nc
    styles = Counter(re.findall(r'style="([^"]*)"', h))
    base = {"D1": "res-detail-reserved.html"}
    bname = BASE.get(f.name[0]) or ("res-detail-scan.html" if f.name.startswith("D5") else "res-detail-completed.html" if f.name.startswith("D6") else "res-detail-reserved.html")
    bs = Counter(re.findall(r'style="([^"]*)"', (REF / "pages/status/reservation-board" / bname).read_text()))
    added = sorted(set(styles) - set(bs))
    if added: out["new_styles"][f.name] = added
(HERE / "shots/check.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
print(json.dumps({k: (v if k != "scenes" else {"n": len(v), "all_shot": all(v.values())}) for k, v in out.items()}, ensure_ascii=False, indent=1))
