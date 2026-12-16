import pytest


def is_pangram(text: str) -> bool:
    alphabet = set("abcdefghijklmnopqrstuvwxyz")
    letters_in_text = {char.lower() for char in text if "a" <= char.lower() <= "z"}
    return alphabet.issubset(letters_in_text)


# --- Тесты (pytest) ---


@pytest.mark.parametrize(
    "sentence",
    [
        "The quick brown fox jumps over the lazy dog",
        "Sphinx of black quartz, judge my vow!",
        "Pack my box with five dozen liquor jugs.",
    ],
)
def test_classic_pangrams(sentence):
    assert is_pangram(sentence) is True


@pytest.mark.parametrize(
    "sentence",
    [
        "The quick brown fox jumps over the lazy do",  # нет 'g'
        "Sphinx of black quartz, judge my vo",  # нет 'w'
        "Hello, world!",
    ],
)
def test_not_pangrams(sentence):
    assert is_pangram(sentence) is False


def test_empty_string():
    assert is_pangram("") is False


def test_only_special_chars_and_digits():
    assert is_pangram("1234567890 !@#$%^&*()_+-=") is False