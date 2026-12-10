from judge.__main__ import check_batch

INP = {"batch": "ko-zh", "pair": "ko-zh", "targets": [{"sentence_id": "F-001", "engine": "soniox"},
                                                      {"sentence_id": "F-001", "engine": "gpt"}]}


def item(engine, **over):
    base = {"sentence_id": "F-001", "engine": engine,
            "meaning": {"verdict": "맞음", "reason": "같은 뜻"},
            "negation": {"verdict": "없음", "where": None, "reason": "없음"},
            "omission": {"verdict": "없음", "where": None, "reason": "없음"},
            "addition": {"verdict": "없음", "where": None, "reason": "없음"}}
    base.update(over)
    return base


def test_good_batch_passes():
    assert check_batch(INP, {"batch": "ko-zh", "items": [item("soniox"), item("gpt")]}) == []


def test_missing_extra_and_bad_values():
    errs = check_batch(INP, {"batch": "ko-zh", "items": [item("soniox"), item("deepl")]})
    assert any("빠진 대상" in e for e in errs) and any("입력에 없는" in e for e in errs)
    errs = check_batch(INP, {"batch": "ko-zh", "items": [
        item("soniox", meaning={"verdict": "대충", "reason": "x"}),
        item("gpt", omission={"verdict": "있음", "where": None, "reason": "빠짐"})]})
    assert any("meaning" in e for e in errs) and any("where" in e for e in errs)
    errs = check_batch(INP, {"batch": "ko-zh", "items": [item("soniox"), item("soniox"), item("gpt")]})
    assert any("두 번" in e for e in errs)
