from hw5.vote.src.helpers import read_csv
from hw5.vote.src.helpers import convert_fields_to_int
from hw5.vote.src.helpers import compute_total_pop_by_age


def read_test_table():
    fields, table = read_csv("hw5/vote/test/test_data.csv")
    convert_fields_to_int(table, ["Total population"])
    return fields, table


def compute_total_pop_by_age_generic(age_group, expected):
    fields, table = read_test_table()

    actual = compute_total_pop_by_age(table, age_group)
    assert actual == expected

def test_compute_total_pop_by_age_noAge():
    age_group = "no age"
    expected = 0
    compute_total_pop_by_age_generic(age_group, expected)

def test_compute_total_pop_by_age_1to2():
    age_group = "1 to 2"
    expected = 500
    compute_total_pop_by_age_generic(age_group, expected)


def test_compute_total_pop_by_age_3to4():
    age_group = "3 to 4"
    expected = 700
    compute_total_pop_by_age_generic(age_group, expected)


def test_compute_total_pop_by_age_5to6():
    age_group = "5 to 6"
    expected = 700
    compute_total_pop_by_age_generic(age_group, expected)


def test_compute_total_pop_by_age_6to8():
    age_group = "7 to 8"
    expected = 1500
    compute_total_pop_by_age_generic(age_group, expected)


def test_compute_total_pop_by_age_9plus():
    age_group = "9+"
    expected = 1000
    compute_total_pop_by_age_generic(age_group, expected)
