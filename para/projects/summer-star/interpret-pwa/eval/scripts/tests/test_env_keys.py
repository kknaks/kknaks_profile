"""키 검사 — 유료 호출 없음. 임시 .env 에 가짜 값만 쓴다."""

import importlib.util
import os

import pytest

from common import env
from common.paths import AUDIO

DUMMY = "dummy-not-a-real-key"


def load_generate():
    spec = importlib.util.spec_from_file_location("generate_under_test", AUDIO / "generate.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


@pytest.fixture
def clean_env(monkeypatch):
    for k in ("ELEVENLABS_API_KEY", "SONIOX_API_KEY", "OPENAI_API_KEY", "DEEPL_API_KEY", "OTHER_KEY"):
        monkeypatch.delenv(k, raising=False)


def test_generate_load_env_ignores_other_keys(tmp_path, monkeypatch, clean_env):
    (tmp_path / ".env").write_text(
        f"# comment\nSONIOX_API_KEY={DUMMY}-s\nELEVENLABS_API_KEY='{DUMMY}'\nOPENAI_API_KEY={DUMMY}-o\n"
        f"DEEPL_API_KEY={DUMMY}-d\nOTHER_KEY=x\nnot a pair\n", encoding="utf-8")
    gen = load_generate()
    monkeypatch.setattr(gen, "EVAL", tmp_path)
    assert gen.load_env() == DUMMY
    for other in ("SONIOX_API_KEY", "OPENAI_API_KEY", "DEEPL_API_KEY", "OTHER_KEY"):
        assert other not in os.environ  # 다른 키는 읽지도 환경에 넣지도 않는다


def test_generate_load_env_still_requires_elevenlabs(tmp_path, monkeypatch, clean_env):
    (tmp_path / ".env").write_text(f"SONIOX_API_KEY={DUMMY}\n", encoding="utf-8")
    gen = load_generate()
    monkeypatch.setattr(gen, "EVAL", tmp_path)
    with pytest.raises(ValueError):
        gen.load_env()


def test_eval_keys_read_only_their_names(tmp_path, clean_env):
    p = tmp_path / ".env"
    p.write_text(f"ELEVENLABS_API_KEY=e\nSONIOX_API_KEY={DUMMY}\nDEEPL_API_KEY=\nOTHER=1\n", encoding="utf-8")
    assert env.engine_key("soniox", p) == DUMMY
    assert env.key_present("deepl", p) is False  # 빈 값 = 없음
    with pytest.raises(env.MissingKey) as exc:
        env.engine_key("gpt", p)
    assert DUMMY not in str(exc.value)
    assert env.read_keys(["ELEVENLABS_API_KEY", "OTHER"], p) == {"ELEVENLABS_API_KEY": "e", "OTHER": "1"}
