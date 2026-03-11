from hw5.vote.src.helpers import read_csv
from hw5.vote.src.helpers import convert_fields_to_int
from hw5.vote.src.helpers import pop_more_than


def read_test_table():
    fields, table = read_csv("hw5/vote/test/test_data.csv")
    convert_fields_to_int(table, ["Total population"])
    return fields, table


def pop_more_than_generic(pop_val, expected):
    fields, table = read_test_table()

    actual = pop_more_than(table, pop_val)
    assert actual == expected


def test_pop_more_than_0():
    pop_val = 0
    expected = {"TSTATE1", "TSTATE2"}
    pop_more_than_generic(pop_val, expected)


def test_pop_more_than_1000():
    pop_val = 1000
    expected = {"TSTATE1"}
    pop_more_than_generic(pop_val, expected)


def test_pop_more_than_5000():
    pop_val = 5000
    expected = set()
    pop_more_than_generic(pop_val, expected)



