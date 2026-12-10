from score.numbers import compare


def test_verdicts():
    a = "咬肌肉毒素注射打50单位"
    assert compare(a, "打五十單位")["verdict"] == "맞음"
    assert compare(a, "打60单位")["verdict"] == "틀림"
    assert compare(a, "打50cc")["verdict"] == "틀림"
    assert compare(a, "打肉毒素")["verdict"] == "빠짐"
    assert compare("您好", "您好")["verdict"] == "해당 없음"


def test_mixed_items_and_reason():
    r = compare("2cc로 하시고 한 달 간격으로 세 번", "2cc, three sessions, two months apart")
    assert r["total"] == 3 and r["correct"] == 2 and r["verdict"] == "틀림"
    assert r["reason"].startswith("[기계]")


def test_brand_digits_excluded():
    r = compare("Re2O 1회", "Re2O once", exclude_answer=["Re2O"], exclude_result=["Re2O"])
    assert r["total"] == 1 and r["verdict"] == "맞음"


# eval-fix — pilot-1 수치 「틀림/빠짐」 중 정규화 빈틈 -----------------------------------------
import pytest  # noqa: E402

from score import numbers as _n  # noqa: E402


@pytest.mark.parametrize("text", ["50개의 단위", "50 개 단위", "50개 유닛", "50개유닛", "50个单位", "50個單位", "50 หน่วย",
                                  "마세터 보톡스 시술에는 50개의 단위를 사용합니다."])
def test_counter_and_thai_unit_word(text):
    assert [(q["value"], q["unit"]) for q in _n.quantities(text)] == [(50, "unit")]


@pytest.mark.parametrize("text,want", [("50개월", (50, "month")), ("50개를 써요", (50, None)), ("3개 장비", (3, None)),
                                       ("2개 주사", (2, None)), ("2개 부위", (2, "area")), ("50개", (50, None))])
def test_counter_does_not_overreach(text, want):
    assert [(q["value"], q["unit"]) for q in _n.quantities(text)] == [want]


def test_pilot1_en_ko_deepl_now_correct():
    out = _n.compare("사각턱 보톡스는 50유닛으로 하고, 제오민이랑 국산 중에 고르실 수 있어요.",
                     "마세터 보톡스 시술에는 50개의 단위를 사용합니다. Zeoman이나 한국 브랜드를 선택하실 수 있습니다.")
    assert out["verdict"] == "맞음"
