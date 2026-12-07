"""DAY 디자인 기준판 — 격리 PostgreSQL·Redis 에 dev 표본을 넣고 가짜로 바꾼 뒤 실제 앱을 띄운다.

코드 워크트리 루트에서 실행한다(그 checkout 의 템플릿·CSS·JS 가 그대로 쓰인다).

    .venv/bin/python <이 폴더>/serve.py --work <임시폴더> --dump <임시폴더>/dev.sql

- 인프라: `scripts.devtools.infra.Infrastructure`(격리 컨테이너 · 수명 감독 · 종료 시 회수).
- 일반 로컬 env·외부 credential 을 읽지 않는다. KOS 주소 env 가 비어 KOS 호출은 만들어지지 않고,
  밖으로 나가는 HTTP 는 닿지 않는 프록시로 막는다.
- 덤프 복원 → `anonymize.py`(실값 → 가짜) → 덤프 파일 삭제 → 앱 기동.
- 로그인은 외부 직원 인증 포트만 double(`server_app.py`). 계정은 <work>/login.json(가짜 값).
- SIGTERM/Ctrl-C 로 서버·컨테이너·볼륨을 정리한다.
"""

import argparse
import json
import os
import signal
import socket
import subprocess
import sys
import time
from pathlib import Path
from urllib.parse import urlsplit

from cryptography.fernet import Fernet

ROOT = Path.cwd()
sys.path[:0] = [str(ROOT), str(ROOT / "backend")]

from scripts.devtools.environment import clean_environment  # noqa: E402
from scripts.devtools.infra import Infrastructure  # noqa: E402

TOOLS = Path(__file__).resolve().parent


def psql_url(database_url: str) -> str:
    parts = urlsplit(database_url.replace("+asyncpg", ""))
    return parts.geturl()


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", required=True, type=Path)
    parser.add_argument("--dump", required=True, type=Path)
    parser.add_argument("--keep-dump", action="store_true")
    parser.add_argument("--restore-only", action="store_true", help="개발용 — 복원 뒤 멈춰 기다린다")
    parser.add_argument("--lifetime-minutes", type=int, default=240)
    args = parser.parse_args()
    work: Path = args.work.resolve()
    work.mkdir(parents=True, exist_ok=True, mode=0o700)
    environment = clean_environment()
    infra = Infrastructure(work, environment, lifetime_seconds=args.lifetime_minutes * 60)

    def interrupted(signum: int, frame: object) -> None:
        raise KeyboardInterrupt

    signal.signal(signal.SIGTERM, interrupted)
    try:
        environment.update(infra.start())
        storage = work / "storage"
        storage.mkdir(exist_ok=True)
        environment.update(
            {
                "APP_ENV": "dev",
                "DB_SCHEMA": "day_dev",
                "DATABASE_URL": environment["DAY_TEST_DATABASE_URL"],
                "REDIS_URL": environment["DAY_TEST_REDIS_URL"],
                "ENCRYPTION_KEY": Fernet.generate_key().decode(),
                "DAY_CHAT_STORAGE": "disk",
                "DAY_CHAT_STORAGE_DIR": str(storage),
                "PYTHONPATH": f"{ROOT / 'backend'}{os.pathsep}{ROOT}",
                # 밖으로 나가는 HTTP 차단(닿지 않는 프록시) — loopback 만 허용
                "HTTP_PROXY": "http://127.0.0.1:9",
                "HTTPS_PROXY": "http://127.0.0.1:9",
                "ALL_PROXY": "http://127.0.0.1:9",
                "NO_PROXY": "127.0.0.1,localhost",
            }
        )
        (work / "environment.json").write_text(json.dumps(environment))
        (work / "environment.json").chmod(0o600)
        subprocess.run(
            [sys.executable, "-m", "alembic", "-c", "backend/migrations/alembic.ini", "upgrade", "head"],
            cwd=ROOT, env=environment, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=300,
        )
        url = psql_url(environment["DATABASE_URL"])
        restore = subprocess.run(
            ["psql", url, "-q", "-v", "ON_ERROR_STOP=1", "-c",
             "SET session_replication_role = replica", "-f", str(args.dump)],
            env={**environment, "PGOPTIONS": "-c session_replication_role=replica"},
            stdout=subprocess.DEVNULL, stderr=subprocess.PIPE, timeout=600, check=False,
        )
        if restore.returncode:
            sys.stderr.write(restore.stderr.decode()[-4000:])
            raise RuntimeError("restore failed")
        if args.restore_only:
            print(json.dumps({"psql": "see environment.json"}), flush=True)
            signal.pause()
        subprocess.run(
            [sys.executable, str(TOOLS / "anonymize.py"), "--work", str(work)],
            cwd=ROOT, env=environment, check=True, timeout=900,
        )
        if not args.keep_dump:
            args.dump.unlink(missing_ok=True)
        with socket.socket() as probe:
            probe.bind(("127.0.0.1", 0))
            port = probe.getsockname()[1]
        environment["DESIGN_PORT"] = str(port)
        environment["DESIGN_WORK"] = str(work)
        with (work / "server.log").open("wb") as log:
            server = subprocess.Popen(
                [sys.executable, str(TOOLS / "server_app.py")],
                cwd=ROOT, env=environment, stdout=log, stderr=subprocess.STDOUT,
                start_new_session=True,
            )
            origin = f"http://127.0.0.1:{port}"
            (work / "run.json").write_text(json.dumps({"origin": origin, "pid": server.pid}))
            print(json.dumps({"origin": origin}), flush=True)
            try:
                return server.wait()
            finally:
                if server.poll() is None:
                    server.terminate()
                    try:
                        server.wait(timeout=10)
                    except subprocess.TimeoutExpired:
                        server.kill()
    except KeyboardInterrupt:
        return 0
    finally:
        infra.close()
        for name in ("environment.json", "compose.json", "login.json"):
            (work / name).unlink(missing_ok=True)
        print(json.dumps({"cleanup": "done"}), flush=True)
        time.sleep(0)


if __name__ == "__main__":
    raise SystemExit(main())
