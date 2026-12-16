import re

from normalizer import normalize


def load_corpus(file_path):
    with open(file_path, "r", encoding="utf-8") as file:
        text = file.read()

    tokens = re.findall(r'\w+(?:\u200c\w+)*', text)

    normalized_tokens = []

    for token in tokens:
        word = normalize(token)

        if word:
            normalized_tokens.append(word)

    return normalized_tokens


def load_corpus_into_trie(file_path, trie):
    words = load_corpus(file_path)

    for word in words:
        trie.insert(word)

    return len(words)