"""가짜 값 생성 — 구조·길이·말투는 원본을 따르고 값은 전부 새로 만든다.

실행마다 다른 seed(되돌릴 수 없음) · 같은 실행 안에서는 같은 원본 → 같은 가짜(이름 · 외부 id).
"""

import hashlib
import random
import re
import secrets
import string
from datetime import date, timedelta

SALT = secrets.token_bytes(16)

SURNAMES = """김 이 박 최 정 강 조 윤 장 임 한 오 서 신 권 황 안 송 류 홍 전 고 문 양 손 배 백 허 유 남 심 노 하 곽 성 차 주 우 구 민 진 나 지 엄 채 원 천 방 공 현 함 변 염 여 추 도 소 석 선 설 마 길 연 위 표 명 기 반 왕 금 옥 육 인 맹 제 모 탁 국 어 은 편 용""".split()  # 한 글자씩(붙은 글이 우연히 실명이 되지 않게)
GIVEN = """민 서 지 현 우 준 하 윤 도 연 수 아 은 재 예 린 채 원 시 진 가 람 나 래 다 은 소 율 하 린 서 아 주 원 유 나 지 안 태 윤 건 우 승 민 현 서 도 윤 수 빈 예 준 지 호 은 우 하 준 서 준 지 민 서 윤 채 은 유 진 다 인 소 연 혜 린 세 아 보 람 슬 기 한 결""".split()
LATIN_FIRST = ["Mina", "Yuna", "Sora", "Haru", "Riko", "Emma", "Lena", "Nora", "Aiko", "Kana",
               "Linh", "Anna", "Maya", "Rina", "Saki", "Yuri", "Mei", "Ivy", "Ada", "Eva"]
LATIN_LAST = ["Tanaka", "Sato", "Nguyen", "Tran", "Smith", "Brown", "Ito", "Kato", "Wang",
              "Chen", "Lee", "Park", "Kim", "Mori", "Ono", "Abe", "Lim", "Tan", "Ng", "Le"]
KANA = "あいうえおかきくけこさしすせそたちつてとなにぬねのはひふへほまみむめもやゆよらりるれろわ"
KANJI = "佐田中山川木村井上原野森林松本小高橋石藤沢岡島谷花結愛咲芽衣美奈子真由里香静"
JAMO = "ᄀᄂᄃᄅᄆᄇᄉᄋᄌᄎᄏᄐᄑᄒ"
CJAMO = "ㄱㄴㄷㄹㅁㅂㅅㅇㅈㅊㅋㅌㅍㅎ"
ORIGINALS: set[str] = set()  # anonymize 가 채운다 — 가짜가 우연히 다른 실값과 같지 않게

WORDS = {
    1: list("좀꼭및등약후전중더잘금첫"),
    2: ["상담", "시술", "진행", "예정", "확인", "요청", "고객", "피부", "관리", "예약", "방문",
        "통증", "마취", "부위", "경과", "안내", "설명", "결정", "희망", "추가", "변경", "일정",
        "동행", "회복", "주의", "진정", "재생", "탄력", "보습", "색소", "모공", "리프", "토닝",
        "필러", "턱선", "이마", "눈가", "볼륨", "세안", "냉각", "연고", "처방", "접수", "대기"],
    3: ["원장님", "실장님", "재방문", "상담실", "시술실", "진정팩", "보호자", "마취제", "예약일",
        "첫방문", "리터치", "부기는", "다음주", "오전에", "오후에", "요청함", "확인함", "안내함"],
    4: ["사후관리", "경과관찰", "통증관리", "피부진정", "추가상담", "예약변경", "일정조율",
        "시술안내", "동의서명", "주의사항", "재생크림", "전체얼굴", "진행예정", "설명드림"],
}
KO_SENTENCES = [
    "시술 전 주의사항 다시 안내드림.", "통증에 민감하셔서 마취 시간 넉넉히 잡음.",
    "다음 방문 때 경과 보고 추가 여부 결정하기로 함.", "보호자 동행 예정이라 대기 공간 안내함.",
    "오후 일정 선호하셔서 예약 시간 조율함.", "지난 시술 후 붉은기 있었다고 하셔서 진정 관리 같이 진행.",
    "상담 내용 차트에 정리해 두었음.", "원장님 상담 후 최종 결정 예정.", "결제는 시술 당일 진행하기로 함.",
    "세안 후 연고 바르는 방법 설명드림.", "부위별 진행 순서 확인 부탁드립니다.",
    "통역 필요 없음, 간단한 안내만 부탁하심.", "첫 방문이라 동의서 작성 먼저 진행.",
    "냉각 충분히 해 드리고 귀가 안내함.", "다음 주 같은 시간대로 재예약 원하심.",
    "시술 범위는 상담실에서 다시 확인 예정.", "피부 상태 보고 강도 조절하기로 함.",
    "회복 기간 일정 고려해서 진행 날짜 정함.", "사진 촬영 동의하심.", "추가 상담 원하시면 실장님께 연결.",
]
JA_SENTENCES = ["施術前の注意事項をご案内しました。", "午後の時間帯を希望されています。",
                "通訳は不要とのことです。", "次回の来院時に経過を確認します。", "同伴者と一緒に来院予定です。"]
EN_SENTENCES = ["Prefers an afternoon slot.", "No interpreter needed.", "Will confirm the plan after the consult.",
                "Coming with a friend.", "Please check the treatment area again."]


def rng(*key: object) -> random.Random:
    h = hashlib.sha256(SALT + repr(key).encode()).digest()
    return random.Random(int.from_bytes(h[:8], "big"))


_NAME_MAP: dict[str, str] = {}
_USED_NAMES: set[str] = set()


def is_hangul(ch: str) -> bool:
    return "가" <= ch <= "힣"


def person_name(original: str | None) -> str | None:
    """사람 이름 → 같은 글자 수 · 같은 문자 체계의 가짜 이름. 같은 원본은 같은 가짜."""
    if original is None or not original.strip():
        return original
    key = original.strip()
    if key in _NAME_MAP:
        return original.replace(key, _NAME_MAP[key])
    r = rng("name", key)
    for _ in range(50):
        fake = _fake_name(key, r)
        if fake != key and fake not in _USED_NAMES and fake not in ORIGINALS:
            break
    _USED_NAMES.add(fake)
    _NAME_MAP[key] = fake
    return original.replace(key, fake)


def _fake_name(key: str, r: random.Random) -> str:
    if all(is_hangul(c) or c == " " for c in key):
        n = len(key.replace(" ", ""))
        if n <= 1:
            return r.choice(SURNAMES)
        return r.choice(SURNAMES) + "".join(r.choice(GIVEN) for _ in range(n - 1))
    if re.fullmatch(r"[A-Za-z .,'-]+", key) and re.search(r"[A-Za-z]{2}", key):
        upper = key.isupper()
        parts = key.split()
        out = [r.choice(LATIN_LAST) if i == 0 and len(parts) > 1 else r.choice(LATIN_FIRST)
               for i in range(len(parts))] or [r.choice(LATIN_FIRST)]
        s = " ".join(out)
        return s.upper() if upper else s
    if re.fullmatch(r"[぀-ヿ ]+", key):
        return "".join(c if c == " " else r.choice(KANA) for c in key)
    if re.fullmatch(r"[一-鿿]+", key):
        return "".join(r.choice(KANJI) for _ in key)

    # 섞인 모양(예: 「[TAG] 이름 1234-…」 · 「직무명1」 · 자모만) — 조각마다 같은 길이 · 같은 문자 체계로.
    # 구두점 · 공백 · 괄호 말고 남는 글자는 없다.
    def part(m: re.Match[str]) -> str:
        w = m.group(0)
        if re.fullmatch(r"\[[A-Z]{2,8}\]", w):
            return w
        if w.isdigit():
            return "".join(str(r.randrange(10)) for _ in w)
        if is_hangul(w[0]):
            return r.choice(SURNAMES) + "".join(r.choice(GIVEN) for _ in range(len(w) - 1))
        if w.isascii():
            pool = string.ascii_uppercase if w.isupper() else string.ascii_lowercase
            return "".join(r.choice(pool) for _ in w)
        if "ᄀ" <= w[0] <= "ᇿ":
            return "".join(r.choice(JAMO) for _ in w)
        if "ㄱ" <= w[0] <= "ㆎ":
            return "".join(r.choice(CJAMO) for _ in w)
        if re.match(r"[぀-ヿ]", w):
            return "".join(r.choice(KANA) for _ in w)
        if all(c.isalpha() and ord(c) < 0x250 for c in w):  # 악센트 붙은 라틴
            return "".join(r.choice(string.ascii_uppercase if c.isupper() else string.ascii_lowercase) for c in w)
        return "".join(r.choice(KANJI) for _ in w)

    return re.sub(r"\[[A-Z]{2,8}\]|[가-힣]+|\d+|[A-Za-z]+|[ᄀ-ᇿ]+|[ㄱ-ㆎ]+|[぀-ヿ]+|[一-鿿]+"
                  r"|[^\s\[\]().,/·_\-#@:+&'\"]+", part, key)


def name_map() -> dict[str, str]:
    return dict(_NAME_MAP)


def digits(original: str | None, keep_prefix: int = 0) -> str | None:
    if original is None or original == "":
        return original
    r = rng("digits", original)
    out = []
    for i, c in enumerate(original):
        out.append(c if (not c.isdigit() or i < keep_prefix) else str(r.randrange(10)))
    return "".join(out)


def phone(original: str | None) -> str | None:
    if not original:
        return original
    keep = 3 if original.startswith("010") else 0
    return digits(original, keep)


ORIGINAL_BIRTHS: set[date] = set()  # anonymize 가 채운다 — 가짜 날짜가 다른 사람의 실제 생일과 겹치지 않게


def birth(original: date | None) -> date | None:
    if original is None:
        return None
    r = rng("birth", original.isoformat())
    for _ in range(100):
        fake = original + timedelta(days=r.randint(-900, 900) or 17)
        if fake not in ORIGINAL_BIRTHS:
            return fake
    return fake


def email(original: str | None, n: int) -> str | None:
    if not original:
        return original
    return f"user{n:03d}@example.com"


def handle(original: str | None) -> str | None:
    if not original:
        return original
    r = rng("handle", original)
    return "".join(r.choice(string.ascii_lowercase + string.digits) for _ in original)[:max(4, len(original))]


def hexid(original: str) -> str:
    r = rng("id", original)
    out = []
    for c in original:
        if c in "0123456789abcdef":
            out.append(r.choice("0123456789abcdef"))
        elif c in "ABCDEF":
            out.append(r.choice("0123456789ABCDEF"))
        elif c.isdigit():
            out.append(str(r.randrange(10)))
        elif c.isalpha():
            out.append(r.choice(string.ascii_lowercase if c.islower() else string.ascii_uppercase))
        else:
            out.append(c)
    return "".join(out)


ADDRESSES = ["서울특별시 강남구 가상로 12", "서울특별시 서초구 예시대로 45", "경기도 성남시 분당구 샘플길 7",
             "부산광역시 해운대구 가짜로 101", "서울특별시 마포구 테스트로 33"]


def address(original: str | None) -> str | None:
    if not original:
        return original
    return rng("addr", original).choice(ADDRESSES)


def address_detail(original: str | None) -> str | None:
    if not original:
        return original
    r = rng("addrd", original)
    return f"{r.randint(101, 120)}동 {r.randint(101, 1504)}호"


# --- 자유 텍스트 ----------------------------------------------------------------------------

LABEL = re.compile(r"^(\s*(?:\[[^\]\n]{1,20}\]|[A-Za-z]{1,3}\)|\d{1,2}[.)]|[-•·*ㅁ>]|[가-힣A-Za-z][가-힣A-Za-z .]{0,11}\s*:))")
TOKEN = re.compile(r"[가-힣]+|[A-Za-z]+|\d+|[぀-ヿ一-鿿]+|[ㄱ-ㅎㅏ-ㅣ]+")
KEEP_LATIN = {"ROOM", "NO", "OUT", "TIME", "Dr", "DR", "O", "X", "N", "H", "unit", "cc", "ml",
              "mg", "shot", "shots", "vip", "VIP", "KOS", "DAY", "QR", "OK", "Linky", "LINKY"}


class TextFaker:
    """줄 단위. 양식 줄(라벨 · 체크 항목)은 라벨과 양식 어휘를 남기고 내용 단어만 바꾸고,
    서술 줄은 같은 길이의 가짜 문장으로 바꾼다."""

    def __init__(self, template_words: set[str], names: dict[str, str]) -> None:
        self.template = template_words
        self.names = names

    def __call__(self, text: str | None, key: object = None) -> str | None:
        if text is None or text == "":
            return text
        r = rng("text", text, key)
        return "\n".join(self._changed(line, r) for line in text.split("\n"))

    def _changed(self, line: str, r: random.Random) -> str:
        """바뀌지 않은 줄(양식 어휘 · 단위만으로 된 내용 줄)은 남기지 않는다 — 순수 양식 줄만 그대로."""
        out = self._line(line, r)
        if out == line and re.search(r"[^\W\d_]", line):
            rest = re.sub(r"\[[^\]]*\]|^[^:]{1,12}:|\b[OoXx]\b", "", line)
            if len(re.findall(r"[^\W\d_]", rest)) > 2 and not re.fullmatch(r"\s*[-=_~*.]{3,}\s*", line):
                head = (LABEL.match(line).group(1) if LABEL.match(line) else "")
                return head + self._sentence(line[len(head):], r)
        return out

    def _line(self, line: str, r: random.Random) -> str:
        if not line.strip():
            return line
        if re.fullmatch(r"\s*[-=_~*.]{3,}\s*", line):
            return line
        m = LABEL.match(line)
        words = TOKEN.findall(line)
        template_hit = any(w in self.template for w in words)
        if m or template_hit or len(line) <= 12:
            head = m.group(1) if m else ""
            rest = line[len(head):]
            if re.search(r"이름|실장|원장|담당|Dr|보호자|성명", head):
                # 사람 이름 칸 — 첫 한글 낱말을 가짜 이름으로(나머지 「ROOM NO.」 같은 양식은 그대로)
                rest = re.sub(r"[가-힣]{2,4}", lambda mt: person_name(mt.group(0)) or "", rest, count=1)
                return head + self._words(rest, r, keep_names=True)
            return head + self._words(rest, r)
        return self._sentence(line, r)

    def _words(self, s: str, r: random.Random, keep_names: bool = False) -> str:
        fakes = set(_NAME_MAP.values()) if keep_names else set()

        def swap(mt: re.Match[str]) -> str:
            w = mt.group(0)
            if w in fakes:
                return w
            if w in self.names:
                return self.names[w]
            if w in self.template:
                return w
            if w[0].isdigit():
                return w if len(w) <= 3 else "".join(str(r.randrange(10)) for _ in w)
            if is_hangul(w[0]):
                return w if len(w) == 1 else _ko_word(len(w), r)  # 한 글자(회 · 분 · 개)는 단위로 둔다
            if w.isascii():
                if w in KEEP_LATIN:
                    return w
                pool = string.ascii_uppercase if w.isupper() else string.ascii_lowercase
                return "".join(r.choice(pool) for _ in w)
            if re.match(r"[ㄱ-ㅎㅏ-ㅣ]", w):
                return "".join(r.choice("ㄱㄴㄷㄹㅁㅂㅇㅈ") for _ in w)
            return "".join(r.choice("あいうえおかきくけこ") for _ in w)

        return TOKEN.sub(swap, s)

    def _sentence(self, line: str, r: random.Random) -> str:
        lead = line[: len(line) - len(line.lstrip())]
        body = line.strip()
        if re.search(r"[぀-ヿ]", body):
            pool = JA_SENTENCES
        elif not re.search(r"[가-힣]", body):
            pool = EN_SENTENCES
        else:
            pool = KO_SENTENCES
        target = len(body)
        out = ""
        while len(out) < target:
            out += (" " if out and pool is not JA_SENTENCES else "") + r.choice(pool)
        if len(out) > target:
            cut = out[:target]
            space = cut.rfind(" ")
            out = cut[:space] if space > target * 0.6 else cut
            out = out.rstrip(" ,")
            if out and out[-1] not in ".。!?":
                out += "." if pool is not JA_SENTENCES else "。"
            out = out[: max(target, 1)]
        return lead + out


def _ko_word(n: int, r: random.Random) -> str:
    out = ""
    while len(out) < n:
        k = min(4, n - len(out))
        out += r.choice(WORDS[k])
    return out


def png(width: int = 640, height: int = 480) -> bytes:
    """회색 자리표시 PNG(무압축 대신 zlib) — 외부 도구 없이 만든다."""
    import struct
    import zlib

    raw = b"".join(b"\x00" + bytes([0xD4, 0xD6, 0xDB]) * width for _ in range(height))

    def chunk(kind: bytes, data: bytes) -> bytes:
        return struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind + data))

    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0))
            + chunk(b"IDAT", zlib.compress(raw, 9)) + chunk(b"IEND", b""))
