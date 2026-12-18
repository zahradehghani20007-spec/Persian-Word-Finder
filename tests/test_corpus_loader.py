import os
import tempfile
import unittest

from corpus_loader import load_corpus, load_corpus_into_trie
from trie import Trie


class TestCorpusLoader(unittest.TestCase):
    def create_temp_file(self, text):
        temp = tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", delete=False)
        temp.write(text)
        temp.close()
        self.addCleanup(os.remove, temp.name)
        return temp.name

    def test_empty_file(self):
        self.assertEqual(load_corpus(self.create_temp_file("")), [])

    def test_one_word(self):
        self.assertEqual(load_corpus(self.create_temp_file("سلام")), ["سلام"])

    def test_multiple_words(self):
        self.assertEqual(load_corpus(self.create_temp_file("سلام دنیا")), ["سلام", "دنیا"])

    def test_repeated_words(self):
        path = self.create_temp_file("سلام سلام دنیا")
        trie = Trie()
        self.assertEqual(load_corpus_into_trie(path, trie), 3)
        self.assertEqual(dict(trie.collect_words()), {"سلام": 2, "دنیا": 1})

    def test_punctuation(self):
        self.assertEqual(load_corpus(self.create_temp_file("سلام، دنیا! خوبی؟")), ["سلام", "دنیا", "خوبی"])

    def test_normalization(self):
        self.assertEqual(load_corpus(self.create_temp_file("ي ك")), ["ی", "ک"])

    def test_zwnj_preserved(self):
        self.assertEqual(load_corpus(self.create_temp_file("می‌روم")), ["می‌روم"])

    def test_digits_and_underscores_are_separators(self):
        self.assertEqual(load_corpus(self.create_temp_file("سلام123 دنیا_test ۱۲۳")), ["سلام", "دنیا", "test"])

    def test_diacritic_does_not_split_word(self):
        self.assertEqual(load_corpus(self.create_temp_file("سَلامٌ")), ["سلام"])

    def test_leading_and_trailing_zwnj_are_not_included(self):
        self.assertEqual(load_corpus(self.create_temp_file("\u200cسلام دنیا\u200c")), ["سلام", "دنیا"])


if __name__ == "__main__":
    unittest.main()
