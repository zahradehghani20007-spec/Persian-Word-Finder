import unittest

from trie import Trie
from autocomplete import Autocomplete


class TestAutocomplete(unittest.TestCase):

    def setUp(self):
        self.trie = Trie()

        self.trie.insert("دانش", 5)
        self.trie.insert("دانشگاه", 10)
        self.trie.insert("دانشجو", 3)
        self.trie.insert("دانشمند", 8)
        self.trie.insert("کتاب", 7)

        self.ac = Autocomplete(self.trie)

    def test_valid_prefix(self):
        result = self.ac.complete("دا", 2)

        self.assertEqual(
            result,
            [("دانشگاه", 10), ("دانشمند", 8)]
        )

    def test_invalid_prefix(self):
        self.assertEqual(self.ac.complete("xyz"), [])

    def test_empty_prefix(self):
        result = self.ac.complete("", 10)

        self.assertEqual(len(result), 5)

    def test_k_one(self):
        result = self.ac.complete("دا", 1)

        self.assertEqual(result, [("دانشگاه", 10)])

    def test_k_larger_than_results(self):
        result = self.ac.complete("دا", 100)

        self.assertEqual(len(result), 4)

    def test_equal_frequencies(self):
        self.trie.insert("داده", 10)

        result = self.ac.complete("دا", 2)

        self.assertEqual(len(result), 2)
        self.assertEqual(result[0][1], 10)
        self.assertEqual(result[1][1], 10)

    def test_unnormalized_persian_input(self):

        result = self.ac.complete("ك", 5)

        self.assertIn(("کتاب", 7), result)

    def test_zero_k(self):
        self.assertEqual(self.ac.complete("دا", 0), [])

    def test_negative_k(self):
        self.assertEqual(self.ac.complete("دا", -1), [])


if __name__ == "__main__":
    unittest.main()