from hw5.vote.src.helpers import read_csv
from hw5.vote.src.helpers import convert_fields_to_int
from hw5.vote.src.helpers import voters_more_than_500


def read_test_table():
    fields, table = read_csv("hw5/vote/test/test_data.csv")
    convert_fields_to_int(table, ["Total voted"])
    return fields, table


def voters_more_than_500_generic(age_group, expected):
    fields, table = read_test_table()

    actual = voters_more_than_500(table, age_group)
    assert actual == expected


def test_voters_more_than_500_noAge():
    age_group = "no age"
    expected = set()
    voters_more_than_500_generic(age_group, expected)


def test_voters_more_than_500_1to2():
    age_group = "1 to 2"
    expected = set()
    voters_more_than_500_generic(age_group, expected)


def test_voters_more_than_500_3to4():
    age_group = "3 to 4"
    expected = set()
    voters_more_than_500_generic(age_group, expected)


def test_voters_more_than_500_5to6():
    age_group = "5 to 6"
    expected = set()
    voters_more_than_500_generic(age_group, expected)


def test_voters_more_than_500_7to8():
    age_group = "7 to 8"
    expected = {"TSTATE1"}
    voters_more_than_500_generic(age_group, expected)


def test_voters_more_than_500_9plus():
        age_group = "9+"
        expected = set()
        voters_more_than_500_generic(age_group, expected)
