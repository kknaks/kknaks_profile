"""2차 튜닝 — 조건 옵션 · 단어집 뽑기 · 엔진에 싣는 값 · fake 끝까지. 외부 호출 0."""

import asyncio
import json
import re
import shutil

import pytest
from websockets.asyncio.server import serve

from common import jsonl
from common.paths import EVAL, run_dir
from run import conditions as C
from run.engines import create
from run.engines.base import Unsupported
from score import normalize as N
from tests.test_engines_mock import KEY, drive

LEX = json.loads((EVAL / "data" / "tuning-lexicon.json").read_text(encoding="utf-8"))["terms"]
FOREIGN = ("zh", "zh-Hant", "yue", "ja", "en", "th")
PAIRS = [f"ko-{x}" for x in FOREIGN] + [f"{x}-ko" for x in FOREIGN]


def _forms(lang, rep_only=False, simplified=False):
    out = set()
    for t in LEX:
        if lang == "ko":
            out |= {t["ko"]} | (set() if rep_only else set(t["ko_aliases"]))
        elif lang in t["names"]:
            nm = t["names"][lang]
            out |= {nm["name"]} | (set() if rep_only else set(nm["aliases"]))
    return {N.to_simplified(x) for x in out} if simplified else out


def _src_tgt(pair):
    return (pair[:-3], "ko") if pair.endswith("-ko") else ("ko", pair[3:])


# --------------------------------------------------------------------------- 단어집 뽑기(Soniox ③)
@pytest.mark.parametrize("pair", PAIRS)
def test_soniox_context_pair_languages_and_direction(pair):
    v = C.values("soniox-3", pair)
    ctx = v["context"]
    src, tgt = _src_tgt(pair)
    trad = {"zh-Hant", "yue"}
    # 인식 terms = 원문 언어 표기만(ko→X 는 ko 이름 · X→ko 는 현지 표기 + aliases · zh-Hant/yue 는 간체)
    allowed = _forms(src, simplified=src in trad)
    assert ctx["terms"] and set(ctx["terms"]) <= allowed
    # 번역 translation_terms = 그 방향만(원문 대표 → 대상 대표) · 별칭 없음(압축 규칙 4)
    src_rep = _forms(src, rep_only=True, simplified=src in trad)
    tgt_rep = _forms(tgt, rep_only=True, simplified=tgt in trad)
    for p in ctx["translation_terms"]:
        assert p["source"] in src_rep, p
        assert p["target"] in tgt_rep, p
    # 중복 없음
    assert len(ctx["terms"]) == len(set(ctx["terms"]))
    assert len({p["source"] for p in ctx["translation_terms"]}) == len(ctx["translation_terms"])


@pytest.mark.parametrize("pair", ["ko-zh", "zh-ko", "th-ko", "ko-en"])
def test_soniox_context_compression_rules(pair):
    v = C.values("soniox-3", pair)
    ctx = v["context"]
    # (1) 공백 없는 JSON 으로 잰다
    assert v["size"]["chars"] == len(json.dumps(ctx, ensure_ascii=False, separators=(",", ":")))
    # (3) 절충 — 자기 매핑(source == target)은 ① 줄에서만
    cand = {r["id"]: r for r in C.candidates("soniox-3", pair)["rows"]}
    for row in cand.values():
        for p in row.get("translation_terms") or []:
            if N.name_key(p["source"]) == N.name_key(p["target"]):
                assert row["group"] == "①", row["ko"]
    # 프롬프트 = 운영 general 3쌍 + 운영 text 4문장 + 숫자 지시 1줄
    prompt = json.loads((EVAL / "data" / "tuning-prompt.json").read_text(encoding="utf-8"))
    assert ctx["general"] == [{"key": g["key"], "value": g["value"]} for g in prompt["general"]]
    lines = ctx["text"].split(prompt["text_joiner"])
    assert lines[:4] == prompt["text"] and len(lines) == 5 and "numbers" in lines[4]


def test_soniox_context_in_config_message():
    v = C.values("soniox-3", "ko-zh")
    eng = create("soniox", key=KEY, run_tag="r:ko-zh:F-001:soniox-3", tuning=v)
    msg = eng.config_message("ko", "zh")
    assert msg["context"] == v["context"] and msg["client_reference_id"] == "r:ko-zh:F-001:soniox-3"
    assert eng.extra_record()["tuning"]["context_chars"] == v["size"]["chars"]
    assert "context" not in create("soniox", key=KEY).config_message("ko", "zh")  # 조건 없음 = 1차 그대로


def test_soniox_invalid_request_is_fatal_only_with_context():
    eng = create("soniox", key=KEY, tuning=C.values("soniox-3", "ko-zh"))
    with pytest.raises(Exception) as e:
        eng.parse({"error_code": 400, "error_type": "invalid_request", "error_message": "context too large"})
    assert getattr(e.value, "fatal", False) is True
    with pytest.raises(Exception) as e2:
        create("soniox", key=KEY).parse({"error_code": 400, "error_message": "x"})
    assert getattr(e2.value, "fatal", False) is False


# --------------------------------------------------------------------------- 단어집 뽑기(DeepL ② · ③)
@pytest.mark.parametrize("pair", [p for p in PAIRS if p != "yue-ko"])
def test_deepl_spoken_terms_300_cut(pair):
    sp = C.spoken_terms("deepl-2", pair)
    src, _ = _src_tgt(pair)
    assert sp["lang"] == ("zh" if src == "zh-Hant" else src)
    assert 0 < sp["chars"] <= 300 and sp["chars"] == len("\n".join(sp["entries"]))
    assert len(sp["entries"]) == len(set(sp["entries"]))
    assert all(C.spoken_entry_ok(t) for t in sp["entries"])
    assert set(sp["entries"]) <= _forms(src)  # 원문 언어 표기만(zh-Hant 은 번체 그대로)
    # 후보 순서대로 — 넘는 첫 줄에서 멈춘다
    if sp["cut_at_rank"] is not None:
        rows = C.candidates("deepl-2", pair)["rows"]
        nxt = next(r for r in rows if r["rank"] == sp["cut_at_rank"])
        add = [t for t in nxt["spoken_terms"] if t not in sp["entries"]]
        assert len("\n".join(sp["entries"] + add)) > 300


def test_deepl_zh_hant_spoken_terms_traditional():
    sp = C.spoken_terms("deepl-2", "zh-Hant-ko")
    assert any(N.to_simplified(t) != t for t in sp["entries"])  # 번체 그대로(간체로 바꾸지 않음)


@pytest.mark.parametrize("pair", ["ko-th", "th-ko", "ko-yue"])
def test_deepl_glossary_none_for_th_yue(pair):
    assert C.glossary("deepl-3", pair) is None


@pytest.mark.parametrize("pair", ["ko-zh", "ko-zh-Hant", "zh-Hant-ko", "ja-ko", "ko-en"])
def test_deepl_glossary_direction_and_codes(pair):
    g = C.glossary("deepl-2", pair)
    src, tgt = _src_tgt(pair)
    code = {"zh-Hant": "zh"}
    assert g["source_lang"] == code.get(src, src) and g["target_lang"] == code.get(tgt, tgt)
    srcs = [s for s, _ in g["entries"]]
    assert len(srcs) == len(set(srcs)) and all("\t" not in s + t for s, t in g["entries"])
    assert set(srcs) <= _forms(src, rep_only=True) and {t for _, t in g["entries"]} <= _forms(tgt, rep_only=True)


def test_deepl3_translate_values():
    t = C.translate_values("deepl-3", "ko-zh")
    assert t["model_type"] == "quality_optimized" and len(t["custom_instructions"]) == 5
    assert all(len(x) <= 300 for x in t["custom_instructions"])
    assert t["context"].count("\n") == 2 and t["context"].startswith("domain: ")
    assert C.translate_values("deepl-3", "ko-yue")["custom_instructions"] is None  # yue 는 style_rules ✗(문서)
    assert C.translate_values("deepl-3", "ko-th")["custom_instructions"] is None  # th 는 실물 400(pilot-2)
    assert C.translate_values("deepl-3", "th-ko")["custom_instructions"]  # 대상 ko 는 됨


def test_condition_unsupported_pairs():
    assert C.unsupported(C.get("deepl-2"), "ko-yue") and C.unsupported(C.get("deepl-2"), "yue-ko")
    assert C.unsupported(C.get("deepl-3"), "yue-ko") and not C.unsupported(C.get("deepl-3"), "ko-yue")
    assert not any(C.unsupported(C.get("soniox-3"), p) for p in PAIRS)


# --------------------------------------------------------------------------- 엔진 값
def test_deepl2_session_body_has_resource_ids():
    v = {**C.values("deepl-2", "ko-zh"), "spoken_terms_id": "sp-1", "glossary_id": "gl-1"}
    body = create("deepl", key=KEY, tuning=v).session_body("ko", "zh")
    assert body["spoken_terms_id"] == "sp-1" and body["glossary_ids"] == ["gl-1"] and body["target_languages"] == ["zh"]


def test_deepl3_bodies():
    v = {**C.values("deepl-3", "zh-Hant-ko"), "spoken_terms_id": "sp-2", "glossary_id": "gl-2"}
    eng = create("deepl3", key=KEY, tuning=v)
    eng.src, eng.tgt = "zh-Hant", "ko"
    body = eng.session_body("zh-Hant", "ko")
    assert "target_languages" not in body and "glossary_ids" not in body and body["spoken_terms_id"] == "sp-2"
    assert body["source_language"] == "zh"
    tb = eng.translate_body("你好")
    assert tb["source_lang"] == "ZH" and tb["target_lang"] == "KO" and tb["glossary_id"] == "gl-2"
    assert tb["model_type"] == "quality_optimized" and len(tb["custom_instructions"]) == 5 and tb["context"]
    with pytest.raises(Unsupported):
        eng.check_support("yue", "ko")
    eng.check_support("ko", "yue")  # ko→yue 는 두 단계로 시도(텍스트 YUE)
    assert eng.lang_settings("ko", "yue")["translate"]["target_lang"] == "YUE"


def test_deepl3_two_step_flow(monkeypatch):
    """Voice 받아쓰기 확정 조각 셋 → 문장부호에서 모아 /v2/translate 두 번 → 순서대로 이음 · 단계별 시각."""
    calls = []

    async def handler(ws):
        async for raw in ws:
            msg = json.loads(raw)
            if "end_of_source_media" in msg:
                for text in (" 리쥬란 힐러는 2cc로 하시고,", " 한 달 간격으로 세 번 받으세요.", " 감사합니다"):
                    await ws.send(json.dumps({"source_transcript_update": {"concluded": [
                        {"language": "ko", "text": text, "start_time": 0, "end_time": 600}], "tentative": []}}))
                for m in ({"end_of_source_transcript": {}}, {"end_of_stream": {}}):
                    await ws.send(json.dumps(m))
                break

    def fake_translate(text):
        calls.append(text)
        return {"translations": [{"text": f"<{text}>", "billed_characters": len(text), "model_type_used": "quality_optimized"}]}

    async def main():
        async with serve(handler, "127.0.0.1", 0) as server:
            port = server.sockets[0].getsockname()[1]
            v = {**C.values("deepl-3", "ko-en"), "spoken_terms_id": "sp", "glossary_id": "gl"}
            eng = create("deepl3", key=KEY, tuning=v)
            monkeypatch.setattr(eng, "_request_session", lambda b: {
                "streaming_url": f"ws://127.0.0.1:{port}/x", "token": "t", "session_id": "s"})
            monkeypatch.setattr(eng, "_translate", fake_translate)
            r, _ = await drive(eng, "ko", "en")
            return r, eng

    r, eng = asyncio.run(main())
    assert r.status == "ok", r.error
    assert calls == ["리쥬란 힐러는 2cc로 하시고, 한 달 간격으로 세 번 받으세요.", "감사합니다"]  # 끝에 남은 것도
    assert "".join(r.final_parts) == "<리쥬란 힐러는 2cc로 하시고, 한 달 간격으로 세 번 받으세요.> <감사합니다>"
    rec = eng.extra_record()
    assert [s["i"] for s in rec["stages"]] == [0, 1] and [s["src_segments"] for s in rec["stages"]] == [2, 1]
    for s in rec["stages"]:
        assert s["src_concluded_ms"] <= s["tr_request_ms"] <= s["tr_response_ms"]
    assert rec["translate_billed_characters"] == sum(len(c) for c in calls)
    assert r.times["last_src_final"] <= r.times["last_final"]


def test_deepl3_voice_without_target_falls_back(monkeypatch):
    from run.engines.base import EngineError
    from run.engines.deepl3 import DeepLTwoStepEngine

    monkeypatch.setattr(DeepLTwoStepEngine, "voice_targets_rejected", False)
    bodies = []

    def session(body):
        bodies.append(body)
        if "target_languages" not in body:
            raise EngineError("deepl 세션 요청 HTTP 400", 400)
        raise EngineError("stop here", 499)

    eng = create("deepl3", key=KEY, tuning={**C.values("deepl-3", "ko-ja"), "spoken_terms_id": "sp"})
    monkeypatch.setattr(eng, "_request_session", session)
    with pytest.raises(EngineError):
        asyncio.run(eng.connect("ko", "ja"))
    assert "target_languages" not in bodies[0] and bodies[1]["target_languages"] == ["en"]


# --------------------------------------------------------------------------- fake 로 조건 셋 끝까지
def test_fake_three_conditions_end_to_end():
    from run.__main__ import main as run_main
    from score.score import run as score_run

    rid = "dry-tuning-test"
    shutil.rmtree(run_dir(rid), ignore_errors=True)
    try:
        run_main(["--dry-run", "--run-id", rid, "--condition", "soniox-3,deepl-2,deepl-3",
                  "--pairs", "ko-zh,ko-yue,th-ko", "--sentences", "F-012,F-014", "--time-scale", "0.02", "--parallel", "2"])
        root = run_dir(rid)
        split = C.split()
        for pair in ("ko-zh", "ko-yue", "th-ko"):
            rows = jsonl.read(root / "sheet" / f"{pair}.jsonl")
            assert [r["sentence_id"] for r in rows] == ["F-012", "F-014"]
            for r in rows:
                assert r["split"] == split[r["sentence_id"]]
                assert set(r["engines"]) == {"soniox-3", "deepl-2", "deepl-3"}
                assert r["engines"]["soniox-3"]["tuning"]["context_chars"] > 0
                if pair == "ko-yue":
                    assert r["engines"]["deepl-2"]["status"] == "unsupported"
                    assert r["engines"]["deepl-3"]["status"] == "ok"
                if r["engines"]["deepl-3"]["status"] == "ok":
                    assert r["engines"]["deepl-3"]["stages"]
        rj = json.loads((root / "run.json").read_text(encoding="utf-8"))
        assert rj["tuning"]["lexicon"] == "lexicon-2" and rj["tuning"]["split"] == "split-1"
        assert rj["conditions"]["ko-zh"]["soniox-3"]["context_chars"] > 0
        assert rj["conditions"]["th-ko"]["deepl-2"]["glossary"] is None
        assert rj["conditions"]["ko-zh"]["deepl-2"]["spoken_terms"]["chars"] <= 300
        assert (root / "conditions" / "deepl-3" / "ko-yue.json").exists()
        assert not (root / "conditions" / "deepl-2" / "ko-yue.json").exists()
        sc = score_run(rid)
        assert {r["engine"] for r in sc["rows"]} == {"soniox-3", "deepl-2", "deepl-3"}
        assert all(r["split"] in ("select", "check") for r in sc["rows"])
        items = [i for r in sc["rows"] if r["status"] == "ok" for i in (r["names"].get("items") or [])]
        assert items and all("in_lexicon" in i for i in items)
        assert any(r["latency"] and r["latency"].get("stages") for r in sc["rows"] if r["engine"] == "deepl-3")
    finally:
        shutil.rmtree(run_dir(rid), ignore_errors=True)


def test_no_condition_is_first_round():
    """조건 없음 = 1차와 같은 칸 · 같은 설정(context 없음 · split 칸 없음)."""
    from run.__main__ import main as run_main

    rid = "dry-tuning-off"
    shutil.rmtree(run_dir(rid), ignore_errors=True)
    try:
        run_main(["--dry-run", "--run-id", rid, "--pairs", "ko-zh", "--sentences", "1", "--time-scale", "0.02"])
        rows = jsonl.read(run_dir(rid) / "sheet" / "ko-zh.jsonl")
        assert set(rows[0]["engines"]) == {"soniox", "gpt", "deepl"} and "split" not in rows[0]
        assert all("tuning" not in c for c in rows[0]["engines"].values())
        rj = json.loads((run_dir(rid) / "run.json").read_text(encoding="utf-8"))
        assert "tuning" not in rj and not (run_dir(rid) / "conditions").exists()
    finally:
        shutil.rmtree(run_dir(rid), ignore_errors=True)


def test_cli_rejects_engines_with_condition():
    from run.__main__ import parse_args

    with pytest.raises(SystemExit):
        parse_args(["--engines", "soniox", "--condition", "soniox-3"])
    with pytest.raises(SystemExit):
        parse_args(["--condition", "nope"])
    assert re.match(r"^\d{8}-\d{6}$", parse_args(["--condition", "soniox-3"]).run_id)
