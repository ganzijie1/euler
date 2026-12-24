"""Exact checks for the rational-weight construction, including overlapping indices."""
from collections import defaultdict
from fractions import Fraction as F
from math import gcd


def multiply(poly, a, b):
    return [a*x+b*y for x, y in zip(poly+[0], [0]+poly)]


def auxiliary(base, order):
    poly = [1, -2, 1]
    for l in range(1, order+1):
        poly = multiply(poly, 1, -base**l)
    return {base**k: x for k, x in enumerate(poly)}


def harmonic(n):
    def interval(a, b):
        if b-a == 1:
            return F(1, a)
        mid = (a+b)//2
        return interval(a, mid)+interval(mid, b)
    return interval(1, n+1)-F(1, 2*n)


def check(order, p):
    poly = [F(1)]
    for l in range(1, order+1):
        poly = multiply(poly, F(1, 1-p**l), F(-p**l, 1-p**l))
    slope = sum(k*x for k, x in enumerate(poly))
    initial = {p**k: x for k, x in enumerate(multiply(poly, 1+slope, -slope))}
    u, v = [auxiliary(base, order) for base in (2, 3)]
    indices = set(initial) | {p*j for j in u.keys() | v.keys()}
    h = {j: harmonic(j) for j in indices}
    a = sum(x*h[j] for j, x in initial.items())
    lu, lv = [sum(x*h[p*j] for j, x in z.items()) for z in (u, v)]
    for value in (lu, lv):
        assert value.denominator % p == 0 and value.denominator % (p*p)
    c = F(p, 2*p+1)
    for r in (0, 1, F(577, 1000), a, a+c*lu):
        w = defaultdict(F, initial)
        d = (r-a-c*lu)/lv
        for z, factor in ((u, c), (v, d)):
            for j, x in z.items():
                w[p*j] += factor*x
        assert sum(w.values()) == 1
        assert sum(x*h[j] for j, x in w.items()) == r
        assert sum(x for j, x in w.items() if j%2) == 1+c
        assert all(sum(x/j**l for j, x in w.items()) == 0 for l in range(1, order+1))
        for prime in (2, 3, p):
            total = F(0)
            for j, x in w.items():
                assert gcd(x.denominator, p) == 1
                assert (x.numerator % p == 0) == (j != 1)
                while j%prime == 0:
                    total += x
                    j //= prime
            assert total == 0
    print(order, p, max(indices), '5 exact checks passed')


if __name__ == '__main__':
    for prime in (29, 31, 37):
        check(1, prime)
    check(2, 83)
