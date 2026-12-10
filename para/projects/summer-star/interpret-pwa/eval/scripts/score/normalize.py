"""정규화 규칙 한 곳 — 간체/번체 · 전각/반각 · 라틴 악센트 · 숫자 표기(한자 · 한국어 고유어 · 태국 숫자 · 영어 낱말) ·
단위 이름. 시술명 · 수치 채점이 모두 여기를 쓴다. 단위 시험: tests/test_normalize.py

규칙
1. 글자: NFKC(전각 → 반각 · 호환 문자) → 번체를 간체로(OpenCC t2s) → 소문자.
2. 이름 비교(name_key): 1 + 라틴 악센트 제거(JUVÉDERM = JUVEDERM) + 글자 · 숫자 아닌 것 전부 제거(띄어쓰기 · 가운뎃점 ·
   하이픈 · 괄호 · +). 태국 · 한글 · 한자의 결합 문자는 건드리지 않는다.
3. 숫자: 아라비아 숫자 · 태국 숫자(๐~๙) · 한자 숫자(一~九 · 十 · 百 · 千 · 万 · 两) · 한국어 고유어(한·두·세·네…열,
   단위 앞에서만) · 영어 낱말(one~twelve · twenty… · a/an 단위 앞) · 태국 낱말(หนึ่ง~สิบ, 단위 앞에서만) →
   정수/소수. once = 1회 · twice = 2회 · 일주일 = 1주 · ครั้งเดียว = 1회.
4. 단위: UNITS 표의 표기를 정규 단위 이름으로(unit · shot · cc · month · week · day · minute · hour · times · kj ·
   pulse · month_of_year · percent …). 표에 없는 말이 붙은 숫자는 단위 없음(None) — 값만 대조.
"""

import re
import unicodedata
from functools import lru_cache


@lru_cache(maxsize=1)
def _t2s():
    from opencc import OpenCC

    return OpenCC("t2s")


def to_simplified(text: str) -> str:
    return _t2s().convert(text) if text else text


def _strip_latin_accents(text: str) -> str:
    out = []
    for ch in text:
        if ch.isalpha() and "LATIN" in unicodedata.name(ch, ""):
            base = unicodedata.normalize("NFKD", ch)
            out.append("".join(c for c in base if not unicodedata.combining(c)))
        else:
            out.append(ch)
    return "".join(out)


def text_norm(text: str) -> str:
    """규칙 1."""
    if not text:
        return ""
    return to_simplified(unicodedata.normalize("NFKC", text)).casefold()


def name_key(text: str) -> str:
    """규칙 2 — 이름 비교용."""
    t = _strip_latin_accents(text_norm(text))
    return "".join(ch for ch in t if ch.isalnum() or unicodedata.category(ch) in ("Mn", "Mc"))


# ---------------------------------------------------------------------------- 숫자
THAI_DIGITS = str.maketrans("๐๑๒๓๔๕๖๗๘๙", "0123456789")
CJK_DIGITS = {"零": 0, "〇": 0, "一": 1, "二": 2, "两": 2, "兩": 2, "三": 3, "四": 4, "五": 5, "六": 6, "七": 7, "八": 8,
              "九": 9}
CJK_UNITS = {"十": 10, "百": 100, "千": 1000}
CJK_BIG = {"万": 10000, "萬": 10000}


def cjk_number(text: str) -> int | None:
    """한자 숫자 → 정수. 五十 = 50 · 十二 = 12 · 两 = 2 · 三千 = 3000 · 一万五千 = 15000. 숫자가 아니면 None."""
    if not text or any(ch not in CJK_DIGITS and ch not in CJK_UNITS and ch not in CJK_BIG for ch in text):
        return None
    total, section, digit = 0, 0, None
    for ch in text:
        if ch in CJK_DIGITS:
            digit = CJK_DIGITS[ch]
        elif ch in CJK_UNITS:
            section += (1 if digit is None else digit) * CJK_UNITS[ch]
            digit = None
        else:  # 万
            section += digit or 0
            total += (section or 1) * CJK_BIG[ch]
            section, digit = 0, None
    return total + section + (digit or 0)


KO_NATIVE = {"한": 1, "두": 2, "세": 3, "네": 4, "다섯": 5, "여섯": 6, "일곱": 7, "여덟": 8, "아홉": 9, "열": 10}
EN_WORDS = {"one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9,
            "ten": 10, "eleven": 11, "twelve": 12, "fifteen": 15, "twenty": 20, "thirty": 30, "forty": 40,
            "fifty": 50, "sixty": 60, "hundred": 100, "a": 1, "an": 1, "single": 1}
TH_WORDS = {"หนึ่ง": 1, "สอง": 2, "สาม": 3, "สี่": 4, "ห้า": 5, "หก": 6, "เจ็ด": 7, "แปด": 8, "เก้า": 9, "สิบ": 10}

# ---------------------------------------------------------------------------- 단위 (표기 → 정규 이름)
# 긴 표기가 먼저 맞도록 길이 순으로 정렬해 쓴다. 번체는 text_norm 에서 간체가 되므로 간체만 적어도 되지만 읽기 쉽게 둘 다 둔다.
UNITS = {
    "unit": ["units", "unit", "u", "유닛", "단위", "单位", "單位", "単位", "ユニット", "ยูนิต", "หน่วย"],
    "shot": ["shots", "shot", "샷", "发", "發", "ショット", "ช็อต", "ช็อท"],
    "cc": ["cc", "ml", "씨씨", "毫升", "ซีซี", "シーシー"],
    "month": ["months", "month", "개월", "달", "个月", "個月", "か月", "ヶ月", "カ月", "ケ月", "เดือน"],
    "week": ["weeks", "week", "주일", "주", "个星期", "個星期", "星期", "个礼拜", "個禮拜", "礼拜", "禮拜", "周", "週間", "週",
             "สัปดาห์", "อาทิตย์"],
    "day": ["days", "day", "일", "天", "日", "วัน"],
    "minute": ["minutes", "minute", "mins", "min", "분", "分钟", "分鐘", "分", "นาที"],
    "hour": ["hours", "hour", "시간", "小时", "小時", "钟头", "鐘頭", "钟", "鐘", "時間", "ชั่วโมง"],
    "times": ["times", "time", "sessions", "session", "treatments", "회", "번", "차례", "次", "回", "ครั้ง"],
    "kj": ["kilojoules", "kilojoule", "kj", "킬로줄", "千焦耳", "千焦", "キロジュール", "กิโลจูล"],
    "pulse": ["pulses", "pulse", "펄스", "个脉冲", "個脈衝", "脉冲", "脈衝", "パルス", "พัลส์"],
    "percent": ["%", "퍼센트", "percent"],
    "line": ["lines", "line", "줄", "本", "条", "條", "เส้น"],
    "sheet": ["sheets", "sheet", "장", "枚", "แผ่น"],
    "area": ["areas", "area", "부위", "部位", "จุด"],
    "month_of_year": ["월", "月"],
}
MONTH_NAMES = {"january": 1, "february": 2, "march": 3, "april": 4, "may": 5, "june": 6, "july": 7, "august": 8,
               "september": 9, "october": 10, "november": 11, "december": 12,
               "มกราคม": 1, "กุมภาพันธ์": 2, "มีนาคม": 3, "เมษายน": 4, "พฤษภาคม": 5, "มิถุนายน": 6, "กรกฎาคม": 7,
               "สิงหาคม": 8, "กันยายน": 9, "ตุลาคม": 10, "พฤศจิกายน": 11, "ธันวาคม": 12}
FIXED_PHRASES = {  # 숫자 없이 수치를 뜻하는 말 → [(값, 단위)…]
    "일주일": [(1, "week")], "once": [(1, "times")], "twice": [(2, "times")], "ครั้งเดียว": [(1, "times")],
    "두세 번": [(2, "times"), (3, "times")], "두세번": [(2, "times"), (3, "times")],
    "两三次": [(2, "times"), (3, "times")], "二三回": [(2, "times"), (3, "times")],
    "สองสามครั้ง": [(2, "times"), (3, "times")],
}


@lru_cache(maxsize=1)
def unit_table() -> list[tuple[str, str]]:
    pairs = []
    for canon, words in UNITS.items():
        for w in words:
            pairs.append((text_norm(w), canon))
    pairs.sort(key=lambda p: -len(p[0]))
    return pairs


# 숫자와 단위 사이의 양사 — 「50개의 단위」 · 「50 개 단위」 · 「50个单位」(eval-fix · pilot-1 en-ko F-012 deepl).
# 단위가 바로 맞지 않을 때만 건너뛰고, 건너뛴 뒤에도 단위가 없으면 단위 없음(「50개」 = 값만). 「개월」은 month 가 먼저 맞는다.
COUNTERS = ("개의", "개", "个", "個")


def unit_of(text_after: str) -> tuple[str | None, int]:
    """숫자 바로 뒤(이미 text_norm 된) 글에서 단위 → (정규 단위, 소비한 글자 수). 양사(개 · 개의 · 个 · 個)를 건너뛴다."""
    unit, used = _unit_direct(text_after)
    if unit is not None:
        return unit, used
    s = text_after.lstrip(" ")
    for c in COUNTERS:
        if s.startswith(c):
            rest = s[len(c):]
            unit, used = _unit_direct(rest)
            word = rest.lstrip(" ")[:used - (len(rest) - len(rest.lstrip(" ")))]
            nxt = rest[used:used + 1]
            if unit is not None and len(word) == 1 and "가" <= word <= "힣" and nxt and "가" <= nxt <= "힣":
                continue  # 「3개 장비」 · 「2개 주사」 — 한 글자 한글 단위가 낱말 머리일 뿐
            if unit is not None:
                return unit, (len(text_after) - len(rest)) + used
    return None, 0


def _unit_direct(text_after: str) -> tuple[str | None, int]:
    s = text_after.lstrip(" ")
    if s.startswith("-") and len(s) > 1 and s[1].isalpha():  # 5-session · two-week
        s = s[1:]
    skipped = len(text_after) - len(s)
    for word, canon in unit_table():
        if s.startswith(word):
            end = len(word)
            # 라틴 단위는 낱말 경계에서만(2cc · 50 units 는 맞고 2ccc · 3months 의 일부는 아님)
            if word.isascii() and word.isalpha() and end < len(s) and s[end].isascii() and s[end].isalpha():
                continue
            return canon, skipped + end
    return None, 0
