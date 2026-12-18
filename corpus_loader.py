"""Load Unicode words from a UTF-8 corpus."""

import unicodedata

from normalizer import normalize


def _is_word_character(char):
    """Letters and combining marks are part of a token; digits are not."""
    return unicodedata.category(char)[0] in {"L", "M"}


def _tokenize(text):
    """Yield letter-based tokens, preserving internal Persian ZWNJ."""
    token = []
    length = len(text)

    for index, char in enumerate(text):
        if _is_word_character(char):
            token.append(char)
        elif (
            char == "\u200c"
            and token
            and index + 1 < length
            and _is_word_character(text[index + 1])
        ):
            token.append(char)
        else:
            if token:
                yield "".join(token)
                token.clear()

    if token:
        yield "".join(token)


def load_corpus(file_path):
    """Read and normalize all words from a UTF-8 text file."""
    with open(file_path, "r", encoding="utf-8") as file:
        text = file.read()

    normalized_tokens = []
    for token in _tokenize(text):
        word = normalize(token)
        if word:
            normalized_tokens.append(word)

    return normalized_tokens


def load_corpus_into_trie(file_path, trie):
    """Insert every corpus token and return the total token count."""
    words = load_corpus(file_path)

    for word in words:
        trie.insert(word)

    return len(words)
