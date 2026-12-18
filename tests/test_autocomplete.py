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
        self.assertEqual(self.ac.complete("دا", 2), [("دانشگاه", 10), ("دانشمند", 8)])

    def test_invalid_prefix(self):
        self.assertEqual(self.ac.complete("xyz"), [])

    def test_empty_prefix(self):
        self.assertEqual(len(self.ac.complete("", 10)), 5)

    def test_k_one(self):
        self.assertEqual(self.ac.complete("دا", 1), [("دانشگاه", 10)])

    def test_k_larger_than_results(self):
        self.assertEqual(len(self.ac.complete("دا", 100)), 4)

    def test_equal_frequencies(self):
        self.trie.insert("داده", 10)
        result = self.ac.complete("دا", 2)
        self.assertEqual(len(result), 2)
        self.assertEqual([item[1] for item in result], [10, 10])

    def test_unnormalized_persian_input(self):
        self.assertIn(("کتاب", 7), self.ac.complete("ك", 5))

    def test_zero_and_negative_k(self):
        self.assertEqual(self.ac.complete("دا", 0), [])
        self.assertEqual(self.ac.complete("دا", -1), [])

    def test_non_integer_k(self):
        with self.assertRaises(TypeError):
            self.ac.complete("دا", 2.5)

    def test_boolean_k(self):
        with self.assertRaises(TypeError):
            self.ac.complete("دا", True)

    def test_non_string_prefix(self):
        with self.assertRaises(TypeError):
            self.ac.complete(123)


if __name__ == "__main__":
    unittest.main()
