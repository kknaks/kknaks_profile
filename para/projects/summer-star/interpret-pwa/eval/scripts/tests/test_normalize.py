from score import normalize as N
from score.numbers import quantities


def q(text, exclude=()):
    return [(x["value"], x["unit"]) for x in quantities(text, exclude)]


def test_fullwidth_and_traditional():
    assert N.text_norm("ＡＢＣ１２３") == "abc123"
    assert N.text_norm("單位") == N.text_norm("单位")
    assert N.text_norm("雙下巴") == N.text_norm("双下巴")


def test_name_key():
    assert N.name_key("Ultherapy PRIME") == N.name_key("ultherapy-prime") == N.name_key("ＵＬＴＨＥＲＡＰＹ　ＰＲＩＭＥ")
    assert N.name_key("JUVÉDERM") == N.name_key("Juvederm")
    assert N.name_key("Clear + Brilliant") == N.name_key("Clear+Brilliant")
    assert N.name_key("鋼筋索") == N.name_key("钢筋索")
    assert N.name_key("รีจูรัน ฮีลเลอร์") == "รีจูรันฮีลเลอร์"  # 태국 결합 문자는 남는다


def test_cjk_number():
    assert N.cjk_number("五十") == 50
    assert N.cjk_number("十二") == 12
    assert N.cjk_number("两") == 2
    assert N.cjk_number("三千") == 3000
    assert N.cjk_number("一万五千") == 15000
    assert N.cjk_number("一百五十") == 150
    assert N.cjk_number("起") is None


def test_50_units_everywhere():
    want = [(50, "unit")]
    assert q("50 units") == want
    assert q("50유닛") == want
    assert q("五十单位") == want
    assert q("五十單位") == want
    assert q("50単位") == want
    assert q("50 ยูนิต") == want
    assert q("๕๐ ยูนิต") == want
    assert q("５０ｕｎｉｔｓ") == want


def test_durations_and_counts():
    assert q("한 달 간격으로 세 번") == [(1, "month"), (3, "times")]
    assert q("一个月打一次，共三次") == [(1, "month"), (1, "times"), (3, "times")]
    assert q("1か月おきに3回") == [(1, "month"), (3, "times")]
    assert q("three sessions a month apart") == [(3, "times"), (1, "month")]
    assert q("일주일 동안") == [(1, "week")]
    assert q("twice") == [(2, "times")]
    assert q("5-session package") == [(5, "times")]
    assert q("40분 정도") == [(40, "minute")]
    assert q("40分钟左右") == [(40, "minute")]
    assert q("7월에") == [(7, "month_of_year")]
    assert q("in July") == [(7, "month_of_year")]


def test_ranges_share_unit():
    assert q("2~3일") == [(2, "day"), (3, "day")]
    assert q("2到3天") == [(2, "day"), (3, "day")]
    assert q("2 to 3 days") == [(2, "day"), (3, "day")]
    assert q("between 150 and 200 units") == [(150, "unit"), (200, "unit")]
    assert q("두세 번") == [(2, "times"), (3, "times")]
    assert q("两三次") == [(2, "times"), (3, "times")]


def test_not_numbers():
    assert q("十分好") == []  # 매우
    assert q("第一次做") == []  # 처음
    assert q("one line at a time") == [(1, "line")]
    assert q("Re2O 하고 O2Derm") == []  # 이름 속 숫자
    assert q("클라리티2 레이저", exclude=["클라리티2"]) == []
