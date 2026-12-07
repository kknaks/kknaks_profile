"""누출 검사용 실값 목록 — dev 덤프(임시 폴더)에서 사람 · 자유 입력 값을 모아 임시 폴더에 쓴다.

    python3 <이 폴더>/leak_values.py --dump <임시>/dev.sql --code <코드 워크트리> --out <임시>/leak-values.json

목록 자체가 실값이다 — 산출물 폴더에 두지 말고 check.py 를 돌린 뒤 지운다.
빼는 값(건수만 남긴다): ⓪ 양식 줄(라벨 + O/x 만) ① 저장소 코드 · 템플릿에 그대로 있는 글(견본 이름 · 안내 문구 · 자리표시)
② 업무 사전 칸(시술 · 상품 · 방 · 유입 · 직무 · 파트너 코드 등) 글 안에 들어 있는 값 — 둘 다 화면에 원래 보이는 글이다.
③ 글자가 없는 구분선 줄.
"""

import argparse
import json
import re
from pathlib import Path

COLUMNS = {
    "customer": ["name", "name_pronunciation", "passport_surname", "passport_given_names", "phone_number",
                 "additional_phone_number", "email", "address", "address_detail", "sns_account_id",
                 "referrer_name", "unregistered_name", "customer_notes", "legacy_notes", "birth_date", "chart_number"],
    "staff": ["name", "real_name", "email", "license_number"],
    "account": ["name", "email"],
    "agency": ["name", "login_id"],
    "hospital": ["registered_name", "phone_number", "address", "representative_name", "company_registration_number"],
    "reservation_request_version": ["name", "phonetic_name", "phone_number", "email", "sns_account_id",
                                    "desired_procedures", "memo", "cancel_reason", "birth_date"],
    "reservation_request_comment": ["author_name", "body"],
    "customer_memo": ["body"],
    "visit": ["reservation_notes", "procedure_order_note", "consultation_info_note", "discharge_reason"],
    "visit_task": ["procedure_note", "assignee_note", "doctor_note"],
    "visit_task_chart_log": ["body"],
    "consultation": ["consultation_note"],
    "chat_message": ["body"],
    "notice": ["content"],
    "notification": ["body"],
    "external_ref": ["external_id"],
    "agreement_template": ["file_name"],
}
# JSON 칸 — 글 · 긴 숫자 값을 모두 모은다(연결 설정 비밀값 · 테넌트 · 병원 코드)
JSON_COLUMNS = {"crm_connection": ["config", "tenant_info"]}
# 업무 사전 글 안에 섞인 병원 표시(동의서 제목 앞 「[…]」 꼬리표) — 사전 제외를 하지 않는다
TAG_COLUMNS = {"agreement_template": ["title", "file_name"], "agreement_category": ["title"]}
NO_DICTIONARY = {"external_id", "crm_json", "agreement_tag", "file_name"}
FREE = {"customer_notes", "legacy_notes", "desired_procedures", "memo", "cancel_reason", "body",
        "reservation_notes", "procedure_order_note", "consultation_info_note", "discharge_reason",
        "procedure_note", "assignee_note", "doctor_note", "consultation_note", "content"}


DICTIONARY = {
    "product": ["title"], "product_option": ["title"], "product_category": ["name"], "treatment": ["name"],
    "treatment_item": ["title"], "room": ["title"], "zone": ["title"], "funnel": ["name"],
    "funnel_category": ["name"], "job_role": ["name"], "customer_category": ["name"], "customer_type": ["name"],
    "etc_task_type": ["title"], "etcetera_product": ["title"], "medicine": ["name"], "machine": ["name"],
    "reservation_group": ["title"], "agreement_template": ["title"], "agreement_category": ["title"],
    "prepaid_card": ["title"], "prepaid_card_product": ["title"], "ticket_bundle": ["title", "product_title"],
    "ticket_set": ["title"], "purchase_item": ["title", "product_title"], "visit_task": ["title", "option_title",
    "product_title", "treatment_name"], "visit_requested_procedure": ["product_title", "option_title"],
    "agency": ["client_code"], "reservation_request": ["client"], "reservation_request_comment": ["client"],
    "hospital": ["name"], "brand": ["name"], "notification": ["title"],
}
CODE_DIRS = ["backend/day/templates", "backend/day/static", "backend/day/routers", "backend/day/presentation",
             "backend/day/policies", "backend/day/services", "backend/day/menu.py", "backend/day/emr"]


NUMERIC = {"chart_number", "birth_date", "phone_number", "additional_phone_number", "license_number", "external_id"}


def copy_rows(text: str, table: str) -> list[dict[str, str]]:
    m = re.search(rf"^COPY day_dev\.{table} \(([^)]*)\) FROM stdin;\n(.*?)^\\\.$", text, re.M | re.S)
    if not m:
        return []
    names = [c.strip().strip('"') for c in m.group(1).split(",")]
    return [dict(zip(names, line.split("\t"))) for line in m.group(2).splitlines()]


def unescape(v: str) -> str:
    return v.replace("\\n", "\n").replace("\\t", "\t").replace("\\r", "\r").replace("\\\\", "\\")


def _flatten(x: object, out: set[str]) -> None:
    if isinstance(x, dict):
        for v in x.values():
            _flatten(v, out)
    elif isinstance(x, list):
        for v in x:
            _flatten(v, out)
    elif isinstance(x, (str, int)) and not isinstance(x, bool) and len(str(x)) >= 6 \
            and (re.search(r"\d", str(x)) or len(str(x)) >= 12):  # 「shared」 같은 설정 낱말은 뺀다
        out.add(str(x))


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dump", required=True, type=Path)
    ap.add_argument("--code", required=True, type=Path)
    ap.add_argument("--out", required=True, type=Path)
    args = ap.parse_args()
    text = args.dump.read_text()
    found: dict[str, set[str]] = {}
    for table, cols in COLUMNS.items():
        m = re.search(rf"^COPY day_dev\.{table} \(([^)]*)\) FROM stdin;\n(.*?)^\\\.$", text, re.M | re.S)
        if not m:
            continue
        names = [c.strip().strip('"') for c in m.group(1).split(",")]
        for line in m.group(2).splitlines():
            row = dict(zip(names, line.split("\t")))
            for c in cols:
                v = row.get(c)
                if not v or v == "\\N":
                    continue
                v = unescape(v)
                kind = "free" if c in FREE else c
                if c in FREE:
                    for part in re.split(r"[\n]", v):
                        part = part.strip()
                        if len(part) >= 10:
                            found.setdefault(kind, set()).add(part)
                else:
                    found.setdefault(kind, set()).add(v.strip())
    for table, cols in JSON_COLUMNS.items():
        for row in copy_rows(text, table):
            for c in cols:
                v = row.get(c)
                if v and v != "\\N":
                    _flatten(json.loads(unescape(v)), found.setdefault("crm_json", set()))
    for table, cols in TAG_COLUMNS.items():
        for row in copy_rows(text, table):
            for c in cols:
                m = re.match(r"\[[^\]]+\]", unescape(row.get(c) or ""))
                if m:
                    found.setdefault("agreement_tag", set()).add(m.group(0))
    dictionary = "\n".join(unescape(r.get(c) or "") for t, cols in DICTIONARY.items()
                            for r in copy_rows(text, t) for c in cols)
    code = ""
    for d in CODE_DIRS:
        p = args.code / d
        for f in ([p] if p.is_file() else sorted(p.rglob("*"))):
            if f.is_file() and f.suffix in (".py", ".html", ".js", ".css", ".txt", ".json"):
                code += f.read_text(errors="ignore")
    excluded = {"code": 0, "dictionary": 0, "separator": 0, "template": 0}
    out: dict[str, list[str]] = {}
    for kind, vals in found.items():
        keep = []
        for v in sorted(vals):
            body = re.sub(r"^\s*\d+[.)]\s*", "", v)
            if kind == "free" and not re.search(r"[^\W\d_]", v):
                excluded["separator"] += 1
            elif kind == "free" and len(re.findall(r"[^\W\d_]", re.sub(
                    r"\[[^\]]*\]|^[^:]{1,12}:|\b[OoXx]\b", "", v))) <= 2:
                excluded["template"] += 1  # 양식 줄(「OUT TIME : x」 · 「[임플란트 여부] O」)
            elif kind != "agreement_tag" and re.fullmatch(r"\[[^\]]{1,20}\]", v):
                excluded["template"] += 1  # 대괄호 꼬리표만(「[ccc 시험]」 같은 시험 표시) — 가짜 글도 양식으로 남긴다
            elif kind in NUMERIC:  # 숫자 칸은 check.py 가 그 자리 모양으로만 찾는다
                keep.append(v)
            elif v in code:
                excluded["code"] += 1
            elif kind not in NO_DICTIONARY and (v in dictionary or body in dictionary):
                excluded["dictionary"] += 1
            else:
                keep.append(v)
        out[kind] = keep
    out["_excluded"] = [json.dumps(excluded)]
    args.out.write_text(json.dumps(out, ensure_ascii=False))
    args.out.chmod(0o600)
    print(json.dumps({"kept": {k: len(v) for k, v in out.items() if k != "_excluded"}, "excluded": excluded},
                     ensure_ascii=False))


if __name__ == "__main__":
    main()
