"""Exact integer calculations for odd Boolean lattices. Python 3.10+; no dependencies."""
from functools import lru_cache
from math import comb


@lru_cache(maxsize=262144)
def shadow(r, m):
    """Size of the lower shadow of the first m r-sets in colex order."""
    if r < 1 or m < 0:
        raise ValueError('require r >= 1, m >= 0')
    total = 0
    while m:
        if r == 1:
            return total + 1
        lo, hi = r, 2 * r
        while comb(hi, r) <= m:
            lo, hi = hi, hi * 2
        while hi - lo > 1:
            mid = (lo + hi) // 2
            if comb(mid, r) <= m:
                lo = mid
            else:
                hi = mid
        total += comb(lo, r - 1)
        m -= comb(lo, r)
        r -= 1
    return total


def feasible(k, x, a, b, y):
    """Whether the four prescribed counts are attainable, in increasing rank order."""
    if k < 2 or min(x, a, b, y) < 0:
        raise ValueError('require k >= 2 and nonnegative counts')
    n = 2 * k + 1
    if max(x, y) > comb(n, k + 2):
        return False
    upper = b + shadow(k + 2, y)
    return upper <= comb(n, k) and a + shadow(k + 2, x) + shadow(k + 1, upper) <= comb(n, k)


def first_block(k, s):
    """Rightmost first-block index q with S(q) <= s, including the plateau."""
    if k < 2 or not 0 <= s <= comb(k + 3, 2):
        raise ValueError('outside the first block')
    return max(i for i in range(k + 4) if i * (k + 2) - comb(i, 2) <= s)


def predicted(k, s):
    """The staircase theorem, including its exceptional split."""
    if k < 7:
        raise ValueError('the staircase theorem requires k >= 7')
    q = first_block(k, s)
    return 2 * q + int(s in (k + 1, 2 * k + 2) or (k == 7 and s in (37, 38)))