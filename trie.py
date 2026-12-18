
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

        if not isinstance(freq, int) or isinstance(freq, bool):
            raise TypeError("Frequency must be an integer")

        if freq <= 0:
            raise ValueError("Frequency must be a positive integer")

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

    def delete(self, word):
        if not isinstance(word, str):
            raise TypeError("Word must be a string")

        if word == "":
            return False

        current = self.root
        path = []

        for char in word:
            child = current.children.search(char)

            if child is None:
                return False

            path.append((current, child))
            current = child

        if not current.is_word:
            return False

        current.is_word = False
        current.frequency = 0

        for parent, child in reversed(path):
            if child.is_word or not child.children.is_empty():
                break

            parent.children.delete(child.char)

        return True

    def count_words(self):
        count = 0

        def traverse(node):
            nonlocal count

            if node.is_word:
                count += 1

            current = node.children.head

            while current is not None:
                traverse(current.data)
                current = current.next

        traverse(self.root)

        return count

    def count_nodes(self):
        count = 0

        def traverse(node):
            nonlocal count

            current = node.children.head

            while current is not None:
                count += 1
                traverse(current.data)
                current = current.next

        traverse(self.root)

        return count

    def collect_words(self):
        result = []

        def traverse(node, current_word):
            if node.is_word:
                result.append((current_word, node.frequency))

            current = node.children.head

            while current is not None:
                child = current.data
                traverse(child, current_word + child.char)
                current = current.next

        traverse(self.root, "")

        return result
