"""
Unit tests for functionS in the ngram_builder module

To activate pytest on Pycharm follow these steps:
> go to Pycharm Settings
> Expand Tools
> Click Python Integrated Tools
> Under Testing section: Default test runner, select pytest
> Click Fix to install the module if prompted

@author: Amin G. Alhashim (aalhashi@macalester.edu)
"""

from hw4.ngram.src.ngram_builder import build_ngram


def test_build_ngram_return_str():
    words = ["this", "is", "test"]

    for n in range(1, 3):
        model = build_ngram(words, n)
        assert type(model) is dict
        assert len(model) == len(words) - n + 1
        for token in model:
            assert type(token) is tuple
            assert len(token) == n
            assert type(model[token]) is int


def test_build_ngram_empty_words():
    words = []

    for n in range(1, 3):
        model = build_ngram(words, n)
        assert len(model) == 0


def test_build_ngram_one_word_1gram():
    words = ["python"]
    n = 1
    expected = {("python",): 1}

    model = build_ngram(words, n)
    assert model == expected


def test_build_ngram_two_dist_word_1gram():
    words = ["python", "great"]
    n = 1
    expected = {("python",): 1, ("great", ): 1}

    model = build_ngram(words, n)
    assert model == expected


def test_build_ngram_two_same_word_1gram():
    words = ["python", "python"]
    n = 1
    expected = {("python",): 2}

    model = build_ngram(words, n)
    assert model == expected


def test_build_ngram_two_dist_word_2gram():
    words = ["python", "great"]
    n = 2
    expected = {("python", "great"): 1}

    model = build_ngram(words, n)
    assert model == expected


def test_build_ngram_two_same_word_2gram():
    words = ["python", "python"]
    n = 2
    expected = {("python", "python"): 1}

    model = build_ngram(words, n)
    assert model == expected


# TODO: write your unit tests below
