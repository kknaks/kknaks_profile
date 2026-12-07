"""격리 DB(DB_SCHEMA) 안의 dev 표본을 가짜로 바꾼다 — 사람을 가리키거나 자유 입력인 값 전부.

업무 사전 값(시술명 · 상품명 · 금액 · 시각 · 상태 · 지점명 · 방 · 직무)은 그대로 둔다.
암호화 칸은 이 실행의 ENCRYPTION_KEY 로 가짜 평문을 새로 암호화한다(원래 암호문은 버린다).
사진 · 펜차트 · 첨부 파일은 회색 자리표시 이미지로 저장소(DAY_CHAT_STORAGE_DIR)에 만든다.

serve.py 가 부른다. 독립 실행 시 env: DATABASE_URL · DB_SCHEMA · ENCRYPTION_KEY · DAY_CHAT_STORAGE_DIR.
"""

import argparse
import asyncio
import hashlib
import json
import os
import re
import sys
from collections import Counter
from pathlib import Path
from typing import Any

import asyncpg

sys.path.insert(0, str(Path(__file__).resolve().parent))
import fake  # noqa: E402

from common.crypto import encrypt_value  # noqa: E402

SCHEMA = os.environ["DB_SCHEMA"]
NAME_COLUMNS = {
    "customer": ["name", "unregistered_name", "referrer_name"],
    "staff": ["name", "real_name"],
    "account": ["name"],
    "reservation_request_version": ["name"],
    "reservation_request_comment": ["author_name"],
}
FREE_TEXT = {
    "visit": ["reservation_notes", "procedure_order_note", "consultation_info_note", "discharge_reason",
              "funnel_detail"],
    "visit_task": ["procedure_note", "assignee_note", "doctor_note"],
    "visit_task_chart_log": ["body"],
    "visit_etc_work": ["memo"],
    "consultation": ["consultation_note"],
    "customer_memo": ["body"],
    "customer": ["customer_notes", "legacy_notes", "funnel_detail", "legacy_funnel_detail"],
    "chat_message": ["body"],
    "notice": ["content"],
    "prepaid_card_ledger": ["memo"],
    "reservation_group": ["memo"],
    "reservation_request_comment": ["body"],
    "reservation_request_version": ["desired_procedures", "memo", "cancel_reason"],
    "notification": ["body"],
    "external_outbox": ["last_error"],
}
FILE_TABLES = {
    "visit_photo": "content_type",
    "id_photo": None,
    "chat_attachment": None,
    "signed_agreement": "content_type",
    "agreement_template": "content_type",
}
PII_KEY = re.compile(r"name|phone|memo|note|text|body|content|email|birth|passport|address|comment|"
                     r"reason|registration|sns|account|author|actor|zip|title", re.I)


PLACEHOLDER_PDF = (b"%PDF-1.4\n1 0 obj<</Type/Catalog/Pages 2 0 R>>endobj 2 0 obj<</Type/Pages/Kids[3 0 R]"
                   b"/Count 1>>endobj 3 0 obj<</Type/Page/Parent 2 0 R/MediaBox[0 0 595 842]>>endobj\n"
                   b"trailer<</Root 1 0 R>>\n%%EOF\n")


class Run:
    def __init__(self, db: asyncpg.Connection) -> None:
        self.db = db
        self.ids: dict[str, str] = {}
        self.counter = Counter[str]()

    async def rows(self, table: str, cols: list[str]) -> list[asyncpg.Record]:
        sel = ", ".join(f'"{c}"' for c in cols)
        return await self.db.fetch(f'SELECT ctid, {sel} FROM "{SCHEMA}"."{table}"')

    async def update(self, table: str, cols: list[str], values: list[tuple[Any, ...]]) -> None:
        if not values:
            return
        sets = ", ".join(f'"{c}" = ${i + 2}' for i, c in enumerate(cols))
        await self.db.executemany(f'UPDATE "{SCHEMA}"."{table}" SET {sets} WHERE ctid = $1', values)

    def ext(self, value: str) -> str:
        if value not in self.ids:
            self.ids[value] = fake.hexid(value)
        return self.ids[value]

    # --- JSON ------------------------------------------------------------------------------
    def walk(self, value: Any, text: fake.TextFaker, key: str = "") -> Any:
        if isinstance(value, dict):
            return {k: self.walk(v, text, k) for k, v in value.items()}
        if isinstance(value, list):
            return [self.walk(v, text, key) for v in value]
        if isinstance(value, str) and value:
            if value in self.ids:
                return self.ids[value]
            if re.search(r"name", key, re.I) and len(value) <= 30:
                return fake.person_name(value)
            if re.search(r"phone|registration|passport|zip", key, re.I):
                return fake.digits(value)
            if re.search(r"email", key, re.I):
                self.counter["email"] += 1
                return fake.email(value, 900 + self.counter["email"])
            if re.search(r"birth", key, re.I):
                return fake.digits(value)
            if PII_KEY.search(key) or re.search(r"[가-힣぀-ヿ]", value):
                return text(value, key)
        return value


async def template_words(db: asyncpg.Connection) -> set[str]:
    """양식 어휘 — 오더 메모 30% 이상에 나오는 단어(라벨 · 체크 항목)만 남긴다."""
    notes = [r[0] for r in await db.fetch(
        f"SELECT procedure_order_note FROM {SCHEMA}.visit WHERE coalesce(procedure_order_note,'') <> ''")]
    counts: Counter[str] = Counter()
    for n in notes:
        counts.update(set(re.findall(r"[가-힣]+|[A-Za-z]+", n)))
    floor = max(3, int(len(notes) * 0.3))
    return {w for w, c in counts.items() if c >= floor}


async def main(work: Path) -> None:
    url = os.environ["DATABASE_URL"].replace("+asyncpg", "")
    db = await asyncpg.connect(url)
    run = Run(db)
    storage = Path(os.environ["DAY_CHAT_STORAGE_DIR"])
    async with db.transaction():
        # 0) 외부 id 지도 — external_ref 의 KOS id · 번호
        refs = await run.rows("external_ref", ["external_id", "external_number"])
        await run.update("external_ref", ["external_id", "external_number"], [
            (r["ctid"], run.ext(r["external_id"]), fake.digits(r["external_number"])) for r in refs])

        # 1) 사람 이름(같은 원본 → 같은 가짜) — 자유 텍스트 안의 이름도 이 지도로 바꾼다
        name_rows = {table: await run.rows(table, cols) for table, cols in NAME_COLUMNS.items()}
        extra = await db.fetch(f"SELECT name_pronunciation, passport_surname, passport_given_names, sns_account_id "
                               f"FROM {SCHEMA}.customer")
        for rows in [*name_rows.values(), extra]:
            for r in rows:
                fake.ORIGINALS.update(str(v).strip() for k, v in r.items() if k != "ctid" and v)
        for q in ("customer", "reservation_request_version"):
            fake.ORIGINAL_BIRTHS.update(r[0] for r in await db.fetch(
                f"SELECT birth_date FROM {SCHEMA}.{q} WHERE birth_date IS NOT NULL"))
        for table, cols in NAME_COLUMNS.items():
            for r in name_rows[table]:
                for c in cols:
                    fake.person_name(r[c])
        names = fake.name_map()
        text = fake.TextFaker(await template_words(db), names)

        # 2) 고객
        cols = ["chart_number", "name", "name_pronunciation", "passport_surname", "passport_given_names",
                "birth_date", "registration_number", "foreign_registration_number", "passport_number",
                "passport_expiry_date", "phone_number", "additional_phone_number", "email", "address",
                "address_detail", "zip_code", "sns_account_id", "referrer_name", "unregistered_name",
                "custom_attributes", "unni_information"]
        rows = await run.rows("customer", cols)
        used_chart: set[str] = {r['chart_number'] for r in rows if r['chart_number']}  # 원본과도 겹치지 않게
        out = []
        for i, r in enumerate(rows):
            chart = r["chart_number"]
            if chart:
                chart = fake.digits(chart)
                while chart in used_chart:
                    chart = str(int(chart) + 1).zfill(len(r["chart_number"]))
                used_chart.add(chart)
            nm = fake.person_name(r["name"])
            out.append((
                r["ctid"], chart, nm,
                fake.person_name(r["name_pronunciation"]) if r["name_pronunciation"] else r["name_pronunciation"],
                fake.person_name(r["passport_surname"]).upper() if r["passport_surname"] else r["passport_surname"],
                fake.person_name(r["passport_given_names"]).upper() if r["passport_given_names"] else r["passport_given_names"],
                fake.birth(r["birth_date"]),
                encrypt_value(fake.digits("900101-2000000")) if r["registration_number"] else None,
                encrypt_value(fake.digits("880101-5000000")) if r["foreign_registration_number"] else None,
                encrypt_value("M" + fake.digits(f"{i:08d}")) if r["passport_number"] else None,
                fake.birth(r["passport_expiry_date"]),
                fake.phone(r["phone_number"]), fake.phone(r["additional_phone_number"]),
                fake.email(r["email"], i + 1), fake.address(r["address"]), fake.address_detail(r["address_detail"]),
                fake.digits(r["zip_code"]), fake.handle(r["sns_account_id"]),
                fake.person_name(r["referrer_name"]), fake.person_name(r["unregistered_name"]),
                json.dumps(run.walk(json.loads(r["custom_attributes"]), text)) if r["custom_attributes"] else None,
                json.dumps(run.walk(json.loads(r["unni_information"]), text)) if r["unni_information"] else None,
            ))
        await run.update("customer", cols, out)

        # 3) 직원 · 계정 · 에이전시 · 병원 · 기기
        rows = await run.rows("staff", ["name", "real_name", "email", "license_number"])
        await run.update("staff", ["name", "real_name", "email", "license_number", "profile_image_url"], [
            (r["ctid"], fake.person_name(r["name"]), fake.person_name(r["real_name"]),
             fake.email(r["email"], 500 + i), fake.digits(r["license_number"]), None)
            for i, r in enumerate(rows)])
        rows = await run.rows("account", ["name", "email"])
        await run.update("account", ["name", "email"], [
            (r["ctid"], fake.person_name(r["name"]), fake.email(r["email"], 700 + i)) for i, r in enumerate(rows)])
        rows = await run.rows("agency", ["name", "login_id"])
        await run.update("agency", ["name", "login_id"], [
            (r["ctid"], f"샘플에이전시{i + 1}", f"agency{i + 1:02d}") for i, r in enumerate(rows)])
        rows = await run.rows("hospital", ["registered_name", "phone_number", "address", "address_detail",
                                           "zip_code", "website_url", "tax_bill_email", "company_name",
                                           "company_registration_number", "representative_name",
                                           "nursing_institution_number", "qualified_invoice_issuer_number"])
        await run.update("hospital", ["registered_name", "phone_number", "address", "address_detail", "zip_code",
                                      "website_url", "tax_bill_email", "company_name",
                                      "company_registration_number", "representative_name",
                                      "nursing_institution_number", "qualified_invoice_issuer_number",
                                      "logo_image_url", "representative_stamp_image_url",
                                      "business_license_image_url", "hospital_map_image_url"], [
            (r["ctid"], "샘플의원" if r["registered_name"] else r["registered_name"], fake.phone(r["phone_number"]),
             fake.address(r["address"]), fake.address_detail(r["address_detail"]), fake.digits(r["zip_code"]),
             "https://example.com" if r["website_url"] else None,
             "billing@example.com" if r["tax_bill_email"] else None,
             "샘플메디컬" if r["company_name"] else r["company_name"], fake.digits(r["company_registration_number"]),
             fake.person_name(r["representative_name"]), fake.digits(r["nursing_institution_number"]),
             fake.digits(r["qualified_invoice_issuer_number"]), None, None, None, None)
            for r in rows])
        rows = await run.rows("device", ["install_id", "name"])
        await run.update("device", ["install_id", "name", "push_token", "push_token_hash"], [
            (r["ctid"], run.ext(r["install_id"]), _names_in(r["name"], names),
             encrypt_value("fake-push-token-%d" % i), hashlib.sha256(b"fake%d" % i).hexdigest())
            for i, r in enumerate(rows)])
        rows = await run.rows("chat_room", ["title"])
        await run.update("chat_room", ["title"], [(r["ctid"], _names_in(r["title"], names)) for r in rows])

        # 4) 연결 설정 — 비밀값은 가짜로 새로 암호화 · 테넌트 id 는 외부 id 지도로
        rows = await run.rows("crm_connection", ["config", "tenant_info"])
        out = []
        for r in rows:
            config = json.loads(r["config"])
            for k in list(config):
                if k in {"open_api_key", "system_email", "system_password"}:
                    config[k] = encrypt_value({"system_email": "system@example.com"}.get(k, "fake-" + k))
                elif isinstance(config[k], str):
                    config[k] = run.ext(config[k])
            info = run.walk(json.loads(r["tenant_info"]), text) if r["tenant_info"] else None
            if isinstance(info, dict):
                info = {k: (run.ext(v) if isinstance(v, str) and k != "hospitalNationality" else v)
                        for k, v in info.items()}
            out.append((r["ctid"], json.dumps(config), json.dumps(info) if info is not None else None))
        await run.update("crm_connection", ["config", "tenant_info"], out)

        # 5) 예약 요청 판(에이전시 입력 신원)
        cols = ["phonetic_name", "birth_date", "phone_number", "sns_account_id", "email"]
        rows = await run.rows("reservation_request_version", ["name", *cols])
        await run.update("reservation_request_version", ["name", *cols], [
            (r["ctid"], fake.person_name(r["name"]), fake.person_name(r["phonetic_name"]), fake.birth(r["birth_date"]),
             fake.phone(r["phone_number"]), fake.handle(r["sns_account_id"]), fake.email(r["email"], 300 + i))
            for i, r in enumerate(rows)])
        rows = await run.rows("reservation_request_comment", ["author_name"])
        await run.update("reservation_request_comment", ["author_name"], [
            (r["ctid"], fake.person_name(r["author_name"])) for r in rows])
        for table in ("partner_consultation_start", "partner_payment_request"):
            rows = await run.rows(table, ["actor"])
            await run.update(table, ["actor"], [(r["ctid"], fake.handle(r["actor"])) for r in rows])

        # 6) 자유 텍스트
        for table, cols in FREE_TEXT.items():
            rows = await run.rows(table, cols)
            await run.update(table, cols, [
                (r["ctid"], *[text(_names_in(r[c], names), (table, c)) for c in cols]) for r in rows])

        # 알림 제목은 시스템 문구(「… · 새 예약 요청이 왔어요」 · 「원장 호출」) — 이름만 바꾼다
        rows = await run.rows("notification", ["title"])
        await run.update("notification", ["title"], [(r["ctid"], _names_in(r["title"], names)) for r in rows])

        # 7) JSON 칸(문진 답 · 이벤트 · 쓰기 큐)
        for table, cols in {"questionnaire_history": ["answers"], "event_log": ["payload"],
                            "external_outbox": ["body", "confirm"]}.items():
            rows = await run.rows(table, cols)
            await run.update(table, cols, [
                (r["ctid"], *[json.dumps(run.walk(json.loads(r[c]), text)) if r[c] is not None else None
                              for c in cols]) for r in rows])

        # 8) 암호화 기록 — 원래 암호문은 읽을 수 없어 버리고, 가짜 기록으로 새로 만든다
        await db.execute(f"DELETE FROM {SCHEMA}.consultation_checkout")
        await fake_payment_requests(run)

        # 9) 파일 — 회색 자리표시
        image = fake.png()
        image_sha = hashlib.sha256(image).hexdigest()
        pdf_sha = hashlib.sha256(PLACEHOLDER_PDF).hexdigest()
        for table, ctype in FILE_TABLES.items():
            cols = ["file_key"] + ([ctype] if ctype else [])
            extra = ["thumb_file_key"] if table == "chat_attachment" else []
            rows = await run.rows(table, cols + extra)
            out = []
            for r in rows:
                is_pdf = bool(ctype and r[ctype] and "pdf" in r[ctype])
                for key in [r["file_key"]] + [r[e] for e in extra]:
                    if key:
                        path = storage / key
                        path.parent.mkdir(parents=True, exist_ok=True)
                        path.write_bytes(PLACEHOLDER_PDF if is_pdf else image)
                out.append((r["ctid"], pdf_sha if is_pdf else image_sha))
            await run.update(table, ["sha256"], out)
    await db.close()
    (work / "anonymize.json").write_text(json.dumps({"names": len(names), "external_ids": len(run.ids)}))


def _names_in(value: str | None, names: dict[str, str]) -> str | None:
    if not value:
        return value
    for real in sorted(names, key=len, reverse=True):
        if len(real) >= 2 and real in value:
            value = value.replace(real, names[real])
    return value


async def fake_payment_requests(run: Run) -> None:
    """수납 요청(Charty) — 그 방문의 구매 항목 · 상품 외부 id 로 가짜 제출을 만든다."""
    rows = await run.db.fetch(f"SELECT ctid, id, visit_id FROM {SCHEMA}.partner_payment_request")
    if not rows:
        return
    options = await run.db.fetch(
        f"""SELECT po.id AS option_id, po.product_id, ro.external_id AS option_ext, rp.external_id AS product_ext
            FROM {SCHEMA}.product_option po
            JOIN {SCHEMA}.external_ref ro ON ro.entity_id = po.id AND ro.entity_type = 'product_option'
            JOIN {SCHEMA}.external_ref rp ON rp.entity_id = po.product_id AND rp.entity_type = 'product'
            LIMIT 40""")
    out = []
    for i, r in enumerate(rows):
        lines = []
        if options:
            for k in range(1 + i % 3):
                o = options[(i * 7 + k * 3) % len(options)]
                lines.append({"kind": "product", "productId": o["product_ext"], "optionId": o["option_ext"],
                              "quantity": 1, "priceType": "list", "unitAmount": 50000 * (k + 1),
                              "discountAmount": 0})
        else:
            lines.append({"kind": "prepaid_top_up", "prepaidCardProductId": "fake-card", "quantity": 1,
                          "unitAmount": 100000, "discountAmount": 0})
        body = {"lines": lines, "orderDiscountAmount": 0, "prepaidUses": [], "memo": None, "currency": "KRW"}
        out.append((r["ctid"], encrypt_value(json.dumps(body, separators=(",", ":")))))
    await run.update("partner_payment_request", ["submission"], out)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", required=True, type=Path)
    asyncio.run(main(parser.parse_args().work))
