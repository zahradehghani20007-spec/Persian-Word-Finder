"""UTF-8 persistence for Trie words and their frequencies."""

import os

from trie import Trie
from normalizer import normalize


def save_trie(trie, file_path):
    """Save all words as tab-separated word/frequency records."""
    file_path = os.fspath(file_path)
    parent = os.path.dirname(os.path.abspath(file_path))
    os.makedirs(parent, exist_ok=True)

    # Write to a temporary file first so an interrupted save is less likely
    # to leave a partially written persistence file.
    temporary_path = file_path + ".tmp"
    try:
        with open(temporary_path, "w", encoding="utf-8", newline="\n") as file:
            for word, frequency in trie.collect_words():
                file.write(f"{word}\t{frequency}\n")
        os.replace(temporary_path, file_path)
    finally:
        if os.path.exists(temporary_path):
            os.remove(temporary_path)


def load_trie(file_path):
    """Load valid records; malformed lines are skipped safely."""
    trie = Trie()

    with open(file_path, "r", encoding="utf-8") as file:
        for line in file:
            line = line.rstrip("\r\n")
            parts = line.split("\t")
            if len(parts) != 2:
                continue

            word, frequency_text = parts
            word = normalize(word)
            if not word:
                continue

            try:
                frequency = int(frequency_text)
            except ValueError:
                continue

            if frequency <= 0:
                continue

            trie.insert(word, freq=frequency)

    return trie
