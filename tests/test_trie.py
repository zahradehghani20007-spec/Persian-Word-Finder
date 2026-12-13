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


if __name__ == "__main__":
    unittest.main()