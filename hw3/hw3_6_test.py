from hw3_6 import *


def test_reverseLetters_allsmallletters():
    test_str = "abcdefg"
    actual = reverseLetters(test_str)
    expected = "gfedcba"

    assert actual == expected


def test_reverseLetters_mixletters():
    test_str = "HiJkLmNoP"
    actual = reverseLetters(test_str)
    expected = "ponmlkjih"

    assert actual == expected


def test_reverseLetters_single():
    test_str = "a"
    actual = reverseLetters(test_str)
    expected = "a"

    assert actual == expected


def test_reverseLetters_empty():
    test_str = ""
    actual = reverseLetters(test_str)
    expected = ""

    assert actual == expected


def test_reverseLetters_pallarndrom():
    test_str = "Did Hannah see bees? Hannah did."
    actual = reverseLetters(test_str)
    expected = 'didhannahseebeeshannahdid'

    assert actual == expected


def test_reverseLetters_allnumbers():
    test_str = "123:456"
    actual = reverseLetters(test_str)
    expected = ""

    assert actual == expected

