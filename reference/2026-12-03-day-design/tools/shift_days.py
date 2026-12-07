"""모든 시각 · 날짜 칸을 같은 일수만큼 민다 — 시술 현황판이 「오늘」만 그리므로, 판 상태가 가장 많은
최근 하루(사진이 있는 날 중 시술 대기·진행·완료 방문과 호출이 가장 많은 날)를 오늘로 옮겨 판 화면을 뜬다. 시각(시:분)과 칸 사이 관계는 그대로.
생년월일 · 여권 만료일은 밀지 않는다. capture 의 자연 날짜 단계가 끝난 뒤 한 번 실행한다.

    .venv/bin/python <이 폴더>/shift_days.py --work <serve 의 work>   → 민 일수를 출력
"""

import argparse
import asyncio
import json
from pathlib import Path

import asyncpg

S = "day_dev"
SKIP = {("customer", "birth_date"), ("customer", "passport_expiry_date"),
        ("reservation_request_version", "birth_date")}


async def main(work: Path) -> None:
    env = json.loads((work / "environment.json").read_text())
    db = await asyncpg.connect(env["DATABASE_URL"].replace("+asyncpg", ""))
    # 사진이 있는 최근 30일 중 판 상태가 가장 많은 날(시술 대기 · 진행 ×2 + 시술 완료 + 호출)
    days = await db.fetchval(f"""
        WITH d AS (SELECT id, flow_step, (reserved_start_at at time zone 'Asia/Seoul')::date AS d
                   FROM {S}.visit WHERE deleted_at IS NULL AND reservation_status <> 'canceled'
                     AND reserved_start_at > now() - interval '30 days' AND reserved_start_at < now())
        SELECT (now() at time zone 'Asia/Seoul')::date - d.d FROM d
        LEFT JOIN {S}.doctor_call dc ON dc.visit_id = d.id
        LEFT JOIN {S}.visit_photo ph ON ph.visit_id = d.id
        GROUP BY d.d HAVING count(ph.id) > 0
        ORDER BY 2 * count(DISTINCT d.id) FILTER (WHERE d.flow_step IN ('procedure_waiting', 'procedure'))
                 + count(DISTINCT d.id) FILTER (WHERE d.flow_step = 'procedure_done')
                 + count(DISTINCT dc.id) DESC LIMIT 1""")
    cols = await db.fetch(
        "SELECT table_name, column_name, data_type FROM information_schema.columns "
        "WHERE table_schema = $1 AND data_type IN ('timestamp with time zone', 'date', "
        "'timestamp without time zone') AND table_name NOT IN ('alembic_version')", S)
    async with db.transaction():
        await db.execute("SET session_replication_role = replica")
        by_table: dict[str, list[str]] = {}
        for c in cols:
            if (c["table_name"], c["column_name"]) not in SKIP:
                by_table.setdefault(c["table_name"], []).append(c["column_name"])
        for table, names in by_table.items():
            sets = ", ".join(f'"{n}" = "{n}" + interval \'{days} days\'' for n in names)
            await db.execute(f'UPDATE {S}."{table}" SET {sets}')
    await db.close()
    print(json.dumps({"shift_days": days}))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--work", required=True, type=Path)
    asyncio.run(main(ap.parse_args().work))
