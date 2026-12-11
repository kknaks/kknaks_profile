"""day-room-memo-fix1 시안 1 — 예약 상세 모달 · 예약 정보 2열 · 예약메모 칸 키움 · 직원 메모 블록.

    python3 _build.py      (이 폴더에서)

- 바탕 셸 = 기준판 res-detail-reserved.html(예약 현황 + 모달). 모달(<dialog>)만 dev `7d00fdd5` 템플릿
  partials/reservations_detail.html · partials/customer_memos.html 꼴 그대로 손으로 펼쳐 갈아 끼운다.
- CSS · JS = 기준판 assets/dev-62ae72a5(dev 62ae72a5 static 바이트 그대로 · 62ae72a5 → 7d00fdd5 사이 예약 상세 · 직원 메모 CSS 변경 0).
  기준판 루트 assets(d3a54894)는 직원 메모 · 예약 상세 클래스가 그 뒤 바뀌어 dev 꼴이 안 나온다.
- 기준판 · 코드는 읽기만. 값은 전부 가짜.
- 장면 안 손 스타일은 아래 HAND_* 다섯뿐 — 리포트 「손 스타일」 절에 그대로 옮긴다.
"""

import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
REF_DIR = ROOT / "reference/2026-12-03-day-design"
REF = REF_DIR / "pages/status/reservation-board"
A = "../../../../reference/2026-12-03-day-design/"
DEV = A + "assets/dev-62ae72a5/"

# ── 손 스타일(기존 꼴 없음 · 크기 값만 · 색은 안 씀) ──
HAND_GRID = "display:grid;grid-template-columns:auto minmax(0,1fr) auto minmax(0,1fr);gap:8px 12px"  # 예약 정보 2열 판
HAND_CELL = "display:contents"  # 2열 판 안의 한 줄(라벨 · 값을 판 칸에 바로 놓음)
HAND_MBOX = "height:152px"  # 예약메모 칸(80px → 152px = 6줄)
HAND_SPAN = "grid-column:2 / -1"  # 고침 1 — 동행 줄 값 = 2열 판 맨 아래 전체 폭(라벨은 왼쪽 열 라벨 칸)
HAND_LEGACY_H = "font-size:inherit"  # M7(나) 「기존 고객 메모」 제목 — 고객 차트(바탕 12px)에선 14px · 모달(바탕 14px)에선 16px 로 커지는 것을 막음


def rep(h: str, old: str, new: str, count: int = 1) -> str:
    n = h.count(old)
    assert n == count, f"{n} != {count}: {old[:80]!r}"
    return h.replace(old, new)


def svg(src: str, pat: str) -> str:
    m = re.search(r'<svg[^>]*>(?:(?!</svg>).)*?' + pat + r'.*?</svg>', src, re.S)
    assert m, pat
    return m.group(0)


SHELL = (REF / "res-detail-reserved.html").read_text()
COMPLETED = (REF / "res-detail-completed.html").read_text()
CHART = (REF_DIR / "pages/customer/chart-memo-add.html").read_text()

X_ICON = svg(SHELL, r'M18 6L12 12')
STAR = svg(CHART, r'M12 3\.5l2\.6')
PV_LEFT = re.search(r'data-day-res-pv-toggle="" aria-label="이전 방문 기록 접기" aria-expanded="true">(<svg.*?</svg>)', COMPLETED, re.S).group(1)
PV_RIGHT = re.search(r'class="day-res-dt__pvc-h"[^>]*aria-expanded="true"><span>.*?</span>(<svg.*?</svg>)', COMPLETED, re.S).group(1)
CHECK16 = svg(SHELL, r'M10 3L4\.5 8\.5')
# icons.html "more" (0 0 24 24 · stroke15) — dev 매크로 icon('more', 16) 펼친 것
MORE = ('<svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" class="day-ic" fill="none" '
        'stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
        '<circle cx="12" cy="12" r="1"></circle><circle cx="12" cy="5" r="1"></circle><circle cx="12" cy="19" r="1"></circle></svg>')

VID = "5f0c2a7e-0d1b-4c3e-9a51-7b2d3e4f6a10"
CID = "c1d2e3f4-0000-4a5b-8c6d-112233445566"


def off(t: str) -> str:
    return f'<em class="day-res-dt__off">{t}</em>'


def kv(label: str, body: str, cls: str = "", style: str = "") -> str:
    st = f' style="{style}"' if style else ""
    return f'<div class="day-res-dt__kv{" " + cls if cls else ""}"{st}><span class="day-res-dt__k">{label}</span><div class="day-res-dt__v">{body}</div></div>'


def kv_line(label: str, body: str, cls: str = "", button: str = "") -> str:
    return f'<div class="day-res-dt__kv is-line{" " + cls if cls else ""}"><span class="day-res-dt__k">{label}</span><div class="day-res-dt__v"><div>{body}</div>{button}</div></div>'


def qr_button() -> str:
    return (f'<button type="button" class="ms-btn ms-btn--outline ms-btn--ss " data-day-res-dp-open="questionnaire" data-day-pop="res-dp-pop-questionnaire" '
            f'aria-haspopup="true" aria-expanded="false" aria-controls="res-dp-pop-questionnaire">문진 QR</button>'
            f'<div id="res-dp-pop-questionnaire" class="day-pop day-menu day-res-dp__pop" role="menu" hidden=""><div class="day-res-dp__slot" data-day-res-dp-targets="questionnaire"></div></div>')


def health(tags: list[str] | None) -> str:
    if tags is None:
        return off("문진 전")
    return '<ul class="cc-risk">' + "".join(f'<li class="ms-badge ms-badge--warning ms-badge--sm">{t}</li>' for t in tags) + "</ul>"


# ───────────── 직원 메모(customer_memos.html 꼴) ─────────────

def memo_meta(m: dict) -> str:
    upd = ""
    if m.get("upd"):
        who, when = m["upd"]
        upd = (f'<span class="day-divider-v" aria-hidden="true"></span>'
               f'<span>수정 {who} <time datetime="{when.replace(".", "-")}">{when}</time></span>')
    return (f'<small class="cc-memo-meta"><span>{m["by"]}</span><span class="day-divider-v" aria-hidden="true"></span>'
            f'<time datetime="{m["at"].replace(".", "-")}">{m["at"]}</time>{upd}</small>')


def memo_record(m: dict) -> str:
    on = m.get("imp")
    star = (f'<span class="cc-memo-star cc-memo-star-on" role="img" aria-label="중요">{STAR}</span>' if on
            else f'<span class="cc-memo-star" aria-hidden="true">{STAR}</span>')
    mid = m["id"]
    return f'''<article class="cc-memo-record" id="cc-memo-{mid}"{' data-cc-important=""' if on else ""}>
  <button type="button" data-cc-memo-body="" data-cc-memo-body-edit="" aria-expanded="false" class="cc-memo-line">{star}<span><span class="cc-memo-line-body">{m["body"]}</span>{memo_meta(m)}</span></button>
  <button type="button" class="ms-btn ms-btn--text day-btn--xs cc-memo-menu-trigger" data-day-pop="cc-memo-menu-{mid}" aria-haspopup="true" aria-expanded="false" aria-controls="cc-memo-menu-{mid}" aria-label="직원 메모 더보기" data-cc-memo-menu="">{MORE}</button>
  <div id="cc-memo-menu-{mid}" class="day-pop day-menu cc-memo-menu" role="menu" aria-label="직원 메모 작업" hidden=""><button type="button" class="day-menu__row" role="menuitem" data-cc-memo-open="edit">수정</button><button type="button" class="day-menu__row day-menu__row--danger" role="menuitem" data-cc-memo-open="delete">삭제</button></div>
</article>'''


EDITOR = '''<details data-cc-memo-detail="" data-cc-memo-add="" open=""><summary hidden="">메모 추가</summary>
  <form class="cc-memo-editor" data-cc-memo-form="">
    <textarea class="day-textarea day-textarea--compact" name="body" aria-label="직원 메모" placeholder="메모를 입력하세요"></textarea>
    <div class="cc-form-message" role="alert"></div>
    <div class="cc-actions">
      <label class="cc-important"><input type="checkbox" class="ms-checkbox" name="important" value="true">중요</label>
      <button type="button" data-cc-pop-close="" class="ms-btn ms-btn--outline ms-btn--ss ">취소</button>
      <button type="submit" class="ms-btn ms-btn--primary ms-btn--ss day-busy">저장</button>
    </div>
  </form>
</details>'''


def memo_section(memos: list[dict], adding: bool = False, legacy: str = "") -> str:
    """예약 모달 안 직원 메모 블록 — 머리 = 모달 섹션 머리(h4 + 오른쪽 단추) · 몸 = 고객 차트 memo_summary 그대로."""
    shown = max(3, sum(1 for m in memos if m.get("imp")))
    add_btn = "" if adding else '<button type="button" class="ms-btn ms-btn--gray ms-btn--ss " data-cc-memo-add="">메모 추가</button>'
    body = EDITOR if adding else ""
    if memos:
        body += '<div class="cc-memo-list">' + "".join(memo_record(m) for m in memos[:shown]) + "</div>"
    else:
        body += '<p class="cc-muted cc-memo-empty">메모가 없어요</p>'
    if len(memos) > shown:
        body += (f'<div class="cc-more"><div class="cc-memo-list" id="cc-more-memos" hidden="" inert="">'
                 + "".join(memo_record(m) for m in memos[shown:]) + '</div>'
                 f'<button type="button" class="ms-btn day-btn--filled-gray ms-btn--s " data-cc-memo-toggle="" aria-expanded="false" aria-controls="cc-more-memos">'
                 f'<span class="cc-more-closed">더 보기 ({len(memos) - shown})</span><span class="cc-more-open">접기</span></button></div>')
    if legacy:
        body += f'<div class="cc-legacy"><h3 style="{HAND_LEGACY_H}">기존 고객 메모</h3><p class="cc-notetext">{legacy}</p></div>'
    return f'''<section class="day-res-dt__sec cc-dialog" data-scene-memo="">
        <div class="day-res-dt__h"><h4>직원 메모</h4>{add_btn}</div>
        {body}
      </section>'''


# ───────────── 모달 ─────────────

LABEL = {"reserved": "예약", "completed": "귀가 완료"}


def pv_section() -> str:
    return f'''<section class="day-res-dt__pv" data-day-res-pv="">
      <div class="day-res-dt__pv-h"><h4>이전 방문 기록</h4><button type="button" class="day-res-dt__pv-btn" data-day-res-pv-toggle="" aria-label="이전 방문 기록 접기" aria-expanded="true">{PV_LEFT}</button></div>
      <div class="day-res-dt__pv-l">
        <div class="day-res-dt__pvc is-open" data-day-res-pvc=""><button type="button" class="day-res-dt__pvc-h" data-day-res-pvc-toggle="" aria-expanded="true"><span>2026.11.30<small class="day-res-dt__pvc-at">14:32</small></span>{PV_RIGHT}</button>
          <dl class="day-res-dt__pvc-b">
            <div><dt>예약 담당</dt><dd>박지훈</dd></div>
            <div><dt>상담</dt><dd>오세린 실장</dd></div>
            <div><dt>시술</dt><dd>한도윤 원장</dd></div>
            <div class="is-col"><dt>받은 시술</dt><dd><span class="day-res-dt__pvc-t">• 울쎄라 프라임 300shot</span></dd></div>
            <div><dt>수납</dt><dd>550,000 원</dd></div>
          </dl>
        </div>
        <div class="day-res-dt__pvc" data-day-res-pvc=""><button type="button" class="day-res-dt__pvc-h" data-day-res-pvc-toggle="" aria-expanded="false"><span>2026.10.12<small class="day-res-dt__pvc-at">11:05</small></span>{PV_RIGHT}</button>
          <dl class="day-res-dt__pvc-b">
            <div><dt>예약 담당</dt><dd>박지훈</dd></div>
            <div><dt>상담</dt><dd>오세린 실장</dd></div>
            <div><dt>시술</dt><dd>한도윤 원장</dd></div>
            <div class="is-col"><dt>받은 시술</dt><dd><span class="day-res-dt__pvc-t">• 바디보톡스 하이톡스 100unit</span></dd></div>
          </dl>
        </div>
      </div>
    </section>'''


def right(stage: str) -> str:
    if stage == "completed":
        rows = '''<tbody>
          <tr><td><span class="day-res-dt__pn"><span>써마지 FLX 300shot</span></span></td><td></td><td><em class="day-res-dt__tag">시술 종료</em></td></tr>
          <tr><td><span class="day-res-dt__pn"><span>필러 1cc</span></span></td><td></td><td><em class="day-res-dt__tag">시술 종료</em></td></tr>
          </tbody>'''
        pc = '''<div class="day-res-dt__pc is-done">
          <dl>
            <div><dt>상품 합계</dt><dd>1,650,000 원</dd></div>
            <div><dt>선불 차감</dt><dd>0 원</dd></div>
            <div><dt>할인 금액</dt><dd>0 원</dd></div>
          </dl>
          <i></i>
          <div class="day-res-dt__pc-t"><span>총 수납 금액</span><b>1,650,000원</b></div>
          <dl class="day-res-dt__pc-s">
            <div><dt>수납 완료</dt><dd>1,650,000 원</dd></div>
            <div><dt>수납 필요</dt><dd class="">0 원</dd></div>
          </dl>
        </div>'''
    else:
        rows = '<tbody><tr class="is-empty"><td colspan="3">추가된 시술이 없습니다.</td></tr></tbody>'
        pc = '''<div class="day-res-dt__pc">
          <dl>
            <div><dt>상품 합계</dt><dd>0 원</dd></div>
            <div><dt>선불 차감</dt><dd>0 원</dd></div>
            <div><dt>할인 금액</dt><dd>0 원</dd></div>
          </dl>
          <i></i>
          <div class="day-res-dt__pc-t"><span>총 수납 금액</span><b>0원</b></div>
          <dl class="day-res-dt__pc-s">
            <div><dt>수납 완료</dt><dd>0 원</dd></div>
            <div><dt>수납 필요</dt><dd class="">0 원</dd></div>
          </dl>
        </div>'''
    return f'''<div class="day-res-dt__right">
      <section class="day-res-dt__rs">
        <h4>시술 목록</h4>
        <table class="day-res-dt__ptbl">
          <colgroup><col><col class="day-res-dt__ptbl-today"><col class="day-res-dt__ptbl-st"></colgroup>
          <thead><tr><th>상품명</th><th>오늘</th><th>상태</th></tr></thead>
          {rows}
        </table>
      </section>
      <section class="day-res-dt__rs">
        <div class="day-res-dt__pch">
          <h4>수납 정보</h4>
        </div>
        {pc}
      </section>
    </div>'''


def foot(stage: str) -> str:
    if stage == "completed":
        return ""
    return '''<div class="day-res-dt__foot" data-day-res-only-on="false">
    <span class="day-res-dt__grow"></span>
    <button type="button" class="ms-btn ms-btn--primary  " data-day-res-lock="">접수</button>
  </div>'''


def modal(c: dict, after: bool, memo: dict | None = None) -> str:
    """c = 고객 · 예약 값 · after = 바뀐 판 · memo = {memos, adding, legacy, keep_notes}"""
    stage = c["stage"]
    is_new = c["is_new"]
    pv = not is_new
    badge = '<span class="day-res-dt__vbadge is-new">초진</span>' if is_new else '<span class="day-res-dt__vbadge">재진</span>'
    if c.get("id_form"):
        idv = ('<form class="day-res-dt__idf" data-day-res-id-form=""><input type="hidden" name="checked" value="false">'
               f'<label class="day-res-dt__cbl"><input type="checkbox" class="day-res-dt__cb" name="checked" value="true" data-day-res-id=""{" checked" if c.get("id_ok") else ""}>신분증 확인</label></form>')
    else:
        idv = '<span data-day-res-id-ok="">O</span>' if c.get("id_ok") else off("미확인")
    q = c["q"]
    qv = off("작성 필요") if q is None else f'제출됨 · {q} <span class="day-res-dp__kos">보냄</span>'
    qbtn = qr_button() if (q is None and stage == "reserved") else ""
    rows = [
        kv_line("이름/발음", f'{c["name"]} / {c.get("pron") or "—"}'),
        kv_line("연락처", c["phone"]),
        kv_line("SNS", c.get("sns") or off("미입력")),
        kv_line("생년월일/성별", (c["birth"] if c.get("birth") else off("미입력")) + " / " + c["gender"]),
        kv_line("국적", "대한민국"),
        kv_line("신분확인", idv, "is-id"),
        kv_line("초진 문진", qv, "", qbtn),
        kv("건강정보", health(c.get("health"))),
    ]
    notes = c.get("notes")
    keep_notes = not (after and memo and memo.get("legacy"))
    if notes and keep_notes:
        rows.append(kv("특이사항", notes))
    edit_btn = '<button type="button" class="ms-btn ms-btn--outline ms-btn--ss " data-day-res-lock="" data-day-res-cust-edit="">고객 정보 수정</button>'
    cust = f'''<section class="day-res-dt__sec">
        <div class="day-res-dt__h">
          <button type="button" class="day-res-dt__name" data-day-res-chart="" data-cc-open="" title="고객 차트 열기">{c["name"]}</button>{badge}
          <span class="day-res-dt__grow"></span>
          {edit_btn}
        </div>
        <div class="day-res-dt__rows">{"".join(rows)}
        </div>
      </section>'''
    r = c["res"]
    grp = '<div class="day-res-dt__grp" data-day-res-grp=""><span class="day-res-dt__grp-v" data-day-res-grp-view="">'
    mates = r.get("companions") or []
    if mates:
        grp += "<i>·</i>".join(f'<button type="button" class="day-res-dt__edit" data-day-res-open="" title="예약 상세 열기">{m}</button>' for m in mates)
        if stage == "reserved":
            grp += '<button type="button" class="day-res-dt__xs" data-day-res-grp-edit="">수정</button>'
    else:
        grp += ('<button type="button" class="day-res-dt__grp-add" data-day-res-grp-edit="">+ 동행 추가</button>' if stage == "reserved" else off("없음"))
    grp += "</span></div>"
    items = [
        ("담당자", r["assignee"], ""),
        ("예약 일시", r["at"], ""),
        ("동행", grp, ""),
        ("지정원장", r.get("doctor") or "지정 안 함", ""),
        ("유입 경로", r.get("funnel") or "—", ""),
        ("귀가희망시각", r.get("discharge") or "—", ""),
        ("통역", r.get("interp") or "—", ""),
        ("희망시술", r.get("want") or "—", "is-pre"),
    ]
    memo_txt = r.get("memo")
    mbox_body = memo_txt if memo_txt else off("없음")
    if after:
        # 고침 1 — 순서 = 담당자 · 예약 일시 / 지정원장 · 유입 경로 / 귀가희망시각 · 통역 / 희망시술(오른쪽 비움) / 동행(전체 폭)
        order = ["담당자", "예약 일시", "지정원장", "유입 경로", "귀가희망시각", "통역", "희망시술"]
        by = {k: (v, cls) for k, v, cls in items}
        grid = ""
        for i, k in enumerate(order):
            grid += kv(k, by[k][0], by[k][1], HAND_CELL)
        grid += '<span></span><span></span>'  # 희망시술 오른쪽 빈 두 칸(라벨 · 값)
        grid += (f'<div class="day-res-dt__kv" style="{HAND_CELL}"><span class="day-res-dt__k">동행</span>'
                 f'<div class="day-res-dt__v" style="{HAND_SPAN}">{by["동행"][0]}</div></div>')
        res_rows = f'<div class="day-res-dt__rows" style="{HAND_GRID}">{grid}</div>'
        mbox = f'<div class="day-res-dt__kv is-memo"><span class="day-res-dt__k">예약메모</span><div class="day-res-dt__mbox" style="{HAND_MBOX}">{mbox_body}</div></div>'
        res_rows += f'<div class="day-res-dt__rows">{mbox}</div>'
    else:
        res_rows = '<div class="day-res-dt__rows">' + "".join(kv(k, v, cls) for k, v, cls in items)
        res_rows += f'<div class="day-res-dt__kv is-memo"><span class="day-res-dt__k">예약메모</span><div class="day-res-dt__mbox">{mbox_body}</div></div></div>'
    btns = ""
    if stage == "reserved":
        btns = ('<button type="button" class="ms-btn ms-btn--outline ms-btn--ss " data-day-res-lock="">예약 변경</button>'
                '<button type="button" class="ms-btn ms-btn--outline ms-btn--ss " data-day-res-lock="">예약 취소</button>')
    resv = f'''<section class="day-res-dt__sec">
        <div class="day-res-dt__h">
          <h4>예약 정보</h4>{btns}
        </div>
        {res_rows}
      </section>'''
    memo_html = memo_section(memo["memos"], memo.get("adding", False), memo.get("legacy", "")) if (after and memo is not None) else ""
    head_cls = stage.replace("_", "-")
    return f'''<dialog id="reservation-detail" class="ms-modal day-modal day-res-dt{" has-pv" if pv else ""}" aria-labelledby="reservation-detail-title" data-day-res-detail="{VID}" data-day-res-stage="{stage}" open="">
  <div class="day-res-dt__head day-res-dt__head--{head_cls}">
    <h3 class="day-res-dt__title" id="reservation-detail-title">{LABEL[stage]}</h3>
    <button type="button" class="day-res-dt__x" data-close-dialog="" aria-label="닫기">{X_ICON}</button>
  </div>
  <div class="day-res-dt__body">
    {pv_section() if pv else ""}
    <div class="day-res-dt__left">{cust}{memo_html}{resv}
    </div>
    {right(stage)}
  </div>
  {foot(stage)}
</dialog>'''


def page(dialog: str, click: str = "") -> str:
    h = SHELL
    # 에셋: CSS · day.js · medikit.js = dev-62ae72a5 · htmx · static-dialogs = 기준판 루트(바이트 같음 · dev 폴더에 없음)
    h = rep(h, '"../../../assets/medikit.css"', f'"{DEV}medikit.css"')
    h = rep(h, '"../../../assets/day.css"', f'"{DEV}day.css"')
    h = rep(h, '"../../../assets/medikit.js"', f'"{DEV}medikit.js"')
    h = rep(h, '"../../../assets/day.js"', f'"{DEV}day.js"')
    h = h.replace('"../../../assets/', f'"{A}assets/')
    h = re.sub(r'href="\.\./\.\./(?!\.\.)', f'href="{A}pages/', h)
    h = re.sub(r'href="((?:res|reservations)[a-z0-9-]*\.html)"', rf'href="{A}pages/status/reservation-board/\1"', h)
    a = f' data-scene-click="{click}"' if click else ""
    h = rep(h, '<html lang="ko" data-product="crm" data-day-mounted="">', f'<html lang="ko" data-product="crm"{a}>')
    h = rep(h, f'<script defer="" src="{A}assets/static-dialogs.js"></script>',
            f'<script defer="" src="{A}assets/static-dialogs.js"></script>\n  <script defer="" src="scene-open.js"></script>')
    s = h.find('<dialog id="reservation-detail"')
    e = h.find("</dialog>", s) + len("</dialog>")
    assert s > 0 and e > s
    return h[:s] + dialog + h[e:]


# ───────────── 가짜 값 ─────────────

M1C = dict(stage="reserved", is_new=True, name="김하늘", phone="010-2741-8836", birth=None, gender="여성",
           id_form=True, id_ok=True, q=None, health=None,
           res=dict(assignee="박지훈", at="2026.12.10 14:30"))

MEMOS5 = [
    dict(id="m1", body="레이저 시술 뒤 홍조가 오래감 · 출력 낮춰서 진행", by="오세린", at="2026.11.30", imp=True),
    dict(id="m2", body="오후 4시 전 귀가 희망(자녀 하원)", by="박지훈", at="2026.12.08"),
    dict(id="m3", body="주차 지원 2시간 요청", by="이수아", at="2026.12.02", upd=("박지훈", "2026.12.03")),
    dict(id="m4", body="문자 안내보다 전화 선호", by="오세린", at="2026.11.30"),
    dict(id="m5", body="지난 방문 때 대기 길어 불편 표현", by="이수아", at="2026.10.12"),
]
M2C = dict(stage="reserved", is_new=False, name="정유진", phone="010-5532-1907", birth="1988.07.21 (만38세)", gender="여성",
           sns="카카오톡 · yujin_j", id_form=True, id_ok=True, q="2026.11.30 14:46", health=["고혈압", "항생제", "금속"],
           res=dict(assignee="박지훈", at="2026.12.10 15:00", doctor="한도윤 원장", funnel="인스타그램",
                    discharge="17:00", want="울쎄라 300샷 상담 희망", memo="지난번과 같은 출력 원함"))
LONG = ("지난 방문 때 레이저 뒤 홍조가 3일 정도 지속됨\n이번에는 출력 낮춰서 진행 희망\n오후 4시 전 귀가 필요(자녀 하원)\n"
        "주차 지원 2시간 요청\n동행 없음 · 통역 불필요\n결제는 남은 선불권 먼저 차감 원함")
M5C = dict(M1C, res=dict(assignee="박지훈", at="2026.12.10 14:30", memo=LONG))
TAGS15 = ["필러 시술", "고혈압", "저혈압", "심장질환", "항혈전제/항응고제", "스테로이드", "고혈압/당뇨약", "진통제", "항생제",
          "여드름약", "금속", "알콜/소독제", "인공심박동기", "금속핀/철심", "치아 임플란트"]
M6C = dict(stage="completed", is_new=True, name="최민서", phone="010-3318-6624", birth="1979.02.11 (만47세)", gender="여성",
           id_form=False, id_ok=True, q="2026.12.10 10:57", health=TAGS15,
           res=dict(assignee="이수아", at="2026.12.10 11:00", doctor="한도윤 원장", funnel="네이버 예약", discharge="13:00",
                    want="써마지 · 필러 상담"))
MEMOS2 = [
    dict(id="n1", body="상담 때 가격 비교 많이 하심 · 견적서 출력 원함", by="오세린", at="2026.12.10", imp=True),
    dict(id="n2", body="다음 방문 리터치 일정 문자 요청", by="이수아", at="2026.12.10"),
]
NOTES = "보톡스 알러지 반응 이력 있음 · 상담 때 원장 확인"
M7C = dict(M2C, notes=NOTES)
M8C = dict(M2C, res=dict(M2C["res"], companions=["윤서아", "강도현"]))

SCENES = {
    # 번호: (고객 · 예약, 직원 메모, 열 단추)
    "M1": (M1C, dict(memos=[]), ""),
    "M2": (M2C, dict(memos=MEMOS5), ""),
    "M3": (M2C, dict(memos=MEMOS5, adding=True), ""),
    "M4": (M2C, dict(memos=MEMOS5), "[data-day-pop='cc-memo-menu-m2']"),
    "M5": (M5C, dict(memos=[]), ""),
    "M6": (M6C, dict(memos=MEMOS2), ""),
    "M7a": (M7C, dict(memos=MEMOS2), ""),
    "M7b": (M7C, dict(memos=MEMOS2, legacy=NOTES), ""),
    "M8": (M8C, dict(memos=MEMOS2), ""),
}


def main() -> None:
    for sc, (c, memo, click) in SCENES.items():
        (HERE / f"{sc}-before.html").write_text(page(modal(c, after=False)))
        (HERE / f"{sc}-after.html").write_text(page(modal(c, after=True, memo=memo), click))
    print("built", list(SCENES))


if __name__ == "__main__":
    main()
