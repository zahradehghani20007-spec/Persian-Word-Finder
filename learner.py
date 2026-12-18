
from normalizer import normalize


class Learner:
    def __init__(self, trie):
        self.trie = trie

    def learn(self, word):
        if not isinstance(word, str):
            return False

        word = normalize(word)

        if not self.trie.search(word):
            return False

        self.trie.insert(word, freq=1)

        return True
