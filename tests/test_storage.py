
import unittest
import os
import tempfile

from trie import Trie
from storage import save_trie, load_trie


class TestStorage(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.file_path = os.path.join(
            self.temp_dir.name, "words.txt"
        )

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_save_and_load(self):
        trie = Trie()
        trie.insert("hello", 5)
        trie.insert("world", 3)

        save_trie(trie, self.file_path)
        restored = load_trie(self.file_path)

        self.assertEqual(
            restored.collect_words(),
            trie.collect_words()
        )

    def test_load_empty_file(self):
        open(self.file_path, "w", encoding="utf-8").close()

        trie = load_trie(self.file_path)

        self.assertEqual(trie.count_words(), 0)
        self.assertEqual(trie.collect_words(), [])

    def test_load_missing_file(self):
        with self.assertRaises(FileNotFoundError):
            load_trie(self.file_path)

    def test_ignore_invalid_lines(self):
        with open(self.file_path, "w", encoding="utf-8") as file:
            file.write("hello\t5\n")
            file.write("invalid_line\n")
            file.write("world\tabc\n")
            file.write("python\t-2\n")
            file.write("computer\t3\n")

        trie = load_trie(self.file_path)

        self.assertEqual(trie.search("hello"), True)
        self.assertEqual(trie.search("computer"), True)
        self.assertFalse(trie.search("world"))
        self.assertFalse(trie.search("python"))

    def test_duplicate_words_are_summed(self):
        with open(self.file_path, "w", encoding="utf-8") as file:
            file.write("hello\t3\n")
            file.write("hello\t5\n")

        trie = load_trie(self.file_path)

        self.assertEqual(
            trie.collect_words(),
            [("hello", 8)]
        )


if __name__ == "__main__":
    unittest.main()
