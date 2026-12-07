"""캡처 대상 id — 가짜로 바꾼 격리 DB 에서 고른다(값이 아니라 id 만)."""

import json
from pathlib import Path

import asyncpg

S = "day_dev"
KST = "Asia/Seoul"


async def load_targets(work: Path, phase: str) -> dict[str, str]:
    env = json.loads((work / "environment.json").read_text())
    db = await asyncpg.connect(env["DATABASE_URL"].replace("+asyncpg", ""))
    t: dict[str, str] = {}

    async def one(key: str, sql: str) -> None:
        row = await db.fetchrow(sql)
        if row is not None:
            for k, v in row.items():
                t[f"{key}_{k}" if k != "id" else key] = str(v)

    await one("hospital", f"SELECT hospital_id AS id FROM {S}.crm_connection LIMIT 1")
    t["event_id"] = "00000000-0000-4000-8000-000000000001"
    today = f"(now() at time zone '{KST}')::date"
    day = f"(v.reserved_start_at at time zone '{KST}')::date"
    base = f"FROM {S}.visit v JOIN {S}.customer c ON c.id = v.customer_id WHERE v.deleted_at IS NULL"
    for step in ("reserved", "reception", "consultation_waiting", "consultation", "procedure_waiting",
                 "procedure", "procedure_done", "completed"):
        await one(f"v_{step}", f"""SELECT v.id, v.customer_id AS customer, {day} AS date {base}
            AND v.flow_step = '{step}' AND v.reservation_status <> 'canceled'
            ORDER BY abs({day} - {today}), (SELECT count(*) FROM {S}.visit_task t WHERE t.visit_id = v.id) DESC
            LIMIT 1""")
    await one("v_canceled", f"SELECT v.id, {day} AS date {base} AND v.reservation_status = 'canceled' "
                            f"ORDER BY abs({day} - {today}) LIMIT 1")
    await one("v_future", f"""SELECT v.id, {day} AS date {base} AND v.flow_step = 'reserved'
            AND v.reservation_status = 'reserved' AND {day} > {today} ORDER BY {day} LIMIT 1""")
    await one("v_foreign", f"""SELECT v.id, {day} AS date {base} AND c.nationality <> 'KR'
            AND v.reservation_status <> 'canceled' AND v.flow_step NOT IN ('reserved', 'completed')
            ORDER BY abs({day} - {today}) LIMIT 1""")
    await one("v_open_foreign", f"""SELECT v.id {base} AND {day} = {today} AND c.nationality <> 'KR'
            AND v.reservation_status <> 'canceled' AND v.flow_step IN ('reserved', 'reception')
            AND NOT EXISTS (SELECT 1 FROM {S}.identity_check i WHERE i.customer_id = c.id)
            AND NOT EXISTS (SELECT 1 FROM {S}.questionnaire_history q WHERE q.customer_id = c.id)
            ORDER BY v.reserved_start_at LIMIT 1""")
    await one("v_payreq", f"""SELECT v.id, {day} AS date {base}
            AND EXISTS (SELECT 1 FROM {S}.partner_payment_request p WHERE p.visit_id = v.id)
            ORDER BY abs({day} - {today}) LIMIT 1""")
    await one("busy", f"""SELECT {day} AS date, count(*) AS n {base} AND {day} <= {today} AND {day} >= {today} - 14
            GROUP BY 1 ORDER BY 2 DESC LIMIT 1""")
    await one("cust", f"""SELECT c.id FROM {S}.customer c
            ORDER BY (SELECT count(*) FROM {S}.customer_memo m WHERE m.customer_id = c.id) DESC,
                     (SELECT count(*) FROM {S}.purchase p WHERE p.customer_id = c.id) DESC,
                     (SELECT count(*) FROM {S}.visit v WHERE v.customer_id = c.id) DESC LIMIT 1""")
    await one("cust_pay", f"""SELECT c.id FROM {S}.customer c
            ORDER BY (SELECT count(*) FROM {S}.purchase_transaction p JOIN {S}.purchase pu ON pu.id = p.purchase_id
                      WHERE pu.customer_id = c.id) DESC LIMIT 1""")
    await one("cust_name", f"""SELECT left(c.name, 1) AS q FROM {S}.customer c
            WHERE c.name ~ '^[가-힣]' GROUP BY 1 ORDER BY count(*) DESC LIMIT 1""")
    for status in ("requested", "confirmed", "canceled", "closed"):
        await one(f"rq_{status}", f"""SELECT r.id FROM {S}.reservation_request r WHERE r.status = '{status}'
            ORDER BY (SELECT count(*) FROM {S}.reservation_request_comment m WHERE m.reservation_request_id = r.id) DESC,
                     r.created_at DESC LIMIT 1""")
    if phase == "shifted":
        await one("v_photo", f"""SELECT v.id {base} AND {day} = {today}
            AND EXISTS (SELECT 1 FROM {S}.visit_photo p WHERE p.visit_id = v.id)
            AND v.flow_step IN ('procedure_waiting', 'procedure', 'procedure_done')
            ORDER BY (SELECT count(*) FROM {S}.visit_photo p WHERE p.visit_id = v.id) DESC LIMIT 1""")
        await one("v_board", f"""SELECT v.id {base} AND {day} = {today}
            AND v.flow_step IN ('procedure_waiting', 'procedure')
            ORDER BY (SELECT count(*) FROM {S}.visit_task t WHERE t.visit_id = v.id) DESC LIMIT 1""")
    await db.close()
    return t
