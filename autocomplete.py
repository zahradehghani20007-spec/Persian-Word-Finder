"""Frequency-ranked prefix completion using a custom min-heap."""

from normalizer import normalize
from heap import CustomHeap


class Autocomplete:
    def __init__(self, trie):
        self.trie = trie

    def _find_prefix_node(self, prefix):
        current = self.trie.root

        for char in prefix:
            child = current.children.search(char)
            if child is None:
                return None
            current = child

        return current

    def _collect_top_words(self, node, path, k, heap):
        """Traverse descendants while retaining only the best k entries."""
        if node.is_word:
            word = "".join(path)
            item = (node.frequency, word)

            if heap.size() < k:
                heap.push(item)
            elif item > heap.peek():
                heap.pop()
                heap.push(item)

        current = node.children.head
        while current is not None:
            child = current.data
            path.append(child.char)
            self._collect_top_words(child, path, k, heap)
            path.pop()
            current = current.next

    def complete(self, prefix, k=5):
        if not isinstance(k, int) or isinstance(k, bool):
            raise TypeError("K must be an integer")
        if k <= 0:
            return []

        prefix = normalize(prefix)
        node = self._find_prefix_node(prefix)
        if node is None:
            return []

        heap = CustomHeap(is_min=True)
        self._collect_top_words(node, list(prefix), k, heap)

        results = []
        while not heap.is_empty():
            frequency, word = heap.pop()
            results.append((word, frequency))

        results.reverse()
        return results
