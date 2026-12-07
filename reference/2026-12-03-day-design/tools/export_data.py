"""가짜 fixture 내보내기 — 뜬 화면(raw/*.html)에 나온 id 의 행과 그 자식 행을 표별 JSON 으로.

    .venv/bin/python <이 폴더>/export_data.py --work <serve 의 work> --raw <work>/raw --phase natural --out <산출물>/data

값은 이미 anonymize.py 로 가짜다. 암호문 · 해시 · 토큰 칸은 내보내지 않는다.
phase 마다 data/<phase>/ — shifted 는 날짜를 민 뒤의 값(판 화면과 같은 날짜).
"""

import argparse
import asyncio
import json
import re
import sys
from datetime import date, datetime
from decimal import Decimal
from pathlib import Path
from uuid import UUID

import asyncpg

sys.path.insert(0, str(Path(__file__).resolve().parent))
from states import STATES  # noqa: E402

S = "day_dev"
UUID_RE = re.compile(r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}")
# 표 → 그 표를 이 id 집합과 잇는 칸들
TABLES = {
    "hospital": ["id"], "room": ["id"], "zone": ["id"], "job_role": ["id"], "staff": ["id"],
    "reservation_group": ["id"],
    "customer": ["id"], "customer_memo": ["customer_id"], "questionnaire_history": ["customer_id"],
    "visit": ["id", "customer_id"], "visit_task": ["visit_id"], "visit_task_staff": ["visit_task_id"],
    "visit_task_chart_log": ["visit_task_id"], "visit_anesthesia": ["visit_id"], "visit_etc_work": ["visit_id"],
    "visit_photo": ["visit_id"], "visit_requested_procedure": ["visit_id"], "visit_occupied_resource": ["visit_id"],
    "doctor_call": ["visit_id"], "consultation": ["visit_id"], "companion_member": ["visit_id"],
    "purchase": ["customer_id", "visit_id"], "purchase_item": ["purchase_id"],
    "purchase_transaction": ["purchase_id"], "ticket": ["customer_id"], "prepaid_card_customer": ["customer_id"],
    "reservation_request": ["id"], "reservation_request_version": ["reservation_request_id"],
    "reservation_request_comment": ["reservation_request_id"], "partner_payment_request": ["visit_id"],
    "display_request": ["visit_id"], "notice": ["hospital_id"], "agency": ["hospital_id"],
}
DROP = re.compile(r"registration_number|passport_number|password_hash|push_token|token_hash|csrf|submission|"
                  r"^record$|access_token|qr_|file_key|sha256|request_digest|request_key")


def jsonable(v: object) -> object:
    if isinstance(v, (UUID, Decimal)):
        return str(v)
    if isinstance(v, (datetime, date)):
        return v.isoformat()
    if isinstance(v, str) and v.startswith("{") and v.endswith("}"):
        try:
            return json.loads(v)
        except ValueError:
            return v
    return v


async def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--work", required=True, type=Path)
    ap.add_argument("--raw", required=True, type=Path)
    ap.add_argument("--phase", default="natural")
    ap.add_argument("--out", required=True, type=Path)
    args = ap.parse_args()
    ids: set[str] = set()
    for s in STATES:
        if s.get("phase", "natural") == args.phase and (args.raw / f"{s['id']}.html").exists():
            ids |= set(UUID_RE.findall((args.raw / f"{s['id']}.html").read_text()))
    env = json.loads((args.work / "environment.json").read_text())
    db = await asyncpg.connect(env["DATABASE_URL"].replace("+asyncpg", ""))
    have: dict[str, set[str]] = {}
    for r in await db.fetch("SELECT table_name, column_name FROM information_schema.columns WHERE table_schema = $1", S):
        have.setdefault(r["table_name"], set()).add(r["column_name"])
    links = {}
    for table, cols in TABLES.items():
        ok = [c for c in cols if c in have.get(table, set())]
        if not ok:  # 칸 이름이 다르면 흔한 연결 칸으로
            ok = [c for c in ("visit_task_id", "task_id", "visit_id", "customer_id", "purchase_id")
                  if c in have.get(table, set())][:1]
        if ok:
            links[table] = ok
    out = args.out / args.phase
    out.mkdir(parents=True, exist_ok=True)
    counts = {}
    id_list = list(ids)
    for _ in range(2):  # 자식의 자식(visit_task → staff 등)까지 한 번 더
        for table, cols in links.items():
            cond = " OR ".join(f"{c}::text = ANY($1::text[])" for c in cols)
            rows = await db.fetch(f"SELECT * FROM {S}.{table} WHERE {cond}", id_list)
            for r in rows:
                for k, v in r.items():
                    if isinstance(v, UUID):
                        ids.add(str(v))
            id_list = list(ids)
    for table, cols in links.items():
        cond = " OR ".join(f"{c}::text = ANY($1::text[])" for c in cols)
        rows = await db.fetch(f"SELECT * FROM {S}.{table} WHERE {cond} ORDER BY 1", id_list)
        data = [{k: jsonable(v) for k, v in r.items() if not DROP.search(k)} for r in rows]
        (out / f"{table}.json").write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n")
        counts[table] = len(data)
    await db.close()
    (out / "_counts.json").write_text(json.dumps(counts, ensure_ascii=False, indent=1) + "\n")
    print(json.dumps({"phase": args.phase, "tables": len(counts), "rows": sum(counts.values())}))


if __name__ == "__main__":
    asyncio.run(main())
