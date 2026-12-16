
# Trie Time Complexity Analysis

Let L be the length of the input word.

In this project, each TrieNode stores its children in a sorted singly linked list.

## 1. Insert(word)

For each character, the algorithm searches the linked list of children.

- Searching for a child: O(|Σ|)
- Processing all characters: O(L × |Σ|)
- Creating a new node: O(1), excluding linked-list insertion cost.

Overall time complexity: O(L × |Σ|)

## 2. Search(word)

For each character, the algorithm searches the linked list of children.

Overall time complexity: O(L × |Σ|)

## 3. StartsWith(prefix)

The algorithm follows the prefix characters and searches for each child in the linked list.

Overall time complexity: O(L × |Σ|)

## Space Complexity

In the worst case, inserting a word of length L creates L new nodes.

Space complexity for one new word: O(L).
