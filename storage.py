
from trie import Trie
from normalizer import normalize


def save_trie(trie, file_path):
    with open(file_path, "w", encoding="utf-8") as file:
        for word, frequency in trie.collect_words():
            file.write(f"{word}\t{frequency}\n")


def load_trie(file_path):
    trie = Trie()

    with open(file_path, "r", encoding="utf-8") as file:
        for line in file:
            parts = line.strip().split("\t")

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
