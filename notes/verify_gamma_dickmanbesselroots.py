"""Exact checks for Bessel truncations and reduction modulo primes."""
from fractions import Fraction
from math import factorial
from sympy import primerange


def roots(x, bound):
    for p in primerange(3, bound):
        if x % p == 0:
            continue
        a, r, y = 1, 0, 1
        for m in range(1, p):
            y = y * x % p
            a, r = (m*m*a + y) % p, (m*m*r + m*a) % p
            if a == r == 0:
                u, v, w = 1, 0, 1
                for i in range(1, m + 1):
                    w = w*x % (p*p)
                    u, v = (i*i*u + w) % (p*p), (i*i*v + i*u) % (p*p)
                yield p, m, u//p, v//p


def check(x):
    a, r = 1, 0
    h, s, b = Fraction(0), Fraction(0), Fraction(1)
    for m in range(1, 51):
        h += Fraction(1, m)
        t = Fraction(x**m, factorial(m)**2)
        b += t
        s += t*h
        a, r = m*m*a + x**m, m*m*r + m*a
        assert b*factorial(m)**2 == a
        assert s/b == h - Fraction(r, a)


if __name__ == '__main__':
    for x in (1, 4, 9, 16, 64):
        check(x)
        print(x, list(roots(x, 4000)))
