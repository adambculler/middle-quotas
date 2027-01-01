"""Reproduce finite comparisons and check the proposed staircase. Run without -O."""
from math import comb
from quota import shadow, feasible, predicted, first_block


def colex(r, m):
    z = (1 << r) - 1
    for _ in range(m):
        yield z
        low = z & -z
        nxt = z + low
        z = nxt | (((nxt ^ z) >> 2) // low)


def lower(family):
    result = set()
    for z in family:
        bits = z
        while bits:
            bit = bits & -bits
            result.add(z ^ bit)
            bits ^= bit
    return result


def direct(r, m):
    return len(lower(colex(r, m)))


def comparisons(K):
    table, exceptions = [], []
    for k in range(7, 13):
        row = []
        for e in (0, 1):
            margins = []
            for q in range(1, k + 2):
                s = K(k + 2, q + e) - e
                for j in range(1, q + 1):
                    m = K(k + 2, q + e + j) - s
                    h = s - K(k + 2, q - j)
                    cost = K(k, m)
                    if cost <= h:
                        exceptions.append((k, q, j, e, cost, h))
                    else:
                        margins.append(cost - h)
            row.append(min(margins))
        table.append(tuple(row))
    return table, exceptions


def splits(k, s, total):
    c = comb(2 * k, k + 1) - s
    return [(x, total - x) for x in range(total // 2 + 1)
            if feasible(k, x, c, c, total - x)]


def check_stairs(last):
    count = thresholds = bonuses = 0
    for k in range(7, last + 1):
        for s in range(comb(k + 3, 2) + 1):
            q, d = first_block(k, s), predicted(k, s)
            ok = splits(k, s, d)
            assert ok and not splits(k, s, d + 1), (k, s, d, ok)
            # Deleting outer members makes testing the next total sufficient.
            if s == shadow(k + 2, q):
                assert ok == [(q, q)], (k, s, ok)
                thresholds += 1
            if d % 2:
                expected = (1, 10) if k == 7 and s in (37, 38) else (q, q + 1)
                assert ok == [expected], (k, s, ok)
                bonuses += 1
            count += 1
    print(f'k=7..{last}: {count} quotas, {thresholds} threshold splits, {bonuses} bonus splits checked.')


def check_witness(k, s, x, y):
    n = 2 * k + 1
    full = (1 << n) - 1
    c = comb(2 * k, k + 1) - s
    def side(t):
        outer = set(colex(k + 2, t))
        blocked = lower(outer)
        middle = set(colex(k + 1, len(blocked) + c)) - blocked
        assert len(middle) == c and max(middle | outer) <= full
        return outer, middle
    left, left_mid = side(x)
    right, right_mid = side(y)
    levels = [{full ^ z for z in left}, {full ^ z for z in left_mid}, right_mid, right]
    assert [len(layer) for layer in levels] == [x, c, c, y]
    blocked = set()
    for r, layer in zip(range(k + 2, k - 2, -1), reversed(levels)):
        assert all(z.bit_count() == r for z in layer) and not blocked.intersection(layer)
        blocked = lower(blocked | layer)
    print(f'Explicit incomparable family: n={n}, s={s}, counts={(x, c, c, y)}.')


def main():
    if not __debug__:
        raise RuntimeError('Run without -O: assertions are required.')
    a = comparisons(shadow)
    b = comparisons(direct)
    assert a == b
    assert a[0] == [(2, 5), (3, 5), (4, 7), (5, 8), (6, 9), (7, 10)], a
    assert a[1] == [(7, 5, 4, 1, 28, 29)], a
    print('Finite lemma: binomial and independently constructed shadows agree.')
    print('Minimum positive margins (e=0, e=1), k=7..12:', a[0])
    print('Nonpositive cases (k,q,j,e,cost,H):', a[1])
    check_stairs(32)
    for s in (37, 38):
        check_witness(7, s, 1, 10)
    for s in range(35, 40):
        print(f'k=7, s={s}, quota={comb(14,8)-s}, maximum={predicted(7,s)}, splits={splits(7,s,predicted(7,s))}')
    print('All checks passed. The finite sweep is a check, not a proof for arbitrary k.')


if __name__ == '__main__':
    main()