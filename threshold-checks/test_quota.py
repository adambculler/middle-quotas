"""Independent finite tests for the middle-quota formulas (standard library)."""
import math
import unittest
from itertools import product
from quota import shadow, feasible, predicted, first_block


def lower(sets):
    return {z ^ (1 << i) for z in sets for i in range(z.bit_length()) if z & (1 << i)}


def profiles(n):
    """Enumerate all antichains by inclusion or exclusion of the least available set."""
    k = n // 2
    cut = [sum(1 << b for b in range(1 << n) if a & b in (a, b)) for a in range(1 << n)]
    bins = [min(3, max(0, z.bit_count() - k + 1)) for z in range(1 << n)]
    def visit(left, row):
        if not left:
            yield tuple(row)
            return
        bit = left & -left
        z = bit.bit_length() - 1
        yield from visit(left ^ bit, row)
        ix = bins[z]
        row[ix] += 1
        yield from visit(left & ~cut[z], row)
        row[ix] -= 1
    yield from visit((1 << (1 << n)) - 1, [0] * 4)


class QuotaTests(unittest.TestCase):
    def test_direct_lower_shadows(self):
        for r in range(1, 10):
            seen = set()
            self.assertEqual(shadow(r, 0), 0)
            for i, z in enumerate((z for z in range(1 << 9) if z.bit_count() == r), 1):
                seen.update(lower([z]))
                self.assertEqual(shadow(r, i), len(seen), (r, i))

    def test_every_five_point_antichain(self):
        rows = list(profiles(5))
        self.assertEqual(len(rows), 7581)
        observed = set(rows)
        expected = {row for row in product(range(7), range(12), range(12), range(7)) if feasible(2, *row)}
        self.assertEqual(observed, expected)

    def test_threshold_plateau(self):
        for k in range(7, 33):
            t = math.comb(k + 3, 2)
            self.assertEqual(first_block(k, t), k + 3)
            self.assertEqual(predicted(k, t), 2 * (k + 3))
            self.assertEqual(predicted(k, 0), 0)
            self.assertEqual(predicted(k, k + 1), 1)
            self.assertEqual(predicted(k, 2 * k + 2), 3)

    def test_exception(self):
        self.assertEqual(shadow(7, 8), shadow(7, 7))
        self.assertEqual([predicted(7, s) for s in (35, 36, 37, 38, 39)], [10, 10, 11, 11, 12])
        for s in (36, 37, 38):
            quota = math.comb(14, 8) - s
            self.assertEqual(feasible(7, 1, quota, quota, 10), s >= 37)
            self.assertEqual(feasible(7, 10, quota, quota, 1), s >= 37)

    def test_domains(self):
        for f, args in [(shadow, (0, 1)), (shadow, (2, -1)), (predicted, (6, 1)),
                        (predicted, (7, 46)), (first_block, (7, -1)), (feasible, (1, 0, 0, 0, 0)),
                        (feasible, (2, -1, 1, 1, 1))]:
            with self.assertRaises(ValueError):
                f(*args)


if __name__ == '__main__':
    unittest.main()