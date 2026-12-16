import unittest


def compress_string(text: str) -> str:
    if not text:
        return ""

    parts = []
    current_char = text[0]
    count = 1

    for char in text[1:]:
        if char == current_char:
            count += 1
        else:
            parts.append(f"{current_char}{count}")
            current_char = char
            count = 1

    parts.append(f"{current_char}{count}")
    compressed = "".join(parts)

    return compressed if len(compressed) < len(text) else text


class TestCompressString(unittest.TestCase):
    def test_long_repeats(self):
        self.assertEqual(compress_string("aabcccccaaa"), "a2b1c5a3")
        self.assertEqual(compress_string("zzzzzz"), "z6")

    def test_no_repeats(self):
        # "abcdef" -> "a1b1c1d1e1f1" (длиннее исходной, возвращается оригинал)
        self.assertEqual(compress_string("abcdef"), "abcdef")
        # "aabb" -> "a2b2" (длина равна исходной, возвращается оригинал)
        self.assertEqual(compress_string("aabb"), "aabb")

    def test_single_character(self):
        # "a" -> "a1" (длиннее исходной, возвращается "a")
        self.assertEqual(compress_string("a"), "a")

    def test_empty_string(self):
        self.assertEqual(compress_string(""), "")


if __name__ == "__main__":
    unittest.main()