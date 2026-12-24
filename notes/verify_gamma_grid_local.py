from fractions import Fraction as Q
from math import prod, gcd
from itertools import combinations


def C(d, a):
    return Q(d*d, a*(d-a))


def F(m, q, a):
    return (q*C(m, a)-sum(C(m*q, a+m*j) for j in range(q)))/(2*(q-1))


def val(x, p):
    if not x:
        return float('inf')
    a, b = x.as_integer_ratio()
    t = 0
    while a % p == 0:
        a //= p
        t += 1
    while b % p == 0:
        b //= p
        t -= 1
    return t


def check(S):
    m = prod(S)
    b = (m-1)//2
    for p in S:
        ds = []
        for q in S:
            d = (F(m, q, b)-F(m, q, 1))/(m*m)
            assert val(d-Q(3*q*(q+1), 2), p) >= 1
            ds.append(val(d, p))
        assert min(ds) == int(all(q == p or q == 2*p-1 for q in S))
    if m < 500:
        units = [a for a in range(1, m) if gcd(a, m) == 1]
        avg = sum(C(m, a) for a in units)/(2*len(units))
        for p in S:
            assert val(avg, p) >= 3
            for q in S:
                for a in units:
                    assert val(F(m, q, a)/(m*m)-Q(q*(q+1), 2*a*a), p) >= 1


cases = [S for k in [1, 2, 3] for S in combinations(
    [5,7,11,13,17,19,23,29,31,37,41,43,47], k) if max(S) < 2*min(S)]
for case in cases:
    check(case)
print(len(cases), 'prime sets verified')
print('exceptional pairs', [s for s in cases if len(s)==2 and s[1]==2*s[0]-1])
