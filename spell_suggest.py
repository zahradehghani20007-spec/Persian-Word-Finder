"""Generate and rank one-edit spelling suggestions for Trie words."""

from normalizer import normalize
from heap import CustomHeap
from trie import Trie


class SpellSuggester:
    def __init__(self, trie):
        self.trie = trie

    def _get_alphabet(self):
        """Return sorted unique characters occurring in the Trie, without set."""
        chars = []
        stack = [self.trie.root]

        while stack:
            node = stack.pop()
            current = node.children.head
            while current is not None:
                child = current.data
                chars.append(child.char)
                stack.append(child)
                current = current.next

        chars.sort()
        alphabet = []
        previous = None
        for char in chars:
            if char != previous:
                alphabet.append(char)
                previous = char

        return alphabet

    def _generate_candidates(self, word, alphabet):
        """Yield candidates one edit away (delete/insert/replace/transpose)."""
        length = len(word)

        # Deletion
        for index in range(length):
            yield word[:index] + word[index + 1:]

        # Insertion
        for index in range(length + 1):
            for char in alphabet:
                yield word[:index] + char + word[index:]

        # Replacement
        for index in range(length):
            for char in alphabet:
                if char != word[index]:
                    yield word[:index] + char + word[index + 1:]

        # Adjacent transposition
        for index in range(length - 1):
            if word[index] != word[index + 1]:
                yield (
                    word[:index]
                    + word[index + 1]
                    + word[index]
                    + word[index + 2:]
                )

    def _get_frequency(self, word):
        current = self.trie.root

        for char in word:
            current = current.children.search(char)
            if current is None:
                return 0

        return current.frequency if current.is_word else 0

    def suggest(self, word):
        word = normalize(word)

        if not word or self.trie.search(word):
            return []

        alphabet = self._get_alphabet()
        if not alphabet:
            return []

        # A temporary Trie provides duplicate detection without a built-in set.
        seen = Trie()
        valid_words = []

        for candidate in self._generate_candidates(word, alphabet):
            candidate = normalize(candidate)
            if not candidate or seen.search(candidate):
                continue

            # Mark every generated candidate as seen, even if it is not a
            # dictionary word, so repeated invalid candidates are not checked
            # against the main Trie again.
            seen.insert(candidate)
            if self.trie.search(candidate):
                valid_words.append(candidate)

        heap = CustomHeap(is_min=False)
        for candidate in valid_words:
            heap.push((self._get_frequency(candidate), candidate))

        suggestions = []
        while not heap.is_empty():
            frequency, candidate = heap.pop()
            suggestions.append((candidate, frequency))

        return suggestions
