import string
import pytest


def is_strong_password(password: str) -> bool:
    if len(password) < 8:
        return False

    has_upper = any(char.isupper() for char in password)
    has_lower = any(char.islower() for char in password)
    has_digit = any(char.isdigit() for char in password)
    special_chars = set(string.punctuation)
    has_special = any(char in special_chars for char in password)

    return all([has_upper, has_lower, has_digit, has_special])


# --- Тесты (pytest) ---


def test_valid_password():
    assert is_strong_password("StrongP@ss1") is True
    assert is_strong_password("Abcdef1!") is True


def test_too_short():
    assert is_strong_password("Ab1!xyz") is False  # 7 символов
    assert is_strong_password("") is False


def test_no_uppercase():
    assert is_strong_password("weakpass1!") is False


def test_no_lowercase():
    assert is_strong_password("WEAKPASS1!") is False


def test_no_digit():
    assert is_strong_password("WeakPass!@") is False


def test_no_special_char():
    assert is_strong_password("WeakPass12") is False