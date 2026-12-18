
from normalizer import normalize
from heap import CustomHeap


class SpellSuggester:
    def __init__(self, trie):
        self.trie = trie

    def _get_alphabet(self):
        alphabet = []

        words = self.trie.collect_words()

        for word, frequency in words:
            for char in word:
                if char not in alphabet:
                    alphabet.append(char)

        return alphabet

    def _generate_candidates(self, word, alphabet):
        candidates = []

        # 1. Deletion
        for i in range(len(word)):
            candidate = word[:i] + word[i + 1:]
            candidates.append(candidate)

        # 2. Insertion
        for i in range(len(word) + 1):
            for char in alphabet:
                candidate = word[:i] + char + word[i:]
                candidates.append(candidate)

        # 3. Replacement
        for i in range(len(word)):
            for char in alphabet:
                if char != word[i]:
                    candidate = word[:i] + char + word[i + 1:]
                    candidates.append(candidate)

        # 4. Adjacent transposition
        for i in range(len(word) - 1):
            if word[i] != word[i + 1]:
                candidate = (
                    word[:i]
                    + word[i + 1]
                    + word[i]
                    + word[i + 2:]
                )
                candidates.append(candidate)

        return candidates

    def _get_frequency(self, word):
        current = self.trie.root

        for char in word:
            child = current.children.search(char)

            if child is None:
                return 0

            current = child

        if current.is_word:
            return current.frequency

        return 0

    def suggest(self, word):
        word = normalize(word)

        if word == "" or self.trie.search(word):
            return []

        alphabet = self._get_alphabet()

        candidates = self._generate_candidates(word, alphabet)

        valid_words = []

        for candidate in candidates:
            candidate = normalize(candidate)

            if candidate == "":
                continue

            if self.trie.search(candidate):
                if candidate not in valid_words:
                    valid_words.append(candidate)

        heap = CustomHeap(is_min=False)

        for candidate in valid_words:
            frequency = self._get_frequency(candidate)
            heap.push((frequency, candidate))

        suggestions = []

        while not heap.is_empty():
            frequency, candidate = heap.pop()
            suggestions.append((candidate, frequency))

        return suggestions
