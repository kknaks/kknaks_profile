"""§8 검증 — 장면 파일의 클래스 · style 속성 · 문구를 기준판(dev-62ae72a5 CSS + 기준판 화면)과 대조 → shots/check.json"""
import json, re
from collections import Counter
from pathlib import Path
HERE = Path(__file__).resolve().parent
REF = HERE.parents[3] / "reference/2026-12-03-day-design"
css = "".join((REF / "assets" / p).read_text() for p in ("day.css", "medikit.css", "dev-62ae72a5/day.css", "dev-62ae72a5/medikit.css"))
ref_html = "".join(p.read_text() for p in (REF / "pages").rglob("*.html"))
def classes(h): return Counter(c for m in re.findall(r'class="([^"]*)"', h) for c in m.split())
known = set(classes(ref_html)) | set(re.findall(r'\.([a-zA-Z][\w-]*)', css))
shell_styles = Counter(re.findall(r'style="([^"]*)"', (REF / "pages/status/reservation-board/res-detail-reserved.html").read_text()))
scenes = sorted(HERE.glob("M*-*.html"))
out = {"scenes": {}, "new_classes": {}, "new_styles": {}, "x_ok": {}}
for f in scenes:
    h = f.read_text()
    out["scenes"][f.name] = (HERE / "shots" / (f.stem + ".png")).exists() and (HERE / "shots" / (f.stem + "-900.png")).exists()
    nc = sorted(c for c in classes(h) if c not in known)
    if nc: out["new_classes"][f.name] = nc
    added = Counter({k: v for k, v in Counter(re.findall(r'style="([^"]*)"', h)).items() if k not in shell_styles})
    if added: out["new_styles"][f.name] = dict(added)
(HERE / "shots/check.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
print(json.dumps({"n_scene_files": len(scenes), "all_shot": all(out["scenes"].values()), "new_classes": out["new_classes"], "new_styles": out["new_styles"]}, ensure_ascii=False, indent=1))
