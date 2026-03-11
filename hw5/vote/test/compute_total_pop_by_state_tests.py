from hw5.vote.src.helpers import read_csv
from hw5.vote.src.helpers import convert_fields_to_int
from hw5.vote.src.helpers import compute_total_pop_by_state


def read_test_table():
    fields, table = read_csv("hw5/vote/test/test_data.csv")
    convert_fields_to_int(table, ["Total population"])
    return fields, table


def compute_total_pop_by_state_generic(state, expected):
    fields, table = read_test_table()

    actual = compute_total_pop_by_state(table, state)
    assert actual == expected


def test_compute_total_pop_by_state_NOSTATE():
    state = "NOSTATE"
    expected = 0
    compute_total_pop_by_state_generic(state, expected)


def test_compute_total_pop_by_state_STATE1():
    state = "TSTATE1"
    expected = 3800
    compute_total_pop_by_state_generic(state, expected)


def test_compute_total_pop_by_state_STATE2():
    state = "TSTATE2"
    expected = 600
    compute_total_pop_by_state_generic(state, expected)
