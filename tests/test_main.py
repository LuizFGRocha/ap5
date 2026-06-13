import unittest

from ap5 import main

class TestMathOperations(unittest.TestCase):

    def test_add(self):
        self.assertEqual(main.add(2, 3), 5)
        self.assertEqual(main.add(-1, 1), 0)

    def test_subtract(self):
        self.assertEqual(main.subtract(10, 4), 6)

    def test_multiply(self):
        self.assertEqual(main.multiply(3, 4), 12)

    def test_divide(self):
        self.assertEqual(main.divide(10, 2), 5.0)
        with self.assertRaises(ValueError):
            main.divide(10, 0)

    def test_power(self):
        self.assertEqual(main.power(2, 3), 8)

if __name__ == '__main__':
    unittest.main()