import pytest


def group_by_length(words: list[str]) -> dict[int, list[str]]:
    grouped = {}
    for word in words:
        length = len(word)
        if length not in grouped:
            grouped[length] = []
        grouped[length].append(word)
    return grouped


# --- Тесты (pytest) ---


def test_different_lengths():
    words = ["cat", "dog", "apple", "hi", "banana", "sun"]
    expected = {
        3: ["cat", "dog", "sun"],
        5: ["apple"],
        2: ["hi"],
        6: ["banana"],
    }
    assert group_by_length(words) == expected


def test_same_lengths():
    words = ["one", "two", "six", "ten"]
    assert group_by_length(words) == {3: ["one", "two", "six", "ten"]}


def test_empty_list():
    assert group_by_length([]) == {}


def test_with_empty_strings():
    words = ["", "a", "", "bb", "c"]
    expected = {
        0: ["", ""],
        1: ["a", "c"],
        2: ["bb"],
    }
    assert group_by_length(words) == expected