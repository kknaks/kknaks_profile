"""2차 튜닝 조사 — 1차(full-1)에서 못 잡은 말 · 언어쌍별 단어집 후보 · 고르는 쪽/확인하는 쪽 나눔.

read-only 분석. API 호출 없음 · lexicon.json · 실행기 안 건드림.
실행: eval/scripts/.venv/bin/python eval/tuning/scripts/survey.py   (레포 루트 아무 데서나)
옵션: --rank-from all|select  (① 순서를 174문장 전체 실패로 셀지, 고르는 쪽 실패만으로 셀지. 기본 all = 발주서 B)
      --data-out <이름>          (원자료 파일 이름 · 기본 survey-1-data.json)
2차(eval-tuning) 후보 = lexicon-2 · `--rank-from select --data-out survey-2-data.json` (survey-1-data.json 은 그대로 둔다).
lexicon-2 의 새 갈래 「상담어」(survey-1 A-4)도 부위 · 고민처럼 LLM 사유에서 맞춘다.

만드는 것
- eval/tuning/candidates/<engine>-<pair>.json   (B)
- eval/tuning/split-1.json                      (C · 고르는 쪽/확인하는 쪽)
- eval/tuning/survey-1-data.json                (A 표 원자료 · lexicon 에 없는 말 원자료 · 수치)
"""

import argparse
import collections
import json
import random
import re
import sys
from pathlib import Path

EVAL = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(EVAL / "scripts"))
from score import normalize as N  # noqa: E402

RUN = EVAL / "results" / "full-1"
TUNING = EVAL / "tuning"
ENGINES = ("soniox", "deepl")
LANGS = ("zh", "zh-Hant", "yue", "ja", "en", "th")
PAIRS = [f"ko-{x}" for x in LANGS] + [f"{x}-ko" for x in LANGS]
SONIOX_MARKS = (10000, 15000, 20000, 25000, 30000)
DEEPL_SPOKEN_LIMIT = 300
DEEPL_NO_GLOSSARY = {"th", "yue"}
DEEPL_NO_ENGINE = {"yue-ko"}  # 원문 yue 인식 불가 — Voice · 두 단계 모두
FAIL = ("빠짐", "틀림")


def load(p):
    return json.loads(Path(p).read_text())


def jsonl(p):
    return [json.loads(line) for line in Path(p).read_text().splitlines() if line.strip()]


def other(pair):
    if pair.endswith("-ko"):
        return pair[:-3], "X→ko"
    return pair[3:], "ko→X"


def K(s):
    return N.name_key(s or "")


# ----------------------------------------------------------------------------- 원천
lex = load(EVAL / "data" / "tuning-lexicon.json")
terms = lex["terms"]
by_id = {t["id"]: t for t in terms}
ko_key = {}
for t in terms:
    for k in [t["ko"]] + t["ko_aliases"]:
        ko_key.setdefault(K(k), t["id"])
prompt = load(TUNING / "prompt.json")
sent = load(EVAL / "data" / "ko-sentences.json")
sents = {s["id"]: s for s in sent["sentences"]}
nbl = collections.defaultdict(list)  # (ko name, lang) -> accepted
for n in load(EVAL / "check" / "names-by-lang.json")["names"]:
    nbl[(n["name"], n["lang"])] += n["accepted"]
scores = [r for r in load(RUN / "scores.json")["rows"] if r["engine"] in ENGINES]
sheet = {}
for p in PAIRS:
    for r in jsonl(RUN / "sheet" / f"{p}.jsonl"):
        sheet[(p, r["sentence_id"])] = r


def lid(name):
    return ko_key.get(K(name))


def src_forms_ko(name, sid):
    """ko→X: 원문(한국어)에서 이 이름이 나올 꼴."""
    t = by_id.get(lid(name))
    forms = {name}
    if t:
        forms |= {t["ko"], *t["ko_aliases"]}
    s = sents[sid]
    if len(s["names"]) == len(s["forms"]) and name in s["names"]:
        forms.add(s["forms"][s["names"].index(name)])
    return forms


def src_forms_x(name, lang, source_text):
    """X→ko: 원문(X 대본)에 실제로 나온 이 이름의 꼴."""
    t = by_id.get(lid(name))
    forms = set(nbl.get((name, lang), []))
    if t and lang in t["names"]:
        forms |= {t["names"][lang]["name"], *t["names"][lang]["aliases"]}
    st = K(source_text)
    return {f for f in forms if K(f) and K(f) in st}


def cause_of(pair, sid, engine, name=None, ko_term=None):
    """인식 · 번역 · 원문표기없음 · 미상."""
    lang, d = other(pair)
    row = sheet.get((pair, sid))
    rec = (row or {}).get("engines", {}).get(engine, {}).get("recognized_source")
    if not rec:
        return "미상"
    if d == "ko→X":
        forms = src_forms_ko(name, sid) if name else {ko_term["ko"], *ko_term["ko_aliases"]}
    else:
        if name:
            forms = src_forms_x(name, lang, row["source_text"])
        else:
            nm = ko_term["names"].get(lang, {})
            forms = {f for f in [nm.get("name"), *nm.get("aliases", [])] if f and K(f) in K(row["source_text"])}
        if not forms:
            return "원문표기없음"
    rk = K(rec)
    if any(K(f) and K(f) in rk for f in forms):
        return "번역"
    # 다른 허용 표기(다른 언어 대표 · 별칭 · 라틴 표기)로 받아 적었으면 인식은 잡은 것으로 본다(예: ja 원문 DENSITY → デンシティ)
    t = by_id.get(lid(name)) if name else ko_term
    if t and any(K(f) and len(K(f)) >= 2 and K(f) in rk for f in all_forms(t, name)):
        return "번역"
    return "인식"


def all_forms(t, name=None):
    fs = {t["ko"], *t["ko_aliases"]}
    for nm in t["names"].values():
        fs |= {nm["name"], *nm["aliases"]}
    if name:
        for l in LANGS:
            fs |= set(nbl.get((name, l), []))
    fs |= {f.replace(" plus", "+").replace(" Plus", "+") for f in fs}
    return fs


# ----------------------------------------------------------------------------- A. 시술명
A_names = collections.defaultdict(lambda: collections.defaultdict(lambda: {"n": 0, "cause": collections.Counter(), "sids": []}))
names_total = collections.Counter()
for r in scores:
    cell = (r["engine"], r["pair"])
    for it in (r.get("names") or {}).get("items", []):
        if it["result"] in ("맞음",) + FAIL:
            names_total[cell] += 1
        if it["result"] not in FAIL:
            continue
        i = lid(it["name"])
        e = A_names[cell][i]
        e["n"] += 1
        e["cause"][cause_of(r["pair"], r["sentence_id"], r["engine"], name=it["name"])] += 1
        e["sids"].append(r["sentence_id"])

# ----------------------------------------------------------------------------- A. 부위 · 고민 (LLM 판정 사유)
AMBIGUOUS = {"주사"}  # 고민 「주사(rosacea)」 — 문장 속 「주사(injection)」와 글자가 같아 사유 맞춤에서 뺀다
pool = [t for t in terms if t["type"] in ("부위", "고민", "상담어") and len(K(t["ko"])) >= 2 and t["ko"] not in AMBIGUOUS]
any_keys = sorted({k for k in ko_key if len(k) >= 2}, key=len)
A_other = collections.defaultdict(lambda: collections.defaultdict(lambda: {"n": 0, "cause": collections.Counter(), "sids": []}))
unmatched = collections.defaultdict(lambda: {"n": 0, "cells": collections.Counter(), "sids": set()})
SPLIT_RE = re.compile(r"\s*(?:·|,|/|、| 및 |\(|\))\s*")


def bad(r):
    m = (r.get("meaning") or {}).get("verdict")
    return m in ("부분", "틀림") or (r.get("omission") or {}).get("verdict") == "있음"


for r in scores:
    if not bad(r):
        continue
    ktext = K(sents[r["sentence_id"]]["text"])
    texts = []
    if (r.get("omission") or {}).get("verdict") == "있음" and r["omission"].get("where"):
        texts.append(r["omission"]["where"])
    if (r.get("meaning") or {}).get("verdict") in ("부분", "틀림"):
        # 「A 가 B 로 바뀜」 의 A 쪽만(바뀐 결과 B 는 원문 말이 아님)
        reason = re.sub(r"^\[LLM\]\s*", "", r["meaning"].get("reason") or "")
        texts.append(re.split(r"(?:이|가|은|는)?\s*\S*로\s*바뀜|→", reason)[0])
    jt = K(" ".join(texts))
    hit = [t for t in pool if K(t["ko"]) in jt and K(t["ko"]) in ktext]
    hit = [t for t in hit if not any(K(t["ko"]) != K(o["ko"]) and K(t["ko"]) in K(o["ko"]) for o in hit)]
    for t in hit:
        e = A_other[(r["engine"], r["pair"])][t["id"]]
        e["n"] += 1
        e["cause"][cause_of(r["pair"], r["sentence_id"], r["engine"], ko_term=t)] += 1
        e["sids"].append(r["sentence_id"])
    # lexicon 에 없는 말 — 빠진 자리(omission.where) 조각 중 어떤 lexicon 줄도 안 걸리는 것
    if (r.get("omission") or {}).get("verdict") == "있음" and r["omission"].get("where"):
        for frag in SPLIT_RE.split(r["omission"]["where"]):
            frag = frag.strip(" 「」'\".")
            fk = K(frag)
            if len(fk) < 2 or fk not in ktext:
                continue
            if any(k in fk or fk in k for k in any_keys if len(k) >= 2):
                continue
            u = unmatched[frag]
            u["n"] += 1
            u["cells"][f"{r['engine']}:{r['pair']}"] += 1
            u["sids"].add(r["sentence_id"])

# ----------------------------------------------------------------------------- A. 수치
A_num = {}
num_by_sid = collections.defaultdict(lambda: {"n": 0, "cells": collections.Counter(), "expected": set()})
for r in scores:
    nm = r.get("numbers") or {}
    cell = (r["engine"], r["pair"])
    c = A_num.setdefault(cell, {"wrong": 0, "total": 0})
    for it in nm.get("items", []):
        c["total"] += 1
        if it["result"] != "맞음":
            c["wrong"] += 1
            x = num_by_sid[r["sentence_id"]]
            x["n"] += 1
            x["cells"][f"{r['engine']}:{r['pair']}"] += 1
            x["expected"].add(it["expected"]["text"])

# ----------------------------------------------------------------------------- C. 나눔 (split-1)
sid_fail = collections.Counter()
for r in scores:
    for it in (r.get("names") or {}).get("items", []):
        if it["result"] in FAIL:
            sid_fail[r["sentence_id"]] += 1
name_sids = collections.defaultdict(set)
for s in sents.values():
    for n in s["names"]:
        name_sids[n].add(s["id"])
multi = {n: ids for n, ids in name_sids.items() if len(ids) >= 2}


def split_score(sel):
    chk = set(sents) - sel
    pen = 0.0
    for n, ids in multi.items():  # 두 문장 이상 이름은 양쪽에
        if not (ids & sel) or not (ids & chk):
            pen += 10
    def diff(f):
        return abs(sum(f(sents[i]) for i in sel) - sum(f(sents[i]) for i in chk))
    pen += diff(lambda s: len(s["names"]))
    pen += diff(lambda s: "숫자·단위" in s["tags"]) * 2
    pen += diff(lambda s: "부정" in s["tags"]) * 2
    pen += diff(lambda s: sid_fail[s["id"]]) / 10
    return pen


def make_split(seed=20261210, tries=20000):
    rnd = random.Random(seed)
    strata = collections.defaultdict(list)
    for s in sents.values():
        strata[(s["set"], s["side"])].append(s["id"])
    best = None
    for _ in range(tries):
        sel = set()
        for k, ids in sorted(strata.items()):
            ids = sorted(ids)
            rnd.shuffle(ids)
            h = len(ids) // 2 + (rnd.random() < 0.5 and len(ids) % 2)
            sel |= set(ids[:h])
        if len(sel) != 87:
            continue
        sc = split_score(sel)
        if best is None or sc < best[0]:
            best = (sc, sel)
    # 지역 개선 — 같은 층끼리 맞바꿈
    sc, sel = best
    improved = True
    while improved:
        improved = False
        for a in sorted(sel):
            for b in sorted(set(sents) - sel):
                if (sents[a]["set"], sents[a]["side"]) != (sents[b]["set"], sents[b]["side"]):
                    continue
                cand = (sel - {a}) | {b}
                c2 = split_score(cand)
                if c2 < sc - 1e-9:
                    sc, sel, improved = c2, cand, True
                    break
            if improved:
                break
    return sc, sel


# ----------------------------------------------------------------------------- B. 후보
# 코디 지시(2026-12-10): 순서 = ① 1차 못 잡은 말(시술명·부위·고민 · 횟수 순) ② proper ③ 나머지 시술명.
# 1차에서 안 틀린 부위·고민(옛 ④⑤⑥)은 후보에서 뺀다. Soniox context 는 압축 규칙 (1)~(5)를 적용한 크기로 센다.
def t2s(s):
    return N.to_simplified(s)


def forms_of(t, pair):
    """(원문 쪽 대표, 원문 쪽 별칭들, 대상 쪽 대표, 대상 쪽 별칭들). 대상 표기가 없으면 None."""
    lang, d = other(pair)
    nm = t["names"].get(lang)
    if not nm:
        return None
    ko = (t["ko"], list(t["ko_aliases"]))
    x = (nm["name"], list(nm["aliases"]))
    return (ko + x) if d == "ko→X" else (x + ko)


def ordered_rows(engine, pair, rank_from, sel):
    fails = {}
    for src in (A_names, A_other):
        for i, e in src.get((engine, pair), {}).items():
            f = fails.setdefault(i, {"n": 0, "n_select": 0, "cause": collections.Counter()})
            f["n"] += e["n"]
            f["n_select"] += sum(1 for s in e["sids"] if s in sel)
            f["cause"] += e["cause"]
    key = "n" if rank_from == "all" else "n_select"
    g1 = sorted([i for i in fails if fails[i][key] > 0], key=lambda i: (-fails[i][key], i))
    seen = set(g1)
    rows = [(i, "①") for i in g1]
    for g, f in (("②", lambda t: t.get("proper")), ("③", lambda t: t["type"] == "시술명")):
        for t in terms:
            if t["id"] not in seen and f(t):
                rows.append((t["id"], g))
                seen.add(t["id"])
    return rows, fails


def fields_for(group, fail):
    if group == "①":
        c = fail["cause"]
        fs = []
        if c["인식"] or c["원문표기없음"] or c["미상"]:
            fs.append("인식")
        if c["번역"] or c["원문표기없음"] or c["미상"]:
            fs.append("번역")
        return fs or ["인식", "번역"]
    return ["인식", "번역"]  # ②③ 시술명


# 압축 규칙 — 누적으로 적용(R0 = 운영식 · R5 = 다 적용). 채택안 = R5 (단 (3) 은 ① 줄의 자기 매핑을 남김)
VARIANTS = ["R0", "R1", "R2", "R3", "R4", "R5"]


def soniox_parts(t, pair, fs, group, v):
    """한 줄이 변형 v 에서 context 에 보태는 terms · translation_terms."""
    lang, d = other(pair)
    trad = lang in ("zh-Hant", "yue")
    f = forms_of(t, pair)
    if not f:
        return [], []
    s_rep, s_al, t_rep, t_al = f
    cv_src = (lambda s: t2s(s)) if trad and d == "X→ko" else (lambda s: s)
    cv_tgt = (lambda s: t2s(s)) if trad and d == "ko→X" else (lambda s: s)
    terms_ = [cv_src(x) for x in [s_rep, *s_al]] if "인식" in fs else []
    tt = []
    if "번역" in fs:
        srcs = [s_rep, *s_al] if v in ("R0", "R1", "R2", "R3") else [s_rep]  # (4) 별칭은 인식에만
        tt = [{"source": cv_src(s), "target": cv_tgt(t_rep)} for s in srcs]
        if v in ("R0", "R1"):  # (2) 전: 반대 방향도(운영 two_way 식)
            tt += [{"source": cv_tgt(s), "target": cv_src(s_rep)} for s in [t_rep, *t_al]]
        if v in ("R3", "R4", "R5"):  # (3) 같은 표기 빼기 — ① 줄은 남김(문서: 이름을 그대로 두려면 자기 자신으로 매핑)
            tt = [p for p in tt if K(p["source"]) != K(p["target"]) or group == "①"]
    return terms_, tt


def soniox_size(ctx, v):
    if v == "R0":
        return len(json.dumps(ctx, ensure_ascii=False))
    return len(json.dumps(ctx, ensure_ascii=False, separators=(",", ":")))  # (1) 공백 없이


def build(engine, pair, rank_from, sel):
    lang, d = other(pair)
    rows, fails = ordered_rows(engine, pair, rank_from, sel)
    out = []
    base_text = prompt["text_joiner"].join(prompt["text"])
    if engine == "soniox":
        ctxs, seen_t, seen_s, marks = {}, {}, {}, {v: {} for v in VARIANTS}
        for v in VARIANTS:
            ctxs[v] = {"general": [{"key": g["key"], "value": g["value"]} for g in prompt["general"]],
                       "text": base_text, "terms": [], "translation_terms": []}
            seen_t[v], seen_s[v] = set(), set()
        base = {v: soniox_size(ctxs[v], v) for v in VARIANTS}
        removed5 = 0
    else:
        sp_rep, sp_all, seen_sp_rep, seen_sp_all = [], [], set(), set()
        gloss_n, seen_g, marks = 0, set(), {}
    g_ok = lang not in DEEPL_NO_GLOSSARY
    for rank, (i, g) in enumerate(rows, 1):
        t = by_id[i]
        f = fails.get(i, {"n": 0, "n_select": 0, "cause": collections.Counter()})
        fs = fields_for(g, f)
        reason = {"①": f"1차 못 잡음 {f['n']}회", "②": "proper", "③": "시술명"}[g]
        row = {"rank": rank, "id": i, "group": g, "type": t["type"], "level": t.get("level"),
               "proper": bool(t.get("proper")), "ko": t["ko"], "reason": reason,
               "fails": {"all": f["n"], "select": f["n_select"], "cause": dict(f["cause"])}, "fields": fs}
        if not forms_of(t, pair):
            row["note"] = [f"{lang} 표기 없음"]
        if engine == "soniox":
            for v in VARIANTS:
                tm, tt = soniox_parts(t, pair, fs, g, v)
                if v == "R5":  # (5) text 에 이미 있는 말은 terms 에서 뺀다
                    keep = [x for x in tm if K(x) not in K(base_text)]
                    removed5 += len(tm) - len(keep)
                    tm = keep
                tm = [x for x in tm if x not in seen_t[v]]
                seen_t[v] |= set(tm)
                tt = [p for p in tt if p["source"] not in seen_s[v]]
                seen_s[v] |= {p["source"] for p in tt}
                ctxs[v]["terms"] += tm
                ctxs[v]["translation_terms"] += tt
                size = soniox_size(ctxs[v], v)
                for m in SONIOX_MARKS:
                    if m not in marks[v] and size > m:
                        marks[v][m] = rank
                if v == "R5":
                    row.update({"terms": tm, "translation_terms": tt, "cum_chars": size})
                if v == "R0":
                    row["cum_chars_R0"] = size
        else:
            fo = forms_of(t, pair)
            if fo and "인식" in fs:
                s_rep, s_al = fo[0], fo[1]
                add_rep = [x for x in [s_rep] if x not in seen_sp_rep]
                add_all = [x for x in [s_rep, *s_al] if x not in seen_sp_all]  # 중복 금지(문서) → 한 번만
            else:
                add_rep, add_all = [], []
            seen_sp_rep |= set(add_rep); sp_rep += add_rep
            seen_sp_all |= set(add_all); sp_all += add_all
            c_all, c_rep = len("\n".join(sp_all)), len("\n".join(sp_rep))
            add_g = []
            if g_ok and fo and "번역" in fs:
                p = {"source": fo[0], "target": fo[2]}  # (4) 별칭 없이 대표만
                if (K(p["source"]) != K(p["target"]) or g == "①") and p["source"] not in seen_g:
                    add_g = [p]
                    seen_g.add(p["source"])
            gloss_n += len(add_g)
            row.update({"spoken_terms": add_all, "spoken_lang": "ko" if d == "ko→X" else lang,
                        "cum_spoken_chars": c_all, "cum_spoken_chars_rep_only": c_rep,
                        "glossary": add_g if g_ok else "불가", "cum_glossary_entries": gloss_n if g_ok else None})
            if "all" not in marks and c_all > DEEPL_SPOKEN_LIMIT:
                marks["all"] = rank
            if "rep" not in marks and c_rep > DEEPL_SPOKEN_LIMIT:
                marks["rep"] = rank
        out.append(row)
    meta = {"engine": engine, "pair": pair, "direction": d, "lang": lang, "rows": len(out),
            "rank_from": rank_from,
            "order": "① 1차 못 잡은 말(시술명·부위·고민 · 횟수 많은 순) ② proper ③ 나머지 시술명 — 1차에서 안 틀린 부위·고민은 뺌",
            "fields_rule": "① = 원인대로(인식 틀림 → 인식 · 번역 틀림 → 번역 · 원문표기없음/미상 → 둘 다) · ②③ = 인식+번역",
            "counts": dict(collections.Counter(r["group"] for r in out)),
            "group1_select_only": sum(1 for r in out if r["group"] == "①" and r["fails"]["select"] > 0)}
    if engine == "soniox":
        meta["size"] = {
            "unit": "context JSON 글자 수(ensure_ascii=False · 프롬프트 general+text 포함)",
            "adopted": "R5 (rows[].cum_chars)",
            "variants": {v: {"base_prompt_chars": base[v], "total_chars": soniox_size(ctxs[v], v),
                             "terms": len(ctxs[v]["terms"]), "translation_terms": len(ctxs[v]["translation_terms"]),
                             "first_rank_over": {str(m): marks[v].get(m) for m in SONIOX_MARKS}} for v in VARIANTS},
            "rule5_removed_terms": removed5,
            "note": "first_rank_over[m] = 이 순위 줄을 넣으면 m 자를 넘음 · null = 전부 넣어도 안 넘음",
            "script": "zh-Hant·yue 는 운영처럼 간체(t2s)로 넣음" if lang in ("zh-Hant", "yue") else None}
    else:
        meta["size"] = {"spoken_terms_lang": "ko" if d == "ko→X" else lang,
                        "spoken_limit_chars": DEEPL_SPOKEN_LIMIT,
                        "first_rank_over_spoken300": marks.get("all"),
                        "first_rank_over_spoken300_rep_only": marks.get("rep"),
                        "spoken_total_chars": out[-1]["cum_spoken_chars"] if out else 0,
                        "glossary": "불가(th·yue)" if not g_ok else
                                    {"entries_total": out[-1]["cum_glossary_entries"] if out else 0,
                                     "limit": "문서에 없음(플랜이 개수만)"},
                        "paths": "② Voice(spoken terms + glossary) · ③ 받아쓰기 → /v2/translate(glossary + context + custom_instructions)"
                                 + (" · ko-yue 는 ② 불가 · ③ 의 대상 YUE 확인 필요(glossary 불가)" if pair == "ko-yue" else ""),
                        "script": "zh-Hant 원문 spoken terms 는 대본 표기 그대로(간체/번체 중 무엇이 걸리는지 실물 확인 항목)"
                                  if lang == "zh-Hant" and d == "X→ko" else None}
    return {"meta": meta, "rows": out}


# ----------------------------------------------------------------------------- 실행
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--rank-from", choices=("all", "select"), default="all")
    ap.add_argument("--data-out", default="survey-1-data.json",
                    help="A 표 원자료 파일 이름(tuning/ 아래). survey-1 원자료를 지키려면 다른 이름으로 — eval-tuning 은 survey-2-data.json")
    a = ap.parse_args()

    sc, sel = make_split()
    chk = sorted(set(sents) - sel)
    sel_l = sorted(sel)

    def stats(ids):
        ss = [sents[i] for i in ids]
        return {"sentences": len(ss), "set": dict(collections.Counter(s["set"] for s in ss)),
                "side": dict(collections.Counter(s["side"] for s in ss)),
                "name_slots": sum(len(s["names"]) for s in ss),
                "numbers_tag": sum("숫자·단위" in s["tags"] for s in ss),
                "negation_tag": sum("부정" in s["tags"] for s in ss),
                "full1_name_fails_soniox_deepl": sum(sid_fail[i] for i in ids),
                "speech_sec": {l: round(sum((sheet.get((p, i)) or {}).get("audio", {}).get("speech_sec", 0)
                                            for i in ids), 1)
                               for l, p in [("ko", "ko-en")] + [(x, f"{x}-ko") for x in LANGS]}}

    multi_both = sum(1 for n, ids in multi.items() if ids & sel and ids - sel)
    split = {"_doc": "2차 튜닝 문장 나눔 — 고르는 쪽(select)으로 단어집 길이·칸을 고르고, 최종 점수는 확인하는 쪽(check)으로만 낸다",
             "version": "split-1", "seed": 20261210, "method": "층(set×side) 안에서 반반 · 무작위 20000회 + 맞바꿈 개선 · "
             "벌점 = 두 문장 이상 이름이 한쪽에만(×10) + 이름 자리 수 차 + 숫자·부정 태그 차(×2) + 1차 시술명 실패 수 차(÷10)",
             "score": round(sc, 2), "select": sel_l, "check": chk,
             "stats": {"select": stats(sel_l), "check": stats(chk),
                       "multi_sentence_names": len(multi), "multi_names_on_both_sides": multi_both,
                       "single_sentence_names": sum(1 for ids in name_sids.values() if len(ids) == 1)}}
    (EVAL / "data" / "split-1.json").write_text(json.dumps(split, ensure_ascii=False, indent=1) + "\n")

    summary = {}
    for eng in ENGINES:
        for p in PAIRS:
            if eng == "deepl" and p in DEEPL_NO_ENGINE:
                continue
            c = build(eng, p, a.rank_from, sel)
            body = ",\n".join(json.dumps(r, ensure_ascii=False) for r in c["rows"])
            (TUNING / "candidates" / f"{eng}-{p}.json").write_text(
                '{"meta": ' + json.dumps(c["meta"], ensure_ascii=False, indent=1) + ',\n"rows": [\n' + body + "\n]}\n")
            summary[f"{eng}:{p}"] = c["meta"]

    def cell_dump(src):
        o = {}
        for (e, p), d in src.items():
            o[f"{e}:{p}"] = sorted(
                [{"id": i, "ko": by_id[i]["ko"], "type": by_id[i]["type"], "n": v["n"], "cause": dict(v["cause"]),
                  "sids": sorted(set(v["sids"]))} for i, v in d.items()], key=lambda x: (-x["n"], x["id"]))
        return o

    data = {
        "_doc": "survey-1.md 의 원자료 — survey.py 가 만든다",
        "names_slots_total": {f"{e}:{p}": n for (e, p), n in names_total.items()},
        "A_names": cell_dump(A_names),
        "A_area_concern": cell_dump(A_other),
        "A_numbers": {f"{e}:{p}": v for (e, p), v in A_num.items()},
        "numbers_by_sentence": sorted([{"sid": s, "text": sents[s]["text"], "expected": sorted(v["expected"]),
                                        "wrong": v["n"], "cells": dict(v["cells"])} for s, v in num_by_sid.items()],
                                      key=lambda x: -x["wrong"]),
        "unmatched_omission_fragments": sorted([{"frag": f, "n": v["n"], "cells": len(v["cells"]),
                                                 "sids": sorted(v["sids"])} for f, v in unmatched.items()],
                                               key=lambda x: (-x["n"], x["frag"])),
        "candidates_meta": summary,
    }
    (TUNING / a.data_out).write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n")
    print("ok", len(summary), "candidate files · split score", round(sc, 2))


if __name__ == "__main__":
    main()
