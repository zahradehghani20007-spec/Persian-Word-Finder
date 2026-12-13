
from linked_list import SortedLinkedList


class TrieNode:
    def __init__(self, char=""):
        self.char = char
        self.children = SortedLinkedList()
        self.is_word = False
        self.frequency = 0


class Trie:
    def __init__(self):
        self.root = TrieNode()
