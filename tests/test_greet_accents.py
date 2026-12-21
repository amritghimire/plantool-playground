import unittest

import playground


class GreetAccentsTest(unittest.TestCase):
    def test_greet_preserves_accents_and_trims_spaces(self):
        self.assertEqual(playground.greet("  José  "), "Hello, José!")
