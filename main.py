from trie import Trie
from normalizer import normalize
from corpus_loader import load_corpus_into_trie


def main():
    trie = Trie()

    print("Persian Word Finder")
    print("-------------------")

    while True:
        command = input(
            "\nEnter command "
            "(insert/search/prefix/delete/normalize/load/exit): "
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