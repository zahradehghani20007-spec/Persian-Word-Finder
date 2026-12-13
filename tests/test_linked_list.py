import unittest
from linked_list import SortedLinkedList


class TestSortedLinkedList(unittest.TestCase):

    def setUp(self):
        self.linked_list = SortedLinkedList()

    def test_empty_list(self):
        self.assertTrue(self.linked_list.is_empty())
        self.assertEqual(self.linked_list.traverse(), [])

    def test_insert_one_item(self):
        self.assertTrue(self.linked_list.insert("ب"))
        self.assertEqual(self.linked_list.traverse(), ["ب"])

    def test_insert_multiple_items(self):
        for char in ["پ", "ا", "ت", "ب"]:
            self.linked_list.insert(char)

        self.assertEqual(
            self.linked_list.traverse(),
            ["ا", "ب", "ت", "پ"]
        )

    def test_insert_duplicate(self):
        self.linked_list.insert("ب")

        self.assertFalse(self.linked_list.insert("ب"))
        self.assertEqual(self.linked_list.traverse(), ["ب"])

    def test_search_existing_item(self):
        self.linked_list.insert("ب")

        self.assertEqual(self.linked_list.search("ب"), "ب")

    def test_search_missing_item(self):
        self.linked_list.insert("ب")

        self.assertIsNone(self.linked_list.search("ت"))

    def test_delete_first_item(self):
        for char in ["ا", "ب", "ت"]:
            self.linked_list.insert(char)

        self.assertTrue(self.linked_list.delete("ا"))
        self.assertEqual(self.linked_list.traverse(), ["ب", "ت"])

    def test_delete_middle_item(self):
        for char in ["ا", "ب", "ت"]:
            self.linked_list.insert(char)

        self.assertTrue(self.linked_list.delete("ب"))
        self.assertEqual(self.linked_list.traverse(), ["ا", "ت"])

    def test_delete_last_item(self):
        for char in ["ا", "ب", "ت"]:
            self.linked_list.insert(char)

        self.assertTrue(self.linked_list.delete("ت"))
        self.assertEqual(self.linked_list.traverse(), ["ا", "ب"])

    def test_delete_missing_item(self):
        self.linked_list.insert("ب")

        self.assertFalse(self.linked_list.delete("ت"))


if __name__ == "__main__":
    unittest.main()