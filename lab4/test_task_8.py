import pytest


def flatten_list(nested: list) -> list:
    result = []
    for item in nested:
        if isinstance(item, list):
            result.extend(flatten_list(item))
        else:
            result.append(item)
    return result


# --- Тесты (pytest) ---


def test_flat_list():
    assert flatten_list([1, 2, 3, 4]) == [1, 2, 3, 4]


def test_deeply_nested_list():
    assert flatten_list([1, [2, [3, 4], 5], 6]) == [1, 2, 3, 4, 5, 6]
    assert flatten_list([[[[1]], 2], [3, [4, [5]]]]) == [1, 2, 3, 4, 5]


def test_with_empty_sublists():
    assert flatten_list([1, [], [2, [], [3]], []]) == [1, 2, 3]
    assert flatten_list([[], [[]], [[[]]]]) == []


def test_empty_list():
    assert flatten_list([]) == []