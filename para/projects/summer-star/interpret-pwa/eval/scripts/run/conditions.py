"""conditions — 2차 튜닝 조건(eval/tuning/conditions.json)을 쌍마다 엔진 형식 값으로 뽑는다. 네트워크 없음(순수 함수).

조건이 없으면(기본) 실행기는 1차와 똑같이 돈다 — 이 모듈은 쓰이지 않는다.

뽑는 값(쌍 하나):
- soniox-3 → Soniox config_message.context {general, text, terms, translation_terms} + 크기(글자 수 · 공백 없는 JSON)
- deepl-2  → spoken terms(원문 언어 · 300자까지) + glossary(그 쌍 후보 전부 · th/yue 없음)
- deepl-3  → deepl-2 와 같은 spoken terms · glossary + /v2/translate 값(custom_instructions · context · model_type)
값은 후보 파일(tuning/candidates/<후보>-<쌍>.json · survey.py 가 lexicon-2 · --rank-from select 로 만듦)의 순서와
압축 규칙(R5)을 그대로 따른다. 여기서는 잇고 · 중복을 빼고 · 300자에서 자르고 · 언어 코드를 엔진 값으로 바꾼다.
in_lexicon(채점)을 위해 실제로 넣은 줄 id 를 칸별로 남긴다(recognition_ids · translation_ids).
"""

import hashlib
import json
from functools import lru_cache

from common.paths import EVAL

TUNING = EVAL / "tuning"
VOICE_SPOKEN_LANG = {"zh-Hant": "zh"}  # spoken terms 언어 = ISO 639-1(문서) — 대만 원문도 zh 목록(번체 그대로)


def _load(path):
    return json.loads(path.read_text(encoding="utf-8"))


@lru_cache(maxsize=1)
def spec() -> dict:
    return _load(EVAL / "data" / "tuning-conditions.json")


@lru_cache(maxsize=1)
def prompt() -> dict:
    return _load(EVAL / spec()["prompt"])


@lru_cache(maxsize=1)
def split() -> dict:
    """{문장ID: "select" | "check"}."""
    s = _load(EVAL / spec()["split"])
    return {**{x: "select" for x in s["select"]}, **{x: "check" for x in s["check"]}}


def split_version() -> str:
    return _load(EVAL / spec()["split"])["version"]


def names() -> list[str]:
    return list(spec()["conditions"])


def get(name: str) -> dict:
    conds = spec()["conditions"]
    if name not in conds:
        raise ValueError(f"알 수 없는 조건: {name} (가능: {', '.join(conds)})")
    return {"name": name, **conds[name]}


def vendor(cond: dict) -> str:
    """키 · 동시 한도 · 사용량을 나누는 단위(config engines 의 이름)."""
    return {"deepl3": "deepl"}.get(cond["engine"], cond["engine"])


def unsupported(cond: dict, pair: str) -> str | None:
    if pair in cond.get("unsupported_pairs", []):
        return f"조건 {cond['name']}: 쌍 {pair} 불가(conditions.json unsupported_pairs — 문서)"
    return None


@lru_cache(maxsize=64)
def candidates(cond_name: str, pair: str) -> dict:
    cond = get(cond_name)
    path = TUNING / cond["candidates"].format(pair=pair)
    if not path.exists():
        raise FileNotFoundError(f"후보 파일 없음: {path.relative_to(EVAL)}")
    return _load(path)


def instruction_lines() -> list[str]:
    p = prompt()
    return list(p["text"]) + list((p.get("tuning_additions") or {}).get("text", []))


def prompt_text() -> str:
    return prompt()["text_joiner"].join(instruction_lines())


def general_pairs() -> list[dict]:
    return [{"key": g["key"], "value": g["value"]} for g in prompt()["general"]]


def compact(value) -> str:
    return json.dumps(value, ensure_ascii=False, separators=(",", ":"))


def digest(value) -> str:
    return hashlib.sha256(json.dumps(value, ensure_ascii=False, sort_keys=True).encode()).hexdigest()


# --------------------------------------------------------------------------- Soniox ③
def soniox_context(cond_name: str, pair: str) -> dict:
    cand = candidates(cond_name, pair)
    terms, tterms, seen_t, seen_s = [], [], set(), set()
    rec_ids, tr_ids = [], []
    # 쌍별 상한(conditions.json soniox-3.max_chars) — 넘는 첫 줄에서 멈춤(후보 순서 = ① → ② → ③ 이라 뒤쪽 ③ 부터 빠짐)
    max_chars = (get(cond_name).get("max_chars") or {}).get(pair)
    cut_at = None
    for row in cand["rows"]:
        if max_chars:
            trial_t = terms + [t for t in row.get("terms") or [] if t not in seen_t]
            trial_s = tterms + [{"source": p["source"], "target": p["target"]}
                                for p in row.get("translation_terms") or [] if p["source"] not in seen_s]
            trial = {"general": general_pairs(), "text": prompt_text(), "terms": trial_t, "translation_terms": trial_s}
            if len(compact(trial)) > max_chars:
                cut_at = row.get("rank")
                break
        add_t = [t for t in row.get("terms") or [] if t not in seen_t]
        add_s = [p for p in row.get("translation_terms") or [] if p["source"] not in seen_s]
        seen_t |= set(add_t)
        seen_s |= {p["source"] for p in add_s}
        terms += add_t
        tterms += [{"source": p["source"], "target": p["target"]} for p in add_s]
        if row.get("terms"):
            rec_ids.append(row["id"])
        if row.get("translation_terms"):
            tr_ids.append(row["id"])
    context = {"general": general_pairs(), "text": prompt_text(), "terms": terms, "translation_terms": tterms}
    size = {"chars": len(compact(context)),
            "chars_by_field": {k: len(compact(v)) for k, v in context.items()},
            "terms": len(terms), "translation_terms": len(tterms), "candidate_rows": len(cand["rows"]),
            "max_chars": max_chars, "cut_at_rank": cut_at}
    return {"kind": "soniox_context", "condition": cond_name, "pair": pair, "context": context, "size": size,
            "recognition_ids": rec_ids, "translation_ids": tr_ids,
            "candidates": {"file": cond_name_file(cond_name, pair), "rank_from": cand["meta"].get("rank_from")},
            "hash": digest(context)}


def cond_name_file(cond_name: str, pair: str) -> str:
    return "tuning/" + get(cond_name)["candidates"].format(pair=pair)


# --------------------------------------------------------------------------- DeepL ② · ③
def spoken_entry_ok(term: str) -> bool:
    """문서(spoken terms): 빈 줄 · 앞뒤 공백 · 제어문자(C0 · C1) 금지."""
    if not term or term != term.strip():
        return False
    return not any(ord(c) < 32 or 127 <= ord(c) < 160 for c in term)


def spoken_terms(cond_name: str, pair: str) -> dict:
    cond = get(cond_name)
    cand = candidates(cond_name, pair)
    limit = int(cond["spoken_terms"]["limit_chars"])
    entries, ids, seen, cut_at, skipped = [], [], set(), None, []
    for row in cand["rows"]:
        add = []
        for t in row.get("spoken_terms") or []:
            if t in seen or t in add:  # 대소문자 구분 중복 금지(문서) — 한 번만
                continue
            if not spoken_entry_ok(t):
                skipped.append(t)
                continue
            add.append(t)
        if not add:
            continue
        if len("\n".join(entries + add)) > limit:
            cut_at = row["rank"]  # 후보 순서대로 — 넘는 첫 줄에서 멈춘다(뒤의 짧은 줄로 채우지 않음)
            break
        entries += add
        seen |= set(add)
        ids.append(row["id"])
    src = pair.split("-ko")[0] if pair.endswith("-ko") else "ko"
    lang = VOICE_SPOKEN_LANG.get(src, src)
    return {"lang": lang, "entries": entries, "chars": len("\n".join(entries)), "limit_chars": limit,
            "cut_at_rank": cut_at, "ids": ids, "skipped_invalid": skipped, "hash": digest({"lang": lang, "entries": entries})}


def glossary(cond_name: str, pair: str) -> dict | None:
    cond = get(cond_name)
    g = cond["glossary"]
    src, tgt = (pair[:-3], "ko") if pair.endswith("-ko") else ("ko", pair[3:])
    if src in g["unsupported_langs"] or tgt in g["unsupported_langs"]:
        return None
    cand = candidates(cond_name, pair)
    entries, ids, seen = [], [], set()
    for row in cand["rows"]:
        gl = row.get("glossary")
        if not isinstance(gl, list):
            continue
        for p in gl:
            s, t = p["source"].strip(), p["target"].strip()
            if not s or not t or s in seen or "\t" in s + t or "\n" in s + t:
                continue
            entries.append([s, t])
            seen.add(s)
            ids.append(row["id"])
    lm = g.get("lang_map", {})
    value = {"source_lang": lm.get(src, src), "target_lang": lm.get(tgt, tgt), "entries": entries}
    return {**value, "ids": ids, "hash": digest(value)}


def translate_values(cond_name: str, pair: str) -> dict:
    cond = get(cond_name)
    tr = cond["translate"]
    tgt = "ko" if pair.endswith("-ko") else pair[3:]
    lines = instruction_lines()
    too_long = [x for x in lines if len(x) > 300]
    if too_long:
        raise ValueError(f"custom_instructions 한 개 300자 초과: {too_long}")
    ci = None if tgt in tr.get("custom_instructions_unsupported_targets", []) else lines
    context = "\n".join(f"{g['key']}: {g['value']}" for g in general_pairs())
    return {"model_type": tr["model_type"], "custom_instructions": ci,
            "custom_instructions_note": None if ci else tr.get("custom_instructions_note"),
            "context": context, "per": tr.get("per", "sentence")}


def deepl_values(cond_name: str, pair: str) -> dict:
    cond = get(cond_name)
    out = {"kind": cond["engine"], "condition": cond_name, "pair": pair,
           "spoken_terms": spoken_terms(cond_name, pair), "glossary": glossary(cond_name, pair),
           "candidates": {"file": cond_name_file(cond_name, pair), "rank_from": candidates(cond_name, pair)["meta"].get("rank_from")}}
    if cond["engine"] == "deepl3":
        out["translate"] = translate_values(cond_name, pair)
        out["voice_targets"] = cond.get("voice_targets", "none")
        out["voice_fallback_target"] = cond.get("voice_fallback_target", "en")
    sp, gl = out["spoken_terms"], out["glossary"]
    out["recognition_ids"] = list(sp["ids"])
    out["translation_ids"] = list(gl["ids"]) if gl else []
    return out


def values(cond_name: str, pair: str) -> dict:
    """조건 × 쌍의 엔진 형식 값 전부(기록용 · 엔진에 넘김)."""
    cond = get(cond_name)
    if cond["engine"] == "soniox":
        return soniox_context(cond_name, pair)
    return deepl_values(cond_name, pair)


def summary(v: dict) -> dict:
    """run.json · 기록지에 싣는 짧은 요약(목록 본문 없이)."""
    if v["kind"] == "soniox_context":
        return {"context_chars": v["size"]["chars"], "context_chars_by_field": v["size"]["chars_by_field"],
                "terms": v["size"]["terms"], "translation_terms": v["size"]["translation_terms"],
                "hash": v["hash"][:16], "candidates": v["candidates"]}
    sp, gl = v["spoken_terms"], v["glossary"]
    out = {"spoken_terms": {"lang": sp["lang"], "entries": len(sp["entries"]), "chars": sp["chars"],
                            "cut_at_rank": sp["cut_at_rank"], "id": v.get("spoken_terms_id"), "hash": sp["hash"][:16]},
           "glossary": None if gl is None else {"source_lang": gl["source_lang"], "target_lang": gl["target_lang"],
                                                "entries": len(gl["entries"]), "id": v.get("glossary_id"),
                                                "hash": gl["hash"][:16]},
           "candidates": v["candidates"]}
    if v.get("translate"):
        t = v["translate"]
        out["translate"] = {"model_type": t["model_type"],
                            "custom_instructions": len(t["custom_instructions"] or []),
                            "custom_instructions_note": t.get("custom_instructions_note"),
                            "context_chars": len(t["context"]), "per": t["per"]}
    return out
