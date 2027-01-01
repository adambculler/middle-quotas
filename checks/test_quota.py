"""Independent small checks on the two-quota calculation."""
from itertools import combinations
from math import comb
import unittest

from quota import feasible, inverse, optimum, shadow


class QuotaTests(unittest.TestCase):
    def test_shadow_and_inverse(self):
        for r in range(2, 6):
            sets = sorted(combinations(range(8), r), key=lambda a: a[::-1])
            faces = set()
            for i, a in enumerate(sets, 1):
                faces.update(combinations(a, r - 1))
                self.assertEqual(shadow(r, i), len(faces))
                self.assertLess(inverse(r, len(faces) - 1), i)
                self.assertGreaterEqual(inverse(r, len(faces)), i)
            self.assertEqual(shadow(r, 0), 0)
            self.assertEqual(inverse(r, 0), 0)

    def test_endpoint_and_exception(self):
        for k, s, t, value in [(7, 0, 0, 0), (7, 36, 36, 10), (7, 37, 37, 11),
                               (7, 7, 44, 10), (2, 4, 4, 5), (7, 45, 45, 20)]:
            self.assertEqual(optimum(k, s, t), value)
            self.assertEqual(optimum(k, t, s), value)

    def test_feasibility(self):
        b = comb(14, 8)
        self.assertTrue(feasible(7, 1, b - 37, b - 37, 10))
        self.assertFalse(feasible(7, 1, b - 36, b - 36, 10))
        self.assertTrue(feasible(7, 0, b - 7, b - 44, 10))
        self.assertFalse(feasible(7, 0, b - 6, b - 44, 10))

    def test_small_grid(self):
        for k in range(1, 4):
            b, h = comb(2 * k, k + 1), comb(2 * k + 1, k + 2)
            for s in range(b + 1):
                for t in range(b + 1):
                    expected = max(x + y for x in range(h + 1) for y in range(h + 1)
                                   if feasible(k, x, b - s, b - t, y))
                    self.assertEqual(optimum(k, s, t), expected)

    def test_domain(self):
        for args in [(7, -1, 0), (7, 0, -1), (2, 4, 5), (2, 5, 4), (0, 0, 0)]:
            with self.assertRaises(ValueError):
                optimum(*args)
        for f in (shadow, inverse):
            with self.assertRaises(ValueError):
                f(3, -1)


if __name__ == '__main__':
    unittest.main()