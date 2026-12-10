"""입력(읽기 전용): data/ · audio/manifest.json · check/decisions.json."""

import hashlib
import json
from functools import lru_cache

from common.paths import AUDIO, CHECK, DATA, EVAL

FOREIGN = ("zh", "zh-Hant", "yue", "ja", "en", "th")
# 12쌍: ko→X 6 + X→ko 6. 쌍 ID = "<원문>-<대상>" (예: ko-zh · zh-Hant-ko) — 기록지 파일 이름
PAIRS = [("ko", x) for x in FOREIGN] + [(x, "ko") for x in FOREIGN]


def pair_id(src: str, tgt: str) -> str:
    return f"{src}-{tgt}"


PAIR_IDS = {pair_id(s, t): (s, t) for s, t in PAIRS}


def parse_pair(value: str) -> tuple[str, str]:
    if value not in PAIR_IDS:
        raise ValueError(f"알 수 없는 쌍: {value} (가능: {', '.join(PAIR_IDS)})")
    return PAIR_IDS[value]


def _load(path):
    return json.loads(path.read_text(encoding="utf-8"))


@lru_cache(maxsize=1)
def sentences() -> dict:
    return _load(DATA / "ko-sentences.json")


@lru_cache(maxsize=1)
def translations() -> dict:
    return {row["sentence_id"]: row for row in _load(DATA / "ko-translations.json")["translations"]}


@lru_cache(maxsize=1)
def manifest() -> dict:
    return _load(AUDIO / "manifest.json")


@lru_cache(maxsize=1)
def decisions() -> dict:
    return _load(CHECK / "decisions.json")


def sha256_file(path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def input_hashes() -> dict:
    files = [DATA / "ko-sentences.json", DATA / "ko-translations.json", DATA / "ko-directions.json",
             AUDIO / "manifest.json", CHECK / "decisions.json"]
    return {str(p.relative_to(EVAL)): sha256_file(p) for p in files}
