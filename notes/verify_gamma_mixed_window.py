"""Integer Hermite normal form checks, independent of the Jacobi proof."""
from collections import Counter
from fractions import Fraction as F
from math import gcd, lcm
from flint import fmpz_mat
from sympy import primerange


def predicted(s,u,n):
    D = 1
    for p in primerange(2,n+1):
        m = p
        while m<=n:
            if Counter(i%m for i in range(s+1)) - Counter(-j%m for j in range(u+1,n+1)):
                break
            D *= p
            m *= p
    assert D == lcm(*range(s+1,n-u+1), *range(s+u+1,n+1))
    return D


def harmonic(n):
    return sum(F(1,j) for j in range(1,n+1))


def check(s,u,n):
    scale = lcm(*range(1,n+s+1))
    a = fmpz_mat([[scale//(i+j) for i in range(s+1)] for j in range(u+1,n+1)])
    basis = fmpz_mat(a.hnf().tolist()[:s+1]).transpose()
    # R=(1-Q)/(1-x), so its first u coefficients are 1
    c = harmonic(s)+harmonic(s+u)
    d, rows = 1, []
    for i in range(s+1):
        rhs = scale*(c-harmonic(i+u))
        assert rhs.denominator==1
        rows.append([scale,int(rhs)])
        c += d
        d = 1-(i+1)*d
    v = basis.solve(fmpz_mat(rows))
    assert all(int(z)==z for z in v.entries())
    assert gcd(*(int(v[i,0]) for i in range(s+1))) == predicted(s,u,n)


for s in range(14):
    for u in range(1,13):
        for r in range(1,9):
            check(s,u,s+u+r)
print('Verified 1344 cases.')

