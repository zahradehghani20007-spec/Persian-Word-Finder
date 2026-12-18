import unittest

from trie import Trie
from spell_suggest import SpellSuggester


class TestSpellSuggester(unittest.TestCase):
    def setUp(self):
        self.trie = Trie()
        self.suggester = SpellSuggester(self.trie)

    def test_deletion(self):
        self.trie.insert("کتاب", 3)
        self.assertIn(("کتاب", 3), self.suggester.suggest("کتابب"))

    def test_insertion(self):
        self.trie.insert("کتاب", 3)
        self.assertIn(("کتاب", 3), self.suggester.suggest("کتا"))

    def test_replacement(self):
        self.trie.insert("زندگی", 4)
        self.assertIn(("زندگی", 4), self.suggester.suggest("زندگب"))

    def test_transposition(self):
        self.trie.insert("کتاب", 3)
        self.assertIn(("کتاب", 3), self.suggester.suggest("کتبا"))

    def test_duplicate_suggestions(self):
        self.trie.insert("کتاب", 3)
        results = self.suggester.suggest("کتااب")
        self.assertEqual(results.count(("کتاب", 3)), 1)

    def test_correct_word(self):
        self.trie.insert("کتاب", 3)
        self.assertEqual(self.suggester.suggest("کتاب"), [])

    def test_empty_input(self):
        self.assertEqual(self.suggester.suggest(""), [])

    def test_frequency_order(self):
        self.trie.insert("کتاب", 2)
        self.trie.insert("کتار", 5)
        results = self.suggester.suggest("کتا")
        self.assertEqual(results[0], ("کتار", 5))
        self.assertEqual(results[1], ("کتاب", 2))

    def test_arabic_input_is_normalized(self):
        self.trie.insert("علی", 4)
        self.assertIn(("علی", 4), self.suggester.suggest("عليي"))

    def test_non_string_input(self):
        with self.assertRaises(TypeError):
            self.suggester.suggest(123)

    def test_empty_trie(self):
        self.assertEqual(self.suggester.suggest("سلام"), [])


if __name__ == "__main__":
    unittest.main()
