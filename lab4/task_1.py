import unittest


def count_vowels(text: str) -> int:
    vowels = "aeiouyаеёиоуыэюяAEIOUYАЕЁИОУЫЭЮЯ"
    return sum(1 for char in text if char in vowels)


class TestCountVowels(unittest.TestCase):
    def test_empty_string(self):
        self.assertEqual(count_vowels(""), 0)

    def test_no_vowels(self):
        self.assertEqual(count_vowels("bcdfg клмнпрст"), 0)

    def test_mixed_case(self):
        self.assertEqual(count_vowels("HeLlO ПрИвЕт"), 4)

    def test_numbers_and_punctuation(self):
        self.assertEqual(count_vowels("Python 3.12! Тест №1?"), 3)

    def test_only_vowels(self):
        self.assertEqual(count_vowels("aeiou аеёиоуыэюя"), 15)


if __name__ == "__main__":
    unittest.main()