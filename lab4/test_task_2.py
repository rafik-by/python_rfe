import unittest


def find_common_elements(list1: list, list2: list) -> list:
    set2 = set(list2)
    seen = set()
    result = []

    for item in list1:
        if item in set2 and item not in seen:
            seen.add(item)
            result.append(item)

    return result


class TestFindCommonElements(unittest.TestCase):
    def test_common_elements(self):
        self.assertEqual(find_common_elements([1, 2, 3, 4], [3, 4, 5, 6]), [3, 4])

    def test_completely_different_lists(self):
        self.assertEqual(find_common_elements([1, 2, 3], [4, 5, 6]), [])

    def test_empty_lists(self):
        self.assertEqual(find_common_elements([], []), [])
        self.assertEqual(find_common_elements([1, 2, 3], []), [])
        self.assertEqual(find_common_elements([], [1, 2, 3]), [])

    def test_duplicates_and_order(self):
        list1 = [4, 2, 2, 3, 4, 1, 5]
        list2 = [1, 4, 4, 2]
        self.assertEqual(find_common_elements(list1, list2), [4, 2, 1])


if __name__ == "__main__":
    unittest.main()