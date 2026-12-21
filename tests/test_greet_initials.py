import unittest

import playground


class TestGreetInitials(unittest.TestCase):
    def test_greet_preserves_initials_and_trims_spaces(self):
        self.assertEqual(playground.greet("  A.B. Lee  "), "Hello, A.B. Lee!")
