import os
import tempfile
import unittest

from trie import Trie
from storage import save_trie, load_trie


class TestStorage(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.file_path = os.path.join(self.temp_dir.name, "nested", "words.txt")

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_save_and_load(self):
        trie = Trie()
        trie.insert("hello", 5)
        trie.insert("world", 3)
        save_trie(trie, self.file_path)
        restored = load_trie(self.file_path)
        self.assertEqual(restored.collect_words(), trie.collect_words())

    def test_load_empty_file(self):
        os.makedirs(os.path.dirname(self.file_path), exist_ok=True)
        open(self.file_path, "w", encoding="utf-8").close()
        trie = load_trie(self.file_path)
        self.assertEqual(trie.count_words(), 0)
        self.assertEqual(trie.collect_words(), [])

    def test_load_missing_file(self):
        with self.assertRaises(FileNotFoundError):
            load_trie(self.file_path)

    def test_ignore_invalid_lines(self):
        os.makedirs(os.path.dirname(self.file_path), exist_ok=True)
        with open(self.file_path, "w", encoding="utf-8") as file:
            file.write("hello\t5\ninvalid_line\nworld\tabc\npython\t-2\ncomputer\t3\n")
        trie = load_trie(self.file_path)
        self.assertTrue(trie.search("hello"))
        self.assertTrue(trie.search("computer"))
        self.assertFalse(trie.search("world"))
        self.assertFalse(trie.search("python"))

    def test_duplicate_words_are_summed(self):
        os.makedirs(os.path.dirname(self.file_path), exist_ok=True)
        with open(self.file_path, "w", encoding="utf-8") as file:
            file.write("hello\t3\nhello\t5\n")
        trie = load_trie(self.file_path)
        self.assertEqual(trie.collect_words(), [("hello", 8)])

    def test_normalizes_loaded_words(self):
        os.makedirs(os.path.dirname(self.file_path), exist_ok=True)
        with open(self.file_path, "w", encoding="utf-8") as file:
            file.write("علي\t2\n")
        self.assertEqual(load_trie(self.file_path).collect_words(), [("علی", 2)])

    def test_save_creates_parent_directory_and_no_temp_remains(self):
        trie = Trie()
        trie.insert("سلام", 2)
        save_trie(trie, self.file_path)
        self.assertTrue(os.path.isfile(self.file_path))
        self.assertFalse(os.path.exists(self.file_path + ".tmp"))


if __name__ == "__main__":
    unittest.main()
