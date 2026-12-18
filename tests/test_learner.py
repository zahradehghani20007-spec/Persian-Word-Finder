
import unittest

from trie import Trie
from learner import Learner


class TestLearner(unittest.TestCase):

    def setUp(self):
        self.trie = Trie()
        self.trie.insert("hello", freq=2)
        self.learner = Learner(self.trie)

    def test_learn_existing_word(self):
        result = self.learner.learn("hello")

        self.assertTrue(result)
        self.assertEqual(
            self.trie.collect_words(),
            [("hello", 3)]
        )

    def test_learn_invalid_word(self):
        result = self.learner.learn("world")

        self.assertFalse(result)
        self.assertEqual(
            self.trie.collect_words(),
            [("hello", 2)]
        )

    def test_learn_non_string(self):
        result = self.learner.learn(123)

        self.assertFalse(result)
        self.assertEqual(
            self.trie.collect_words(),
            [("hello", 2)]
        )

    def test_learn_normalized_word(self):
        trie = Trie()
        trie.insert("علی", freq=2)
        learner = Learner(trie)

        # Arabic Yeh should be normalized to Persian Yeh
        result = learner.learn("علي")

        self.assertTrue(result)
        self.assertEqual(trie.collect_words(), [("علی", 3)])


if __name__ == "__main__":
    unittest.main()
