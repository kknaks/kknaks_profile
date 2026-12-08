"""day-reservations-fix3 고침 4(design-4) — 고침 7(F1 · F3 ~ F10) 장면 H1 ~ H8 · H3b ~ H3d · H5b.

    python3 _build_h.py      (이 폴더에서)

- 바탕: E1-after(지금 상세 보기) · E2-after(지금 고객 정보 수정 중) · A1-after(등록 창 콤보 · 달력) · D5-after(접수 바닥) ·
  기준판 res-book-edit(예약 변경 창). 기준판 · 바탕 파일은 읽기만.
- 기존 클래스만. 새 클래스는 YM_CSS 하나(연 · 월 격자)뿐 — 리포트에 전부.
- 값은 전부 가짜.
"""

import calendar
import datetime as dt
import re

from _build import A, CHECK, CHEV, HERE, load, rep, save, scene

E1 = (HERE / "E1-after.html").read_text()
E2 = (HERE / "E2-after.html").read_text()
A1 = (HERE / "A1-after.html").read_text()
D5 = (HERE / "D5-after.html").read_text()

DIAL = [("82", "+82 대한민국"), ("886", "+886 대만"), ("81", "+81 일본"), ("86", "+86 중국"), ("852", "+852 홍콩"),
        ("1", "+1 미국"), ("61", "+61 호주"), ("1", "+1 캐나다"), ("54", "+54 아르헨티나"), ("57", "+57 콜롬비아")]
SNS = [("", "선택"), ("kakaotalk", "카카오톡"), ("line", "라인"), ("instagram", "인스타그램"), ("whatsapp", "왓츠앱"),
       ("wechat", "위챗"), ("etc", "기타")]
GENDER = [("FEMALE", "여성"), ("MALE", "남성")]
NAT = [("KR", "대한민국"), ("TW", "대만"), ("JP", "일본"), ("CN", "중국"), ("HK", "홍콩"), ("US", "미국"), ("AU", "호주"),
       ("CA", "캐나다"), ("AR", "아르헨티나"), ("CO", "콜롬비아")]

CAL_IC = re.search(r'(<svg[^>]*viewBox="0 0 16 16"[^>]*><path d="M5.33333 1.33333V3.33333[^"]*"></path></svg>)', A1).group(1)
PREV = re.search(r'(<svg[^>]*><path d="M12.5 15L7.5 10L12.5 5"></path></svg>)', A1).group(1)
NEXT = re.search(r'(<svg[^>]*><path d="M7.5 15L12.5 10L7.5 5"></path></svg>)', A1).group(1)

# 새 클래스 — 연 · 월 격자(달력 상자 폭 그대로 · 기존 토큰 · 기존 달력 격자 gap 8px)
YM_CSS = """<style>/* 고침 4 새 클래스 — 생년월일 달력 연 · 월 격자(기존 토큰만) */
.day-res-cal__ym {
  display: grid;
  grid-template-columns: repeat(4, minmax(0, 1fr));
  gap: 8px;
  width: calc(var(--day-res-cal-cell) * 7 + 8px * 6);
}
.day-res-cal__ym .day-res-cal__day {
  width: auto;
}
</style>"""


def xcombo(cid: str, name: str, label: str, opts: list[tuple[str, str]], value: str, shown: str | None = None,
           grow: bool = False) -> str:
    """고객 정보 수정 칸 콤보 — 목록 = 등록 창 day-combo(흰 목록 + ✓) · 트리거 = 28px 인풋 꼴(ms-input day-input--ss)."""
    sel = next((t for v, t in opts if v == value), "")
    shown = sel if shown is None else shown
    ph = " is-placeholder" if value == "" else ""
    seen = False
    rows = []
    for v, t in opts:
        on = v == value and not seen
        seen = seen or on
        rows.append(f'<button type="button" class="day-combo__opt" role="option" data-value="{v}" aria-selected="{"true" if on else "false"}"><span>{t}</span>{CHECK}</button>')
    g = " day-res-dt__grow" if grow else ""
    return (f'<div class="day-combo cc-ledger-heading{g}" data-day-combo=""><input type="hidden" name="{name}" value="{value}">'
            f'<button type="button" class="ms-input day-input--ss day-res-dt__grow" data-day-pop="{cid}" aria-haspopup="listbox" aria-expanded="false" aria-controls="{cid}" aria-label="{label}">'
            f'<span class="day-combo__value{ph}" data-day-combo-value="" data-placeholder="선택">{shown}</span><span class="day-res-dt__grow"></span>{CHEV}</button>'
            f'<div id="{cid}" class="day-pop day-combo__list" role="listbox" aria-label="{label}" hidden="">{"".join(rows)}</div></div>')


def sel_block(h: str, name: str) -> tuple[int, int]:
    """E2 의 <label class="ms-input …"><select name=…>…</select>CHEV</label> 자리."""
    i = h.index(f'<select name="{name}"')
    i = h.rindex("<label ", 0, i)
    j = h.index("</label>", i) + len("</label>")
    return i, j


def swap(h: str, name: str, new: str) -> str:
    i, j = sel_block(h, name)
    return h[:i] + new + h[j:]


# ───────── 달력 ─────────

def cap(y: str, m: str | None) -> str:
    head = f"<span>{y}년 {m}월</span>" if m else f"<span>{y}년</span>"
    return (f'<div class="day-res-cal__cap"><button type="button" class="day-res-cal__nav day-res-cal__nav--prev" aria-label="이전">{PREV}</button>'
            f'{head}<button type="button" class="day-res-cal__nav day-res-cal__nav--next" aria-label="다음">{NEXT}</button></div>')


def days(y: int, m: int, on: int) -> str:
    c = calendar.Calendar(firstweekday=6)
    wd = "".join(f'<span class="day-res-cal__wd">{w}</span>' for w in "일월화수목금토")
    cells = "".join(
        f'<button type="button" class="day-res-cal__day{" is-out" if d.month != m else ""}{" is-on" if d.month == m and d.day == on else ""}">{d.day}</button>'
        for d in c.itermonthdates(y, m))
    return f'<div class="day-res-cal__grid">{wd}{cells}</div>'


def years(lo: int, hi: int, on: int) -> str:
    return '<div class="day-res-cal__ym">' + "".join(
        f'<button type="button" class="day-res-cal__day{" is-on" if v == on else ""}">{v}</button>' for v in range(lo, hi + 1)) + "</div>"


def months(on: int) -> str:
    return '<div class="day-res-cal__ym">' + "".join(
        f'<button type="button" class="day-res-cal__day{" is-on" if v == on else ""}">{v}월</button>' for v in range(1, 13)) + "</div>"


def birth(body: str | None) -> str:
    """생년월일 칸 — 손 입력 그대로 + 달력 단추(등록 창 예약일 달력 부품)."""
    pop = (f'<div id="customer-birth-cal" class="day-pop day-res-cal" role="dialog" aria-label="날짜 고르기" data-day-pop-align="start" hidden="">'
           f'<div>{body}</div></div>') if body else ""
    btn = (f'<button type="button" class="day-res-dt__val" data-day-pop="customer-birth-cal" aria-haspopup="true" aria-expanded="false" aria-controls="customer-birth-cal" aria-label="생년월일">{CAL_IC}</button>')
    return (f'<label class="ms-input day-input--ss day-res-dt__grow"><input type="text" size="1" name="birth_date" aria-label="생년월일" value="1974.03.16" placeholder="YYYY.MM.DD" autocomplete="off">'
            f'{btn}</label>{pop}')


def birth_swap(h: str, body: str) -> str:
    i = h.index('<input type="text" size="1" name="birth_date"')
    i = h.rindex("<label ", 0, i)
    j = h.index("</label>", i) + len("</label>")
    return h[:i] + birth(body) + h[j:]


CAL_DAYS = cap("1974", "03") + days(1974, 3, 16)
CAL_YEARS = cap("1974", "03") + years(1966, 1985, 1974)
CAL_MONTHS = cap("1974", None) + months(3)


# ───────── H2 · H3 · H4 · H5 고객 정보 수정 중 ─────────

def edit_before() -> str:
    """지금 dev — 브라우저 select · 연락처 처음 값 안 묶임 · SNS 계정 비었는데 종류 = 카카오톡."""
    h = rep(E2, 'value="010-2741-8836" placeholder="010-0000-0000"', 'value="01027418836" placeholder="010-0000-0000"')
    h = rep(h, 'name="sns_account_id" aria-label="SNS 계정" value="chaeye_k"', 'name="sns_account_id" aria-label="SNS 계정" value=""')
    return h


def edit_after(body: str | None = None) -> str:
    h = edit_before()
    h = rep(h, 'value="01027418836" placeholder="010-0000-0000"', 'value="010-2741-8836" placeholder="010-0000-0000"')
    h = swap(h, "dial", xcombo("customer-dial", "dial", "국가번호", DIAL, "886"))
    h = swap(h, "sns_type", xcombo("customer-sns", "sns_type", "SNS 종류", SNS, ""))
    h = swap(h, "gender", xcombo("customer-gender", "gender", "성별", GENDER, "FEMALE"))
    h = swap(h, "nationality", xcombo("customer-nat", "nationality", "국적", NAT, "TW", grow=True))
    h = birth_swap(h, body or CAL_DAYS)
    h = rep(h, "</head>", YM_CSS + "\n</head>")
    return h


def click(cid: str) -> str:
    return f"[aria-controls=&quot;{cid}&quot;]"


# ───────── H1 지정원장 = 보기만 ─────────

def doc_text(h: str) -> str:
    i = h.index('<span class="day-res-dt__k">지정원장</span><div class="day-res-dt__v">')
    i = h.index('<div class="day-res-dt__v">', i)
    j = h.index("</form></div>", i) + len("</form></div>")
    seg = h[i:j]
    name = re.search(r'data-day-res-doc-edit="" title="지정원장 바꾸기">([^<]*)</button>', seg).group(1)
    return h[:i] + f'<div class="day-res-dt__v">{name}</div>' + h[j:]


# ───────── H6 예약 변경 창 ─────────

def book_edit(after: bool) -> str:
    h = load("res-book-edit.html")
    i = h.index('<h4 class="day-res-bk__h">예약 정보</h4>')
    j = h.index("</section>", i)
    a = A1.index('<h4 class="day-res-bk__h">예약 정보</h4>')
    b = A1.index("</section>", a)
    sec = A1[a:b]
    # 예약일 = 이 예약 날(2026-12-03 · 기준판 예약 변경 창 값)
    sec = rep(sec, 'name="date" value="2026-12-07"', 'name="date" value="2026-12-03"')
    sec = rep(sec, 'aria-controls="reservation-book-cal">2026.12.07<', 'aria-controls="reservation-book-cal">2026.12.03<')
    sec = rep(sec, 'data-date="2026-12-07"', 'data-date="2026-12-03"')
    sec = rep(sec, 'class="day-res-cal__day is-today" data-day-res-book-date="2026-12-03"', 'class="day-res-cal__day is-today is-on" data-day-res-book-date="2026-12-03"')
    sec = rep(sec, 'class="day-res-cal__day is-on" data-day-res-book-date="2026-12-07"', 'class="day-res-cal__day" data-day-res-book-date="2026-12-07"')
    # 예약 시간 — 등록 창 값(10:30) 지움
    gid = "92eb7f77-2706-4399-91c1-b91355ebe145"
    sec = rep(sec, f'name="start" value="10:30"', 'name="start" value="11:30"' if after else 'name="start" value=""')
    sec = rep(sec, f'name="slot" value="{gid}|10:30"', f'name="slot" value="{gid}|11:30"' if after else 'name="slot" value=""')
    sec = rep(sec, 'data-placeholder="시간 선택">10:30</span>',
              'data-placeholder="시간 선택">11:30</span>' if after else 'data-placeholder="시간 선택">시간 선택</span>')
    sec = rep(sec, f'data-value="{gid}|10:30" aria-selected="true"', f'data-value="{gid}|10:30" aria-selected="false"')
    if after:
        t = sec.index('id="reservation-book-time"')  # 예약 시간 목록만(귀가희망시각 목록은 같은 값을 씀)
        sec = sec[:t] + sec[t:].replace(f'data-value="{gid}|11:30" aria-selected="false"', f'data-value="{gid}|11:30" aria-selected="true"', 1)
    else:
        sec = sec.replace('class="day-combo__value" data-day-combo-value="" data-placeholder="시간 선택">시간 선택',
                          'class="day-combo__value is-placeholder" data-day-combo-value="" data-placeholder="시간 선택">시간 선택')
    memo = "사진 촬영 동의하심."
    if after:
        # 유입 경로 = 콤보(값 있음) · 예약 메모 = 텍스트 에어리어(값 있음) · 담당자 = 로그인한 사람(셸 오른쪽 위 「황윤다」)
        f = sec.index('aria-controls="reservation-book-funnel"')
        f0 = sec.rindex('<div class="day-combo"', 0, f)
        f1 = sec.index('<div id="reservation-book-funnel"', f)
        f2 = sec.index("</div>", f1) + len("</div>")
        part = sec[f0:f2]
        part = rep(part, 'name="funnel_id" value=""', 'name="funnel_id" value="강남언니"') if 'name="funnel_id" value=""' in part else part
        part = rep(part, 'data-placeholder="선택">선택</span>', 'data-placeholder="선택">강남언니</span>')
        part = re.sub(r'aria-selected="true"(><span>선택</span>)', r'aria-selected="false"\1', part)
        part = rep(part, 'aria-selected="false"><span>강남언니</span>', 'aria-selected="true"><span>강남언니</span>')
        sec = sec[:f0] + part + sec[f2:]
        sec = rep(sec, 'placeholder="날짜 / 지점 / 특이사항"></textarea>', f'placeholder="날짜 / 지점 / 특이사항">{memo}</textarea>')
    else:
        # 지금 dev — 유입 경로 · 예약 메모 = 회색 보기 칸(기준판 예약 변경 창 꼴) · 담당자 = 예약을 등록한 직원(가짜)
        f = sec.index('aria-controls="reservation-book-funnel"')
        f0 = sec.rindex('<div class="day-combo"', 0, f)
        f1 = sec.index('<div id="reservation-book-funnel"', f)
        f2 = sec.index("</div>", sec.index("</div>", f1) + 6) + len("</div>")
        sec = sec[:f0] + '<span class="day-res-bk__ro">선택</span>' + sec[f2:]
        m0 = sec.index('<textarea class="day-textarea day-res-bk__memo" name="memo"')
        m1 = sec.index("</textarea>", m0) + len("</textarea>")
        sec = sec[:m0] + f'<span class="day-res-bk__ro day-res-bk__ro--memo">{memo}</span>' + sec[m1:]
        sec = rep(sec, '<span class="day-res-bk__ro">황윤다</span>', '<span class="day-res-bk__ro">국윤도</span>')
    return h[:i] + sec + h[j:]


# ───────── H7 · H8 바닥 팝오버 ─────────

COUNSEL_PICK = "d612b357-4400-41f3-b8b7-d17a950d24cc"  # 곽준한
ROOM_PICK = "r0-1"  # A-룸5


def foot(after: bool, which: str) -> str:
    h = D5
    h = rep(h, '<span data-day-res-pk-label="" data-head="상담사">상담사 선택</span>', '<span data-day-res-pk-label="" data-head="상담사">상담사 · 곽준한</span>')
    h = rep(h, '<span data-day-res-pk-label="" data-head="관리실">관리실 선택</span>', '<span data-day-res-pk-label="" data-head="관리실">관리실 · A-룸5</span>')
    h = rep(h, f'name="counselor_id" value="{COUNSEL_PICK}" data-day-res-val="consult"',
            f'name="counselor_id" value="{COUNSEL_PICK}" data-day-res-val="consult" checked=""')
    if not after:
        return h
    h = doc_text(h)
    # 관리실 — 지금 고른 방 표시(day-opt:has(:checked))
    h = rep(h, f'name="room_id" value="{ROOM_PICK}" data-day-res-val="pick"', f'name="room_id" value="{ROOM_PICK}" data-day-res-val="pick" checked=""')
    # 상담사 — 방 고르기와 같은 부품(day-pick-rooms · day-pick-zone · day-opt) · 위로 열림
    i = h.index('<div id="reservation-detail-counselor" class="day-pop day-res-dt__pk-pop"')
    a = h.index('<form class="day-res-dt__pk-l" data-day-res-pk-list="">', i)
    b = h.index("</form>", a)
    rows = re.findall(r'<label class="day-res-dt__pk-o">\s*<input type="radio" class="day-res-dt__pk-r" name="counselor_id" value="([^"]+)" data-day-res-val="consult"( checked="")?>\s*<span class="day-res-dt__pk-n">([^<]+)</span>', h[a:b])
    assert len(rows) == 17, len(rows)
    opts = "".join(
        f'<label class="day-opt"><input type="radio" class="day-opt__radio day-res-dt__pk-r" name="counselor_id" value="{v}" data-day-res-val="consult"{ck}><span class="day-opt__text"><span class="day-opt__name" data-day-res-pk-name="">{n}</span></span></label>'
        for v, ck, n in rows)
    new = f'<form class="day-res-dt__pk-l" data-day-res-pk-list="">\n<div class="day-pick-rooms">\n<div class="day-pick-zone">{opts}\n</div>\n</div>\n  '
    h = h[:a] + new + h[b:]
    h = rep(h, 'id="reservation-detail-counselor" class="day-pop day-res-dt__pk-pop"', 'id="reservation-detail-counselor" class="day-pop day-res-dt__pk-pop is-up"')
    return h


def strip_scene(h: str) -> str:
    """바탕 파일(이미 장면)의 data-scene-* · 도우미 줄을 빼서 다시 scene() 할 수 있게."""
    h = re.sub(r'(<html lang="ko" data-product="crm")[^>]*>', r'\1 data-day-mounted="">', h, count=1)
    h = rep(h, '\n  <script defer="" src="scene-open.js"></script>', "")
    return h


def sc(h: str, **kw: str) -> str:
    return scene(strip_scene(h), **kw)


def build() -> None:
    save("H1-before.html", sc(E1))
    save("H1-after.html", sc(doc_text(E1)))

    before = edit_before()
    for n in ("H2", "H3", "H3b", "H3c", "H3d", "H4", "H5", "H5b"):
        save(f"{n}-before.html", sc(before))
    save("H2-after.html", sc(edit_after()))
    save("H3-after.html", sc(edit_after(), click=click("customer-dial")))
    save("H3b-after.html", sc(edit_after(), click=click("customer-sns")))
    save("H3c-after.html", sc(edit_after(), click=click("customer-gender")))
    save("H3d-after.html", sc(edit_after(), click=click("customer-nat")))
    save("H4-after.html", sc(edit_after(CAL_DAYS), click=click("customer-birth-cal")))
    save("H5-after.html", sc(edit_after(CAL_YEARS), click=click("customer-birth-cal")))
    save("H5b-after.html", sc(edit_after(CAL_MONTHS), click=click("customer-birth-cal")))

    save("H6-before.html", scene(book_edit(False)))
    save("H6-after.html", scene(book_edit(True)))

    save("H7-before.html", sc(foot(False, "c"), click=click("reservation-detail-counselor")))
    save("H7-after.html", sc(foot(True, "c"), click=click("reservation-detail-counselor")))
    save("H8-before.html", sc(foot(False, "r"), click=click("reservation-detail-room")))
    save("H8-after.html", sc(foot(True, "r"), click=click("reservation-detail-room")))


if __name__ == "__main__":
    build()
    print("ok", sorted(p.name for p in HERE.glob("H*.html")))
