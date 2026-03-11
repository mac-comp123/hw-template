from hw5.vote.src.helpers import read_csv
from hw5.vote.src.helpers import convert_fields_to_int
from hw5.vote.src.helpers import voter_turnout
from math import isclose


def read_test_table():
    fields, table = read_csv("hw5/vote/test/test_data.csv")
    convert_fields_to_int(table, ["Total citizen population", "Total voted"])
    return fields, table


def voter_turnout_generic(age_group, expected):
    fields, table = read_test_table()

    actual = voter_turnout(table, age_group)
    assert isclose(actual, expected, abs_tol=1e-8)


def test_voter_turnout_noAge():
    age_group = "no age"
    expected = 0
    voter_turnout_generic(age_group, expected)


def test_voter_turnout_1to2():
    age_group = "1 to 2"
    expected = 40.00
    voter_turnout_generic(age_group, expected)


def test_voter_turnout_3to4():
    age_group = "3 to 4"
    expected = 42.86
    voter_turnout_generic(age_group, expected)


def test_voter_turnout_5to6():
    age_group = "5 to 6"
    expected = 71.43
    voter_turnout_generic(age_group, expected)


def test_voter_turnout_7to8():
    age_group = "7 to 8"
    expected = 64.29
    voter_turnout_generic(age_group, expected)


def test_voter_turnout_9plus():
    age_group = "9+"
    expected = 66.67
    voter_turnout_generic(age_group, expected)


