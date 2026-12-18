
import os

from trie import Trie
from normalizer import normalize
from corpus_loader import load_corpus_into_trie
from autocomplete import Autocomplete
from spell_suggest import SpellSuggester
from learner import Learner
from storage import save_trie, load_trie


BASE_DIR = os.path.dirname(os.path.abspath(__file__))
STORAGE_PATH = os.path.join(
    BASE_DIR, "data", "learned_words.txt"
)


def save_data(trie):
    save_trie(trie, STORAGE_PATH)


def select_suggestion(results, learner, trie):
    if not results:
        print("No suggestions found.")
        return

    print("\nSuggestions:")

    for index, (word, frequency) in enumerate(results, start=1):
        print(f"{index}. {word} - Frequency: {frequency}")

    choice = input(
        "\nEnter suggestion number to select (0 to cancel): "
    ).strip()

    if not choice.isdigit():
        print("Please enter a valid number.")
        return

    choice = int(choice)

    if choice == 0:
        print("Selection cancelled.")
        return

    if choice < 1 or choice > len(results):
        print("Invalid suggestion number!")
        return

    selected_word = results[choice - 1][0]

    if learner.learn(selected_word):
        save_data(trie)
        print(f"Selected word: {selected_word}")
        print("Word frequency increased.")
        print("Changes saved successfully.")
    else:
        print("Could not learn the selected word.")


def main():

    try:
        trie = load_trie(STORAGE_PATH)
        print("Saved data loaded successfully.")

    except FileNotFoundError:
        trie = Trie()
        print("No saved data found. Starting with an empty Trie.")

    autocomplete = Autocomplete(trie)
    suggester = SpellSuggester(trie)
    learner = Learner(trie)

    print("\nPersian Word Finder")
    print("-------------------")

    while True:

        command = input(
            "\nEnter command "
            "(insert/search/prefix/delete/normalize/"
            "load/complete/suggest/stats/exit): "
        ).strip().lower()

        if command == "exit":
            save_data(trie)
            print("Data saved successfully.")
            print("Goodbye!")
            break

        elif command == "load":

            if trie.count_words() > 0:
                confirm = input(
                    "Trie already contains words. "
                    "Loading another corpus may increase frequencies. "
                    "Continue? (y/n): "
                ).strip().lower()

                if confirm != "y":
                    print("Corpus loading cancelled.")
                    continue

            file_path = input(
                "Enter corpus file path: "
            ).strip()

            try:
                total = load_corpus_into_trie(file_path, trie)
                save_data(trie)

                print("Corpus loaded successfully.")
                print("Total tokens:", total)
                print("Unique words:", trie.count_words())
                print("Data saved successfully.")

            except FileNotFoundError:
                print("File not found!")

            continue

        elif command == "complete":

            prefix = input("Enter prefix: ")
            k = input("Enter number of suggestions (K): ")

            try:
                k = int(k)
            except ValueError:
                print("K must be an integer!")
                continue

            if k <= 0:
                print("K must be greater than zero!")
                continue

            results = autocomplete.complete(prefix, k)

            select_suggestion(results, learner, trie)

            continue

        elif command == "suggest":

            word = input("Enter your word: ")
            results = suggester.suggest(word)

            select_suggestion(results, learner, trie)

            continue

        elif command == "stats":

            print("\nTrie Statistics")
            print("----------------")
            print("Total unique words:", trie.count_words())
            print("Total Trie nodes:", trie.count_nodes())

            continue

        elif command not in [
            "insert", "search", "prefix", "delete", "normalize"
        ]:
            print("Invalid command!")
            continue

        text = input("Enter your word: ")
        word = normalize(text)

        if command == "insert":

            if trie.insert(word):
                save_data(trie)
                print("Word inserted.")
                print("Data saved successfully.")
            else:
                print("Invalid or empty word!")

        elif command == "search":

            print(trie.search(word))

        elif command == "prefix":

            print(trie.starts_with(word))

        elif command == "delete":

            if trie.delete(word):
                save_data(trie)
                print("Word deleted.")
                print("Data saved successfully.")
            else:
                print("Word not found!")

        elif command == "normalize":

            print(word)


if __name__ == "__main__":
    main()
