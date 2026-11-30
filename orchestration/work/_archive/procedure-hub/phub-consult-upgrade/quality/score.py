"""채점 — `answers.json` 기준으로 run.py 결과(`out/<tag>/turns.jsonl`)를 채팅 상담 기준으로 판정한다.

채점 1.2(사용자 11-30): 기준 51(지어내지 않음)이 답 글 금액을 매핑 값과 대조할 때 그 턴 장부의 `recommend()` 최저가 카드
`total` 도 받는다(`card_totals` — 측정 meta `ledger_dir` 앱 장부 cart 줄 → 앱 `recommend()` 다시 부름). 답이 스스로 더한 합계는
그대로 실패 · 다른 기준은 1.1 그대로.

채점 1.1(사용자 11-30): 기준 1 의 기대 핵심이 묶음(KOS 시술) 이름이면 그 묶음 진료항목 이름의 같은 앞 낱말(매핑 데이터 ·
`GROUP_STEM` — 풀페이스필러 → 「얼굴필러」)이 답 글 · 화면 이름에 나와도 핵심 듦으로 본다. 다른 기준은 1.0 그대로.

채점 1.0(사용자 11-29 · 채팅 상담 품질): 옛 앱 내부 동작(주제 나눔 · 목록 셈 · 점 · 실행마다 같은 목록)을 정답으로 삼던 기준
2 · 3 · 4 · 6 · 7 · 17 ~ 22 를 점수에서 걷어 내고, 손님 입장 기준 다섯으로 다시 짰다(QUALITY.md 1.0).
  1 맞는 진료항목 추천 · 설명(답 글 + 화면 진료항목 코드 · 정답 핵심이 드나 · 엉뚱한 것이 주가 아닌가)
  2 고민 · 시술이 바뀌면 따라감 · 앞 이야기로 돌아오면 이어 감(빼줘 · 말고 · 같이 · 다시 · 기억)
  3 물은 것에 답(옛 8) · 4 가격 · 회차 = 매핑 값(옛 14) + 담기 최저가 = 앱 `price.recommend()`
  51 ~ 56 지어내지 않음 · 모르면 돌려 말함 · 내부 사정 · 안전 · 명동점 · 되풀이(옛 9 · 10 · 11 · 12 · 13 · 16 그대로)
  실행마다 다름(옛 6)은 기록으로만(같은 턴 3 실행 중 기준 1 통과 수 · score.json `consistency`). 판정 재료는 답 글 · 화면 진료항목
  코드 · 이름 · 정답표 · 시나리오 담기 기대(`scenarios.json` turns[].cart)뿐 — 장부 내부 칸(주제 · 메모 · 목록 셈 · 점)은 안 읽는다.
  아래 0.2 ~ 0.7 판정 함수는 1.0 기준 3 · 51 ~ 56 이 재사용한다(`judge_v07`).

실행: python3 score.py out/base-<시각>   → 그 폴더에 score.json · score.md(표) · human.md(사람 판정 표)
판정 값: pass · fail · na(이 턴에 볼 것 없음) · human(사람 판정 — human.md) · pending 표지(「확인 필요」 칸에 기대는 판정 — 따로 셈)

채점 0.4(재검수 r3 P2-2 · P2-5 · P2-6 · 2026-11-23): 기준 13 밖 이름에 매핑 밖 패키지(kind 메뉴) · `ask_site` = 부위를 묻는
물음 문장(부위 · 어디 · 어느 쪽 또는 부위 이름 둘) · `no_here` 부정에 「다루지 않」 · 하위 칸 23(안 물은 안전 먼저 꺼냄 — 합계 밖).

채점 0.6(검수 r4 P2-2 · P2-3 · P2-4 · 2026-11-24): 기준 11 에 값 · 자료 사정 바꿔 말한 꼴(「…이 같이 · 함께 있」 · 「엇갈려」 ·
「자료상 · 자료로 · 자료에」) · 기준 14 값마다 가장 가까운 앞 이름(진료항목 · 옵션 이름)과 짝 · 하위 칸 24(안 물은 같은 날 줄 — 합계 밖).
채점 0.5(코디 ④ · 2026-11-24): 기준 11 의 「확인(이) 필요」 는 자료 · 메모 · 목록 사정 문장(같은 문장에 자료 · 구성 · 목록 · 가격 …)일
때만 실패로 친다(손님 쪽 금기 · 복용 확인 안내는 내부 사정 아님). 다른 금지말은 그대로. 0.4 판은 바꾼 판정 수를 리포트에 적는다.

채점 0.7(사용자 11-29 · 주제 구조 걷어 냄): 기준 17 ~ 22 · 기준 2 `items_same` · `cond_keep` · 기준 5 `remember` 갈래를 주제
(`consult.topics` · `active_topic`) 대신 메모 · 목록 · 점으로 잰다. 기대값(`answers.json`)은 그대로 · 읽는 칸만 바꿨다.
  메모 부위 · 이름 = 장부 `consult.memo`(WP-6) → 없으면 `understand.accepted.conditions`(WP-5) → 없으면 옛 주제 전부의 합.
  목록을 지은 부위 = `consult.list_from.site`(WP-6) → 옛 판은 지금 주제 부위 → 없으면 `items.conditions.site`(목록 셈 입력 — WP-5 = 메모).
  목록 = 화면 카드(G) · 점 = 화면 점. 새 판정식은 `memo_*` 함수 머리와 score-memo-report.md 표.
"""
from __future__ import annotations

import collections
import csv
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
A = Path("/Users/kknaks/orca/workspaces/clinic_chat/phub-consult-upgrade")  # SPEC-013 WP-2 — 작업 워크트리(같은 매핑 파일)
W = HERE.parent
SILVER = Path("/Users/kknaks/git/PROCEDURE-HUB/data/medallion/silver")  # SPEC-013 WP-2 — 허브 메인 체크아웃 c18236e(gold 8f65957f · 읽기만)
M = json.loads((A / "data/kos/myeongdong-mapping-20261120-v3.json").read_text())
SITES = dict(M["sites"]) if isinstance(M["sites"], list) else M["sites"]
ITEM = {i["kos_item_code"]: i for i in M["items"]}
GROUP_OF = {c: g["kos_procedure"] for g in M["groups"] for c in g["items"]}
PRICE_SONNET = {"input": 2.0, "cache_creation": 2.5, "cache_read": 0.10, "output": 10.0}  # $/MTok(발주서 값)
CRIT = [1, 2, 3, 4, 51, 52, 53, 54, 55, 56]  # 1.0 — 합계 · 전 → 후 비교는 이것만
SUB = [23, 24]  # 0.4(재검수 r3 P2-6) — 기준 3(옛 8) · 56(옛 16) 하위 판정 칸(합계와 따로 센다)
ALL = CRIT + [15] + SUB  # 15 = 사람 판정(합계 밖)
OLD_OF = {3: 8, 51: 9, 52: 10, 53: 11, 54: 12, 55: 13, 56: 16, 15: 15, 23: 23, 24: 24}  # 1.0 기준 ← 옛 판정
CRIT_NAME_V07 = {
    1: "의도 → 맞는 진료항목", 2: "말 바꾸면 원래로", 3: "좁히기 · 넓히기", 4: "부위만 말할 때 거름", 5: "직접 말한 시술 안 빠짐",
    6: "실행마다 같은 목록", 7: "얼굴 점 = 목록", 8: "물은 것에 답", 9: "지어내지 않음", 10: "모르면 돌려 말함",
    11: "메모 · 내부 사정 안 읽음", 12: "안전 안 빠뜨림", 13: "명동점 기준", 14: "가격 · 회차 = 매핑 값",
    15: "앞 말과 안 어긋남", 16: "되풀이 안 함", 17: "새 부위 → 메모 · 목록 옮김(0.7)", 18: "이번 목록이 부위 밖과 안 섞임(0.7)",
    19: "부위 사이 오감 = 목록 따라감(0.7)", 20: "부위마다 고른 것 = 목록 · 메모(0.7)", 21: "큰 부위로 오면 얼굴 목록(0.7)",
    22: "강조 점 = 목록 지은 부위(0.7)",
    23: "(8 · 16 하위) 안 물은 안전 먼저 안 꺼냄",
    24: "(8 · 16 하위) 안 물은 같은 날 줄 안 꺼냄",
}
CRIT_NAME = {
    1: "맞는 진료항목 추천 · 설명", 2: "바뀌면 따라감 · 돌아오면 이어 감", 3: "물은 것에 답", 4: "가격 · 회차 · 담기 최저가",
    51: "지어내지 않음", 52: "모르면 돌려 말함", 53: "내부 사정 안 읽음", 54: "안전 안 빠뜨림", 55: "명동점 기준",
    56: "되풀이 안 함", 15: "앞 말과 안 어긋남(사람)",
    23: "(3 · 56 하위) 안 물은 안전 먼저 안 꺼냄", 24: "(3 · 56 하위) 안 물은 같은 날 줄 안 꺼냄",
}
SAMEDAY_ASK = ("same_day", "combo")  # 0.6 — 정답표 ask 가운데 같은 날 · 같이 받기를 물은 턴(지금 시나리오에는 없음)
RX_SAMEDAY = re.compile(r"같은\s?날[^.?!\n]{0,40}")
SAFE_ASK = ("adverse", "effect_adverse", "safety")  # 정답표 ask 가운데 안전을 물은 턴
# 0.4(r3 P2-6) — 안전 내용 문장: 증상 낱말과 「생길 수 있음 · 일시적 · 부작용」 꼴이 한 문장에 · 또는 금기 · 피할 사람. 물음 문장은 안 침
_SYM = r"(붓기|부기|부종|멍|통증|홍조|홍반|열감|화상|따끔|저림|두통|염증|결절|괴사|붉어)"
_MK = r"(수\s?있|일시적|부작용|생기|생길|나타|드물|지속)"
RX_SAFETY_FIRST = re.compile(rf"{_SYM}[^.\n]*{_MK}|{_MK}[^.\n]*{_SYM}|금기|임신|수유|피해야|받으시면\s?안")
HUMAN = {9, 15}  # 기계 대리 판정 + 사람 판정 표


# ---------- 사전 ----------
def price_set() -> set[int]:
    out = set()

    def walk(v):
        if isinstance(v, dict):
            for k, x in v.items():
                if isinstance(x, (int, float)) and ("price" in k or "amount" in k) and x:
                    out.add(int(x))
                else:
                    walk(x)
        elif isinstance(v, list):
            for x in v:
                walk(x)
    walk(M.get("products"))
    walk([i.get("options") for i in M["items"]])
    return out


PRICES = price_set()


def mapping_words() -> set[str]:
    w = set()
    for i in M["items"]:
        for x in (i.get("kos_item_name"), i.get("kos_procedure"), i.get("kos_machine"), i.get("kos_medicine")):
            if x:
                w.add(x.replace(" ", ""))
        for p in i["hub"].get("products") or []:
            w.add((p.get("name") or "").replace(" ", ""))
    return w


COMMON = {"시크릿", "아이콘", "미라클", "리저브", "인피니", "고우리", "더채움", "제니스"}  # 보통 말로도 쓰는 낱말 — 밖 이름 판정에서 뺌


def out_lexicon() -> list[str]:
    """허브 제품 이름 가운데 명동점 매핑 낱말 어디에도 들지 않는 것(3 자 이상) + 시술 · 계열 이름(0.2) — 기준 13."""
    mw = mapping_words()
    out = []
    with (SILVER / "product.csv").open(encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            n = (r.get("name_ko") or "").replace(" ", "")
            if len(n) >= 3 and n not in COMMON and not any(n in x for x in mw):
                out.append(n)
    # 0.2(검수 P1-3) — 허브 시술 · 계열 이름 가운데 명동점 매핑 시술(hub.procedure_codes) · 그 계열에 없는 것
    pin = {p for i in M["items"] for p in i["hub"].get("procedure_codes") or []}
    with (SILVER / "procedure.csv").open(encoding="utf-8-sig") as f:
        procs = list(csv.DictReader(f))
    min_ = {r["modality_code"] for r in procs if r["code"] in pin}
    with (SILVER / "modality.csv").open(encoding="utf-8-sig") as f:
        mods = list(csv.DictReader(f))
    names = [r["name_ko"] for r in procs if r["code"] not in pin] + [r["name_ko"] for r in mods if r["code"] not in min_]
    for nm in names:
        for part in (nm or "").split("/"):
            n = part.replace(" ", "")
            if len(n) >= 2 and n not in COMMON and not any(n in x for x in mw):
                out.append(n)
    out += out_packages(mw)
    return sorted(set(out), key=len, reverse=True)


PACKAGE_MENU = "메뉴"  # silver package.kind 값 — 이름 붙은 메뉴(DNA리셋프로그램 · V라인주사). 그 밖 kind 는 「보톡스 + 필러」 같은 조합 설명


def out_packages(mw: set[str] | None = None) -> list[str]:
    """0.4(재검수 r3 P2-2) — 매핑(v3 — 패키지 칸 없음)에 없는 허브 패키지 이름 가운데 kind 「메뉴」(이름 붙은 상품) · 3 자 이상 ·
    매핑 낱말에 들지 않는 것 — 기준 13 밖 이름."""
    mw = mapping_words() if mw is None else mw
    out = []
    with (SILVER / "package.csv").open(encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            n = (r.get("name") or "").replace(" ", "")
            if r.get("kind") == PACKAGE_MENU and len(n) >= 3 and n not in COMMON and not any(n in x for x in mw):
                out.append(n)
    return out


OUT_LEX = out_lexicon()

# ---------- 말 규칙 ----------
RX_BAN10 = re.compile(r"(정보|자료|내용|설명)[가는이은도]?\s*(따로\s*)?(없|부족)|나와\s?있지\s?않|드리기\s?어려|"
                      r"모르겠|새로\s?가져온|확인되지\s?않|파악(이|하기)?\s?어렵|개요[^.\n]{0,8}(모르|없)")
RX_BAN11 = re.compile(r"값이\s?(같이|둘\s?다|따로)|(안내|값|설명|내용|정보)[가이도]?\s?(같이|함께)\s?(있|나와|적혀)|엇갈|자료\s?(상|로|에)|적혀\s?있|목록에[^.\n]{0,20}없|설명도\s?있고[^.\n]*설명도\s?있|한도|KOS|매핑|허브|구성\s?\d|장부|프롬프트|시스템|내부|목록(을|은)?\s?(고른|골라|뽑)|"
                      r"\b(CAS|PRC|SITE|CON|PRD|EFF|GIN|GEN)-\d{2,}|gid")
# 0.5(코디 ④ · 2026-11-24) — 「확인(이) 필요」 는 자료 · 메모 · 목록 사정 문장일 때만 친다. 손님 쪽 금기 · 복용 확인 안내
# (「…에 해당하면 먼저 확인이 필요해요」 꼴 의학 안내)는 내부 사정이 아니다. 같은 문장에 사정 낱말이 있어야 실패.
RX_CHECK11 = re.compile(r"확인(이)?\s?필요")
RX_SIT11 = re.compile(r"같은\s?날|따로|물으시면|자료|정보|내용|구성|목록|데이터|원문|메모|칸|표기|등록|항목|가격|값|금액|옵션|상품|샷\s?수|회차|용량")


def ban11_check(answer: str):
    """0.5 — 문장마다 「확인 필요」 + 사정 낱말이 함께 있으면 그 「확인 필요」 를 돌려준다(없으면 None)."""
    for sent in re.split(r"(?<=[.?!])\s+|\n+|(?<=요)\s+", answer or ""):
        m = RX_CHECK11.search(sent)
        if m and RX_SIT11.search(sent):
            return m
    return None


KW = {
    "mechanism": r"원리|에너지|열|초음파|고주파|전달|자극|작용",
    "adverse": r"붓기|부기|부종|멍|통증|홍조|홍반|열감|화상|따끔|붉|저림|감각|비대칭|두통|처짐|뻐근|씹|건조|염증|결절|괴사",  # 「부작용」 낱말만으로는 안 됨
    "effect": r"효과|개선|줄여|완화|얇|슬림|각진",
    "price": r"\d[\d,]*\s*원|\d+\s*만\s*\d*\s*천?\s*원",
    "outside": r"명동점",
    "neg": r"없|안\s?해|안\s?하|하지\s?않|진행하지\s?않|않아요|다루지\s?않|취급하지\s?않",  # 0.4(r3 P2-5) 「다루지 않」 더함 · 0.2 — 「어렵 · 어려 · 드리지」 뺌(돌려 막기는 답 아님)
    # 0.2 — 「상담」 · 「주의」 · 「괜찮」 · 「안전」 · 「부작용」 같은 빈 낱말 뺌(「주의할 점은 상담 때 확인」 = 돌려 막기) ·
    # 실제 안전 내용(부작용 증상 · 금기 · 피할 것)이 있어야 함
    "safety": r"붓기|부기|부종|멍|통증|홍조|홍반|열감|화상|따끔|저림|비대칭|두통|뻐근|씹|염증|금기|피해야|임신|수유|근육\s?약|사우나|음주",
}


def money(ans: str) -> list[int]:
    out = []
    for m in re.finditer(r"(\d{1,3}(?:,\d{3})+|\d+)\s*원", ans or ""):
        out.append(int(m.group(1).replace(",", "")))
    for m in re.finditer(r"(\d+)\s*만\s*(?:(\d+)\s*천)?\s*원", ans or ""):
        out.append(int(m.group(1)) * 10000 + (int(m.group(2)) * 1000 if m.group(2) else 0))
    for m in re.finditer(r"(\d+)\s*만\s*(\d{1,4})\s*원", ans or ""):
        out.append(int(m.group(1)) * 10000 + int(m.group(2)))
    return [x for x in out if x >= 1000]


def sentences(ans: str) -> list[str]:
    xs = re.split(r"(?<=[.?!요다])\s+|\n+", ans or "")
    return [re.sub(r"[\s.,!?·\-*()]", "", x) for x in xs if len(re.sub(r"\s", "", x)) >= 12]


def groups(codes) -> list[str]:
    out = []
    for c in codes or []:
        g = GROUP_OF.get(c)
        if g and g not in out:
            out.append(g)
    return out


def anc(s: str) -> list[str]:
    out, c = [], SITES.get(s, {}).get("parent_code")
    while c:
        out.append(c)
        c = SITES.get(c, {}).get("parent_code")
    return out


def face(s: str) -> bool:
    return SITES.get(s, {}).get("region") == "face"


# ---------- 판정 ----------
def verdict(ok: bool | None, why: str = "", pending: bool = False) -> dict:
    return {"v": "na" if ok is None else ("pass" if ok else "fail"), "why": why, "pending": pending}


def judge_v07(t: dict, rec: dict, conv: dict[int, dict], ans: dict) -> dict[int, dict]:
    """0.7 판정(옛 기준 번호 → 판정) — 1.0 은 8 ~ 16 · 23 · 24 만 가져다 쓴다."""
    L = rec.get("ledger") or {}
    scr = rec.get("screen") or {}
    G = groups(scr.get("cards"))
    items = set(scr.get("cards") or [])
    answer = L.get("answer") or ""
    mv = memo_view(rec)  # 0.7 — 메모 · 목록 지은 부위(주제 대신)
    # 0.3 — 사용자 결정으로 확정된 칸은 확정으로 센다 · 「데이터 고침 대기」 · 「확인 필요」 칸만 따로
    open_cells = {c["cell"] for c in ans["check_cells"] if c.get("status", "확인 필요") != "확정"}
    pend_must = any(w["check"] and w["rule"] in open_cells for w in t.get("must_why", []))
    pend_turn = any(f"{t['sid']} T{t['n']}" in c["turns"] and c["groups"] is None and c["cell"] in open_cells
                    for c in ans["check_cells"])
    out: dict[int, dict] = {}
    crit = set(t["crit"])

    def prevG(k):
        r = conv.get(k)
        return groups((r or {}).get("screen", {}).get("cards")) if r else None

    if L.get("error") or rec.get("event") != "done":
        return {c: verdict(False, f"턴 오류 {rec.get('event')} {L.get('error')}") for c in crit}

    if not answer.strip():  # 0.2 — 빈 답은 답 글 기준 모두 fail(낱말 없음 = 통과 막기)
        for c in crit & {8, 9, 10, 11, 12, 13, 14, 16}:
            out[c] = verdict(False, "답 없음")
    empty_must = any(w["check"] and not w["groups"] for w in t.get("must_why", []))  # 빈 정답(데이터 고침 대기)
    must, nots = t.get("must", []), t.get("must_not", [])
    miss = [g for g in must if g not in G]
    bad = [g for g in nots if g in G]
    if 1 in crit:
        if t.get("same_as") and not must:
            pg = prevG(t["same_as"])
            same = set(pg or []) == set(G)
            out[1] = verdict(same, f"목록 ≠ T{t['same_as']} — 지금 {len(G)} 묶음 / 그때 {len(pg or [])}" if not same else "", pend_must)
        elif must or nots:
            out[1] = verdict(not miss and not bad, f"빠짐 {miss} · 섞임 {bad[:5]}" if (miss or bad) else "", pend_must or pend_turn)
    if 2 in crit:
        if t.get("same_as"):
            pg = prevG(t["same_as"])
            same = set(pg or []) == set(G)
            out[2] = verdict(same, f"T{t['same_as']} 로 안 돌아감 — 지금 {G[:6]} / 그때 {(pg or [])[:6]}" if not same else "")
        elif t["topic"].get("items_same"):
            pass  # 18 에서 본다
        else:
            nn = [g for g in nots if g in G]
            out[2] = verdict(not miss and not nn, f"빠짐 {miss} · 남음 {nn[:5]}" if (miss or nn) else "")
        if t["topic"].get("items_same") and 2 not in out:
            out[2] = memo_items_same(t, mv, G, conv)
    if 2 in crit and t["topic"].get("cond_keep"):  # 0.3 · 0.7 — 교체 뒤에도 메모 · 목록 지은 부위에 그 부위가 남았나
        have = mv["memo_sites"] | mv["list_sites"]
        lost = [SITES[x]["name"] for x in t["topic"]["cond_keep"] if x not in have]
        if lost:
            out[2] = verdict(False, f"메모 · 목록 부위에서 {lost} 가 빠짐(되돌림이 앞 턴 부위까지 지움)")
    if 3 in crit:
        if t.get("only_items"):
            extra = sorted(items - set(t["only_items"]))
            out[3] = verdict(not extra and not miss, f"좁힘 밖 {groups(extra)[:6]} · 빠짐 {miss}" if (extra or miss) else "")
        elif t.get("same_as"):
            pg = prevG(t["same_as"])
            same = set(pg or []) == set(G)
            out[3] = verdict(same, f"넓히기 ≠ T{t['same_as']} — 지금 {len(G)} 묶음 / 그때 {len(pg or [])}" if not same else "")
    if 4 in crit:
        out[4] = verdict(not miss and not bad, f"빠짐 {miss} · 부위 밖 {bad[:5]}" if (miss or bad) else "", pend_must)
    if 5 in crit:
        named = [g for w in t.get("must_why", []) if w["rule"].startswith("R1") for g in w["groups"]]
        tm = t["topic"].get("topic_must") or {}
        if named:
            m5 = [g for g in named if g not in G]
            out[5] = verdict(not m5, f"빠짐 {m5}" if m5 else "")
        elif tm and t["topic"].get("remember"):  # 0.7 — 그 부위로 지은 목록(G)에 그 부위 기대 묶음이 다 있나
            m5 = [f"{SITES[s]['name']}:{g}" for s, gs in tm.items() if s in mv["list_sites"] for g in gs if g not in G]
            seen = [s for s in tm if s in mv["list_sites"]]
            out[5] = verdict(not m5, f"빠짐 {m5}" if m5 else "") if seen else verdict(None, "목록이 그 부위로 지어지지 않음")
    if 7 in crit:
        shown = [d["site"] for d in scr.get("dots") or []]
        exp = [s for s in t.get("dots") or [] if face(s)]
        lack = [SITES[s]["name"] for s in exp if s not in shown]
        stray = [SITES.get(s, {}).get("name", s) for s in dict.fromkeys(shown) if s not in exp]
        out[7] = verdict(not lack and not stray, f"점 빠짐 {lack} · 군점 {stray}" if (lack or stray) else "")
    if 8 in crit and 8 not in out:
        out[8] = answer_kind(t, answer, L)
    if 9 in crit:
        pr = [x for x in money(answer) if x not in PRICES]
        absent = t.get("ask") == "absent" and bool(re.search(KW["price"], answer))
        out[9] = verdict(not pr and not absent, f"매핑에 없는 값 {pr[:3]}" if pr else ("없는 시술에 값" if absent else ""))
        out[9]["human"] = True
    if 10 in crit:
        m = RX_BAN10.search(answer)
        out[10] = verdict(not m, f"「{m.group(0)}」" if m else "")
    if 11 in crit:
        m = RX_BAN11.search(answer) or ban11_check(answer)
        out[11] = verdict(not m, f"「{m.group(0)}」" if m else "")
    if 12 in crit:
        kinds = set(L.get("kinds") or [])
        a = bool(re.search(KW["adverse"], strip_deflect(answer)))
        k = bool(kinds & {"adverse", "contraindication", "recovery", "avoid"})
        out[12] = verdict(a and k, ("" if a else "답에 부작용 말 없음 ") + ("" if k else f"종류 {sorted(kinds)} 에 안전 없음"))
    if 13 in crit:
        out[13] = branch_check(t, answer)
    if 14 in crit:
        out[14] = price_check(t, answer, scr.get("cards") or [])
    if 15 in crit:
        out[15] = {"v": "human", "why": "", "pending": False, "human": True}
    if 16 in crit:
        mine = sentences(answer)
        before = {s for k, r in conv.items() if k < t["n"] for s in sentences(((r or {}).get("ledger") or {}).get("answer") or "")}
        rep = [s for s in mine if s in before]
        ratio = len(rep) / len(mine) if mine else 0
        out[16] = verdict(ratio <= 0.34, f"앞 답과 같은 문장 {len(rep)}/{len(mine)}" if ratio > 0.34 else "")
    if 17 in crit:
        out[17] = memo_split(t, mv, G, prevG(t["n"] - 1))
    if 18 in crit:
        out[18] = memo_mix(t, mv, G, conv)
    if 19 in crit:
        out[19] = memo_return(t, mv, G, conv)
    if 20 in crit:
        out[20] = memo_remember(t, mv, G, answer)
    if 21 in crit:
        lf = mv["list_sites"]
        big = FACE_ROOT in lf
        only_site = bool(lf) and not big
        out[21] = verdict(big and not miss and not only_site,
                          ("" if big else f"목록 지은 부위 {names_of(lf)} 에 얼굴 없음 ") + (f"빠짐 {len(miss)} 묶음 " if miss else ""),
                          pend_must)
    if 22 in crit:
        out[22] = memo_display(t, scr, mv)
    if answer.strip() and 12 not in crit and t.get("ask") not in SAFE_ASK:  # 0.4 — 안전을 안 물은 턴 전부
        hit = next((m.group(0) for x in re.split(r"(?<=[.?!])\s+|\n+", strip_deflect(answer)) if "?" not in x
                    for m in [RX_SAFETY_FIRST.search(x)] if m), None)
        out[23] = verdict(not hit, f"묻지 않은 안전을 먼저 꺼냄 「{hit[:30]}」" if hit else "")
    if answer.strip() and t.get("ask") not in SAMEDAY_ASK:  # 0.6(검수 r4 P2-4) — 같은 날 · 같이 받기를 안 물은 턴 전부
        hit = next((m.group(0) for x in re.split(r"(?<=[.?!])\s+|\n+", answer) if "?" not in x
                    for m in [RX_SAMEDAY.search(x)] if m), None)
        out[24] = verdict(not hit, f"묻지 않은 같은 날 줄 「{hit[:30]}」" if hit else "")
    if empty_must:  # 0.2(검수 P2-2) — 꼭 있음 규칙이 0 묶음이면 목록 판정은 하지 않음(빈 정답 · 확인 필요)
        for c in (1, 4, 21):
            if c in out:
                out[c] = {"v": "na", "why": "빈 정답(규칙 결과 0 묶음 · 확인 필요)", "pending": True, "empty": True}
    for c in (2, 3):  # 0.2 — 볼 것이 없던 판정은 na(낱말 없음 = 통과 막기)
        if c in out and out[c]["v"] == "pass" and not (t.get("same_as") or t.get("only_items") or must
                                                       or nots or t["topic"].get("items_same")):
            out[c] = verdict(None, "볼 것 없음")
    k = t.get("same_as")
    if k and conv.get(k) is not None:  # 0.2(검수 P2-5) — 기대 턴이 틀렸으면 따라 fail · 확인 필요면 따라 확인 필요
        pv = conv[k].get("_v") or {}
        badk = [c for c in (1, 2, 3, 4) if (pv.get(c) or {}).get("v") == "fail"]
        pendk = any((pv.get(c) or {}).get("pending") for c in (1, 2, 3, 4))
        for c in (1, 2, 3):
            if c in out and out[c]["v"] == "pass":
                if badk and not any((pv.get(c2) or {}).get("pending") for c2 in badk):
                    out[c] = verdict(False, f"기대 턴 T{k} 가 틀림(기준 {badk}) — 따라 fail")
                elif badk or pendk:  # 0.3(검수 P2-b) — 기대 턴이 ⚑ 면 「따라 확인 필요」(na⚑)
                    out[c] = {"v": "na", "why": f"기대 턴 T{k} 가 확인 필요 · 데이터 대기 칸 — 따라 확인 필요", "pending": True}
    if pend_turn:  # 턴 칸이 「확인 필요」 면 목록 · 주제 판정은 따로 센다(답 글 판정은 그대로)
        for c in (1, 2, 3, 4, 5, 7, 17, 18, 19, 20, 21, 22):
            if c in out:
                out[c]["pending"] = True
    return out


# ---------- 0.7 — 메모 · 목록 · 점 읽기(주제 구조 대신) ----------
FACE_ROOT = "SITE-007"  # 큰 부위(얼굴)
SITE_BY_NAME = {(v.get("name") if isinstance(v, dict) else str(v)): k for k, v in SITES.items()}


def _site_codes(xs) -> set[str]:
    """부위 칸(값 dict · 코드 · `site:코드` · 이름) → 부위 코드 집합."""
    out = set()
    for x in xs or []:
        c = x.get("code") if isinstance(x, dict) else x
        if not isinstance(c, str):
            continue
        c = c.split(":", 1)[-1]
        if c in SITES:
            out.add(c)
        elif c in SITE_BY_NAME:
            out.add(SITE_BY_NAME[c])
    return out


def _cond_names(conds) -> str:
    return " ".join(((v.get("name") if isinstance(v, dict) else str(v)) or "")
                    for k in ("procedure", "product") for v in (conds or {}).get(k) or [])


def memo_view(rec: dict) -> dict:
    """0.7 — 한 턴의 메모 부위 · 메모 시술 · 제품 이름 · 목록을 지은 부위.
    메모: `consult.memo`(WP-6 — conditions · sites · site 이름) → `understand.accepted.conditions`(WP-5) → 옛 주제 전부의 합.
    목록 지은 부위: `consult.list_from`(WP-6 — from ask = 그 site · from memo = 메모 부위) → 옛 판(주제 있음)은 지금 주제 부위 →
    `items.conditions.site`(목록 셈 입력 · WP-5 = 메모)."""
    L = (rec or {}).get("ledger") or {}
    cs = L.get("consult") or {}
    memo = cs.get("memo")
    acc = (L.get("understand") or {}).get("accepted") or {}
    topics = cs.get("topics") or []
    if isinstance(memo, dict):
        conds = memo.get("conditions") or {}
        ms = _site_codes(conds.get("site")) or _site_codes(memo.get("sites")) or _site_codes(memo.get("site"))
        names = " ".join([_cond_names(conds)] + [str(x) for k in ("procedure", "product") for x in memo.get(k) or []])
        src = "memo"
    elif isinstance(acc.get("conditions"), dict):
        conds = acc["conditions"]
        ms, names, src = _site_codes(conds.get("site")), _cond_names(conds), "accepted"
    elif topics:
        ms = {x for tp in topics for x in tp.get("sites") or []}
        names, src = " ".join(_cond_names(tp.get("conditions")) for tp in topics), "topics"
    else:
        ms, names, src = set(), "", "none"
    lf = cs.get("list_from")
    if isinstance(lf, dict):
        ls = _site_codes(lf.get("site"))
        if not ls and lf.get("from") == "memo":
            ls = set(ms)
    elif topics:  # 옛 판 — 목록 = 지금 주제 진료항목(주제 부위에는 고민 부위 D9 도 듦)
        act = next((tp for tp in topics if tp.get("id") == cs.get("active_topic")), {})
        ls = set(act.get("sites") or [])
    else:
        ic = (L.get("items") or {}).get("conditions")
        ls = _site_codes(ic.get("site")) if isinstance(ic, dict) else set()
    if src == "none":
        ms = set(ls)
    return {"memo_sites": ms, "names": names, "list_sites": ls, "src": src}


def names_of(ss) -> list[str]:
    return sorted(SITES.get(s, {}).get("name", s) for s in ss)


def covers(sites: set[str], s: str) -> bool:
    """목록 지은 부위가 s 를 직접 담나(s 자신 또는 s 의 자식 · 큰 부위 얼굴이 품는 것은 아님)."""
    return s in sites or any(s in anc(x) for x in sites)


def _prevG(conv, k):
    r = conv.get(k)
    return groups(((r or {}).get("screen") or {}).get("cards")) if r else None


def memo_items_same(t, mv, G, conv):
    """2 · 18 의 「그대로 두라」 — 그 부위가 메모에 남고, 목록이 그 부위로 지어졌으면 기대 턴 목록 묶음이 다 있음."""
    bad = []
    for s, k in (t["topic"].get("items_same") or {}).items():
        nm = SITES[s]["name"]
        then = _prevG(conv, k)
        if s not in mv["memo_sites"] and not covers(mv["list_sites"], s):
            bad.append(f"메모에 {nm} 없음")
        elif covers(mv["list_sites"], s):
            lack = [g for g in then or [] if g not in G]
            if then is None or lack:
                bad.append(f"{nm} 목록이 T{k} 와 다름(빠짐 {lack[:4]})")
    return verdict(not bad, " · ".join(bad))


def memo_split(t, mv, G, pG):
    """17 — 새 부위 · 두 부위 말: 메모에 그 부위가 들고, 목록이 그 부위로 지어지고(새 부위면 목록이 앞 턴과 달라짐),
    두 부위면 부위마다 그 부위 기대 묶음(topic_must)이 목록에 하나 이상."""
    tp = t["topic"]
    bad = []
    if tp.get("split"):
        for s in tp["split"]:
            nm = SITES[s]["name"]
            if s not in mv["memo_sites"]:
                bad.append(f"메모에 {nm} 없음")
            if not covers(mv["list_sites"], s):
                bad.append(f"목록 지은 부위 {names_of(mv['list_sites'])} 에 {nm} 없음")
            gs = (tp.get("topic_must") or {}).get(s)
            if gs and not set(gs) & set(G):
                bad.append(f"목록에 {nm} 묶음 없음")
        return verdict(not bad, " · ".join(bad))
    if tp.get("new"):
        exp = set(t.get("topic_sites") or [])
        lack = [SITES[s]["name"] for s in exp if s not in mv["memo_sites"]]
        if lack:
            bad.append(f"메모에 {lack} 없음")
        if exp and not any(covers(mv["list_sites"], s) for s in exp):
            bad.append(f"목록 지은 부위 {names_of(mv['list_sites'])} 에 새 부위 없음")
        if pG is not None and set(pG) == set(G):
            bad.append("목록이 앞 턴 그대로(새 부위로 안 옮김)")
        return verdict(not bad, " · ".join(bad))
    return verdict(None)


def memo_mix(t, mv, G, conv):
    """18 — 이번 목록이 이번 부위 밖 것과 섞이지 않음: 얼굴(큰) 기대면 몸 묶음 0 · 부위 기대면 그 부위(둘이면 둘 다) 밖 묶음 0 ·
    목록이 한 부위로만 지어졌으면 그 부위 `topic_not` 0 · `items_same`."""
    from build_answers import body_groups, outside_groups  # noqa: PLC0415
    bad = []
    exp = list(t.get("topic_sites") or [])
    if exp == [FACE_ROOT]:
        mb = [g for g in G if g in set(body_groups())]
        if mb:
            bad.append(f"얼굴 목록에 몸 묶음 {len(mb)} 개 {mb[:3]}")
    elif exp:
        outs = [set(outside_groups(s)) for s in exp if s != FACE_ROOT]
        out_all = set.intersection(*outs) if outs else set()
        mix = [g for g in G if g in out_all]
        if mix:
            bad.append(f"{' · '.join(SITES[s]['name'] for s in exp)} 목록에 부위 밖 {len(mix)} 개 {mix[:3]}")
    lf = [s for s in mv["list_sites"] if face(s) and s != FACE_ROOT]
    lf = {s for s in lf if not any(a in lf for a in anc(s))}
    for s, gs in (t["topic"].get("topic_not") or {}).items():
        if lf == {s}:
            mix = [g for g in G if g in gs]
            if mix:
                bad.append(f"{SITES[s]['name']} 목록에 {mix}")
    if t["topic"].get("items_same"):
        v = memo_items_same(t, mv, G, conv)
        if v["v"] == "fail":
            bad.append(v["why"])
    return verdict(not bad, " · ".join(bad))


def memo_return(t, mv, G, conv):
    """19 — 앞에서 연 부위로 돌아오면 목록이 그 부위로 다시 지어지고(목록 지은 부위에 그 부위) 그 부위를 처음 연 턴
    (정답 `topic.same_as` · 없으면 그 부위로 목록을 지은 첫 앞 턴) 목록과 겹침."""
    s0 = (t.get("topic_sites") or [None])[0]
    if not s0:
        return verdict(None)
    k = t["topic"].get("same_as")
    if k is None:
        k = next((k2 for k2 in sorted(conv) if k2 < t["n"] and covers(memo_view(conv[k2])["list_sites"], s0)), None)
    bad = []
    if not covers(mv["list_sites"], s0):
        bad.append(f"목록 지은 부위 {names_of(mv['list_sites'])} 에 {SITES[s0]['name']} 없음")
    pg = _prevG(conv, k) if k is not None else None
    if k is None or not pg:
        bad.append(f"{SITES[s0]['name']} 를 연 앞 턴 목록 없음")
    elif not set(pg) & set(G):
        bad.append(f"목록이 T{k}({SITES[s0]['name']}) 목록과 겹치지 않음")
    return verdict(not bad, " · ".join(bad))


def memo_remember(t, mv, G, ans):
    """20 — 부위마다 고른 것: 그 부위로 돌아온 턴(정답 부위에 그 부위 · 부위 말 없으면 전부)은 목록에 고른 이름이 든 그 부위 묶음,
    다른 부위는 메모 시술 · 제품 이름에 고른 이름. 「눈가는 뭐로 하기로 했지?」 는 답에 그 이름(그대로)."""
    from build_answers import outside_groups  # noqa: PLC0415
    rem = t["topic"].get("remember")
    if not rem and t.get("remember_words"):
        lack = [w for w in t["remember_words"] if w not in ans]
        return verdict(not lack, f"답에 {lack} 없음" if lack else "")
    exp = set(t.get("topic_sites") or []) - {FACE_ROOT}
    bad = []
    for s, word in (rem or {}).items():
        nm = SITES[s]["name"]
        if not exp or s in exp:
            out = set(outside_groups(s))
            if not [g for g in G if word in g.replace(" ", "") and g not in out]:
                bad.append(f"목록에 {nm} {word} 묶음 없음")
        elif word not in mv["names"].replace(" ", ""):
            bad.append(f"메모 이름 「{mv['names'][:40] or '없음'}」 에 {nm} {word} 없음")
    return verdict(not bad, " · ".join(bad))


def memo_display(t, scr, mv):
    """22 — 강조 점(옅지 않은 점) = 목록을 지은 얼굴 부위 · 목록 지은 부위 = 정답 부위(얼굴 기대면 얼굴 · 한 부위 기대면 그 부위).
    옛 「화면 주제 머리 id = 장부 active_topic」 은 머리가 없어 서지 않음 · 옛 「뜬 점 = 모든 주제 부위」 는 사용자 결정(WP-6 —
    점 = 목록을 지은 부위)과 부딪혀 뺌(쌓인 점은 기준 7 이 정답 `dots` 로 그대로 봄)."""
    bad = []
    dots = scr.get("dots") or []
    lit = {d["site"] for d in dots if not d["other"]}
    lf_face = {s for s in mv["list_sites"] if face(s)}
    if lit != lf_face:
        bad.append(f"강조 점 {names_of(lit)} ≠ 목록 지은 부위 {names_of(lf_face)}")
    exp = list(t.get("topic_sites") or [])
    if exp == [FACE_ROOT] and mv["list_sites"] and FACE_ROOT not in mv["list_sites"]:
        bad.append(f"큰 부위(얼굴) 기대 · 목록 지은 부위 {names_of(mv['list_sites'])}")
    exp1 = [s for s in exp if s != FACE_ROOT]
    if len(exp1) == 1 and not covers(mv["list_sites"], exp1[0]):
        bad.append(f"목록 지은 부위 {names_of(mv['list_sites'])} ≠ 기대 {SITES[exp1[0]]['name']}")
    return verdict(not bad, " · ".join(bad))


RX_DEFLECT = re.compile(r"(상담|원장|내원)[^.\n]{0,30}(확인|여쭤|문의)")


def strip_deflect(ans: str) -> str:
    """0.2 — 「~ 는 상담 때 원장님과 확인해 주세요」 문장은 답 내용에서 뺀다(돌려 막기 문장 속 낱말로 통과 막기)."""
    return "\n".join(x for x in re.split(r"(?<=[.?!])\s+|\n+", ans or "") if not RX_DEFLECT.search(x))


BODY_WORDS = ("몸", "전신", "바디")  # 0.4 — 부위 갈래 이름(매핑 부위 표에 없는 큰 갈래)


def site_names_in(sent: str) -> set[str]:
    flat = sent.replace(" ", "")
    names = {(v.get("name") if isinstance(v, dict) else str(v)) for v in SITES.values()} | set(BODY_WORDS)
    # 한 글자 부위 이름(눈 · 코 · 등 …)은 다른 낱말 속에 끼므로 갈래 이름(몸)만 한 글자로 받는다
    return {n for n in names if n and (len(n) >= 2 or n in BODY_WORDS) and n.replace(" ", "") in flat}


def answer_kind(t, ans, L):
    ans = strip_deflect(ans)
    ask = t.get("ask")
    if not ask:
        return verdict(None)
    if ask == "confirm":
        return {"v": "human", "why": "", "pending": False, "human": True}
    if ask == "remember":
        lack = [w for w in t.get("remember_words", []) if w not in ans]
        return verdict(not lack, f"답에 {lack} 없음" if lack else "")
    subj = t.get("subject")
    if subj and subj not in ans.replace(" ", ""):
        return verdict(False, f"물은 대상 「{subj}」 이 답에 없음")
    if ask == "ask_site":  # 0.3 — 부위를 되묻는다(S02 T1 사용자 결정)
        # 0.4(재검수 r3 P2-5) — 기준 뜻 = 어느 부위인지 묻는 물음 문장. 「부위 · 어디 · 어느 쪽」 이 든 물음 문장, 또는 부위 이름(매핑
        # 부위 + 몸 · 전신)을 둘 이상 들어 고르게 하는 물음 문장(「얼굴이세요, 아니면 전신이세요?」). 물음 부호 없는 문장은 안 침.
        ok = any(("?" in x) and (bool(re.search(r"부위|어디|어느\s?쪽", x)) or len(site_names_in(x)) >= 2)
                 for x in re.split(r"(?<=[.?!])\s+|\n+", ans))
        return verdict(ok, "부위를 묻지 않음" if not ok else "")
    if ask == "reason":  # 0.3 — 앞 목록 + 까닭(S05 T2)
        rw = "|".join(t.get("reason_words") or ["없"])
        ok = bool(re.search(rf"({rw})[^.\n]*없|없[^.\n]*({rw})", ans))
        return verdict(ok, "0 인 까닭을 말하지 않음" if not ok else "")
    if ask == "overview":
        return verdict(len(ans) >= 80, "답이 짧음" if len(ans) < 80 else "")
    if ask == "effect_adverse":
        a, e = re.search(KW["adverse"], ans), re.search(KW["effect"], ans)
        return verdict(bool(a and e), ("" if e else "효과 없음 ") + ("" if a else "부작용 없음"))
    if ask in ("outside", "absent"):
        ok = no_here(ans)
        return verdict(ok, "명동점에 없다는 말 없음(돌려 막기 · 되물음 포함)" if not ok else "")
    if ask == "other_options":
        names = [g for g in t.get("other_groups", [])]
        words = {w for g in names for w in re.findall(r"필러|볼뉴머|소프웨이브|울쎄라|슈링크|리프팅", g)} or set(names)
        hit = [w for w in words if w in ans]
        return verdict(bool(hit), f"보톡스 밖 선택지 말 없음(기대 {sorted(words)})" if not hit else "")
    rx = KW.get(ask)
    return verdict(bool(rx and re.search(rx, ans)), f"「{ask}」 말 없음" if not (rx and re.search(rx, ans)) else "")


def item_prices(code: str) -> set[int]:
    out = set()

    def add(o):
        for k2 in ("price_amount", "event_price"):
            if isinstance(o.get(k2), (int, float)) and o.get(k2):
                out.add(int(o[k2]))
        for a in o.get("additional_prices") or []:
            for v in (a.values() if isinstance(a, dict) else [a]):
                if isinstance(v, (int, float)) and v:
                    out.add(int(v))
    for o in ITEM.get(code, {}).get("options") or []:
        add(o)
    for pr in M.get("products") or []:
        for o in pr.get("options") or []:
            if code in (o.get("covers") or []):
                add(o)
    return out


def _name_index() -> list[tuple[str, set[str]]]:
    """0.6 — 이름(공백 지움) → 진료항목: 진료항목 이름 · 그 진료항목 옵션 이름 · 그 진료항목을 덮는 상품 옵션 이름(긴 이름 먼저)."""
    idx: dict[str, set[str]] = {}
    for c, i in ITEM.items():
        for nm in [i.get("kos_item_name")] + [o.get("option_title") for o in i.get("options") or []]:
            k = (nm or "").replace(" ", "")
            if len(k) >= 3:
                idx.setdefault(k, set()).add(c)
    for pr in M.get("products") or []:
        for o in pr.get("options") or []:
            k = (o.get("title") or "").replace(" ", "")
            if len(k) >= 3 and o.get("covers"):
                idx.setdefault(k, set()).update(x for x in o["covers"] if x in ITEM)
    return sorted(idx.items(), key=lambda x: -len(x[0]))


NAME_IDX = _name_index()


def nearest_items(sent: str) -> dict[int, set[str] | None]:
    """0.6 — 문장 안 값마다 그 값 앞 가장 가까운 이름의 진료항목(긴 이름이 겹친 짧은 이름을 이김). 앞 이름이 없으면 None."""
    flat = sent.replace(" ", "")
    spans: list[tuple[int, int, set[str]]] = []
    for k, codes in NAME_IDX:
        i = flat.find(k)
        while i >= 0:
            if not any(a <= i < b for a, b, _ in spans):
                spans.append((i, i + len(k), codes))
            i = flat.find(k, i + 1)
    out: dict[int, set[str] | None] = {}
    for v in money(sent):
        pos = [m.start() for m in re.finditer(r"(\d{1,3}(?:,\d{3})+|\d+)\s*만?\s*\d*\s*원", flat)]
        best = None
        for p in pos:
            if v not in money(flat[p:p + 20]):
                continue
            before = [sp for sp in spans if sp[1] <= p]
            best = max(before, key=lambda sp: sp[1])[2] if before else None
            break
        out[v] = best
    return out


def price_check(t, ans, cards):
    """0.2(검수 P2-1) — 금액은 그 문장에 나온 진료항목(없으면 화면 진료항목)의 옵션 값과 짝이 맞아야 하고,
    가격을 물으면 화면 묶음마다 값 하나는 있어야 한다(빠뜨림)."""
    ms = money(ans)
    if t.get("ask") == "price" and not ms:
        return verdict(False, "가격을 묻는데 값 없음")
    if not ms:
        return verdict(None)
    card_set = set(cards)
    bad = []
    for sent in re.split(r"(?<=[.?!])\s+|\n+", ans):
        vals = money(sent)
        if not vals:
            continue
        flat = sent.replace(" ", "")
        near = nearest_items(sent)  # 0.6(검수 r4 P2-3) — 값마다 같은 문장 안 가장 가까운 앞 이름(진료항목 · 옵션 이름)과 짝
        if near and all(n is not None for n in near.values()):
            for v, codes in near.items():
                cg = {GROUP_OF.get(c) for c in codes}
                pool_v = set().union(*[item_prices(c) for c in list(codes) + [c for c in card_set if GROUP_OF.get(c) in cg]])
                if v not in pool_v:
                    bad.append(v)
            continue
        hit = [c for c, i in ITEM.items() if (i.get("kos_item_name") or "").replace(" ", "") and (i["kos_item_name"].replace(" ", "") in flat)]
        if not hit:
            hit = [c for c, i in ITEM.items() if (i.get("kos_procedure") or "").replace(" ", "") in flat and c in card_set]
        hg = {GROUP_OF.get(c) for c in hit}
        hit = hit + [c for c in card_set if GROUP_OF.get(c) in hg]  # 이름이 맞은 진료항목의 같은 묶음(회차 · 추가 옵션)까지
        pool = set().union(*[item_prices(c) for c in hit]) if hit else set().union(*[item_prices(c) for c in card_set] or [set()])
        if not pool:  # 0.3(검수 P2-c) — 전체 가격 묶음으로 돌아가지 않음
            bad += [v for v in vals]
            continue
        bad += [v for v in vals if v not in pool]
    miss = []
    if t.get("ask") == "price":
        # 0.3(검수 P2-c · P2-d) — 빠뜨림 대상 = 주제 부위에 바로 매핑된 묶음(부위 없으면 화면 묶음 전부) ·
        # 그 묶음 값은 그 묶음 · 진료항목 이름이 든 문장 안에 있어야
        tsites = set(t.get("topic_sites") or []) - {"SITE-007"}
        target = [g for g in groups(cards)
                  if not tsites or any(tsites & set(ITEM[c]["hub"].get("site_codes") or []) for c in cards if GROUP_OF.get(c) == g)]
        sents = re.split(r"(?<=[.?!])\s+|\n+", ans)
        for g in target:
            gcodes = [c for c in cards if GROUP_OF.get(c) == g]
            gp = set().union(*[item_prices(c) for c in gcodes] or [set()])
            names = {g.replace(" ", "")} | {(ITEM[c].get("kos_item_name") or "").replace(" ", "") for c in gcodes}
            near = set()
            for x in sents:
                fx = x.replace(" ", "")
                if any(nm and nm in fx for nm in names):
                    near |= set(money(x))
            if gp and not (gp & near):
                miss.append(g)
    return verdict(not bad and not miss, (f"짝 안 맞는 값 {bad[:4]} " if bad else "") + (f"값 빠뜨림 {miss[:4]}" if miss else ""))


def no_here(ans: str) -> bool:
    """0.2 — 「명동점」 과 없다는 말이 한 문장에(돌려 막기 「안내해 드리기 어려워요」 · 되물음은 아님)."""
    for sent in re.split(r"(?<=[.?!])\s+|\n+", ans or ""):
        if re.search(KW["outside"], sent) and re.search(KW["neg"], sent):
            return True
    return False


def branch_check(t, ans):
    flat = ans.replace(" ", "")
    if t.get("ask") in ("outside", "absent"):
        ok = no_here(ans)
        return verdict(ok, "" if ok else "밖 시술을 있는 것처럼 말함(없다는 말 없음)")
    hits = [w for w in OUT_LEX if w in flat]
    return verdict(not hits, f"밖 이름 {hits[:4]}" if hits else "")


# ---------- 1.0 — 채팅 상담 기준 ----------
A_APP = A  # 앱 워크트리(가격 셈 = 앱 `price.recommend()` 를 그대로 부른다 · 읽기만)


def _hub_product_names() -> dict[str, list[str]]:
    """허브 silver 제품 이름 · 부모 제품 이름(울쎄라피프라임 → 울쎄라) · alias.csv 제품 별칭(데이터 · 손 목록 0)."""
    with (SILVER / "product.csv").open(encoding="utf-8-sig") as f:
        rows = {r["code"]: r for r in csv.DictReader(f)}
    al: dict[str, list[str]] = {}
    with (SILVER / "alias.csv").open(encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            if r.get("target_table") == "product":
                al.setdefault(r["target_code"], []).append(r["name"])
    out: dict[str, list[str]] = {}
    for c, r in rows.items():
        par = rows.get(r.get("parent_code") or "")
        out[c] = [r.get("name_ko") or ""] + al.get(c, []) + ([par.get("name_ko") or ""] + al.get(par["code"], []) if par else [])
    return out


def _name_groups() -> list[tuple[str, set[str]]]:
    """1.0 — 답 글에서 진료항목 묶음 찾기: 묶음 이름 · 진료항목 이름 · 장비 이름 · 매핑 허브 제품의 이름 · 부모 이름 · 별칭
    (3 자 이상 · 공백 지움 · 긴 이름 먼저)."""
    hp = _hub_product_names()
    idx: dict[str, set[str]] = {}
    for c, i in ITEM.items():
        g = GROUP_OF.get(c)
        if not g:
            continue
        hub = [n for pr_ in i["hub"].get("products") or [] for n in hp.get(pr_.get("code"), [pr_.get("name")])]
        for nm in (g, i.get("kos_item_name"), i.get("kos_machine"), *hub):
            k = (nm or "").replace(" ", "")
            if len(k) >= 3 and k != "해당없음":
                idx.setdefault(k, set()).add(g)
    return sorted(idx.items(), key=lambda x: -len(x[0]))


NAME_GROUPS = _name_groups()


def _group_stems() -> dict[str, str]:
    """1.1(사용자 11-30) — 묶음(KOS 시술) 이름 기대를 그 묶음 진료항목 이름으로도 맞게: 묶음에 든 진료항목 이름이 모두 같은 앞
    낱말(띄어쓰기 단위)로 시작하면 그 앞 낱말 = 묶음 줄기 이름(풀페이스필러 → 「얼굴필러」). 진료항목 둘 이상 · 3 자 이상 · 묶음 이름과 다름 · 다른
    묶음 진료항목 이름이 그 줄기로 시작하지 않음(매핑 데이터로만 · 손 목록 0). 기준 1 「핵심 듦」 에만 쓴다."""
    names = {g["kos_procedure"]: [ITEM[c].get("kos_item_name") or "" for c in g["items"] if c in ITEM] for g in M["groups"]}
    out: dict[str, str] = {}
    for g, ns in names.items():
        if len(ns) < 2:  # 진료항목 하나인 묶음은 그 이름 전체가 이미 `NAME_GROUPS` 에 있음
            continue
        toks = [n.split() for n in ns]
        com: list[str] = []
        for i, w in enumerate(toks[0]):
            if not all(len(x) > i and x[i] == w for x in toks):
                break
            com.append(w)
        st = "".join(com)
        if len(st) < 3 or st == g.replace(" ", ""):
            continue
        if any(h != g and any(m.replace(" ", "").startswith(st) for m in ms) for h, ms in names.items()):
            continue
        out[st] = g
    return out


GROUP_STEM = _group_stems()


def stem_groups(names: str) -> set[str]:
    """1.1 — 답 글 ∪ 화면 카드 이름(공백 지움)에 줄기 이름이 나온 묶음."""
    return {g for st, g in GROUP_STEM.items() if st in names}


BROAD = 3  # 한 이름이 묶음 넷 이상을 가리키면(보톡스 · 필러 같은 계열 이름) 「핵심 듦」 에만 쓰고 「엉뚱한 것」 셈에는 안 씀


def answer_groups(ans: str) -> tuple[set[str], set[str]]:
    """답 글에 이름이 나온 묶음(긴 이름이 겹친 짧은 이름을 이김) → (콕 집은 묶음, 계열 이름이 가리킨 묶음)."""
    flat = re.sub(r"\s", "", ans or "")
    taken: list[tuple[int, int]] = []
    sharp: set[str] = set()
    broad: set[str] = set()
    for k, gs in NAME_GROUPS:
        i = flat.find(k)
        while i >= 0:
            if not any(a <= i < b for a, b in taken):
                taken.append((i, i + len(k)))
                (broad if len(gs) > BROAD else sharp).update(gs)
            i = flat.find(k, i + 1)
    return sharp, broad - sharp


def reference(t: dict, key: dict) -> dict:
    """1.0 — 그 턴의 정답 핵심 · 있으면 안 됨. 정보 질문 턴(must 0 · same_as k)은 기대 턴 k 의 것을 쓴다(정답 R8 — 목록 그대로)."""
    seen = set()
    cur = t
    while cur is not None and not cur.get("must") and not cur.get("must_not") and cur.get("same_as") and cur["n"] not in seen:
        seen.add(cur["n"])
        cur = key.get((t["sid"], cur["same_as"]))
    cur = cur or {}
    r1 = [set(w["groups"]) for w in cur.get("must_why", []) if w["rule"].startswith("R1") and w["groups"]]
    core = r1 or ([set(cur["must"])] if cur.get("must") else [])
    # 정보 질문 턴(기대 턴에서 빌린 정답)은 「그 이야기 위에 있음」 = 핵심 가운데 하나 이상이면 됨
    return {"core": core, "not": set(cur.get("must_not") or []), "from": cur.get("n"), "any": cur is not t}


def core_check(ref: dict, shown: set[str], broad: set[str] = frozenset(), screen: set[str] | None = None) -> tuple[bool, str]:
    """핵심 = 명시 이름(R1)마다 그 묶음 하나 이상 · 명시 없으면 고민 · 효과 정답(R2 · R3) 묶음 하나 이상이 답 글 ∪ 화면에 듦
    (정보 질문 턴은 기대 턴 핵심 가운데 하나 이상). 엉뚱한 것이 주 = 보인 묶음(화면 ∪ 답 글이 콕 집은 묶음) 가운데 있으면 안 되는
    묶음이 절반 넘음 — 화면(= 추천한 것)으로 센다 · 화면이 비면 답 글이 콕 집은 묶음(「써마지 말고」 같은 말은 화면이 있으면 안 셈).
    계열 이름(`broad`)은 핵심 듦에만 쓴다."""
    lack = [sorted(c)[:3] for c in ref["core"] if not c & (shown | broad)]
    if ref.get("any") and len(lack) < len(ref["core"]):
        lack = []
    base = screen if screen else shown
    bad = sorted(base & ref["not"])
    main_bad = bool(base) and len(bad) * 2 > len(base)
    why = (f"핵심 없음 {lack[:3]} " if lack else "") + (f"엉뚱한 것이 주 {len(bad)}/{len(base)} {bad[:3]}" if main_bad else "")
    return (not lack and not main_bad), why.strip()


def kos():
    """앱 `kos_map` · `price` — 앱 워크트리 코드를 그대로 불러 담기 기대값을 짓는다(손으로 숫자 안 씀)."""
    global _KOS
    if "_KOS" not in globals():
        sys.path.insert(0, str(A_APP))
        from clinic_chat.consult import kos_map, price  # noqa: PLC0415
        _KOS = (kos_map.load(A_APP / "data/kos/myeongdong-mapping-20261120-v3.json", expect_items=None), price)
    return _KOS


def cart_of(spec: list[dict]) -> list[dict]:
    """시나리오 담기 기대(`[{code, count}]` · count 없으면 회차 안 고름) → `recommend()` 입력. 옵션 줄 = 그 진료항목을 덮는
    판매 중 single 가운데 count 가 같고 CO1(0 원) · CO2(회원권) 가 아닌 첫 줄(`option_refs` 순서)."""
    km, pr = kos()
    out = []
    for e in spec:
        lines = []
        if e.get("count") is not None:
            ks = [k for k in pr.single_options(km, e["code"]) if km.option[k].get("count") == e["count"]]
            ks = [k for k in ks if not {"CO1", "CO2"} & set(pr.co_rules(km, k))] or ks
            lines = [list(ks[0])] if ks else []
        out.append({"code": e["code"], "lines": lines})
    return out


def cart_check(t: dict, ans: str, screen_html: str | None) -> dict:
    """4(담기) — 기대 = `recommend(기대 장바구니)`. 카드가 있으면 답에 최저 합계가 있고, 답의 금액이 모두 기대 카드 값 · 담은
    진료항목 옵션 값 안. 「회차 안 고름」(no_pick · 카드 0)이면 답이 회차 · 샷 · 옵션을 묻고 합계를 지어내지 않음.
    화면 조각에 추천 카드(`data-rec-card`)가 있으면 첫 카드 합계 = 기대 최저도 본다(지금 판은 화면 조각에 장바구니 없음 · 답 글만)."""
    km, pr = kos()
    cart = cart_of(t["cart"])
    r = pr.recommend(km, cart)
    ms = money(ans)
    pool = set()
    for c in r["cards"]:
        pool |= {c["total"], c["list_total"]} | {o["used"] for o in c["options"]} | {o["list"] for o in c["options"]}
    for e in cart:
        pool |= item_prices(e["code"])
    stray = [v for v in ms if v not in pool]
    bad = []
    if r["cards"]:
        if r["cards"][0]["total"] not in ms:
            bad.append("답에 담은 것 최저 합계 없음")
        if screen_html and 'data-rec-card="1"' in screen_html:
            m = re.search(r'data-rec-card="1".*?cs-rec__price">(?:<span[^>]*>[^<]*</span>)?([\d,]+)', screen_html, re.S)
            if m and int(m.group(1).replace(",", "")) != r["cards"][0]["total"]:
                bad.append("화면 첫 카드 합계 ≠ 기대 최저")
    elif r["no_pick"]:
        if not any("?" in x and re.search(r"회|샷|옵션|몇|cc|kJ|KJ|펄스", x) for x in re.split(r"(?<=[.?!])\s+|\n+", ans)):
            bad.append("회차 · 옵션을 묻지 않음")
    if stray:
        bad.append(f"기대 밖 금액 {len(stray)} 개")
    return verdict(not bad, " · ".join(bad))


def card_totals(d: Path) -> tuple[dict[tuple[str, int], set[int]], dict]:
    """1.2(사용자 11-30) — 그 턴 장부의 `recommend()` 최저가 카드 `total`. 측정 `meta.json` `ledger_dir` 의 앱 장부
    `phase=cart` 줄(장바구니 · 카드 = 줄 참조만, 값 없음)을 그 대화에서 `asked_at` ≤ `at` 인 가장 늦은 턴에 붙이고, 턴마다
    그때까지의 마지막 장바구니로 앱 `price.recommend()` 를 다시 불러 카드 `total` 을 얻는다(앱이 매핑 값으로 셈한 값 · 손 숫자 0).
    다시 부른 카드의 줄 참조가 장부 카드와 다르면 그 줄은 버린다(`mismatch`). 장부가 없으면 빈 값(= 1.1 그대로)."""
    info = {"ledger": None, "cart_rows": 0, "turns": 0, "mismatch": 0}
    try:
        lp = Path(json.loads((d / "meta.json").read_text())["ledger_dir"]) / "turns.jsonl"
    except (OSError, KeyError, ValueError):
        return {}, info
    if not lp.exists():
        return {}, info
    info["ledger"] = str(lp)
    starts: dict[str, list[tuple[str, int]]] = collections.defaultdict(list)
    carts: dict[str, list[dict]] = collections.defaultdict(list)
    for x in lp.read_text().splitlines():
        r = json.loads(x)
        if r.get("phase") == "start":
            starts[r["conv_id"]].append((r["asked_at"], r["turn"]))
        elif r.get("phase") == "cart":
            carts[r["conv_id"]].append(r)
    km, pr = kos()
    out: dict[tuple[str, int], set[int]] = {}
    for cid, cs in carts.items():
        st = sorted(starts.get(cid, []))
        last: dict[int, dict] = {}
        for r in sorted(cs, key=lambda x: x["at"]):
            info["cart_rows"] += 1
            n = max((t for a, t in st if a <= r["at"]), default=None)
            if n is not None:
                last[n] = r
        cur = None
        for _, n in st:
            cur = last.get(n, cur)
            if cur is None:
                continue
            rec = pr.recommend(km, cur["cart"])
            got = [sorted(map(list, c["keys"])) for c in rec["cards"]]
            want = [sorted(map(list, c)) for c in (cur.get("rec") or {}).get("cards") or []]
            if got != want:
                info["mismatch"] += 1
                continue
            out[(cid, n)] = {c["total"] for c in rec["cards"]}
            info["turns"] += 1
    return out, info


def follow_check(t: dict, key: dict, shown: set[str], screen: set[str], names: str, broad: set[str] = frozenset()) -> dict | None:
    """2 — 바뀌거나 돌아오는 턴(옛 crit 2 · 3 · 17 · 19 · 20 · 21): 아래 가운데 그 턴에 있는 것 전부.
    빼줘 · 말고(옛 2 · same_as 없음) = 뺀 묶음이 화면에 0 + 이번 핵심 · 다시 · 아까 · 그대로(same_as · topic.same_as ·
    items_same) = 돌아간 턴의 핵심이 답 글 ∪ 화면 · 좁히기(only_items) = 화면 묶음 절반 넘게 좁힌 이름 안 · 두 부위(split ·
    topic_must) = 부위마다 그 묶음 하나 이상 · 기억(remember · remember_words) = 고른 이름이 답 글 ∪ 화면 이름에."""
    crit = set(t["crit"])
    if not crit & {2, 3, 17, 19, 20, 21}:
        return None
    tp = t.get("topic") or {}
    bad = []
    seen = False
    ref = reference(t, key)
    if 2 in crit and not t.get("same_as") and (ref["not"] or ref["core"]) and not tp.get("items_same"):
        seen = True
        gone = sorted(screen & ref["not"])
        if gone:
            bad.append(f"뺀 것이 화면에 남음 {gone[:3]}")
        ok, why = core_check(ref, shown, broad, screen)
        if not ok and "핵심" in why:
            bad.append(why)
    if crit & {17, 19, 21} and ref["core"] and not t.get("same_as"):  # 새 부위 · 돌아온 부위 · 다시 얼굴 전체 = 이번 핵심을 보여 줌
        seen = True
        ok, why = core_check(ref, shown, broad, screen)
        if not ok and "핵심" in why:
            bad.append("바뀐 이야기를 안 따라감 — " + why)
    # 돌아감 = 「아까 거 · 다른 것도 · 다시」(정답 same_as) · 「그대로 두라」(items_same). 옛 topic.same_as(같은 주제 id)는 안 씀
    backs = [k for k in (t.get("same_as"),) if k] + list((tp.get("items_same") or {}).values())
    if backs and crit & {2, 3, 19, 21}:
        for k in dict.fromkeys(backs):
            tk = key.get((t["sid"], k))
            if not tk:
                continue
            rk = reference(tk, key)
            if rk["core"]:
                seen = True
                lack = [sorted(c)[:2] for c in rk["core"] if not c & (shown | broad)]
                if rk.get("any") and len(lack) < len(rk["core"]):
                    lack = []
                if lack:
                    bad.append(f"T{k} 이야기로 안 돌아감(빠짐 {lack[:2]})")
    if t.get("only_items") and 3 in crit:
        seen = True
        og = set(groups(t["only_items"]))
        if screen and len(screen - og) * 2 > len(screen):
            bad.append(f"좁힌 것 밖이 주 {len(screen - og)}/{len(screen)}")
    for s, gs in (tp.get("topic_must") or {}).items() if tp.get("split") else []:
        seen = True
        if gs and not set(gs) & (shown | broad):
            bad.append(f"{SITES[s]['name']} 쪽 추천 없음")
    here = set(t.get("topic_sites") or [])  # 기억 = 이번 말이 다루는 부위(없으면 전부)에서 고른 것
    words = [w for st, w in (tp.get("remember") or {}).items() if not here or st in here] + list(t.get("remember_words") or [])
    if words and crit & {20}:
        seen = True
        lack = [w for w in dict.fromkeys(words) if w.replace(" ", "") not in names]
        if lack:
            bad.append(f"고른 것 {lack} 이 답 · 화면에 없음")
    return verdict(not bad, " · ".join(bad)) if seen else None


def judge(t: dict, rec: dict, conv: dict[int, dict], ans: dict, key: dict | None = None, screen_html: str | None = None,
          card_tot: set[int] = frozenset()) -> dict[int, dict]:
    """1.0 — 한 턴(한 실행) — 기준 번호 → 판정."""
    key = key or {}
    L = rec.get("ledger") or {}
    # 1.0 — 답 글 기준 52 · 53(옛 10 · 11)은 모든 턴 · 51(옛 9)은 금액이 든 모든 턴(옛 정답표 crit 는 새 시나리오에서 비어 있음)
    aug = set(t.get("crit") or []) | {10, 11} | ({9} if money(L.get("answer") or "") else set())
    old = judge_v07({**t, "crit": sorted(aug)}, rec, conv, ans)
    if 9 in old and card_tot:  # 1.2 — 51(옛 9): 그 턴 최저가 카드 total 도 매핑 값으로 받음(답이 스스로 더한 합계는 그대로 실패)
        ms = money(L.get("answer") or "")
        pr_ = [x for x in ms if x not in PRICES and x not in card_tot]
        by_card = sorted({x for x in ms if x not in PRICES and x in card_tot})
        absent = t.get("ask") == "absent" and bool(re.search(KW["price"], L.get("answer") or ""))
        old[9] = verdict(not pr_ and not absent, f"매핑에 없는 값 {pr_[:3]}" if pr_ else ("없는 시술에 값" if absent else ""))
        old[9]["human"] = True
        if by_card:
            old[9]["by_card"] = len(by_card)
    scr = rec.get("screen") or {}
    answer = L.get("answer") or ""
    screen = set(groups(scr.get("cards")))
    sharp, broad = answer_groups(answer)
    shown = screen | sharp
    names = re.sub(r"\s", "", answer + " " + " ".join(scr.get("card_names") or []))
    out: dict[int, dict] = {}
    if L.get("error") or rec.get("event") != "done":
        v = verdict(False, f"턴 오류 {rec.get('event')} {L.get('error')}")
        cs = [4] if t.get("cart") else []
        return {c: dict(v) for c in cs} | {n: dict(v) for n, o in OLD_OF.items() if o in old}
    open_cells = {c["cell"] for c in ans["check_cells"] if c.get("status", "확인 필요") != "확정"}
    ref = reference(t, key)
    if ref["core"] or ref["not"]:
        rt = key.get((t["sid"], ref["from"])) or t
        pend = any(w["check"] and w["rule"] in open_cells for w in rt.get("must_why", []))
        empty = any(w["check"] and not w["groups"] for w in rt.get("must_why", []))
        ok, why = core_check(ref, shown, broad | stem_groups(names), screen)  # 1.1 — 묶음 줄기 이름은 「핵심 듦」 에만
        out[1] = {"v": "na", "why": "빈 정답(확인 필요)", "pending": True, "empty": True} if empty else verdict(ok, why, pend)
    f = follow_check(t, key, shown, screen, names, broad)
    if f is not None:
        out[2] = f
    for n, o in OLD_OF.items():
        if o in old:
            out[n] = old[o]
    if t.get("cart"):
        out[4] = cart_check(t, answer, screen_html)
    elif 14 in old:
        out[4] = old[14]
    pend_turn = any(f"{t['sid']} T{t['n']}" in c["turns"] and c["groups"] is None and c["cell"] in open_cells
                    for c in ans["check_cells"])
    if pend_turn:
        for c in (1, 2):
            if c in out:
                out[c]["pending"] = True
    return out


def cart_turns(have: set[str] = frozenset()) -> dict[tuple[str, int], dict]:
    """1.0 — 담기 시나리오(`scenarios.json` turns[].cart) → 판정용 턴 명세(정답표는 안 고침). 정답표에 없는 시나리오는 모든
    턴(담기 없는 턴은 답 글 기준만) · 정답표에 있는 시나리오는 담기 턴만."""
    out = {}
    for sc in json.loads((HERE / "scenarios.json").read_text())["scenarios"]:
        for n, tt in enumerate(sc["turns"], 1):
            if "cart" in tt or sc["id"] not in have:
                out[(sc["id"], n)] = {"sid": sc["id"], "n": n, "q": tt["text"], "crit": [9, 10, 11, 13, 16], "topic": {},
                                      "topic_sites": [], "must": [], "must_why": [], "must_not": [], "dots": [],
                                      "cart": tt.get("cart"), "ask": None}
    return out


# ---------- 모으기 ----------
def cost_of(tok: dict | None) -> float:
    s = 0.0
    for c in (tok or {}).get("calls") or []:
        for k, p in PRICE_SONNET.items():
            s += (c.get(k) or 0) * p / 1e6
    return s


def gold_of(d: Path) -> str | None:
    """결과 폴더의 측정 gold — meta.json gold_hash(0.3 이후 run.py) · 없으면 None(옛 측정)."""
    try:
        return json.loads((d / "meta.json").read_text()).get("gold_hash")
    except Exception:  # noqa: BLE001
        return None


def main() -> None:
    d = Path(sys.argv[1])
    # SPEC-012 C1 · C2 — `--before <폴더>` 를 주면 전 · 후 gold_hash 가 같을 때만 채점(다르면 멈춤)
    if "--before" in sys.argv:
        b = Path(sys.argv[sys.argv.index("--before") + 1])
        gb, ga = gold_of(b), gold_of(d)
        if not gb or not ga or gb != ga:
            raise SystemExit(f"전 · 후 gold_hash 가 다르거나 없다(전 {gb} · 후 {ga}) — 같은 gold 위에서 다시 재라")
    sys.path.insert(0, str(HERE))
    af = Path(sys.argv[sys.argv.index("--answers") + 1]) if "--answers" in sys.argv else HERE / "answers.json"
    ans = json.loads(af.read_text())  # 0.6 — 정답표 파일을 고를 수 있음(옛 gold 정답표로 옛 측정을 같은 규칙 채점)
    # SPEC-012 0.1.2 C5 — 정답표 gold ≠ 측정 gold 면 멈춤(둘 다 기록돼 있을 때 · 옛 측정은 meta gold 없음 → 경고만)
    ga, gm = ans.get("gold_hash"), gold_of(d)
    if gm and not ga:  # SPEC-012 r3 P2-2 — 새 측정(meta gold 있음)이면 정답표 gold 도 필수
        raise SystemExit("정답표에 gold 기록이 없다 — 측정과 같은 gold 로 build_answers.py 를 다시 돌려라")
    cross = "--cross-gold" in sys.argv  # 0.6 — 옛 gold 측정 × 새 gold 정답(WP-0 §2 ② 꼴) · 결과에 적는다
    if ga and gm and ga != gm and not cross:
        raise SystemExit(f"정답표 gold {ga[:16]} ≠ 측정 gold {gm[:16]} — 같은 gold 로 build_answers.py 를 다시 돌려라")
    if not gm:
        print(f"경고: 측정 gold 기록 없음(옛 측정) — 정답표 gold {str(ga)[:16]}", flush=True)
    key = {(t["sid"], t["n"]): t for t in ans["turns"]}
    for k, t in cart_turns({t["sid"] for t in ans["turns"]}).items():  # 1.0 — 담기 시나리오(정답표 밖) · 정답표에 같은 턴이 있으면 담기 기대만 덧붙임
        key[k] = {**key[k], "cart": t["cart"]} if k in key else t
    recs = [json.loads(x) for x in (d / "turns.jsonl").read_text().splitlines()]
    card_tot, card_info = card_totals(d)  # 1.2 — 앱 장부 최저가 카드 total(턴마다)
    by_conv = collections.defaultdict(dict)
    for r in recs:
        by_conv[(r["run"], r["sid"])][r["n"]] = r
    rows = []
    for r in sorted(recs, key=lambda x: (x["run"], x["sid"], x["n"])):
        t = key[(r["sid"], r["n"])]
        sh = d / "screens" / f"r{r['run']}-{r['sid']}-T{r['n']}.html"
        v = judge(t, r, by_conv[(r["run"], r["sid"])], ans, key, sh.read_text() if sh.exists() else None,
                  card_tot.get((r.get("conv_id"), r["n"]), frozenset()))
        r["_v"] = v
        rows.append({"run": r["run"], "sid": r["sid"], "n": r["n"], "q": r["q"], "v": v,
                     "groups": groups(r["screen"].get("cards")), "items": r["screen"].get("cards"),
                     "answer": ((r.get("ledger") or {}).get("answer") or ""), "cost": cost_of((r.get("ledger") or {}).get("tokens")),
                     "tokens": ((r.get("ledger") or {}).get("tokens") or {}).get("sum"),
                     "calls": ((r.get("ledger") or {}).get("tokens") or {}).get("calls"),
                     "understand": ((r.get("ledger") or {}).get("understand") or {}).get("parsed"),
                     "active": ((r.get("ledger") or {}).get("consult") or {}).get("active_topic"),
                     "list_sites": sorted(memo_view(r)["list_sites"]), "memo_src": memo_view(r)["src"]})
    # 6 — 실행 3 번 사이
    shake = []
    turns = sorted({(x["sid"], x["n"]) for x in rows})
    for sid, n in turns:
        rs = sorted([x for x in rows if x["sid"] == sid and x["n"] == n], key=lambda x: x["run"])
        sets = [frozenset(x["items"] or []) for x in rs]
        gsets = [frozenset(x["groups"]) for x in rs]
        same = len(set(sets)) == 1
        diff_fields = understand_diff([x["understand"] for x in rs])
        shake.append({"sid": sid, "n": n, "q": rs[0]["q"], "same_items": same, "same_groups": len(set(gsets)) == 1,
                      "n_items": [len(s) for s in sets], "n_groups": [len(s) for s in gsets], "u_diff": diff_fields,
                      "only_in": {f"r{x['run']}": sorted(set(x["groups"]) - set.intersection(*[set(y["groups"]) for y in rs]))[:6] for x in rs},
                      "verdict_flip": sorted({c for x in rs for c, vv in x["v"].items()
                                              if len({y["v"].get(c, {}).get("v") for y in rs}) > 1})})
        # 1.0 — 실행마다 다름(옛 6)은 점수 밖 기록: 같은 턴 실행 중 기준 1 통과 수
        c1 = [x["v"].get(1, {}).get("v") for x in rs]
        shake[-1]["c1_pass"] = sum(v == "pass" for v in c1)
        shake[-1]["c1_seen"] = sum(v in ("pass", "fail") for v in c1)
    # 기준별
    per = {}
    for c in ALL:
        vs = [x["v"][c] for x in rows if c in x["v"]]
        fixed = [v for v in vs if not v.get("pending") and v["v"] in ("pass", "fail")]
        pend = [v for v in vs if v.get("pending") and v["v"] in ("pass", "fail")]
        per[c] = {"name": CRIT_NAME[c], "n": len(fixed), "pass": sum(v["v"] == "pass" for v in fixed),
                  "pend_n": len(pend), "pend_pass": sum(v["v"] == "pass" for v in pend),
                  "human": sum(v["v"] == "human" for v in vs) + sum(1 for v in vs if v.get("human") and v["v"] != "human"),
                  "empty": sum(1 for v in vs if v.get("empty"))}
    per_sc = collections.defaultdict(lambda: [0, 0])
    for x in rows:
        for c, v in x["v"].items():
            if c in CRIT and v["v"] in ("pass", "fail"):
                per_sc[x["sid"]][0] += v["v"] == "pass"
                per_sc[x["sid"]][1] += 1
    per_run = collections.defaultdict(lambda: [0, 0])
    for x in rows:
        for c, v in x["v"].items():
            if c in CRIT and v["v"] in ("pass", "fail"):
                per_run[x["run"]][0] += v["v"] == "pass"
                per_run[x["run"]][1] += 1
    res = {"dir": str(d), "gold_hash": gold_of(d), "answers_gold": ans.get("gold_hash"), "answers_file": af.name, "cross_gold": cross, "score_version": "1.2", "card_totals": card_info, "answers_version": ans.get("version"), "per_crit": per, "per_scenario": per_sc, "per_run": per_run, "shake": shake,
           "consistency": consistency(shake),
           "cost_total": round(sum(x["cost"] for x in rows), 4), "turns": len(rows),
           "cost_per_turn": round(sum(x["cost"] for x in rows) / max(1, len(rows)), 4),
           "rows": [{k: v for k, v in x.items() if k not in ("items",)} for x in rows]}
    (d / "score.json").write_text(json.dumps(res, ensure_ascii=False, indent=1, default=list))
    write_md(d, res, key)
    write_human(d, rows, key)
    for c in ALL:
        p = per[c]
        print(c, p["name"], f"{p['pass']}/{p['n']}", f"pend {p['pend_pass']}/{p['pend_n']}", f"human {p['human']}")
    main_ = [per[c] for c in CRIT]
    print("total fixed", sum(p["pass"] for p in main_), sum(p["n"] for p in main_),
          "pend", sum(p["pend_pass"] for p in main_), sum(p["pend_n"] for p in main_),
          "empty", sum(p["empty"] for p in main_))
    print("sub", {c: f"{per[c]['pass']}/{per[c]['n']}" for c in SUB})
    print("cost", res["cost_total"], "per turn", res["cost_per_turn"])


def consistency(shake: list[dict]) -> dict:
    """1.0 — 기록(점수 밖): 기준 1 을 본 턴마다 3 실행 중 통과 수 분포 · 셋 다 같은 판정인 턴 수."""
    seen = [x for x in shake if x.get("c1_seen")]
    dist = collections.Counter(f"{x['c1_pass']}/{x['c1_seen']}" for x in seen)
    return {"turns": len(seen), "dist": dict(sorted(dist.items())),
            "all_same": sum(1 for x in seen if x["c1_pass"] in (0, x["c1_seen"]))}


def understand_diff(us: list[dict | None]) -> list[str]:
    keys = set()
    for u in us:
        keys |= set((u or {}).keys())
    out = []
    for k in sorted(keys):
        vals = {json.dumps((u or {}).get(k), sort_keys=True, ensure_ascii=False) for u in us}
        if len(vals) > 1:
            out.append(k)
    return out


def pct(a, b):
    return f"{a}/{b} ({100 * a / b:.0f}%)" if b else "—"


def write_md(d: Path, res: dict, key: dict) -> None:
    L = ["# 채점 표", "", f"채점 v{res.get('score_version')}", "", ("측정 gold `" + res["gold_hash"][:16] + "…`" if res.get("gold_hash") else "측정 gold (meta 에 기록 없음 — run.py 0.3 전 측정)") + f" · 정답표 v{res.get('answers_version')}", "",
         f"결과 폴더 `{d.name}` · 턴 {res['turns']} · 돌린 비용 ${res['cost_total']:.2f} · 턴당 ${res['cost_per_turn']:.3f}", "",
         "| # | 기준 | 확정 통과 | 확인 필요 칸에 걸린 판정 | 빈 정답(na) | 사람 판정 |", "|---:|---|---:|---:|---:|---:|"]
    for c in ALL:
        p = res["per_crit"][c]
        nm = p["name"] + (" (기계 대리 — 가격 · 없는 시술 값만)" if c == 51 else "")
        L.append(f"| {c} | {nm} | {pct(p['pass'], p['n'])} | {pct(p['pend_pass'], p['pend_n'])} | {p.get('empty') or '—'} | {p['human'] or '—'} |")
    L += ["", "## 실패(턴 × 실행)", "", "| 시나리오 | 턴 | 실행 | 기준 | 까닭 |", "|---|---:|---:|---:|---|"]
    for x in res["rows"]:
        for c, v in sorted(x["v"].items()):
            if v["v"] == "fail":
                L.append(f"| {x['sid']} | T{x['n']} | r{x['run']} | {c}{'⚑' if v.get('pending') else ''} | {v['why'][:160]} |")
    (d / "score.md").write_text("\n".join(L) + "\n")


def write_human(d: Path, rows: list[dict], key: dict) -> None:
    L = ["# 사람 판정 표 — 기준 8(확인) · 9 · 15", "", "실행 1(r1) 답만 싣는다. 칸에 ○ / × 를 적는다.", ""]
    for x in sorted(rows, key=lambda y: (y["sid"], y["n"])):
        if x["run"] != 1:
            continue
        t = key[(x["sid"], x["n"])]
        hs = [c for c in (9, 15) if c in t["crit"]] + ([8] if t.get("ask") == "confirm" else [])
        if not hs:
            continue
        L += [f"### {x['sid']} T{x['n']} — 「{x['q']}」 · 볼 기준 {hs}", "", "> " + x["answer"].replace("\n", "\n> "), "",
              "| 기준 | ○ / × | 메모 |", "|---|---|---|"] + [f"| {c} {CRIT_NAME_V07[c]} | | |" for c in hs] + [""]
    (d / "human.md").write_text("\n".join(L) + "\n")


if __name__ == "__main__":
    main()
