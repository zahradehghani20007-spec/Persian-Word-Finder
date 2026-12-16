from trie import Trie
from normalizer import normalize


def main():
    trie = Trie()

    print("Persian Word Finder")
    print("-------------------")

    while True:
        command = input(
            "\nEnter command (insert/search/prefix/delete/normalize/exit): "
        ).strip().lower()

        if command == "exit":
            print("Goodbye!")
            break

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