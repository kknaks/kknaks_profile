"""시술명 — 원문 names 마다 결과에 정답 표기(또는 허용 현지명)가 있나.

기준(코디 결정 Q1 = A, 2026-12-09):
ko→X (대상 L)
  1. check/decisions.json fixed_names: 기대 표기 = notation + memo 에 「사용 가능」으로 적힌 L 현지명
     (레티보 乐提葆(중국)/保提拉(대만) · 쥬비덤 乔雅登(중국)). 단, 그 문장 L 정답 번역문에 기대 표기가 하나도 없으면
     (OPEN-1 「현지명 그대로 확정」 자리 등) → 기준 없음.
  2. 언어별 시술명 표(config names_table.path — 있으면): (이름, L) 의 허용 표기 목록. 정답 번역문에 없으면 기준 없음.
  3. 그 밖(기준 표기 없는 이름 · meaning_names 23 뜻 번역) → 기준 없음 — 개수에서 빼고 사유에 적는다(뜻은 LLM 판정).
X→ko
  원문 forms(한국어 문장 속 표기)와 이름 자체 중 정답(한국어 원문)에 실제로 있는 표기가 기대 표기. 240개 전부 채점.
  그 자리에서는 이름의 영문 고정 표기(decisions notation · 예 Elravie Re2O) · 원문 언어 X 의 허용 현지명 ·
  언어별 표 (이름, X) 의 accepted 도 맞음으로 친다(eval-fix — 결과가 원문 표기를 그대로 둔 경우).
세는 단위(eval-fix): 이름 목록이 아니라 원문(한국어 문장)에 실제로 나온 자리. 이름 표기 자리끼리 겹치면 가장 긴 것이
  짧은 것을 덮는다(「엘라비에 리투오 파인」 자리 안의 「엘라비에」 · 「리투오」 · 「엘라비에 리투오」는 따로 세지 않음).
  덮인 이름은 「겹침」으로 개수에서 뺀다. 원문에서 자리를 못 찾은 이름은 전처럼 센다.
  덮인 이름의 「사용 안 함」 별칭(memo)은 덮은 이름이 물려받는다(ko→X · 「Ellavie Rituo」 → 엘라비에 리투오 틀림).
판정(이름마다): 맞음(기대 표기가 결과에 있음) · 틀림(memo 에 「사용 안 함」으로 적힌 별칭이 결과에 있음) · 빠짐(둘 다 없음)
· 기준 없음. 행: 채점 이름 0 → 해당 없음 · 전부 맞음 → 맞음 · 틀림 하나라도 → 틀림 · 그 밖 → 빠짐.
비교는 normalize.name_key(간체화 · 반각 · 소문자 · 악센트/띄어쓰기/기호 제거)로 한다.
"""

import json
import re
from functools import lru_cache

from common import config, data
from common.paths import EVAL
from score import normalize as N

REGION_LANG = {"중국": "zh", "대만": "zh-Hant", "홍콩": "yue", "일본": "ja", "태국": "th"}


def _paren_chunks(memo: str) -> list[str]:
    return re.findall(r"\(([^()]*)\)", memo)


def allowed_local(memo: str) -> dict:
    """「(중국 乐提葆·대만 保提拉은 … 사용 가능)」 → {"zh": ["乐提葆"], "zh-Hant": ["保提拉"]}."""
    out = {}
    for chunk in _paren_chunks(memo):
        if "사용 가능" not in chunk:
            continue
        for region, word in re.findall(r"(중국|대만|홍콩|일본|태국)\s*([^\s·,()]+?)(?:은|는|이|가)?(?=[\s·,]|$)", chunk):
            out.setdefault(REGION_LANG[region], []).append(word)
    return out


def forbidden_aliases(memo: str) -> list[str]:
    """「(Ellavie·음역 사용 안 함)」 → ["Ellavie"] · 「(Lenisna 별칭 사용 안 함)」 → ["Lenisna"]."""
    out = []
    for chunk in _paren_chunks(memo):
        if "사용 안 함" not in chunk:
            continue
        body = chunk.split("사용 안 함")[0]
        body = body.split(".")[-1]  # 「공식. Ellavie·음역 사용 안 함」 → 마지막 문장만
        for word in re.split(r"[·,]", body):
            word = re.sub(r"\s*(별칭|음역)\s*$", "", word.strip())
            if word and word not in ("음역", "별칭"):
                out.append(word)
    return out


@lru_cache(maxsize=1)
def rules() -> dict:
    dec = data.decisions()
    fixed = {}
    for item in dec["fixed_names"]:
        fixed[item["name"]] = {"notation": item["notation"], "local": allowed_local(item["memo"]),
                               "forbidden": forbidden_aliases(item["memo"]), "memo": item["memo"]}
    meaning = {item["name"] for item in dec["meaning_names"]}
    return {"fixed": fixed, "meaning": meaning, "table": names_table()}


def names_table() -> dict:
    """선택 표 — {(이름, 언어): [허용 표기…]}. 형식은 scripts/README.md 「시술명 표」."""
    rel = config.load().get("names_table", {}).get("path")
    path = EVAL / rel if rel else None
    if not path or not path.exists():
        return {}
    rows = json.loads(path.read_text(encoding="utf-8"))
    rows = rows.get("names", rows) if isinstance(rows, dict) else rows
    table = {}
    for row in rows:
        table[(row["name"], row["lang"])] = list(row["accepted"])
    return table


def contains(haystack: str, needle: str) -> bool:
    k = N.name_key(needle)
    return bool(k) and k in N.name_key(haystack)


def expected_ko_to_x(name: str, lang: str, answer: str) -> tuple[list[str] | None, str, list[str]]:
    """→ (기대 표기 또는 None=기준 없음, 근거, 금지 별칭)."""
    r = rules()
    if name in r["fixed"]:
        f = r["fixed"][name]
        cands = [f["notation"], *f["local"].get(lang, [])]
        hit = [c for c in cands if contains(answer, c)]
        if hit:
            return cands, "decisions.json 고정 표기", f["forbidden"]
        return None, f"정답 번역문에 고정 표기 {f['notation']} 없음(현지명 확정 자리)", []
    if (name, lang) in r["table"]:
        cands = r["table"][(name, lang)]
        if any(contains(answer, c) for c in cands):
            return cands, "언어별 시술명 표", []
        return None, "언어별 시술명 표의 표기가 정답 번역문에 없음", []
    if name in r["meaning"]:
        return None, "뜻 번역 이름(meaning_names) — 뜻 판정에서 봄", []
    return None, "언어별 정답 표기 기준 없음", []


def _ko_candidates(name: str, forms: list[str]) -> list[str]:
    base = re.sub(r"\s*\([^)]*\)", "", name).strip()
    inner = re.findall(r"\(([^)]*)\)", name)
    cands = [name, base, *inner]
    kn = N.name_key(base)
    for f in forms:
        kf = N.name_key(f)
        if kf and kn and (kf in kn or kn in kf):
            cands.append(f)
    seen, out = set(), []
    for c in cands:
        if c and N.name_key(c) not in seen:
            seen.add(N.name_key(c))
            out.append(c)
    return out


def expected_x_to_ko(name: str, forms: list[str], answer: str, src: str | None = None) -> tuple[list[str] | None, str]:
    hit = [c for c in _ko_candidates(name, forms) if contains(answer, c)]
    if not hit:
        return None, "한국어 원문에서 표기 자리를 못 찾음"
    basis = ["원문 forms(한국어 표기)"]
    r = rules()
    extra = []
    if name in r["fixed"]:
        f = r["fixed"][name]
        extra += [f["notation"], *(f["local"].get(src, []) if src else [])]
        basis.append("decisions.json 고정 표기")
    if src and (name, src) in r["table"]:
        extra += r["table"][(name, src)]
        basis.append("언어별 시술명 표")
    keys = {N.name_key(c) for c in hit}
    for c in extra:
        if N.name_key(c) and N.name_key(c) not in keys:
            keys.add(N.name_key(c))
            hit.append(c)
    return hit, " + ".join(basis)


def _locate_candidates(name: str, forms: list[str]) -> list[str]:
    """원문 자리 찾기용 — 이름 자체 · 괄호 뺀 이름 · 괄호 안 · 이름과 같은 키의 forms(더 긴 다른 이름 표기는 넣지 않음)."""
    base = re.sub(r"\s*\([^)]*\)", "", name).strip()
    kn = N.name_key(name)
    return [name, base, *re.findall(r"\(([^)]*)\)", name), *[f for f in forms if N.name_key(f) == kn]]


def _spans(text_key: str, needle_key: str) -> list[tuple[int, int]]:
    out, i = [], text_key.find(needle_key) if needle_key else -1
    while i >= 0:
        out.append((i, i + len(needle_key)))
        i = text_key.find(needle_key, i + 1)
    return out


def _name_spans(names: list[str], forms: list[str], text: str) -> dict[str, set]:
    tk = N.name_key(text)
    spans = {}
    for name in names:
        found = set()
        for c in _locate_candidates(name, forms):
            found.update(_spans(tk, N.name_key(c)))
        spans[name] = found
    return spans


def inner_names(names: list[str], forms: list[str], text: str) -> dict[str, list[str]]:
    """{긴 이름: 그 자리 안에 들어 있는 짧은 이름들} — 덮인 이름의 「사용 안 함」 별칭을 덮은 이름이 물려받는 데 쓴다."""
    spans = _name_spans(names, forms, text)
    out = {}
    for big in names:
        inside = [o for o in names if o != big and any(x <= a and b <= y and (y - x) > (b - a)
                                                       for a, b in spans[o] for x, y in spans[big])]
        if inside:
            out[big] = inside
    return out


def covered_names(names: list[str], forms: list[str], text: str) -> dict[str, str]:
    """원문에 실제로 나온 자리 단위 — 자리가 모두 더 긴 다른 이름 자리 안에 있는 이름 → {이름: 덮은 이름}.
    비교는 name_key 공간(띄어쓰기 · 기호 무시)에서. 원문에서 자리를 못 찾은 이름은 덮이지 않음(전처럼 셈)."""
    spans = _name_spans(names, forms, text)
    out = {}
    for name in names:
        if not spans[name]:
            continue
        by = None
        for a, b in spans[name]:
            cover = [o for o in names if o != name and any(x <= a and b <= y and (y - x) > (b - a) for x, y in spans[o])]
            if not cover:
                by = None
                break
            by = by or max(cover, key=lambda o: max(y - x for x, y in spans[o]))
        if by:
            out[name] = by
    return out


def score(job_row: dict, result: str | None) -> dict:
    src, tgt, answer = job_row["src"], job_row["tgt"], job_row["answer"]
    sid = job_row["sentence_id"]
    row = _sentence(sid)
    items = []
    covered = covered_names(row["names"], row["forms"], row["text"])
    inner = inner_names(row["names"], row["forms"], row["text"])
    for name in row["names"]:
        if name in covered:
            items.append({"name": name, "result": "기준 없음", "basis": f"겹침 — 원문 자리가 {covered[name]} 안에 있음"})
            continue
        if src == "ko":
            expected, basis, forbidden = expected_ko_to_x(name, tgt, answer)
            if expected is not None:  # 덮인 짧은 이름의 「사용 안 함」 별칭도 이 자리에서 틀림(Ellavie Re2O 등)
                for sub in inner.get(name, []):
                    if sub in covered and sub in rules()["fixed"]:
                        forbidden = [*forbidden, *[a for a in rules()["fixed"][sub]["forbidden"] if a not in forbidden]]
        else:
            (expected, basis), forbidden = expected_x_to_ko(name, row["forms"], answer, src), []
        if expected is None:
            items.append({"name": name, "result": "기준 없음", "basis": basis})
            continue
        found = [c for c in expected if contains(result or "", c)]
        bad = [a for a in forbidden if contains(result or "", a)]
        if found:
            res = "맞음"
        elif bad:
            res = "틀림"
        else:
            res = "빠짐"
        items.append({"name": name, "result": res, "expected": expected, "found": found or None,
                      "wrong": bad or None, "basis": basis})
    judged = [i for i in items if i["result"] != "기준 없음"]
    correct = sum(1 for i in judged if i["result"] == "맞음")
    if not judged:
        verdict = "해당 없음"
    elif correct == len(judged):
        verdict = "맞음"
    elif any(i["result"] == "틀림" for i in judged):
        verdict = "틀림"
    else:
        verdict = "빠짐"
    parts = []
    for i in items:
        if i["result"] == "맞음":
            parts.append(f"정답 표기 {i['found'][0]} 있음")
        elif i["result"] == "틀림":
            parts.append(f"정답 표기 {i['expected'][0]} 없음, 결과에는 {', '.join(i['wrong'])}(사용 안 함 별칭)")
        elif i["result"] == "빠짐":
            parts.append(f"정답 표기 {' / '.join(i['expected'])} 없음")
        else:
            parts.append(f"{i['name']} 기준 없음({i['basis']})")
    return {"verdict": verdict, "correct": correct, "total": len(judged),
            "excluded": len(items) - len(judged), "wrong_names": [w for i in items for w in (i.get("wrong") or [])],
            "items": items, "reason": "[기계] " + (" · ".join(parts) if parts else "원문에 시술명 없음")}


@lru_cache(maxsize=None)
def _sentence(sid: str) -> dict:
    for row in data.sentences()["sentences"]:
        if row["id"] == sid:
            return row
    raise KeyError(sid)


def exclude_strings(job_row: dict) -> tuple[list[str], list[str]]:
    """수치 뽑기에서 뺄 이름 표기(정답 쪽 · 결과 쪽) — 이름 속 숫자가 수치로 잡히지 않게."""
    row = _sentence(job_row["sentence_id"])
    r = rules()
    words = list(row["names"]) + list(row["forms"])
    for name in row["names"]:
        if name in r["fixed"]:
            f = r["fixed"][name]
            words += [f["notation"], *[w for ws in f["local"].values() for w in ws], *f["forbidden"]]
        for (n, _lang), accepted in r["table"].items():
            if n == name:
                words += accepted
    return words, words
