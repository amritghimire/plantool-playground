import unittest

import playground


class TestGreetTabs(unittest.TestCase):
    def test_greet_preserves_internal_tab(self):
        self.assertEqual(playground.greet('  Ada\tLee  '), 'Hello, Ada\tLee!')
