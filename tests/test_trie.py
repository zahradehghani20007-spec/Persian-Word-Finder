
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

class TestTrieDelete(unittest.TestCase):

    def setUp(self):
        self.trie = Trie()

    def test_delete_existing_word(self):
        self.trie.insert("car")
        self.assertTrue(self.trie.delete("car"))
        self.assertFalse(self.trie.search("car"))

    def test_delete_non_existing_word(self):
        self.trie.insert("car")
        self.assertFalse(self.trie.delete("dog"))

    def test_delete_shared_path(self):
        self.trie.insert("car")
        self.trie.insert("cat")
        self.trie.insert("can")

        self.assertTrue(self.trie.delete("car"))
        self.assertFalse(self.trie.search("car"))
        self.assertTrue(self.trie.search("cat"))
        self.assertTrue(self.trie.search("can"))
        self.assertTrue(self.trie.starts_with("ca"))

    def test_delete_word_that_is_prefix(self):
        self.trie.insert("car")
        self.trie.insert("care")

        self.assertTrue(self.trie.delete("car"))
        self.assertFalse(self.trie.search("car"))
        self.assertTrue(self.trie.search("care"))

    def test_delete_word_with_prefix(self):
        self.trie.insert("car")
        self.trie.insert("care")

        self.assertTrue(self.trie.delete("care"))
        self.assertTrue(self.trie.search("car"))

    def test_delete_last_word(self):
        self.trie.insert("car")

        self.assertTrue(self.trie.delete("car"))
        self.assertFalse(self.trie.starts_with("c"))

    def test_delete_empty_word(self):
        self.assertFalse(self.trie.delete(""))

    def test_delete_frequency(self):
     self.trie.insert("car", 5)
     self.trie.insert("cart", 3)

     self.assertTrue(self.trie.delete("car"))

     node_c = self.trie.root.children.search("c")
     node_a = node_c.children.search("a")
     node_r = node_a.children.search("r")

     self.assertEqual(node_r.frequency, 0)
     self.assertFalse(node_r.is_word)
     self.assertTrue(self.trie.search("cart"))
     
     
     
     def test_count_words(self):
        self.trie.insert("car")
        self.trie.insert("cat")
        self.trie.insert("dog")

        self.assertEqual(self.trie.count_words(), 3)

    def test_count_words_empty_trie(self):
        self.assertEqual(self.trie.count_words(), 0)

    def test_count_nodes(self):
        self.trie.insert("car")
        self.trie.insert("cat")
        self.trie.insert("dog")

        self.assertEqual(self.trie.count_nodes(), 7)

    def test_count_nodes_empty_trie(self):
        self.assertEqual(self.trie.count_nodes(), 0)

    def test_collect_words(self):
        self.trie.insert("car", 3)
        self.trie.insert("cat", 2)
        self.trie.insert("dog", 5)

        result = self.trie.collect_words()

        self.assertEqual(len(result), 3)
        self.assertIn(("car", 3), result)
        self.assertIn(("cat", 2), result)
        self.assertIn(("dog", 5), result)

    def test_collect_words_empty_trie(self):
        self.assertEqual(self.trie.collect_words(), [])

    def test_frequency_after_repeated_insert(self):
        self.trie.insert("hello", 2)
        self.trie.insert("hello", 3)

        result = self.trie.collect_words()

        self.assertIn(("hello", 5), result)

    def test_count_after_delete(self):
        self.trie.insert("car")
        self.trie.insert("cat")
        self.trie.insert("dog")

        self.trie.delete("car")

        self.assertEqual(self.trie.count_words(), 2)
     
     
     

if __name__ == "__main__":
    unittest.main()
