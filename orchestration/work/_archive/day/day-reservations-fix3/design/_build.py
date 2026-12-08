"""day-reservations-fix3 시안 1 — 기준판 정적 HTML 을 복사해 장면별 「기존」 · 「바뀐 것」 파일을 만든다.

    python3 _build.py      (이 폴더에서)

- 기준판(reference/2026-12-03-day-design)은 읽기만 한다. 에셋은 상대 경로로 가리킨다.
- 장면 안은 기준판 클래스만. 새 손 스타일은 TOKEN_STYLES 에 모아 두고 리포트에 전부 적는다.
- 값은 전부 가짜(기준판 가짜 값 + 이 파일에서 지은 가짜 값).
"""

import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
REF_DIR = ROOT / "reference/2026-12-03-day-design"
REF = REF_DIR / "pages/status/reservation-board"
A = "../../../../reference/2026-12-03-day-design/"

# 기존에 없는 꼴 — 토큰 변수로만(리포트 「손 스타일」 절에 그대로 옮긴다)
PAST_BG = "background: var(--ms-gray-200);"  # B1 오늘의 지난 시간 면


def load(name: str) -> str:
    h = (REF / name).read_text()
    h = h.replace('"../../../assets/', f'"{A}assets/')
    # 화면 사이 링크 — 기준판 쪽 파일로
    h = re.sub(r'href="\.\./\.\./(?!\.\.)', f'href="{A}pages/', h)
    h = re.sub(r'href="((?:res|reservations)[a-z0-9-]*\.html)"', rf'href="{A}pages/status/reservation-board/\1"', h)
    return h


def rep(h: str, old: str, new: str, count: int = 1) -> str:
    n = h.count(old)
    assert n == count, f"{n} != {count}: {old[:80]!r}"
    return h.replace(old, new)


def scene(h: str, **attrs: str) -> str:
    """<html> 에 data-scene-* · 도우미 스크립트."""
    a = "".join(f' data-scene-{k}="{v}"' for k, v in attrs.items())
    # 기준판은 뜰 때 붙은 data-day-mounted 가 남아 day.js 가 멈춰 있다 — 장면 파일은 day.js 를 다시 돌린다(콤보 · 우클릭 · 회색 면 배치)
    h = rep(h, '<html lang="ko" data-product="crm" data-day-mounted="">', f'<html lang="ko" data-product="crm"{a}>')
    h = rep(h, f'<script defer="" src="{A}assets/static-dialogs.js"></script>',
            f'<script defer="" src="{A}assets/static-dialogs.js"></script>\n  <script defer="" src="scene-open.js"></script>')
    return h


def save(name: str, h: str) -> None:
    (HERE / name).write_text(h)


BOOK = load("res-book-new.html")
CHEV = re.search(r'(<svg[^>]*viewBox="0 0 20 20"[^>]*><path d="M5 7.5L10 12.5L15 7.5"></path></svg>)', BOOK).group(1)
CHECK = re.search(r'(<svg[^>]*viewBox="0 0 12 12"[^>]*><path d="M10 3L4.5 8.5L2 6"></path></svg>)', BOOK).group(1)


def combo(cid: str, name: str, label: str, value: str, shown: str, opts: list[tuple[str, str]], placeholder: str = "선택",
          is_ph: bool = False) -> str:
    rows = "\n".join(
        f'    <button type="button" class="day-combo__opt" role="option" data-value="{v}" aria-selected="{"true" if v == value else "false"}"><span>{t}</span>{CHECK}</button>'
        for v, t in opts)
    ph = " is-placeholder" if is_ph else ""
    return f'''<div class="day-combo" data-day-combo="">
  <input type="hidden" name="{name}" value="{value}" data-day-res-bk-in="{name}">
  <button type="button" class="day-combo__trigger" data-day-pop="{cid}" aria-haspopup="listbox" aria-expanded="false" aria-controls="{cid}" aria-label="{label}">
    <span class="day-combo__value{ph}" data-day-combo-value="" data-placeholder="{placeholder}">{shown}</span>{CHEV}
  </button>
  <div id="{cid}" class="day-pop day-combo__list" role="listbox" aria-label="{label}" hidden="">
{rows}
  </div>
</div>'''


INTERP = [("", "통역 불필요"), ("en", "영어"), ("ja", "일본어"), ("zh", "중국어"), ("yue", "광둥어")]
TIMES = [f"{m // 60:02d}:{m % 60:02d}" for m in range(600, 1201, 30)]

# ───────────────────────── A 예약 등록 ─────────────────────────


def book_after(h: str) -> str:
    # R1 — 예약 시간 = 시작 시각만
    h, n = re.subn(r'(<span>|data-placeholder="시간 선택">)(\d\d:\d\d) - \d\d:\d\d</span>', r"\1\2</span>", h)
    assert n > 100, n
    # R2 — 지정원장
    h = rep(h, '<span class="day-res-bk__lb">지정 의사</span>', '<span class="day-res-bk__lb">지정원장</span>')
    h = rep(h, 'aria-label="지정 의사"', 'aria-label="지정원장"', 2)
    # R3 — 칸 순서 = 그룹 · 유입 · 지정원장 / 귀가희망시각 · 통역필요 / 희망시술 / 예약 메모
    # 고침 2 — 귀가희망시각 목록 = 예약 시간 목록과 같은 규칙(그룹별 운영 시간 · 간격 · 고른 그룹 것만 보임 — data-day-res-slot-group)
    tl = re.search(r'<div id="reservation-book-time"[^>]*>\n(.*?)\n  </div>', h, re.S).group(1)
    tl = tl.replace('aria-selected="true"', 'aria-selected="false"')
    leave = combo("reservation-book-leave", "desired_discharge", "귀가희망시각", "", "선택", [], is_ph=True)
    leave = rep(leave, 'aria-label="귀가희망시각" hidden="">\n\n', 'aria-label="귀가희망시각" hidden="">\n' + tl + '\n')
    interp = combo("reservation-book-interp", "interpreter_language", "통역필요", "", "통역 불필요", INTERP, placeholder="통역 불필요")
    new = (f'\n        <div class="day-res-bk__row day-res-bk__row--3"><div class="day-res-bk__fld"><span class="day-res-bk__lb">귀가희망시각</span>\n          {leave}</div>'
           f'<div class="day-res-bk__fld"><span class="day-res-bk__lb">통역필요</span>\n          {interp}</div>\n        </div>'
           '<div class="day-res-bk__fld"><span class="day-res-bk__lb">희망시술</span><textarea class="day-textarea day-res-bk__memo" name="desired_procedures" aria-label="희망시술"></textarea></div>')
    h = rep(h, '</div></div>\n        </div><div class="day-res-bk__fld"><span class="day-res-bk__lb">예약 메모</span>',
            '</div></div>\n        </div>' + new + '<div class="day-res-bk__fld"><span class="day-res-bk__lb">예약 메모</span>')
    # 고침 2 — 예약 메모 안내 글자 = 희망 시술 · 통역을 뺌(새 말 없음)
    h = rep(h, 'placeholder="날짜 / 지점 / 희망 시술 / 통역 / 특이사항"', 'placeholder="날짜 / 지점 / 특이사항"')
    return h


def build_a() -> None:
    before = BOOK
    after = book_after(BOOK)
    save("A1-before.html", scene(before))
    save("A1-after.html", scene(after))
    save("A2-before.html", scene(before, click='[aria-controls=&quot;reservation-book-time&quot;]'))
    save("A2-after.html", scene(after, click='[aria-controls=&quot;reservation-book-time&quot;]'))
    # A3 기존 = 통역 칸 없음(예약 메모 안내 글자에만 「통역」) → A1 기존과 같은 화면
    save("A3-before.html", scene(before))
    save("A3-after.html", scene(after, click='[aria-controls=&quot;reservation-book-interp&quot;]'))


# ───────────────────────── B 현황판 ─────────────────────────
NOW = 730  # 12:10 — 「오늘」 판의 지금 시각(가짜)
PAST_END = 750  # 지금 든 30분 칸 끝(12:30)까지 = 지난 시간
BREAK = (780, 840)  # 쉬는 시간 13:00 ~ 14:00(가짜)
OFF_COL = "리프팅"  # 그룹 휴무(가짜)
GRAY_RE = re.compile(r'<div class="day-res-gray"[^>]*>(?:<span class="day-res-part"[^>]*></span>)*</div>')


def gray(s: int, e: int) -> str:
    return f'<div class="day-res-gray" data-day-res-start="{s}" data-day-res-end="{e}"></div>'


def board(after: bool) -> str:
    h = load("reservations.html")
    # 지금 시각 선 · 꼬리표 — 값만 바꾼다(자리 style 은 day.js 가 다시 쓴다)
    h = rep(h, 'data-now-min="1244" style="top: 1552.67px;"', f'data-now-min="{NOW}" style="top: 1552.67px;"')
    h = rep(h, 'data-now-min="1244" style="top: 1502.67px;">20:44', f'data-now-min="{NOW}" style="top: 1502.67px;">12:10')
    parts = re.split(r'(data-day-res-col-title="[^"]*")', h)
    out = [parts[0]]
    for i in range(1, len(parts), 2):
        title = parts[i].split('"')[1]
        body = parts[i + 1]
        m = GRAY_RE.search(body)
        assert m, title
        if title == OFF_COL:
            new = gray(0, 1440)
        elif after:
            px = (PAST_END - 600) // 30 * 70
            new = (f'<div class="day-res-gray" style="top: 0px; height: {px}px; {PAST_BG}"></div>' + gray(*BREAK))
        else:
            new = gray(0, PAST_END) + gray(*BREAK)
        out += [parts[i], body[:m.start()] + new + body[m.end():]]
    return "".join(out)


def build_b() -> None:
    save("B1-before.html", scene(board(False), hover="중화권|660"))
    save("B1-after.html", scene(board(True), hover="중화권|660"))


# ───────────────────────── C 카드 메뉴 ─────────────────────────
CTX = load("res-ctx.html")
# 판은 열 때 지금 시각으로 스크롤한다 — 카드(10:00 · 11:30)가 보이게 지금 시각을 10:20 으로(가짜)
CTX = rep(CTX, 'data-now-min="1245" style="top: 1555px;"', 'data-now-min="620" style="top: 1555px;"')
CTX = rep(CTX, 'data-now-min="1245" style="top: 1505px;">20:45', 'data-now-min="620" style="top: 1505px;">10:20')
MENU_OLD = '''<div class="day-pop day-menu day-res-ctx" role="menu" data-day-res-ctx="" hidden="">
  <button type="button" class="day-menu__row" role="menuitem" data-day-res-ctx-do="move">예약 변경</button>
  <button type="button" class="day-menu__row" role="menuitem" data-day-res-ctx-do="cancel">예약 취소</button>
  <button type="button" class="day-menu__row" role="menuitem" aria-haspopup="true" aria-expanded="false" data-day-res-ctx-do="companion">동행 추가</button><div class="day-pop day-menu day-res-ctx__sub" data-day-res-ctx-sub="" hidden=""></div>
</div>'''


def companions(visit: str, mates: list[tuple[str, str, str]]) -> str:
    """기준 = dev partials/reservations_ctx_companions.html 그대로(글자 · 클래스)."""
    rows = "".join(
        f'\n  <label class="day-res-dt__cbl"><input type="checkbox" class="day-res-dt__cb" name="mate_visit_ids" value="{v}" data-day-res-mate-group="">{n}<em class="day-res-dt__off">{nat}</em></label>'
        for v, n, nat in mates)
    empty = "" if mates else '<em class="day-res-dt__off">같은 시간 예약 없음</em>'
    save_btn = '<button type="submit" class="ms-btn ms-btn--primary ms-btn--s ">저장</button>' if mates else ""
    return f'''<form class="day-res-dt__grp-e" data-day-res-ctx-grp-form="" hx-put="/reservations/companions/group" hx-swap="none" hx-sync="this:drop" hx-disabled-elt="find button" data-day-write="" hx-push-url="false">
  <input type="hidden" name="visit_id" value="{visit}">{empty}{rows}
  <div class="day-res-dt__foot-s">
    <button type="button" class="ms-btn day-btn--filled-gray ms-btn--s " data-day-res-ctx-sub-close="">취소</button>{save_btn}
  </div>
</form>'''


C_CASES = {
    # 장면: (카드 id, 후보)
    "C1": ("4e08444d-f1dd-468d-b04f-0605fe8b06db", [("3be32445-6ef4-47f5-a2a5-3d035295df72", "탁나은소", "CN")]),
    "C2": ("8bdbacb7-f456-4408-b1a2-55d53ce6de9b", []),
}


def build_c() -> None:
    for sc, (card, mates) in C_CASES.items():
        frag = companions(card, mates)
        sel = f'[data-day-res-card=&quot;{card}&quot;]'
        before = rep(CTX, "</body>", f"<template data-scene-sub=\"\">{frag}</template>\n</body>")
        save(f"{sc}-before.html", scene(before, ctx=sel, sub=""))
        menu = f'''<div class="day-pop day-menu day-res-ctx" role="menu" data-day-res-ctx="" hidden="">
  <button type="button" class="day-menu__row" role="menuitem" data-day-res-ctx-back="">‹ 동행 추가</button>
  <div class="day-menu__sep" role="separator"></div>
{frag}
</div>'''
        after = rep(CTX, MENU_OLD, menu)
        save(f"{sc}-after.html", scene(after, ctx=sel))


# ───────────────────────── D 예약 상세 ─────────────────────────
def early(h: str) -> str:
    """뒤 판 스크롤 = 10:20 근처(모달 뒤 배경 — 기준판 캡처 시각 20:4x 대신)."""
    h = re.sub(r'data-now-min="\d+"( style="top: [\d.]+px;">)\d\d:\d\d', r'data-now-min="620"\g<1>10:20', h)
    return re.sub(r'data-now-min="\d+"( style="top: [\d.]+px;")', r'data-now-min="620"\1', h)


SCAN = early(load("res-detail-scan.html"))
RESERVED = early(load("res-detail-reserved.html"))
COMPLETED = early(load("res-detail-completed.html"))


def _cut(h: str, start: str, end: str) -> str:
    i = h.index(start)
    j = h.index(end, i) + len(end)
    return h[i:j]


# [문진 QR] · [여권 스캔] 단추 + 팝오버(기준판 res-detail-scan 마크업 · 열린 팝오버는 닫은 상태로)
QR_BTN = _cut(SCAN, '<button type="button" class="ms-btn ms-btn--outline ms-btn--ss " data-day-res-dp-open="questionnaire"',
              '<div class="day-res-dp__slot" data-day-res-dp-targets="questionnaire"></div></div>')
SCAN_BTN = _cut(SCAN, '<button type="button" class="ms-btn ms-btn--outline ms-btn--ss" data-day-res-dp-open="scan"', "</div></div></div>")
SCAN_BTN = rep(SCAN_BTN, 'aria-expanded="true"', 'aria-expanded="false"')
SCAN_BTN = rep(SCAN_BTN, 'role="menu" style="left: 439px; top: 186.766px;"', 'role="menu" hidden=""')
SCAN_BTN = re.sub(r'<div class="day-res-dp__slot" data-day-res-dp-targets="scan">.*</div></div>$',
                  '<div class="day-res-dp__slot" data-day-res-dp-targets="scan"></div></div>', SCAN_BTN, flags=re.S)
ID_CHECK = _cut(RESERVED, '<form class="day-res-dt__idf"', "</form>")

OFF = lambda t: f'<em class="day-res-dt__off">{t}</em>'  # noqa: E731
KOS = ' <span class="day-res-dp__kos">보냄</span>'
CUST_RE = re.compile(r'<section class="day-res-dt__sec">\s*<div class="day-res-dt__h">\s*<button type="button" class="day-res-dt__name".*?(?=</section><section class="day-res-dt__sec">\s*<div class="day-res-dt__h">\s*<h4>예약 정보</h4>)', re.S)

DIALS = [("82", "+82 대한민국"), ("886", "+886 대만"), ("81", "+81 일본"), ("86", "+86 중국"), ("852", "+852 홍콩"), ("1", "+1 미국")]
NATS = [("KR", "대한민국"), ("TW", "대만"), ("JP", "일본"), ("CN", "중국"), ("HK", "홍콩"), ("US", "미국")]
GENDERS = [("FEMALE", "여성"), ("MALE", "남성")]


def kv(k: str, v: str, cls: str = "") -> str:
    return f'<div class="day-res-dt__kv{cls}"><span class="day-res-dt__k">{k}</span><div class="day-res-dt__v">{v}</div></div>'


# 고침 2 — 바뀐 것 · 수정 중의 고객 칸 6줄 = 늘 28px 줄. 기존 클래스 cc-ledger-heading(flex · 가운데 · min-height 28px · 양끝 정렬 · gap 4)을
# 줄 이름 · 값에 붙인다(손 스타일 없음). 그래서 보기 ↔ 수정 중(28px DS 인풋)이 줄 높이 그대로.
H28 = " cc-ledger-heading"


def kv28(k: str, v: str, cls: str = "") -> str:
    return f'<div class="day-res-dt__kv{cls}"><span class="day-res-dt__k{H28}">{k}</span><div class="day-res-dt__v{H28}">{v}</div></div>'


def kv_btn(k: str, v: str, btn: str, cls: str = "") -> str:
    """값 + 줄 오른쪽 단추(D4) — 28px 줄 · 양끝 정렬로 단추가 오른쪽"""
    return (f'<div class="day-res-dt__kv{cls}"><span class="day-res-dt__k{H28}">{k}</span>'
            f'<div class="day-res-dt__v{H28}"><span>{v}</span>{btn}</div></div>')


# 고침 2 — DS 인풋 · 셀렉트 28px: medikit .ms-input(테두리 바깥 · 안쪽 input/select 테두리 없음 · select appearance none) + day-input--ss(28px)
# · 펼침 표시 = 콤보와 같은 chevron(.ms-input > .day-ic). 늘어날 칸 = day-res-dt__grow(flex 1) · 인풋 size="1" = 줄 폭 안에서 줄어듦(겹침 0)
def sel(name: str, label: str, opts: list[tuple[str, str]], value: str, grow: bool = False) -> str:
    o = "".join(f'<option value="{v}"{" selected" if v == value else ""}>{t}</option>' for v, t in opts)
    g = " day-res-dt__grow" if grow else ""
    return f'<label class="ms-input day-input--ss{g}"><select name="{name}" aria-label="{label}">{o}</select>{CHEV}</label>'


def inp(name: str, label: str, value: str, ph: str = "") -> str:
    p = f' placeholder="{ph}"' if ph else ""
    return f'<label class="ms-input day-input--ss day-res-dt__grow"><input type="text" size="1" name="{name}" aria-label="{label}" value="{value}"{p} autocomplete="off"></label>'


def customer(c: dict, mode: str) -> str:
    """mode = before(지금 dev) · after(바뀐 것) · edit(D5 수정 중)."""
    badge = '<span class="day-res-dt__vbadge is-new">초진</span>' if c["new"] else '<span class="day-res-dt__vbadge">재진</span>'
    head = f'<button type="button" class="day-res-dt__name" data-day-res-chart="" title="고객 차트 열기">{c["name"]}</button>{badge}\n          <span class="day-res-dt__grow"></span>\n'
    if mode == "before":
        head += (QR_BTN if c["qr"] else "") + ("\n" + SCAN_BTN if c["scan"] else "")
    elif mode == "after":
        head += '<button type="button" class="ms-btn ms-btn--outline ms-btn--ss" data-day-res-cust-edit="">고객 정보 수정</button>'
    else:
        head += ('<button type="button" class="ms-btn day-btn--filled-gray ms-btn--ss" data-day-res-cust-cancel="">취소</button>'
                 '<button type="button" class="ms-btn ms-btn--primary ms-btn--ss" data-day-res-cust-save="">저장</button>')
    rows = []
    kv_ = kv if mode == "before" else kv28
    if c["foreign"]:
        rows.append(kv_("성명(여권)", inp("name", "성명(여권)", c["name"]) if mode == "edit" else c["name"]))
    if mode == "edit":
        rows.append(kv_("연락처", sel("dial", "국가번호", DIALS, c["dial"]) + inp("phone", "연락처", c["phone"] or "", "010-0000-0000")))
        rows.append(kv_("생년월일/성별", inp("birth_date", "생년월일", c["birth"], "YYYY.MM.DD") + sel("gender", "성별", GENDERS, c["gender"])))
        rows.append(kv_("국적/통역", sel("nationality", "국적", NATS, c["nat_code"], True) + sel("interpreter_language", "통역", INTERP, c["interp_code"], True)))
    else:
        rows.append(kv_("연락처", c["phone"] or OFF("미입력")))
        rows.append(kv_("생년월일/성별", f'{c["birth"]} ({c["age"]}) / {dict(GENDERS)[c["gender"]]}'))
        if mode == "before":
            nat = f'{c["nat"]} / 통역필요' if c["foreign"] else c["nat"]
        else:
            it = dict(INTERP)[c["interp_code"]] if c["interp_code"] else ""
            nat = f'{c["nat"]} / {it}' if it else c["nat"]
        rows.append(kv_("국적/통역", nat))
    # 신분확인
    idv = ID_CHECK if c["id"] == "check" else ("O" if c["id"] == "O" else OFF("미확인"))
    if mode != "before" and c["scan"]:
        rows.append(kv_btn("신분확인", idv, SCAN_BTN, " is-id"))
    else:
        rows.append(kv_("신분확인", idv, " is-id"))
    # 초진 문진
    q = c["q"]
    if q == "none":
        qv = OFF("작성 필요")
    elif q == "expired":
        qv = "6개월 경과"
    else:
        qv = f"제출됨 · {q[1] if mode != 'before' else q[0]}{KOS}"
    if mode != "before" and c["qr"]:
        rows.append(kv_btn("초진 문진", qv, QR_BTN))
    else:
        rows.append(kv_("초진 문진", qv))
    rows.append(kv("건강정보", OFF("문진 전") if q == "none" else ""))
    prog = c.get("progress", {}).get(mode if mode != "edit" else "after", "")
    return (f'<section class="day-res-dt__sec">\n        <div class="day-res-dt__h">\n          {head}\n        </div>\n{prog}'
            f'        <div class="day-res-dt__rows">{"".join(rows)}\n        </div>\n      ')


def detail(base: str, c: dict, mode: str, foot: str = "keep") -> str:
    h = base
    m = CUST_RE.search(h)
    assert m
    h = h[:m.start()] + customer(c, mode) + h[m.end():]
    if mode != "before":
        # D3 — 지정원장(이 모달의 글자 전부)
        h = rep(h, '<span class="day-res-dt__k">의사 지정</span>', '<span class="day-res-dt__k">지정원장</span>')
        h = h.replace('title="의사 지정 바꾸기"', 'title="지정원장 바꾸기"').replace('aria-label="의사 지정"', 'aria-label="지정원장"')
        assert "의사 지정" not in h
        # 고침 3(OQ-D80) — 유입채널 줄 바로 아래 보기 전용 두 줄 · 유입채널 줄과 같은 부품(day-res-dt__kv) · 값 없음 = 「—」
        m2 = re.search(r'<div class="day-res-dt__kv"><span class="day-res-dt__k">유입채널</span><div class="day-res-dt__v">[^<]*</div></div>', h)
        assert m2 and h.count('<span class="day-res-dt__k">유입채널</span>') == 1
        h = h[:m2.end()] + kv("귀가희망시각", c.get("leave") or "—") + kv("희망시술", c.get("wish") or "—") + h[m2.end():]
        if foot == "reserved":
            # D1 — 예약 상태 바닥 = [접수]만
            i = h.index('<span data-day-res-who-pick="">')
            j = h.index('<button type="button" class="ms-btn ms-btn--primary  " data-day-res-lock="" hx-post="/reservations/visits/', i)
            h = h[:i] + h[j:]
    return h


# 가짜 고객(이름은 기준판 가짜 이름 그대로)
FOREIGN_NEW = dict(name="진채예", new=True, foreign=True, phone=None, dial="886", birth="1974.03.16", age="만52세", gender="FEMALE",
                   nat="대만", nat_code="TW", interp_code="en", id="unverified", q="none", qr=True, scan=True, leave="18:30", wish="울쎄라 300샷 상담 희망")
# 고침 3 — D3(재진) = 귀가희망시각 · 희망시술 값 없음
FOREIGN_RE_DONE = dict(FOREIGN_NEW, new=False, interp_code="", id="O", q=("14:46", "2026.11.30 14:46"), qr=False, scan=False, leave="", wish="")
FOREIGN_RE_EXP = dict(FOREIGN_NEW, new=False, interp_code="", id="O", q="expired", qr=True, scan=False)
DOMESTIC_OPEN = dict(name="모도하", new=True, foreign=False, phone="091-9534-2487", dial="82", birth="1994.09.24", age="만32세",
                     gender="MALE", nat="대한민국", nat_code="KR", interp_code="", id="check", q="none", qr=True, scan=False,
                     leave="18:30", wish="울쎄라 300샷 상담 희망",
                     progress={
                         "before": '<div class="day-res-dp" data-day-res-dp="questionnaire" data-day-res-dp-status="opened">\n  <div class="day-res-dp__head">\n    <span class="day-res-dp__badge is-opened">입력 중</span>\n    <span class="day-res-dp__line">고객이 입력 중 · 14:46</span>\n  </div>\n</div>\n',
                         "after": '<div class="day-res-dp" data-day-res-dp="questionnaire" data-day-res-dp-status="opened">\n  <div class="day-res-dp__head">\n    <span class="day-res-dp__badge is-opened">입력 중</span>\n    <span class="day-res-dp__line">고객이 입력 중 · 2026.12.03 14:46</span>\n  </div>\n</div>\n'})
DOMESTIC_RE = dict(name="길아민", new=False, foreign=False, phone=None, dial="82", birth="2000.07.17", age="만26세", gender="FEMALE",
                   nat="대한민국", nat_code="KR", interp_code="", id="unverified", q=("14:46", "2026.11.30 14:46"), qr=False, scan=False,
                   leave="18:30", wish="울쎄라 300샷 상담 희망")


# D5 — 관리실 목록(dev room_picker 꼴): 구역 탭(2개 이상) · 줄 = 이름 · 「{사용}/{정원}」 · 「사용 가능 / 사용 불가」(막지 않음)
ROOMS = {"4층": [("A-룸2", 0), ("A-룸5", 0), ("A-룸8", 0), ("A-룸9", 0), ("A-시술실2", 0), ("A-시술실3", 0), ("A-트윈 1-1", 0), ("A-트윈 1-2", 0),
                 ("A-회복실1", 0), ("A-회복실3", 0), ("A-레이저실", 1), ("A-룸1", 1), ("A-룸3", 1), ("A-룸4", 1), ("A-룸6", 1), ("A-룸7", 1),
                 ("A-시술실1", 1), ("A-회복실2", 1)],
         "미사용": [("VIP실", 0), ("상담실1", 0), ("상담실2", 0)]}


def room_picker() -> str:
    seg = "".join(
        f'<button type="button" class="day-seg__item" role="tab" data-day-tab="z{i}" aria-selected="{"true" if i == 0 else "false"}" tabindex="{0 if i == 0 else -1}">{z}</button>'
        for i, z in enumerate(ROOMS))
    zones = ""
    for i, (z, rooms) in enumerate(ROOMS.items()):
        rows = "".join(
            f'<label class="day-opt{" is-busy" if used else ""}"><input type="radio" class="day-opt__radio day-res-dt__pk-r" name="room_id" value="r{i}-{k}" data-day-res-val="pick"><span class="day-opt__text"><span class="day-opt__name" data-day-res-pk-name="">{n}</span></span><span class="day-opt__status">{used}/1</span><span class="day-opt__status{"" if used else " is-free"}" data-day-res-pk-st="{"사용 불가" if used else "사용 가능"}">{"사용 불가" if used else "사용 가능"}</span></label>'
            for k, (n, used) in enumerate(rooms))
        zones += f'\n<div class="day-pick-zone" data-day-tab-panel="reservation-room-zones:z{i}"{"" if i == 0 else " hidden"}>{rows}\n</div>'
    return (f'<form class="day-res-dt__pk-l" data-day-res-pk-list="">\n<div class="day-pick-rooms">\n<div class="day-pick-zones"><div class="day-seg" role="tablist" aria-label="구역" data-day-tabs="reservation-room-zones">{seg}</div></div>'
            f'{zones}\n</div>\n  </form>')


# 고침 2 — dev pick CSS: CENTURION_DAY origin/dev ec663a8b backend/day/static/day.css 11200-11227 의 day-pick-* 규칙 그대로(지은 규칙 없음 ·
# 이 판에 없는 .day-pick.is-up .day-call__list 는 뺌)
DEV_PICK_CSS = """<style>/* from CENTURION_DAY origin/dev ec663a8b backend/day/static/day.css:11200-11227 (day-pick-*) */
.day-pick-zones {
  padding: 6px 6px 4px;
}
.day-pick-zones .day-seg {
  --day-seg-w: 100%;
}
.day-pick-rooms {
  display: flex;
  flex-direction: column;
}
.day-pick-zone {
  display: flex;
  flex-direction: column;
}
.is-up .day-pick-zones {
  order: 2;
  padding: 4px 6px 6px;
}
.is-up .day-pick-zone > .is-busy {
  order: -1;
}
.day-pick-zone[hidden] {
  display: none;
}
</style>"""


def d5(h: str, after: bool) -> str:
    if after:
        h = rep(h, "</head>", DEV_PICK_CSS + "\n</head>")
        # 위로 열림 — dev day.js placePop 이 붙이는 is-up(이 판 day.js 엔 없음 · 장면은 늘 위로 열림)
        h = rep(h, 'id="reservation-detail-room" class="day-pop day-res-dt__pk-pop"', 'id="reservation-detail-room" class="day-pop day-res-dt__pk-pop is-up"')
        i = h.index('<div class="day-res-dt__pk-h"><span>빈 방 20개</span></div>')
        j = h.index("</form>", i) + len("</form>")
        h = h[:i] + room_picker() + h[j:]
    return h


def build_d() -> None:
    room = '[aria-controls=&quot;reservation-detail-room&quot;]'
    pairs = {
        "D1": (RESERVED, FOREIGN_NEW, "reserved", {}),
        "D3": (RESERVED, FOREIGN_RE_DONE, "reserved", {}),
        "D4": (RESERVED, FOREIGN_RE_EXP, "reserved", {}),
        "D6": (COMPLETED, DOMESTIC_RE, "keep", {}),
        "D7": (RESERVED, DOMESTIC_OPEN, "reserved", {}),
    }
    for sc, (base, c, foot, kw) in pairs.items():
        save(f"{sc}-before.html", scene(detail(base, c, "before"), **kw))
        save(f"{sc}-after.html", scene(detail(base, c, "after", foot), **kw))
    # D2 — 수정 중(기존 = D1 바뀐 것 · 수정 전)
    save("D2-before.html", scene(detail(RESERVED, FOREIGN_NEW, "after", "reserved")))
    save("D2-after.html", scene(detail(RESERVED, FOREIGN_NEW, "edit", "reserved")))
    # D5 — 접수(오늘) · 관리실 목록 열림
    save("D5-before.html", scene(d5(detail(SCAN, FOREIGN_NEW, "before"), False), click=room))
    save("D5-after.html", scene(d5(detail(SCAN, FOREIGN_NEW, "after", "keep"), True), click=room))


if __name__ == "__main__":
    build_a()
    build_b()
    build_c()
    build_d()
    print("ok", sorted(p.name for p in HERE.glob("*-*.html")))
