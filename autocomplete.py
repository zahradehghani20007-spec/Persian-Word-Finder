from normalizer import normalize
from heap import CustomHeap


class Autocomplete:
    def __init__(self, trie):
        self.trie = trie

    def _find_prefix_node(self, prefix):
        prefix = normalize(prefix)

        current = self.trie.root

        for char in prefix:
            child = current.children.search(char)

            if child is None:
                return None

            current = child

        return current

    def _collect_words(self, node, path, result):
        if node.is_word:
            result.append(("".join(path), node.frequency))

        current = node.children.head

        while current is not None:
            child = current.data

            path.append(child.char)

            self._collect_words(child, path, result)

            path.pop()

            current = current.next

    def complete(self, prefix, k=5):
        if k <= 0:
            return []

        prefix = normalize(prefix)

        node = self._find_prefix_node(prefix)

        if node is None:
            return []

        candidates = []

        self._collect_words(node, list(prefix), candidates)

        heap = CustomHeap(is_min=True)

        for word, frequency in candidates:
            item = (frequency, word)

            if heap.size() < k:
                heap.push(item)

            elif item > heap.peek():
                heap.pop()
                heap.push(item)

        top_words = []

        while not heap.is_empty():
            frequency, word = heap.pop()
            top_words.append((word, frequency))

        top_words.reverse()

        return top_words