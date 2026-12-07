"""가짜로 바꾼 표본 위의 실제 DAY 앱 — 외부 직원 인증 포트와 KOS 문진 읽기만 double.

serve.py 가 부른다(env: DESIGN_PORT · DESIGN_WORK · DATABASE_URL · DB_SCHEMA …).
- 로그인 = 실제 /login 폼 → DAY auth · 세션 · 권한 그대로. 외부 인증 포트만 아래 double.
- 로그인 직원 = 활성 직원 중 하나(가짜 이름). 이메일은 DAY_ADMIN_EMAILS 로 전체 권한.
- 권한 없음 화면용 직원 하나 — 이 격리 DB 에서만 그 직무의 예약 보기 권한 행을 지운다.
- 에이전시 계정 하나의 비밀번호를 이 실행의 임의 값으로 바꾼다(<work>/login.json).
- 쓰기 큐 발송 · KOS 문진 읽기는 저장소 테스트 double(FakeIdentityKos · fake_worker)로 막는다.
"""

import asyncio
import json
import os
import secrets
from datetime import UTC, datetime, timedelta
from pathlib import Path
from unittest.mock import patch

import asyncpg
import uvicorn

ADMIN_EMAIL = "design-viewer@example.com"
os.environ["DAY_ADMIN_EMAILS"] = ADMIN_EMAIL

from day.emr.normalized import (  # noqa: E402
    NormalizedStaffAccountData,
    NormalizedStaffRoleData,
    NormalizedStaffSignInData,
    NormalizedTenantData,
)
from day.emr.base import StaffCredentialsRejected  # noqa: E402
from day.enums.staff import JobRoleTag  # noqa: E402
from day.policies import agency_password  # noqa: E402
from day.routers.api.auth import auth_deps  # noqa: E402
from day.services import outbox_kick, questionnaire_kos, questionnaire_public  # noqa: E402
from day.services.auth import AuthDeps  # noqa: E402
from runtime.main import create_application  # noqa: E402
from tests.day.board.display_support import FakeIdentityKos  # noqa: E402
from tests.verification import fake_worker  # noqa: E402
from tests.verification.scenario import VerificationAuthenticator  # noqa: E402

SCHEMA = os.environ["DB_SCHEMA"]


LIMITED_EMAIL = "design-limited@example.com"


class Authenticator(VerificationAuthenticator):
    """이메일마다 직원 하나 — 전체 권한(ADMIN_EMAIL) · 직무 권한 그대로(LIMITED_EMAIL)."""

    def __init__(self, tenant: str, tenant_name: str, people: dict[str, tuple[dict[str, object], str]]) -> None:
        self.tenant, self.tenant_name, self.people = tenant, tenant_name, people

    async def sign_in(self, email: str, password: str) -> NormalizedStaffSignInData:
        person = self.people.get(email)
        if person is None or password != person[1]:
            raise StaffCredentialsRejected("design credentials rejected", 401)
        return NormalizedStaffSignInData(
            f"user-{email}", email, str(person[0]["name"]), email, datetime.now(UTC) + timedelta(hours=8))

    async def user_tenants(self, token: str) -> list[NormalizedTenantData]:
        return [NormalizedTenantData(self.tenant, self.tenant_name)]

    async def user_account(self, token: str, tenant_external_id: str) -> NormalizedStaffAccountData:
        staff = self.people[token][0]
        return NormalizedStaffAccountData(
            str(staff["staff_ext"]), str(staff["name"]), token,
            NormalizedStaffRoleData(str(staff["role_ext"]), str(staff["role_name"]),
                                    tuple(JobRoleTag(t) for t in (staff["tags"] or ())), False),
            (),
        )


STAFF_SQL = f"""SELECT s.name, j.id AS role_id, rs.external_id AS staff_ext, rr.external_id AS role_ext, j.name AS role_name, j.tags
    FROM {SCHEMA}.staff s
    JOIN {SCHEMA}.job_role j ON j.id = s.job_role_id
    JOIN {SCHEMA}.external_ref rs ON rs.entity_id = s.id AND rs.entity_type = 'staff'
    JOIN {SCHEMA}.external_ref rr ON rr.entity_id = j.id AND rr.entity_type = 'job_role'
    WHERE s.is_active AND {{where}} ORDER BY {{order}}, s.created_at LIMIT 1"""


async def prepare(work: Path) -> Authenticator:
    db = await asyncpg.connect(os.environ["DATABASE_URL"].replace("+asyncpg", ""))
    tenant = await db.fetchrow(
        f"SELECT c.config->>'tenant_id' AS tenant, h.name FROM {SCHEMA}.crm_connection c "
        f"JOIN {SCHEMA}.hospital h ON h.id = c.hospital_id LIMIT 1")
    admin = await db.fetchrow(STAFF_SQL.format(where="true", order="(j.name LIKE '%원장%') DESC"))
    # 직무 권한 그대로 — 관리 태그 없는 직무(고객 목록 권한이 없어 권한 없음 화면이 뜬다)
    limited = await db.fetchrow(STAFF_SQL.format(
        where="NOT (j.tags::text[] && ARRAY['admin','doctor','nurse','skincare']::text[])", order="j.name"))
    if limited:
        # 권한 없음 화면 — 이 격리 DB 에서만 그 직무의 예약 보기 권한 행을 지운다(실제 데이터엔 보기 권한 없는 직무가 없다)
        await db.execute(f"DELETE FROM {SCHEMA}.job_role_permission WHERE job_role_id = $1 AND permission_key = 'reservation'",
                         limited["role_id"])
    passwords = {ADMIN_EMAIL: secrets.token_urlsafe(18), LIMITED_EMAIL: secrets.token_urlsafe(18)}
    agency_pw = secrets.token_urlsafe(18)
    agency = await db.fetchrow(
        f"SELECT id, login_id FROM {SCHEMA}.agency WHERE deleted_at IS NULL ORDER BY login_id LIMIT 1")
    if agency:
        await db.execute(f"UPDATE {SCHEMA}.agency SET password_hash = $1 WHERE id = $2",
                         agency_password.hash_password(agency_pw, secrets.token_bytes(agency_password.SALT_BYTES)),
                         agency["id"])
    await db.close()
    login = work / "login.json"
    login.write_text(json.dumps({
        "staff": {"email": ADMIN_EMAIL, "password": passwords[ADMIN_EMAIL]},
        "limited": {"email": LIMITED_EMAIL, "password": passwords[LIMITED_EMAIL]} if limited else None,
        "agency": {"login_id": agency["login_id"], "password": agency_pw} if agency else None,
    }))
    login.chmod(0o600)
    people = {ADMIN_EMAIL: ({k: v for k, v in admin.items() if k != "role_id"}, passwords[ADMIN_EMAIL])}
    if limited:
        people[LIMITED_EMAIL] = ({k: v for k, v in limited.items() if k != "role_id"}, passwords[LIMITED_EMAIL])
    return Authenticator(tenant["tenant"], tenant["name"], people)


async def main() -> None:
    work = Path(os.environ["DESIGN_WORK"])
    authenticator = await prepare(work)
    from common.db import dispose_engine

    await dispose_engine()
    app = create_application()
    app.dependency_overrides[auth_deps] = lambda: AuthDeps(authenticator=lambda: authenticator)
    kos = FakeIdentityKos()

    async def adapter(session: object, hospital_id: object) -> tuple[None, FakeIdentityKos]:
        return None, kos

    config = uvicorn.Config(app, host="127.0.0.1", port=int(os.environ["DESIGN_PORT"]),
                            access_log=False, log_level="warning")
    with patch.object(outbox_kick, "send_now", fake_worker.accept), \
            patch.object(questionnaire_public, "adapter_of", adapter), \
            patch.object(questionnaire_kos, "adapter_of", adapter):
        await uvicorn.Server(config).serve()


if __name__ == "__main__":
    asyncio.run(main())
