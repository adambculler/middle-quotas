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
    if k < 1 or min(x, a, b, y) < 0:
        raise ValueError('require k >= 1 and nonnegative counts')
    n = 2 * k + 1
    if max(x, y) > comb(n, k + 2):
        return False
    upper = b + shadow(k + 2, y)
    return upper <= comb(n, k) and a + shadow(k + 2, x) + shadow(k + 1, upper) <= comb(n, k)


@lru_cache(maxsize=262144)
def inverse(r, m):
    """Largest number of r-sets with at most m lower faces."""
    r -= 1
    if r < 1 or m < 0:
        raise ValueError('require r >= 2, m >= 0')
    total = 0
    while m:
        if r == 1:
            return total + comb(m, 2)
        lo, hi = r, 2 * r
        while comb(hi, r) <= m:
            lo, hi = hi, hi * 2
        while hi - lo > 1:
            mid = (lo + hi) // 2
            if comb(mid, r) <= m:
                lo = mid
            else:
                hi = mid
        total += comb(lo, r + 1)
        m -= comb(lo, r)
        r -= 1
    return total


def optimum(k, s, t):
    """Maximum outsider count with retained middle counts B-s and B-t."""
    if k < 1 or min(s, t) < 0 or max(s, t) > comb(2 * k, k + 1):
        raise ValueError("Require k >= 1 and both relaxations in [0, B].")
    if k == 1:
        return int(s == t == 1)
    r = k + 2
    return max(
        x + inverse(r, u + inverse(k, d - shadow(r, x)))
        for d, u in ((s, t), (t, s))
        for x in range(inverse(r, d) + 1)
    )