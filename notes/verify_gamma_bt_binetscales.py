"""Exact tests for triangular corrections of scaled harmonic sums."""
from fractions import Fraction as F
from math import comb, factorial, gcd, prod
from collections import Counter


def check(k, d, P):
    B, s = divmod(P, 2*k)
    assert gcd(P, 2*k) == 1
    D = B//2
    a = B-D
    roots = {F(r, 2*j) for j in range(1, k+1) for r in range(1, 2*j)}
    target = F(s, 2*k)
    roots.remove(target)
    assert D > 2*d + len(roots)

    def poly(i):
        return (i*(i+1))**d * prod(x.denominator*i+x.numerator for x in roots)

    w = Counter()
    for j in range(D+1):
        i = a+j
        c = (-1)**(D-j)*comb(D, j)*poly(i)
        for n, sign in [(2*i+2, 1), (i+1, -1), (2*i, -1), (i, 1)]:
            w[n] += sign*c
    assert sum(w.values()) == 0
    for r in range(1, d+1):
        assert sum(F(c, n**r) for n, c in w.items()) == 0
    H = [F(0)]
    for n in range(1, k*max(w)+1):
        H.append(H[-1]+F(1, n))
    for j in range(1, k+1):
        val = sum(c*(H[j*n]-F(1, 2*j*n)) for n, c in w.items())
        expected = 0 if j < k else (
            poly(-target)*(-2*k)**D*factorial(D)
            / prod(P-2*k*l for l in range(D+1)))
        assert val == expected, (j, k, P)
    assert val.denominator % P == 0


if __name__ == "__main__":
    tests = 0
    for k in range(1, 7):
        for P in (1009, 1013, 1019, 1031, 1369, 1849, 2197, 4913):
            if min(p for p in range(2, P+1) if P % p == 0) > 4*k*k:
                check(k, 4, P)
                tests += 1
    print(tests, "exact tests passed")
