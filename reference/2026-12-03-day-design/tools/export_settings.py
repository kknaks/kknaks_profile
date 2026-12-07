"""설정 시안용 표본 — 병원 · 공간 · 예약 그룹 · 분류 · 동의서 설정 테이블을 dev DB 에서 SELECT 만으로 떠서
가짜로 바꾼 뒤 data/<phase>/<table>.json 으로 쓴다.

    ssh -f -N day-db
    PGSERVICE=day-dev python3 <이 폴더>/export_settings.py --out <산출물>/data/natural

- 접속은 psql(libpq 서비스 · ~/.pgpass) + `default_transaction_read_only=on`. 비밀값을 읽거나 쓰지 않는다.
- 범위 = data/<phase>/hospital.json 의 병원(들).
- 업무 사전 값(구역 · 방 · 그룹 · 분류 · 유입 · 동의서 종류 이름, 시간 · 정원 · 요일 · 정책)은 그대로.
  외부 id(KOS id) · 테넌트 · 병원 코드 · 사업자번호 · 자유 텍스트 · 파일 이름은 가짜, 파일 키 · 해시는 내보내지 않는다.
- `crm_connection.config` 는 SELECT 하지 않는다 — 평문 칸 `tenant_id` · `room_assign_etc_task_id` 만 골라 가짜로.
- 이미 있는 표(hospital · zone · room · reservation_group)는 기존 행 값을 그대로 두고
  빠진 칸 · 빠진 행만 보탠다.
"""

import argparse
import json
import os
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import fake  # noqa: E402

S = "day_dev"
KOS_ID = re.compile(r"\b[0-9a-f]{24}\b")
TAG = re.compile(r"^\[[^\]]+\]")
FAKE_TAG = "[샘플의원_본점]"

# 표 → 병원 범위 WHERE(:h = 병원 id 목록)
GROUP = f"(SELECT id FROM {S}.reservation_group WHERE hospital_id = ANY(:h))"
RULE = f"(SELECT id FROM {S}.reservation_rule WHERE hospital_id = ANY(:h))"
TABLES: dict[str, str] = {
    "hospital": "id = ANY(:h)",
    "hospital_operation_timetable": "hospital_id = ANY(:h)",
    "hospital_day_off": "hospital_id = ANY(:h)",
    "crm_connection": "hospital_id = ANY(:h)",
    "zone": "hospital_id = ANY(:h)",
    "room": "hospital_id = ANY(:h)",
    "reservation_group": "hospital_id = ANY(:h)",
    "reservation_group_capacity": f"group_id IN {GROUP}",
    "reservation_group_timetable": f"group_id IN {GROUP}",
    "reservation_group_day_off": f"reservation_group_id IN {GROUP}",
    "reservation_rule": "hospital_id = ANY(:h)",
    "reservation_rule_component": f"reservation_rule_id IN {RULE}",
    "reservation_rule_event": f"reservation_rule_id IN {RULE}",
    "customer_type": "hospital_id = ANY(:h)",
    "customer_category": "hospital_id = ANY(:h)",
    "funnel_category": "hospital_id = ANY(:h)",
    "funnel": "hospital_id = ANY(:h)",
    "agreement_category": "hospital_id = ANY(:h)",
    "agreement_template": "hospital_id = ANY(:h)",
    "external_ref": "hospital_id = ANY(:h) AND entity_type = ANY(ARRAY['hospital','zone','room','reservation_group',"
                    "'reservation_rule','customer_type','customer_category','funnel_category','funnel',"
                    "'agreement_category','agreement_template'])",
}
ORDER = {
    "hospital_operation_timetable": "hospital_id, weekday",
    "reservation_group_capacity": "group_id, zone_id",
    "reservation_group_timetable": "group_id, weekday",
    "crm_connection": "hospital_id",
    "reservation_rule_component": "reservation_rule_id, sort_order",
    "reservation_rule_event": "reservation_rule_id, occurred_at",
    "external_ref": "entity_type, entity_id",
}
# 고르는 칸 — 없으면 전부(*). 비밀 · 파일 칸은 처음부터 SELECT 하지 않는다.
SELECT = {
    "crm_connection": "hospital_id, vendor, is_demo, connected_at, "
                      "config->>'tenant_id' AS tenant_id, config->>'room_assign_etc_task_id' AS room_assign_etc_task_id, "
                      "tenant_info, updated_at, deleted_at",
    "agreement_template": "id, hospital_id, category_id, title, file_name, bytes, content_type, sort_order, "
                          "created_at, updated_at, deleted_at",
}
EXISTING = {"hospital", "zone", "room", "reservation_group"}


def fetch(table: str, hospitals: list[str]) -> list[dict]:
    arr = "ARRAY[" + ",".join(f"'{h}'::uuid" for h in hospitals) + "]"
    where = TABLES[table].replace(":h", arr)
    order = ORDER.get(table, "1")
    sql = (f"SELECT coalesce(json_agg(t), '[]') FROM (SELECT {SELECT.get(table, '*')} FROM {S}.{table} "
           f"WHERE {where} ORDER BY {order}) t")
    env = {**os.environ, "PGOPTIONS": "-c default_transaction_read_only=on"}
    out = subprocess.run(["psql", "-XAtq", "-v", "ON_ERROR_STOP=1", "-c", sql], env=env, check=True,
                         capture_output=True, text=True).stdout
    return json.loads(out)


def kos_ids(text: str | None) -> str | None:
    return KOS_ID.sub(lambda m: fake.hexid(m.group(0)), text) if text else text


def file_name(original: str) -> str:
    stem, dot, ext = original.rpartition(".")
    if not dot:
        stem, ext = original, ""
    if TAG.match(stem):
        stem = TAG.sub(FAKE_TAG, stem)
    else:  # 태그 없는 파일 이름(화면 캡처 등) — 자리표시 이름 + 원래 끝 숫자 자리(가짜 숫자)
        tail = re.search(r"_\d+$", stem)
        stem = "샘플 동의서 이미지" + (fake.digits(tail.group(0)) if tail else "")
    return stem + (dot + ext if dot else "")


def scrub(table: str, row: dict) -> dict:
    r = dict(row)
    if table == "hospital":
        if r.get("registered_name"):
            r["registered_name"] = "샘플의원"
        r["phone_number"] = fake.phone(r.get("phone_number"))
        r["address"] = fake.address(r.get("address"))
        r["address_detail"] = fake.address_detail(r.get("address_detail"))
        r["address_translations"] = None if r.get("address_translations") is None else {
            k: fake.address(k) for k in r["address_translations"]}
        r["zip_code"] = fake.digits(r.get("zip_code"))
        r["website_url"] = "https://example.com" if r.get("website_url") else None
        r["tax_bill_email"] = "billing@example.com" if r.get("tax_bill_email") else None
        r["company_name"] = "샘플메디컬" if r.get("company_name") else r.get("company_name")
        r["translations"] = None if r.get("translations") is None else {k: "샘플의원" for k in r["translations"]}
        for c in ("company_registration_number", "nursing_institution_number", "qualified_invoice_issuer_number"):
            r[c] = fake.digits(r.get(c))
        r["representative_name"] = fake.person_name(r.get("representative_name"))
        for c in ("logo_image_url", "representative_stamp_image_url", "business_license_image_url",
                  "hospital_map_image_url"):
            r[c] = "../assets/placeholder-photo.png" if r.get(c) else None
    elif table == "crm_connection":
        r["tenant_id"] = fake.hexid(r["tenant_id"]) if r.get("tenant_id") else None
        r["room_assign_etc_task_id"] = kos_ids(r.get("room_assign_etc_task_id"))
        info = r.get("tenant_info")
        if isinstance(info, dict):
            r["tenant_info"] = {k: (fake.digits(v) if k == "hospitalCode" and isinstance(v, str)
                                    else fake.hexid(v) if isinstance(v, str) and KOS_ID.fullmatch(v) else v)
                                for k, v in info.items()}
    elif table == "reservation_group":
        r["memo"] = "예약 그룹 메모 샘플"[: len(r["memo"])] if r.get("memo") else r.get("memo")
    elif table == "reservation_rule_event":
        r["payload"] = kos_ids(r.get("payload"))
    elif table == "agreement_template":
        r["title"] = TAG.sub(FAKE_TAG, r["title"])
        r["file_name"] = file_name(r["file_name"])
    elif table == "external_ref":
        r["external_id"] = fake.hexid(r["external_id"])
        r["external_number"] = fake.digits(r.get("external_number"))
    return r


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True, type=Path, help="data/<phase> 폴더")
    args = ap.parse_args()
    if not os.environ.get("PGSERVICE"):
        sys.exit("set PGSERVICE (예: day-dev)")
    hospitals = [h["id"] for h in json.loads((args.out / "hospital.json").read_text())]
    counts_path = args.out / "_counts.json"
    counts = json.loads(counts_path.read_text()) if counts_path.exists() else {}
    report = {}
    for table in TABLES:
        rows = [scrub(table, r) for r in fetch(table, hospitals)]
        path = args.out / f"{table}.json"
        if table in EXISTING and path.exists():
            old = json.loads(path.read_text())
            by_id = {r["id"]: r for r in rows}
            added_cols = 0
            for o in old:  # 기존 행 값은 그대로 — 빠진 칸만 보탠다
                for k, v in by_id.get(o["id"], {}).items():
                    if k not in o:
                        o[k] = v
                        added_cols += 1
            have = {o["id"] for o in old}
            new_rows = [r for r in rows if r["id"] not in have]
            rows = old + new_rows
            report[table] = {"rows": len(rows), "added_rows": len(new_rows), "added_cells": added_cols}
        else:
            report[table] = {"rows": len(rows)}
        path.write_text(json.dumps(rows, ensure_ascii=False, indent=1) + "\n")
        counts[table] = len(rows)
    counts_path.write_text(json.dumps(counts, ensure_ascii=False, indent=1) + "\n")
    print(json.dumps(report, ensure_ascii=False))


if __name__ == "__main__":
    main()
