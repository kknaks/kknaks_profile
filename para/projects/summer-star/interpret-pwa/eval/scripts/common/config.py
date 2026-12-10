import json
from functools import lru_cache

from common.paths import CONFIG


@lru_cache(maxsize=1)
def load() -> dict:
    return json.loads(CONFIG.read_text(encoding="utf-8"))
