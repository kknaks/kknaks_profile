"""수치 — 숫자 · 단위 · 기간 · 횟수. 정답과 결과에서 (값, 단위)를 뽑아 정규화한 뒤 대조한다.

판정(정답의 수치마다):
- 맞음: 같은 값 · 같은 단위(정답 쪽 단위가 없으면 값만 같아도 맞음)
- 틀림: 같은 단위인데 값이 다름 · 또는 같은 값인데 단위가 다름
- 빠짐: 결과에 그 값도 그 단위도 없음
행 판정: 정답에 수치 없음 → 해당 없음 · 전부 맞음 → 맞음 · 하나라도 틀림 → 틀림 · 그 밖 → 빠짐.
시술명 안의 숫자(Re2O · 클라리티2 · O2Derm 등)는 exclude 로 빼고 뽑는다(라틴 글자에 붙은 숫자도 뺀다).
"""

import re

from score import normalize as N

RANGE_SEP = re.compile(r"^\s*(~|〜|～|-|–|—|到|至|to|and|or|或|或者|ถึง|หรือ|ー|에서|이나|や|か)\s*$")
ARABIC = re.compile(r"\d+(?:\.\d+)?")
CJK = re.compile(r"[零〇一二两兩三四五六七八九十百千万萬]+")
KO_NATIVE = re.compile(r"(?<![가-힣])(" + "|".join(sorted(N.KO_NATIVE, key=len, reverse=True)) + r")(?=\s?[가-힣])")
EN_WORD = re.compile(r"\b(" + "|".join(sorted(N.EN_WORDS, key=len, reverse=True)) + r")(?=[\s-])")
TH_WORD = re.compile("(" + "|".join(sorted(N.TH_WORDS, key=len, reverse=True)) + ")")
MONTH = re.compile("(" + "|".join(sorted(N.MONTH_NAMES, key=len, reverse=True)) + ")")


def _prep(text: str, exclude=()) -> str:
    t = N.text_norm(text).translate(N.THAI_DIGITS)
    for ex in sorted({N.text_norm(e) for e in exclude if e}, key=len, reverse=True):
        t = t.replace(ex, " ")
    return re.sub(r"(?<=\d),(?=\d{3}\b)", "", t)  # 1,000 → 1000


def quantities(text: str, exclude=()) -> list[dict]:
    """[{value, unit, text}] — 글 순서대로."""
    t = _prep(text, exclude)
    found = []  # (start, end, value, unit)
    taken = [False] * (len(t) + 1)

    def add(start, end, value, unit):
        if any(taken[start:end]):
            return
        for i in range(start, end):
            taken[i] = True
        found.append((start, end, value, unit))

    for phrase, values in sorted(N.FIXED_PHRASES.items(), key=lambda kv: -len(kv[0])):
        for m in re.finditer(re.escape(N.text_norm(phrase)), t):
            if any(taken[m.start():m.end()]):
                continue
            for i, (value, unit) in enumerate(values):  # 두세 번 = 2회 · 3회 — 같은 자리를 값 수만큼 나눠 쓴다
                add(m.start() + i, m.start() + i + 1 if i < len(values) - 1 else m.end(), value, unit)
    for m in MONTH.finditer(t):
        if m.group(1).isascii() and (t[m.end():m.end() + 1].isalpha() or t[m.start() - 1:m.start()].isalpha()):
            continue
        if m.group(1) == "may":  # 영어 may(조동사)와 구분 안 됨 — 쓰지 않음
            continue
        add(m.start(), m.end(), N.MONTH_NAMES[m.group(1)], "month_of_year")
    for m in ARABIC.finditer(t):
        before = t[m.start() - 1:m.start()]
        if before.isascii() and before.isalpha():
            continue  # re2o 같은 이름 속 숫자
        unit, used = N.unit_of(t[m.end():])
        after = t[m.end():m.end() + 1]
        if unit is None and after.isascii() and after.isalpha():
            continue  # 4d 같은 이름 속 숫자
        value = float(m.group()) if "." in m.group() else int(m.group())
        add(m.start(), m.end() + used, value, unit)
    for m in CJK.finditer(t):
        rest = t[m.end():]
        if rest.startswith(("个", "個", "ヶ", "ケ", "カ")) and not N.unit_of(rest)[0]:
            rest = rest[1:]
        unit, used = N.unit_of(rest)
        if unit is None or (unit == "minute" and rest.startswith("分") and not rest.startswith(("分钟", "分鐘"))):
            continue  # 단위 없는 한자 숫자(一起 · 统一 …) · 十分(매우) 은 수치가 아님
        if t[m.start() - 1:m.start()] == "第":
            continue  # 第一次 = 처음(서수)
        value = N.cjk_number(m.group())
        if value is not None:
            add(m.start(), m.end() + (len(t[m.end():]) - len(rest)) + used, value, unit)
    for rx, table in ((KO_NATIVE, N.KO_NATIVE), (EN_WORD, N.EN_WORDS), (TH_WORD, N.TH_WORDS)):
        for m in rx.finditer(t):
            unit, used = N.unit_of(t[m.end():].lstrip("-"))
            if unit is None or unit == "month_of_year":
                continue
            if m.group(1) in ("a", "an") and unit == "times":
                continue  # at a time · a time 은 수치 아님
            add(m.start(), m.end() + used + (1 if t[m.end():m.end() + 1] == "-" else 0), table[m.group(1)], unit)

    found.sort()
    # 범위 2~3일 · 2到3天 · 2 to 3 days — 앞 숫자에 뒤 단위를 준다
    out = [list(x) for x in found]
    for a, b in zip(out, out[1:]):
        if a[3] is None and b[3] is not None and RANGE_SEP.match(t[a[1]:b[0]]):
            a[3] = b[3]
    return [{"value": v, "unit": u, "text": t[s:e].strip()} for s, e, v, u in out]


def compare(answer: str, result: str, exclude_answer=(), exclude_result=()) -> dict:
    want = quantities(answer, exclude_answer)
    if not want:
        return {"verdict": "해당 없음", "correct": 0, "total": 0, "items": [], "reason": "[기계] 정답에 수치 없음"}
    got = quantities(result or "", exclude_result)
    pool = list(got)
    items = []

    def take(pred):
        for i, q in enumerate(pool):
            if pred(q):
                return pool.pop(i)
        return None

    for q in want:
        hit = take(lambda g: g["value"] == q["value"] and (q["unit"] is None or g["unit"] == q["unit"]))
        if hit:
            items.append({"expected": q, "found": hit, "result": "맞음"})
            continue
        wrong = (q["unit"] is not None and take(lambda g: g["unit"] == q["unit"])) or \
            take(lambda g: g["value"] == q["value"])
        if wrong:
            items.append({"expected": q, "found": wrong, "result": "틀림"})
        else:
            items.append({"expected": q, "found": None, "result": "빠짐"})
    correct = sum(1 for i in items if i["result"] == "맞음")
    if correct == len(items):
        verdict = "맞음"
    elif any(i["result"] == "틀림" for i in items):
        verdict = "틀림"
    else:
        verdict = "빠짐"
    parts = []
    for i in items:
        e = _fmt(i["expected"])
        if i["result"] == "맞음":
            parts.append(f"{e} 있음")
        elif i["result"] == "틀림":
            parts.append(f"{e} 틀림, 결과에는 {_fmt(i['found'])}")
        else:
            parts.append(f"{e} 없음")
    return {"verdict": verdict, "correct": correct, "total": len(items), "items": items,
            "reason": "[기계] " + " · ".join(parts)}


def _fmt(q: dict) -> str:
    return f"{q['value']}{'' if q['unit'] is None else ' ' + q['unit']}({q['text']})"
