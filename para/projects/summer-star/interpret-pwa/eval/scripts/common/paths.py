"""경로 한 곳. eval/ = 이 파일의 두 단계 위."""

from pathlib import Path

SCRIPTS = Path(__file__).resolve().parents[1]
EVAL = SCRIPTS.parent
DATA = EVAL / "data"
AUDIO = EVAL / "audio"
CHECK = EVAL / "check"
RAW_INPUT = EVAL / "raw"
RESULTS = EVAL / "results"
CACHE = EVAL / ".cache"
CONFIG = SCRIPTS / "config.json"


def run_dir(run_id: str) -> Path:
    if not run_id or "/" in run_id or run_id.startswith("."):
        raise ValueError(f"잘못된 실행ID: {run_id!r}")
    return RESULTS / run_id
