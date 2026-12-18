import unittest
from playground import greet


class GreetingTests(unittest.TestCase):
    def test_greeting(self):
        self.assertEqual(greet("Ada"), "Hello, Ada!")

    def test_name_period_is_preserved(self):
        self.assertEqual(greet("Ada B. Lee"), "Hello, Ada B. Lee!")

    def test_name_hyphen_is_preserved(self):
        self.assertEqual(greet("Ada-Lee"), "Hello, Ada-Lee!")

    def test_name_digits_are_preserved(self):
        self.assertEqual(greet("Ada 2"), "Hello, Ada 2!")

    def test_name_punctuation_is_preserved(self):
        self.assertEqual(greet("O'Brien-Smith"), "Hello, O'Brien-Smith!")

    def test_surrounding_whitespace(self):
        self.assertEqual(greet("  Ada  "), "Hello, Ada!")

    def test_surrounding_tabs_and_newlines(self):
        self.assertEqual(greet("\t\nAda\n\t"), "Hello, Ada!")

    def test_repeated_internal_spaces_are_preserved(self):
        self.assertEqual(greet("Ada  Lovelace"), "Hello, Ada  Lovelace!")

    def test_internal_newline_is_preserved(self):
        self.assertEqual(greet("Ada\nLovelace"), "Hello, Ada\nLovelace!")

    def test_unicode(self):
        self.assertEqual(greet("अमृत"), "Hello, अमृत!")

    def test_name_emoji_is_preserved(self):
        self.assertEqual(greet("Ada 🚀"), "Hello, Ada 🚀!")

    def test_long_name_is_preserved(self):
        name = "A" * 200
        self.assertEqual(greet(name), f"Hello, {name}!")

    def test_empty_is_rejected(self):
        for name in ("", " ", "\n"):
            with self.subTest(name=name), self.assertRaisesRegex(ValueError, "empty"):
                greet(name)

    def test_non_text_is_rejected(self):
        with self.assertRaises(TypeError):
            greet(None)

    def test_integer_is_rejected(self):
        with self.assertRaises(TypeError):
            greet(42)

    def test_list_is_rejected(self):
        with self.assertRaises(TypeError):
            greet(["Ada"])
