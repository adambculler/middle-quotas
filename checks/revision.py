"""Exact arithmetic for the second revision; no third-party dependencies."""
from fractions import Fraction
from functools import lru_cache
from math import comb

from quota import inverse, shadow


def candidates(k, s, t):
    """Baseline and at most four feasible exchanges in the first block."""
    ell = k + 3
    cap = comb(ell, 2)
    if k < 7 or not (0 <= s <= cap and 0 <= t <= cap):
        raise ValueError('outside the first-block theorem')
    r = k + 2
    result = {(inverse(r, s), inverse(r, t))}
    for u, w, swap in [(s, t, False), (t, s, True)]:
        a, b = inverse(r, u), inverse(r, w)
        if w == shadow(r, b + 1) - 1 and u - shadow(r, a) >= k:
            result.add((b + 1, a) if swap else (a, b + 1))
        if 2 <= ell - b <= 6:
            cost = shadow(k, cap - w)
            if u >= cost:
                x = inverse(r, u - cost)
                result.add((ell, x) if swap else (x, ell))
    return result


def first_block(k, s, t):
    return max(x + y for x, y in candidates(k, s, t))


@lru_cache(maxsize=16384)
def takagi(t):
    """Exact Takagi values at rationals via eventual periodicity."""
    t = Fraction(t) % 1
    seen = {}
    total, weight = Fraction(0), Fraction(1)
    while t not in seen:
        seen[t] = total, weight
        total += weight * min(t, 1 - t)
        weight /= 2
        t = (2 * t) % 1
    base, old_weight = seen[t]
    return base + (total - base) / (1 - weight / old_weight)


def objective(a, b, v):
    a, b, v = map(Fraction, (a, b, v))
    if not (0 <= a <= 1 and 0 <= b <= 1 and 0 <= v <= a):
        raise ValueError('invalid limiting exchange')
    def U(x):
        return 2 * takagi(x / 2)
    return U(a) + U(b) - U(a - v) - U(b + v) + v - takagi(v)


def windows(r, q, j):
    if r < 1 or not 1 <= j <= q:
        raise ValueError('invalid window')
    p = shadow(r, q + 1) - shadow(r, q)
    if p <= 0:
        raise ValueError('a positive pivot is required')
    A = shadow(r, q) - shadow(r, q - j)
    D = shadow(r, q + j) - shadow(r, q)
    Dp = 1 + shadow(r, q + j + 1) - shadow(r, q + 1)
    return Fraction(A, D), Fraction(A + p - 1, Dp)