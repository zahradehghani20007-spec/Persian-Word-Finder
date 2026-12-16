import os
import tempfile
import unittest

from corpus_loader import load_corpus, load_corpus_into_trie
from trie import Trie


class TestCorpusLoader(unittest.TestCase):

    def create_temp_file(self, text):
        temp = tempfile.NamedTemporaryFile(
            mode="w",
            encoding="utf-8",
            delete=False
        )
        temp.write(text)
        temp.close()
        self.addCleanup(os.remove, temp.name)
        return temp.name

    def test_empty_file(self):
        path = self.create_temp_file("")
        self.assertEqual(load_corpus(path), [])

    def test_one_word(self):
        path = self.create_temp_file("سلام")
        self.assertEqual(load_corpus(path), ["سلام"])

    def test_multiple_words(self):
        path = self.create_temp_file("سلام دنیا")
        self.assertEqual(load_corpus(path), ["سلام", "دنیا"])

    def test_repeated_words(self):
        path = self.create_temp_file("سلام سلام دنیا")
        trie = Trie()

        total = load_corpus_into_trie(path, trie)

        self.assertEqual(total, 3)
        self.assertEqual(trie.count_words(), 2)

        words = trie.collect_words()
        frequencies = dict(words)

        self.assertEqual(frequencies["سلام"], 2)
        self.assertEqual(frequencies["دنیا"], 1)

    def test_punctuation(self):
        path = self.create_temp_file("سلام، دنیا! خوبی؟")
        self.assertEqual(
            load_corpus(path),
            ["سلام", "دنیا", "خوبی"]
        )

    def test_normalization(self):
        path = self.create_temp_file("ي ك")
        self.assertEqual(load_corpus(path), ["ی", "ک"])

    def test_zwnj_preserved(self):
        path = self.create_temp_file("می‌روم")
        self.assertEqual(load_corpus(path), ["می‌روم"])


if __name__ == "__main__":
    unittest.main()
    