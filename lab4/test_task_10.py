import pytest


def divide_elements(numbers: list[float], divisor: float) -> list[float]:
    if divisor == 0:
        raise ValueError("Делитель не может быть равен нулю.")
    return [num / divisor for num in numbers]


# --- Тесты (pytest) ---


def test_positive_numbers():
    assert divide_elements([10, 20, 30], 10) == [1.0, 2.0, 3.0]


def test_negative_numbers():
    assert divide_elements([-10, 20, -30], -5) == [2.0, -4.0, 6.0]


def test_float_numbers():
    result = divide_elements([1.5, 3.0, 4.5], 1.5)
    assert result == pytest.approx([1.0, 2.0, 3.0])

    result_float_div = divide_elements([1, 2], 0.5)
    assert result_float_div == pytest.approx([2.0, 4.0])


def test_empty_list():
    assert divide_elements([], 5) == []


def test_division_by_zero_raises_value_error():
    with pytest.raises(ValueError, match="Делитель не может быть равен нулю"):
        divide_elements([1, 2, 3], 0)

    with pytest.raises(ValueError):
        divide_elements([10, 20], 0.0)