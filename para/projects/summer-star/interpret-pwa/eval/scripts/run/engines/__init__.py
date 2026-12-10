"""엔진 모듈 — 같은 모양(base.Engine). 엔진 추가 = 모듈 하나 + REGISTRY 한 줄."""

from run.engines.base import Engine, EngineError, RateLimited, Unsupported  # noqa: F401


def registry() -> dict:
    from run.engines import deepl, deepl3, gpt, soniox

    return {"soniox": soniox.SonioxEngine, "gpt": gpt.GptEngine, "deepl": deepl.DeepLEngine,
            "deepl3": deepl3.DeepLTwoStepEngine}


def create(name: str, dry_run: bool = False, unit: str | None = None, **kwargs) -> "Engine":
    """name = 엔진 모듈(soniox · gpt · deepl · deepl3). unit = 기록지 칸 이름(1차 = 엔진 이름 · 2차 = 조건 이름)."""
    from run.engines import fake

    reg = registry()
    if name not in reg:
        raise ValueError(f"알 수 없는 엔진: {name} (가능: {', '.join(reg)})")
    if dry_run:
        return fake.FakeEngine(unit or name, real=reg[name], **kwargs)
    return reg[name](**kwargs)


ENGINE_NAMES = ("soniox", "gpt", "deepl")  # 1차 --engines 로 고를 수 있는 것(deepl3 은 조건 deepl-3 으로만)
