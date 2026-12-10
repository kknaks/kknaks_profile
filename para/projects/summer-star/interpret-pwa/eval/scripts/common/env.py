"""키는 eval/.env 의 정해진 이름만 읽는다. 다른 키는 무시(값을 읽지도 않음). 값은 출력 · 로그 · 파일 기록 금지.

환경변수에 같은 이름이 있으면 그것이 먼저다.
"""

import os
from pathlib import Path

from common.paths import EVAL

ENGINE_KEYS = {"soniox": "SONIOX_API_KEY", "gpt": "OPENAI_API_KEY", "deepl": "DEEPL_API_KEY"}


class MissingKey(RuntimeError):
    pass


def read_keys(names, path: Path | None = None) -> dict:
    """names 에 있는 키만 {이름: 값}. 없는 이름은 빠진다."""
    wanted = set(names)
    found = {}
    path = path or EVAL / ".env"
    if path.exists():
        for line in path.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            key, sep, value = line.partition("=")
            key = key.strip()
            if not sep or key not in wanted:
                continue  # 필요 없는 키 — 무시
            value = value.strip()
            if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
                value = value[1:-1]
            if value:
                found[key] = value
    for key in wanted:
        if os.environ.get(key, "").strip():
            found[key] = os.environ[key].strip()
    return found


def engine_key(engine: str, path: Path | None = None) -> str:
    name = ENGINE_KEYS[engine]
    value = read_keys([name], path).get(name)
    if not value:
        raise MissingKey(f"eval/.env 에 {name} 가 없습니다(값은 출력하지 않음)")
    return value


def key_present(engine: str, path: Path | None = None) -> bool:
    return ENGINE_KEYS[engine] in read_keys([ENGINE_KEYS[engine]], path)
