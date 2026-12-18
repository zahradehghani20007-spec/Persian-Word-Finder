import unittest
from normalizer import normalize


class TestNormalizer(unittest.TestCase):
    def test_arabic_yeh(self):
        self.assertEqual(normalize("علي"), "علی")

    def test_arabic_kaf(self):
        self.assertEqual(normalize("كتاب"), "کتاب")

    def test_alef_maksura(self):
        self.assertEqual(normalize("على"), "علی")

    def test_diacritics(self):
        self.assertEqual(normalize("سَلامٌ"), "سلام")

    def test_quranic_marks(self):
        self.assertEqual(normalize("اۖب"), "اب")

    def test_tatweel(self):
        self.assertEqual(normalize("ســلام"), "سلام")

    def test_zwnj_preserved(self):
        self.assertEqual(normalize("می\u200cروم"), "می\u200cروم")

    def test_whitespace_preserved(self):
        self.assertEqual(normalize(" سلام "), " سلام ")

    def test_empty_string(self):
        self.assertEqual(normalize(""), "")

    def test_normal_persian_text(self):
        self.assertEqual(normalize("سلام دنیا"), "سلام دنیا")

    def test_equivalent_characters(self):
        self.assertEqual(normalize("ي ك"), normalize("ی ک"))

    def test_non_string_input(self):
        with self.assertRaises(TypeError):
            normalize(123)


if __name__ == "__main__":
    unittest.main()
