import unittest
from counter import count_through

class CountThroughTest(unittest.TestCase):
    def test_zero(self):
        self.assertEqual(count_through(0), 1)

    def test_three(self):
        self.assertEqual(count_through(3), 4)

if __name__ == "__main__":
    unittest.main()
