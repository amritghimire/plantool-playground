import unittest

from playground.text import slugify


class SlugifyTests(unittest.TestCase):
    def test_examples(self):
        cases = (
            ("Hello World", "hello-world"),
            (" A__B  C! ", "a-b-c"),
            ("A---B", "a-b"),
            ("123", "123"),
        )
        for value, expected in cases:
            with self.subTest(value=value):
                self.assertEqual(slugify(value), expected)

    def test_separator_runs_and_boundaries(self):
        self.assertEqual(slugify("---A!_ \t\n/B...C___"), "a-b-c")

    def test_ascii_letters_and_digits(self):
        self.assertEqual(slugify("ABC123xyz 0042"), "abc123xyz-0042")

    def test_non_ascii_characters_are_separators(self):
        cases = (
            ("éHello世界Worldé", "hello-world"),
            ("AKBİC", "a-b-c"),
            ("A１２３B", "a-b"),
            ("aé__!世界9", "a-9"),
        )
        for value, expected in cases:
            with self.subTest(value=value):
                self.assertEqual(slugify(value), expected)

    def test_rejects_non_text_inputs(self):
        for value in (None, 123, 1.5, True, b"hello", [], {}):
            with self.subTest(value=value):
                with self.assertRaises(TypeError):
                    slugify(value)

    def test_rejects_inputs_without_ascii_letters_or_digits(self):
        for value in ("", " \t\n", "!@#", "---___", "é世界", "Kİ", "１２３"):
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    slugify(value)


if __name__ == "__main__":
    unittest.main()
