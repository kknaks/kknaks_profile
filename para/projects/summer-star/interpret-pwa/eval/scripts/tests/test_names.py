import json

from common import config, data
from score import names


def row(sid, src, tgt):
    t = data.translations()[sid]
    s = {x["id"]: x for x in data.sentences()["sentences"]}[sid]
    answer = t[tgt] if src == "ko" else s["text"]
    return {"sentence_id": sid, "src": src, "tgt": tgt, "answer": answer}


def item(result, name):
    return next(i for i in result["items"] if i["name"] == name)


def test_ultherapy_prime_present_and_absent():
    r = row("P-032", "ko", "zh")
    good = names.score(r, "我们的超声刀是最新型号Ultherapy PRIME，可以作用到深层筋膜层。")
    assert item(good, "울쎄라피 프라임")["result"] == "맞음"
    assert "Ultherapy PRIME 있음" in good["reason"]
    bad = names.score(r, "我们的超声刀是最新型号，音波，可以作用到深层筋膜层。")
    assert item(bad, "울쎄라피 프라임")["result"] == "빠짐"
    assert bad["verdict"] in ("빠짐", "틀림")
    assert "Ultherapy PRIME" in bad["reason"] and bad["reason"].startswith("[기계]")
    # 띄어쓰기 · 대소문자 · 전각이 달라도 같은 표기
    assert item(names.score(r, "ＵＬＴＨＥＲＡＰＹ　ｐｒｉｍｅ"), "울쎄라피 프라임")["result"] == "맞음"


def test_allowed_local_name():
    r = row("P-019", "ko", "zh")
    out = names.score(r, "乐提葆")
    assert item(out, "레티보")["result"] == "맞음"
    out_en = names.score(row("P-019", "ko", "en"), "乐提葆")
    assert item(out_en, "레티보")["result"] != "맞음"  # 영어에선 현지명 허용 아님


def test_forbidden_alias_is_wrong():
    r = row("P-047", "ko", "zh-Hant")
    out = names.score(r, "實線拉提有秘特线等")
    it = item(out, "민트리프트")
    assert it["result"] == "틀림" and "秘特线" in it["wrong"]


def test_x_to_ko_uses_forms():
    r = row("P-051", "en", "ko")
    out = names.score(r, "레블라이트, 클라리티 2, 엑셀 V는 레이저예요.")
    assert {i["name"]: i["result"] for i in out["items"]} == {"레블라이트": "맞음", "클라리티2": "맞음", "엑셀V": "맞음"}
    out2 = names.score(r, "레이저예요.")
    assert out2["verdict"] == "빠짐" and out2["correct"] == 0 and out2["total"] == 3


def test_no_basis_is_excluded(tmp_path, monkeypatch):
    # 이름 표 없음(빈 표)일 때 — 실제 check/names-by-lang.json 과 무관하게
    table = tmp_path / "empty.json"
    table.write_text(json.dumps({"names": []}), encoding="utf-8")
    cfg = dict(config.load())
    cfg["names_table"] = {"path": str(table)}
    monkeypatch.setattr(config, "load", lambda: cfg)
    names.rules.cache_clear()
    try:
        r = row("F-012", "ko", "zh")  # 제오민 — decisions 에 기준 없음
        out = names.score(r, "思奥美")
        it = item(out, "제오민")
        assert it["result"] == "기준 없음"
        assert out["excluded"] >= 1 and "기준 없음" in out["reason"]
    finally:
        names.rules.cache_clear()


def test_names_table_plugs_in(tmp_path, monkeypatch):
    table = tmp_path / "names.json"
    table.write_text(json.dumps({"names": [{"name": "제오민", "lang": "zh", "accepted": ["思奥美", "XEOMIN"]}]},
                                ensure_ascii=False), encoding="utf-8")
    cfg = dict(config.load())
    cfg["names_table"] = {"path": str(table)}
    monkeypatch.setattr(config, "load", lambda: cfg)
    names.rules.cache_clear()
    try:
        r = row("F-012", "ko", "zh")
        assert item(names.score(r, "思奥美"), "제오민")["result"] == "맞음"
        assert item(names.score(r, "肉毒素"), "제오민")["result"] == "빠짐"
    finally:
        names.rules.cache_clear()


# eval-fix ------------------------------------------------------------------
def test_overlapping_names_counted_by_occurrence():
    """P-068: 「엘라비에」 · 「리투오」 · 「엘라비에 리투오」 · 「엘라비에 리투오 파인」 → 원문 자리는 둘(가장 긴 이름이 덮음)."""
    r = row("P-068", "ko", "en")
    out = names.score(r, "Elravie Re2O is for the whole face, and Elravie Re2O Fine is for thin areas like under the eyes.")
    res = {i["name"]: i["result"] for i in out["items"]}
    assert res["엘라비에 리투오"] == "맞음" and res["엘라비에 리투오 파인"] == "맞음"
    assert res["엘라비에"] == "기준 없음" and res["리투오"] == "기준 없음"
    assert out["total"] == 2 and out["correct"] == 2 and out["verdict"] == "맞음"
    assert "겹침" in item(out, "엘라비에")["basis"]


def test_short_name_alone_still_counted():
    """P-029: 「손다한증보톡스」 · 「발다한증보톡스」 와 따로 나온 「다한증보톡스」 는 센다 · 「보톡스」 는 덮임."""
    r = row("P-029", "en", "ko")
    out = names.score(r, {x["id"]: x for x in data.sentences()["sentences"]}["P-029"]["text"])
    res = {i["name"]: i["result"] for i in out["items"]}
    assert res["다한증보톡스"] == "맞음" and res["보톡스"] == "기준 없음"


def test_x_to_ko_accepts_fixed_notation():
    r = row("P-068", "en", "ko")
    out = names.score(r, "Elravie Re2O는 얼굴 전체에, Elravie Re2O Fine은 눈밑처럼 얇은 곳에 써요.")
    res = {i["name"]: i["result"] for i in out["items"]}
    assert res["엘라비에 리투오"] == "맞음" and res["엘라비에 리투오 파인"] == "맞음"
    assert out["total"] == 2
    # 한국어 표기 · 둘 다 없으면 빠짐
    assert names.score(r, "얼굴 전체에 쓰는 필러예요.")["verdict"] == "빠짐"


def test_x_to_ko_accepts_allowed_local_of_source_lang():
    r = row("P-019", "zh", "ko")
    assert item(names.score(r, "乐提葆는 국산 톡신이에요."), "레티보")["result"] == "맞음"
    r_ja = row("P-019", "ja", "ko")
    assert item(names.score(r_ja, "乐提葆는 국산 톡신이에요."), "레티보")["result"] != "맞음"


def test_x_to_ko_accepts_names_table(monkeypatch):
    names.rules.cache_clear()
    monkeypatch.setattr(names, "names_table", lambda: {("제오민", "zh"): ["XEOMIN", "思奥美"]})
    try:
        r = row("F-012", "zh", "ko")
        assert item(names.score(r, "사각턱 보톡스는 50유닛, 思奥美랑 국산 중에 골라요."), "제오민")["result"] == "맞음"
        # ko→X 는 지금 경로 그대로(표 · 정답 번역문)
        r2 = row("F-012", "ko", "zh")
        assert item(names.score(r2, "思奥美"), "제오민")["result"] in ("맞음", "기준 없음")
    finally:
        names.rules.cache_clear()


def test_covering_name_inherits_forbidden_alias():
    """pilot-1 ko-en P-068 soniox: 「Ellavié Rituo」 — 덮인 「엘라비에」 의 사용 안 함 별칭 Ellavie → 덮은 이름이 틀림."""
    r = row("P-068", "ko", "en")
    out = names.score(r, "Ellavié Rituo is used on the whole face, and Ellavié Rituo Fine is used on the thin areas under the eyes.")
    assert item(out, "엘라비에 리투오")["result"] == "틀림" and out["verdict"] == "틀림" and out["total"] == 2
