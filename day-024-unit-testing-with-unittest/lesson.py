"""Day 24: Unit Testing with unittest (Python Foundations)"""

import unittest


def add(a, b):
    return a + b


class T(unittest.TestCase):
    def test_add(self):
        self.assertEqual(add(2, 3), 5)

    def test_neg(self):
        self.assertEqual(add(-1, 1), 0)


unittest.main(argv=["x"], exit=False)
