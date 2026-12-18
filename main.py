
from trie import Trie
from normalizer import normalize
from corpus_loader import load_corpus_into_trie
from autocomplete import Autocomplete
from spell_suggest import SpellSuggester


def main():
    trie = Trie()
    autocomplete = Autocomplete(trie)
    suggester = SpellSuggester(trie)

    print("Persian Word Finder")
    print("-------------------")

    while True:
        command = input(
            "\nEnter command "
            "(insert/search/prefix/delete/normalize/load/complete/suggest/exit): "
        ).strip().lower()

        if command == "exit":
            print("Goodbye!")
            break

        if command == "load":
            file_path = input("Enter corpus file path: ").strip()

            try:
                total = load_corpus_into_trie(file_path, trie)

                print("Corpus loaded successfully.")
                print("Total tokens:", total)
                print("Unique words:", trie.count_words())

            except FileNotFoundError:
                print("File not found!")

            continue

        if command == "complete":
            prefix = input("Enter prefix: ")
            k = input("Enter number of suggestions (K): ")

            try:
                k = int(k)
            except ValueError:
                print("K must be an integer!")
                continue

            results = autocomplete.complete(prefix, k)

            if not results:
                print("No suggestions found.")
            else:
                for word, frequency in results:
                    print(f"{word} - Frequency: {frequency}")

            continue

        if command == "suggest":
            word = input("Enter your word: ")
            results = suggester.suggest(word)

            if not results:
                print("No suggestions found.")
            else:
                for candidate, frequency in results:
                    print(f"{candidate} - Frequency: {frequency}")

            continue

        if command not in [
            "insert", "search", "prefix", "delete", "normalize"
        ]:
            print("Invalid command!")
            continue

        text = input("Enter your word: ")
        word = normalize(text)

        if command == "insert":
            trie.insert(word)
            print("Word inserted.")

        elif command == "search":
            print(trie.search(word))

        elif command == "prefix":
            print(trie.starts_with(word))

        elif command == "delete":
            print(trie.delete(word))

        elif command == "normalize":
            print(word)


if __name__ == "__main__":
    main()
