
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

    def insert(self, word, freq=1):
        if not isinstance(word, str):
            raise TypeError("Word must be a string")

        if word == "":
            return False

        current = self.root

        for char in word:
            child = current.children.search(char)

            if child is None:
                child = TrieNode(char)
                current.children.insert(child)

            current = child

        if current.is_word:
            current.frequency += freq
        else:
            current.is_word = True
            current.frequency = freq

        return True

    def search(self, word):
        if not isinstance(word, str):
            raise TypeError("Word must be a string")

        if word == "":
            return False

        current = self.root

        for char in word:
            child = current.children.search(char)

            if child is None:
                return False

            current = child

        return current.is_word

    def starts_with(self, prefix):
        if not isinstance(prefix, str):
            raise TypeError("Prefix must be a string")

        if prefix == "":
            return True

        current = self.root

        for char in prefix:
            child = current.children.search(char)

            if child is None:
                return False

            current = child

        return True