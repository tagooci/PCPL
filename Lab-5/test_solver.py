import unittest
from solver import solve


class SolverTests(unittest.TestCase):
    def test_four_roots(self):
        self.assertEqual(solve(1, -5, 4), [-2, -1, 1, 2])

    def test_negative_discriminant(self):
        self.assertEqual(solve(1, 0, 1), [])

    def test_repeated_root(self):
        self.assertEqual(solve(1, -8, 16), [-2, 2])


if __name__ == '__main__':
    unittest.main()
