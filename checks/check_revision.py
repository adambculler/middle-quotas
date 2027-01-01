"""Reproduce the finite tables and stress-test the new theorems. Python 3.10+.
Run without -O. There are no dependencies beyond the adjacent source files.
"""
from bisect import bisect_right
from fractions import Fraction as F
from math import comb as C
from quota import shadow, inverse, optimum
from revision import candidates, first_block, objective, takagi, windows


def check_tables():
    cut = [2, 3, 5, 9, 10, 12, 16, 22, 29]
    minima = []
    for e, c in enumerate(cut, 1):
        def cap(k):
            return shadow(k + 2, e) - 1 if e <= 6 else shadow(k + 2, e + 1)
        minima.append(min(shadow(k, c) - cap(k) for k in range(7, 21)))
        assert 21*c - C(c, 2) > cap(21)
        assert c > e + (e > 6)
    assert minima == [5, 2, 2, 3, 1, 4, 10, 23, 35], minima
    print('Unequal quotas: 126 comparisons; minima', minima)
    for d in range(2, 101):
        slacks = []
        for b in range(101):
            J = sum((2*b-5*u)*C(u+d,d-1) for u in range(2*b//5+1)) - min(5, max(0, 2*b-5))
            slack = C(b+d, d+1) + 5*d - J - 2*b
            if b < 5:
                slacks.append(slack)
            assert slack >= 0, (b,d,slack)
            if b >= 4:
                assert 2*C((2*b+1)//5+d+1,d) <= C(b+d,d)
        assert slacks == [5*d,3*d-1,2*d-2,d-2,C(d+1,3)-1], (d,slacks)
    print('Convex-majorant coefficient inequalities checked for 2 <= d <= 100, 0 <= b <= 100.')


def Z(d, t):
    b = 0
    while C(b+d, d) < t:
        b += 1
    return F(b*t - C(b+d, d+1), d)


def small_children():
    table = []
    for a in (2,3,4):
        word = [u for i in range(a) for u in range(i+1)]
        N, L = len(word), a+1
        left, right = [], []
        for s in range(1, a+1):
            p, g = s, C(s, 2)
            for y in range(1, N+1):
                t = 2*s+y+1
                V = Z(1,t) if t <= L else Z(2,N+t)-Z(2,N)
                A = V - g - p
                D = g+p+sum(word[N-y+1:])
                E = g+1+sum(word[N-y:])
                if (s,y) != (1,1):
                    left.append(A/D)
                else:
                    assert A <= 5*D
                right.append((A+p-1)/E)
        table.append((max(left), max(right)))
    assert table == [(F(13,4),F(13,4)),(3,F(19,6)),(F(19,6),F(35,12))], table
    print('Small child upper bounds:', [(str(a),str(b)) for a,b in table])


def ordered_pairs(last_k=20):
    total = gained = twos = 0
    for k in range(7,last_k+1):
        B, N, W = C(2*k,k+1), C(2*k+1,k), C(k+3,2)
        # Original four-level inequality. Any feasible marginal shadow is
        # at most 2W: the excess on one side costs at least its own size.
        S = [0]
        while S[-1] <= 2*W:
            S.append(shadow(k+2,len(S)))
        S.pop()
        K = [shadow(k+1,B+i-W) for i in range(3*W+1)]
        for t in range(W+1):
            b = bisect_right(S,t)-1
            budgets = [N-B-K[W+v-t] for v in S]
            for s in range(W+1):
                a = bisect_right(S,s)-1
                best, winners = -1, set()
                for y, h in enumerate(budgets):
                    x = bisect_right(S,s+h)-1
                    if x < 0:
                        break
                    if x+y > best:
                        best, winners = x+y, {(x,y)}
                    elif x+y == best:
                        winners.add((x,y))
                assert best == first_block(k,s,t), (k,s,t,best,winners)
                bonus = best-a-b
                assert 0 <= bonus <= 2
                if bonus:
                    gained += 1
                    twos += bonus == 2
                    assert winners <= set(candidates(k,s,t)), (k,s,t,winners)
                    assert all(max(a-x,b-y) <= (3 if k>=11 else 5) for x,y in winners)
                if (k,s,t) == (10,55,67):
                    assert winners == {(0,13)} and (a,b)==(5,7)
                total += 1
    print(f'Original profile vs two targets: k=7..{last_k}, {total:,} ordered quota pairs; positive gains {gained:,}; gains of two {twos:,}.')


def other_checks():
    k, s = 7, 1565
    N, B = C(15,7), C(14,8)
    q = inverse(k+2,s)
    pairs = [(x, inverse(k+2, N-(B-s)-shadow(k+1,B-s+shadow(k+2,x)))) for x in range(q+1)]
    best = max(x+y for x,y in pairs)
    assert (q,best) == (830,2002) and [(x,y) for x,y in pairs if x+y == best] == [(0,2002)]
    print('15-point example: quota',B-s,'balanced',2*q,'optimum',best,'unique up to reflection.')
    count = 0
    found = [set(),set()]
    for r in range(2,23):
        # Generate the first 2*300+1 shadow jumps from actual colex sets.
        mask = (1 << r)-1
        pref = [0]
        for i in range(601):
            run = (mask ^ (mask+1)).bit_length()-1
            pref.append(pref[-1] + run)
            v = mask & -mask
            u = mask + v
            mask = u | (((u ^ mask) // v) >> 2)
        assert all(v == shadow(r,i) for i,v in enumerate(pref))
        for q in range(1,301):
            p = pref[q+1]-pref[q]
            if p == 0:
                continue
            for j in range(1,q+1):
                A, D, E = pref[q]-pref[q-j],pref[q+j]-pref[q],1+pref[q+1+j]-pref[q+1]
                if A>4*D:
                    found[0].add(F(A,D))
                if A+p-1>4*E:
                    found[1].add(F(A+p-1,E))
                count += 1
    assert found == [{F(5)}, {F(17,4), F(29,7)}]
    print(f'{count:,} positive-pivot windows from actual colex sets; only values above four: 5 and 17/4, 29/7.')
    for j in range(7):
        a = (1+2*F(1,4**j))/6
        assert objective(a,a,a) == F(1,4**j)
    for i in range(1,97):
        a = F(i,96)
        vals = [objective(a,a,F(j,96)) for j in range(i+1)]
        assert (max(vals)==0) == (a<=F(1,6))
        assert max(vals) >= 2*a-F(1,3)
    print('Exact rational checks: seven recurring endpoints and the full triangular grid of mesh 1/96.')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run without -O: this verifier uses assertions.')
    check_tables()
    small_children()
    other_checks()
    ordered_pairs()