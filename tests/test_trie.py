
import unittest
from trie import Trie, TrieNode
from linked_list import SortedLinkedList


class TestTrieNode(unittest.TestCase):

    def test_create_trie_node(self):
        node = TrieNode("ب")

        self.assertEqual(node.char, "ب")
        self.assertIsInstance(node.children, SortedLinkedList)
        self.assertFalse(node.is_word)
        self.assertEqual(node.frequency, 0)

    def test_create_root(self):
        trie = Trie()

        self.assertIsInstance(trie.root, TrieNode)
        self.assertEqual(trie.root.char, "")
        self.assertFalse(trie.root.is_word)
        self.assertEqual(trie.root.frequency, 0)

    def test_insert_children(self):
        parent = TrieNode()

        parent.children.insert(TrieNode("پ"))
        parent.children.insert(TrieNode("ا"))
        parent.children.insert(TrieNode("ب"))

        children = parent.children.traverse()

        self.assertEqual(
            [child.char for child in children],
            ["ا", "ب", "پ"]
        )

    def test_node_word_status(self):
        node = TrieNode("ت")

        node.is_word = True

        self.assertTrue(node.is_word)

    def test_node_frequency(self):
        node = TrieNode("ب")

        node.frequency = 5

        self.assertEqual(node.frequency, 5)


class TestTrieInsert(unittest.TestCase):

    def test_insert_single_word(self):
        trie = Trie()
        result = trie.insert("car")

        self.assertTrue(result)

        node_c = trie.root.children.search("c")
        node_a = node_c.children.search("a")
        node_r = node_a.children.search("r")

        self.assertIsNotNone(node_r)
        self.assertTrue(node_r.is_word)
        self.assertEqual(node_r.frequency, 1)

    def test_insert_multiple_words(self):
        trie = Trie()

        trie.insert("car")
        trie.insert("cat")
        trie.insert("can")

        node_c = trie.root.children.search("c")
        node_a = node_c.children.search("a")

        self.assertTrue(node_a.children.search("r").is_word)
        self.assertTrue(node_a.children.search("t").is_word)
        self.assertTrue(node_a.children.search("n").is_word)

    def test_insert_duplicate_word(self):
        trie = Trie()

        trie.insert("book")
        trie.insert("book")

        node = trie.root.children.search("b")
        node = node.children.search("o")
        node = node.children.search("o")
        node = node.children.search("k")

        self.assertTrue(node.is_word)
        self.assertEqual(node.frequency, 2)

    def test_insert_custom_frequency(self):
        trie = Trie()
        trie.insert("hello", freq=5)

        node = trie.root.children.search("h")
        node = node.children.search("e")
        node = node.children.search("l")
        node = node.children.search("l")
        node = node.children.search("o")

        self.assertEqual(node.frequency, 5)

    def test_insert_empty_word(self):
        trie = Trie()
        result = trie.insert("")

        self.assertFalse(result)
        self.assertTrue(trie.root.children.is_empty())

    def test_insert_non_string(self):
        trie = Trie()

        with self.assertRaises(TypeError):
            trie.insert(123)


class TestTrieSearch(unittest.TestCase):

    def test_search_existing_word(self):
        trie = Trie()
        trie.insert("computer")

        self.assertTrue(trie.search("computer"))

    def test_search_missing_word(self):
        trie = Trie()
        trie.insert("computer")

        self.assertFalse(trie.search("science"))

    def test_search_prefix_only(self):
        trie = Trie()
        trie.insert("computer")

        self.assertFalse(trie.search("comp"))

    def test_search_empty_word(self):
        trie = Trie()

        self.assertFalse(trie.search(""))

    def test_search_non_string(self):
        trie = Trie()

        with self.assertRaises(TypeError):
            trie.search(123)
            
class TestTrieStartsWith(unittest.TestCase):

    def test_valid_prefix(self):
        trie = Trie()
        trie.insert("computer")

        self.assertTrue(trie.starts_with("comp"))

    def test_prefix_is_not_word(self):
        trie = Trie()
        trie.insert("computer")

        self.assertTrue(trie.starts_with("comp"))
        self.assertFalse(trie.search("comp"))

    def test_invalid_prefix(self):
        trie = Trie()
        trie.insert("computer")

        self.assertFalse(trie.starts_with("science"))

    def test_empty_prefix(self):
        trie = Trie()

        self.assertTrue(trie.starts_with(""))

    def test_non_string_prefix(self):
        trie = Trie()

        with self.assertRaises(TypeError):
            trie.starts_with(123)        


if __name__ == "__main__":
    unittest.main()
