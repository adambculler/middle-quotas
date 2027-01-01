"""Independent finite checks for the private manuscript on middle quotas.

The exact rank enumeration below uses integer masks, not the binomial expansion
implemented in quota.py. Large-parameter examples use exact integer arithmetic.
"""
from bisect import bisect_right
from math import comb, isqrt
from quota import optimum, shadow, inverse


def colex(r, limit=None, cap=None):
    """Prefix sums: enumerate r-subsets in integer order (Gosper successor)."""
    assert r >= 1 and (limit is not None or cap is not None)
    mask = (1 << r) - 1
    values = [0]
    while ((limit is None or len(values) <= limit) and
           (cap is None or values[-1] <= cap)):
        values.append(values[-1] + (mask ^ (mask + 1)).bit_length() - 1)
        low = mask & -mask
        inc = mask + low
        mask = inc | (((inc ^ mask) >> 2) // low)
    return values


def antichain_check(k, expected):
    n = 2*k+1
    B = comb(2*k,k+1)
    masks = range(1 << n)
    bigger = [sum(1 << b for b in masks if a & b == a) for a in masks]
    best = [[-1]*(B+1) for _ in range(B+1)]
    def visit(pool, a, b, out):
        count = 1
        s, t = max(B-a,0), max(B-b,0)
        best[s][t] = max(best[s][t],out)
        while pool:
            v = pool & -pool
            pool -= v
            item = v.bit_length()-1
            rank = item.bit_count()
            count += visit(pool & ~bigger[item], a+(rank == k),
                           b+(rank == k+1), out+(rank not in (k,k+1)))
        return count
    total = visit((1 << (1 << n))-1,0,0,0)
    assert total == expected, (total,expected)
    for s in range(B+1):
        for t in range(B+1):
            if s: best[s][t] = max(best[s][t], best[s-1][t])
            if t: best[s][t] = max(best[s][t], best[s][t-1])
            assert optimum(k,s,t) == best[s][t], (k,s,t,best[s][t])
    print(f'n={n}: {total:,} antichains, {(B+1)**2:,} quota pairs')


def profile_grid(k):
    n = 2*k+1
    B,N,M = comb(2*k,k+1),comb(n,k),comb(n,k+2)
    S,K = colex(k+2,M), colex(k+1,N)
    for s in range(B+1):
        for t in range(B+1):
            # Original four-level colex test, rather than the exchange rule.
            high = -1
            for y,sy in enumerate(S):
                if sy+B-t > N: break
                left = N-(B-s)-K[sy+B-t]
                if left < 0: break
                high = max(high, y+bisect_right(S,left)-1)
            assert high == optimum(k,s,t), (k,s,t,high)
    print(f'k={k}: {(B+1)**2:,} ordered quota pairs vs unshifted profile test')


def window_check():
    count, strong = 0,0
    for r in range(2,11):
        K = colex(r,501)
        for i,v in enumerate(K):
            assert shadow(r,i) == v, (r,i,v)
        for q in range(1,251):
            if K[q+1] == K[q]: continue
            for j in range(1,q+1):
                A,D = K[q]-K[q-j],K[q+j]-K[q]
                U,V = K[q+1]-1-K[q-j],1+K[q+1+j]-K[q+1]
                assert A <= 24*D and U <= 24*V, (r,q,j,A,D,U,V)
                count += 1
                if j >= 6:
                    assert K[q+1]-K[q-j] <= 24*(1+K[q+j]-K[q+1]), (r,q,j)
                    strong += 1
    print(f'Windows: {count:,} triples, both inequalities; {strong:,} common-bound checks')


def small_relaxation(k,h,exhaustive):
    assert k > 24*(h+1)
    cap = comb(k+h,k)
    S, K = colex(k+2,cap=2*cap), colex(k,cap=cap)
    cases = (range(cap+1) if exhaustive else
             sorted({0,cap} | {i*cap//200 for i in range(201)} |
                    {v-e for v in S[1::97] for e in (0,1) if 0 <= v-e <= cap}))
    bonuses,thresholds = 0,0
    for s in cases:
        q = bisect_right(S,s)-1
        bonus = S[q+1] == s+1 and S[q+1]-S[q] >= k+1
        expected = 2*q + int(bonus)
        best = -1
        winners = []
        for x in range(q+1):
            y = bisect_right(S, s+bisect_right(K,s-S[x])-1)-1
            if x+y > best: best,winners=x+y,[]
            if x+y == best: winners.append((x,y))
        assert best == expected, (k,h,s,q,expected,best)
        if bonus:
            bonuses += 1
            assert winners == [(q,q+1)], (k,h,s,winners)
        if S[q] == s:
            thresholds += 1
            assert winners == [(q,q)], (k,h,s,winners)
    print(f'Equal k={k}, h={h}: {len(cases):,} values, {bonuses} bonuses, {thresholds} thresholds')


def unequal_check():
    checked = 0
    for k in range(4,13):
        r = k+2
        for h in range(1,k-2):
            D = comb(r+h,r)
            t = comb(r+h,r-1)-1
            assert max(k,t) < comb(2*k-1,k)
            assert inverse(r,k) == 0 and inverse(r,t) == D-h-1
            assert shadow(r,D-1) == shadow(r,D) == t+1
            assert shadow(r,D+1) == t+r
            assert shadow(k,1) == k
            if k <= 9:
                assert optimum(k,k,t) == optimum(k,t,k) == D, (k,h)
                S = colex(r,D+1)
                assert S[D+1] > k+t
                assert all(S[x]+S[D-x] > k+t for x in range(1,D))
            checked += 1
    print(f'Unequal: {checked} exact boundary checks; full split tests through k=9')


def fifteen_points():
    """Unshifted profile test with shadows generated from bit masks."""
    N, a = comb(15,7), 1438
    S, T = colex(9,2003), colex(8,N)
    def allowed(x,y):
        return a+S[y] <= N and a+S[x]+T[a+S[y]] <= N
    assert allowed(830,830) and not allowed(831,831)
    # Deleting exterior sets preserves both quotas, so one extra suffices.
    assert [x for x in range(2003) if allowed(x,2002-x)] == [0,2002]
    assert not any(allowed(x,2003-x) for x in range(2004))
    assert optimum(7,1565,1565) == 2002
    print('15 points, quotas 1438: balanced 1660, optimum 2002, only one-sided')


def bottom(n,j,L,m):
    """Number of rank-j masks on n bits whose top L bits encode a number <m."""
    assert 0 <= m < (1 << L) and L <= n
    count = 0
    for i in reversed(range(L)):
        if m & (1 << i):
            if j < 0: break
            count += comb(n-L+i,j)
            j -= 1
    return count


def large_examples():
    for n in range(3,8):
        for j in range(n+1):
            for L in range(1,n+1):
                for m in range(1 << L):
                    assert bottom(n,j,L,m) == sum(i.bit_count() == j for i in range(m << (n-L)))
    print('Symmetric construction: k, scaled certified gain k(R-2Q)/B (display rounded)')
    for k in (7,12,20,50,150,400,1000):
        n = 2*k-1
        L = (k**3-1).bit_length()
        b = 1 << L
        m = (b + isqrt((b*b-1)//k) + 1 + k-1)//k
        def enough(u): return u*k >= b and (u*k-b)**2*k >= b*b
        assert enough(m) and not enough(m-1)
        delta,eps,rho = (bottom(n,j,L,m) for j in (k-1,k,k+1))
        C,w,z = (comb(n,j) for j in (k,k+1,k+2))
        B,R,s = C+w,z+w,w+delta
        assert s < C and eps <= delta and delta+eps >= C-w
        assert shadow(k,C-delta) <= C-eps <= s
        assert shadow(k+2,R) == B and shadow(k+2,z) == w
        q = inverse(k+2,s)
        assert z+rho <= q <= z+delta and R > 2*q
        # An upper bound on every optimum, not just on this construction.
        assert inverse(k+2,2*s) >= R
        print(f'{k:4d}  {k*(R-2*q)/B:.6f}')


def main():
    if not __debug__: raise SystemExit('Run without -O: this verifier uses assertions.')
    antichain_check(1,20)
    antichain_check(2,7581)
    for k in (3,4): profile_grid(k)
    window_check()
    for k in (49,50): small_relaxation(k,1,True)
    for k in (73,74,75): small_relaxation(k,2,True)
    small_relaxation(97,3,False)
    unequal_check()
    fifteen_points()
    large_examples()
    print('All checks passed')


if __name__ == '__main__':
    main()