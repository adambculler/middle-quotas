"""Regressions for the two-target rule and the scaled limit."""
import unittest
from math import comb
from fractions import Fraction as F
from revision import first_block, candidates, takagi, objective, windows
from quota import optimum


class RevisionTests(unittest.TestCase):
    def test_long_sacrifice(self):
        self.assertEqual(first_block(10, 55, 67), 13)
        self.assertEqual({p for p in candidates(10, 55, 67) if sum(p) == 13}, {(0, 13)})

    def test_first_block(self):
        for k in range(7, 10):
            for s in range(comb(k + 3, 2) + 1):
                for t in range(s + 1):
                    self.assertEqual(first_block(k, s, t), optimum(k, s, t), (k,s,t))

    def test_bounds(self):
        for k,s,t in [(6,0,0),(7,46,0),(7,0,-1)]:
            with self.assertRaises(ValueError):
                first_block(k,s,t)

    def test_window_examples(self):
        self.assertEqual(windows(3,2,2)[0], 5)
        self.assertEqual(windows(6,3,3)[1], F(17,4))
        self.assertEqual(windows(8,4,4)[1], F(29,7))

    def test_transition(self):
        self.assertEqual(takagi(F(1,3)), F(2,3))
        self.assertEqual(objective(F(1,6), F(1,6), F(1,6)), 0)
        for i in range(6):
            a = (1 + F(2, 4**i))/6
            self.assertEqual(objective(a, a, a), F(1, 4**i))


if __name__ == '__main__':
    unittest.main()