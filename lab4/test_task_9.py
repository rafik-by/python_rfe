import string
import pytest


def word_frequency(text: str) -> dict[str, int]:
    punctuation_chars = string.punctuation + "«»—–…"
    counts = {}

    for raw_word in text.split():
        cleaned = raw_word.strip(punctuation_chars).lower()
        if cleaned:
            counts[cleaned] = counts.get(cleaned, 0) + 1

    return counts


# --- Тесты с фикстурами (pytest) ---


@pytest.fixture
def sample_text() -> str:
    return "Cat, dog, cat! Big CAT? Small dog... And a cat."


@pytest.fixture
def russian_text() -> str:
    return "Привет, мир! «Мир» — это слово; привет."


def test_case_and_punctuation(sample_text):
    expected = {
        "cat": 3,
        "dog": 2,
        "big": 1,
        "small": 1,
        "and": 1,
        "a": 1,
    }
    assert word_frequency(sample_text) == expected


def test_russian_punctuation(russian_text):
    expected = {
        "привет": 2,
        "мир": 2,
        "это": 1,
        "слово": 1,
    }
    assert word_frequency(russian_text) == expected


def test_empty_and_punctuation_only():
    assert word_frequency("") == {}
    assert word_frequency("   ") == {}
    assert word_frequency("!!! ... ??? --- ") == {}