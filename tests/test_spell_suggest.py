
import unittest

from trie import Trie
from spell_suggest import SpellSuggester


class TestSpellSuggester(unittest.TestCase):

    def setUp(self):
        self.trie = Trie()
        self.suggester = SpellSuggester(self.trie)

    def test_deletion(self):
        self.trie.insert("کتاب", 3)

        results = self.suggester.suggest("کتابب")

        self.assertIn(("کتاب", 3), results)

    def test_insertion(self):
        self.trie.insert("کتاب", 3)

        results = self.suggester.suggest("کتا")

        self.assertIn(("کتاب", 3), results)

    def test_replacement(self):
        self.trie.insert("زندگی", 4)

        results = self.suggester.suggest("زندگب")

        self.assertIn(("زندگی", 4), results)

    def test_transposition(self):
        self.trie.insert("کتاب", 3)

        results = self.suggester.suggest("کتبا")

        self.assertIn(("کتاب", 3), results)

    def test_duplicate_suggestions(self):
        self.trie.insert("کتاب", 3)

        results = self.suggester.suggest("کتااب")

        self.assertEqual(results.count(("کتاب", 3)), 1)

    def test_correct_word(self):
        self.trie.insert("کتاب", 3)

        results = self.suggester.suggest("کتاب")

        self.assertEqual(results, [])

    def test_empty_input(self):
        results = self.suggester.suggest("")

        self.assertEqual(results, [])

    def test_frequency_order(self):
        self.trie.insert("کتاب", 2)
        self.trie.insert("کتار", 5)

        results = self.suggester.suggest("کتا")

        self.assertEqual(results[0], ("کتار", 5))
        self.assertEqual(results[1], ("کتاب", 2))


if __name__ == "__main__":
    unittest.main()
