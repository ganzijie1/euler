"""Exact truncations and a high-precision check of the real asymptotic."""
from fractions import Fraction
from math import log
import mpmath as mp


def trunc(x, n):
    a, r, h, y = 1, 0, Fraction(), 1
    for i in range(1, n+1):
        h += Fraction(1, i)
        y *= x
        a, r = i*i*a+y, i*i*r+i*a
    return h-Fraction(r, a)


def test(k, m1, m2):
    y = 2**k
    x = y*y
    m = min(m1, m2)
    t = (k+1)*trunc(x, m1)-k*trunc(4*x, m2)
    with mp.workdps(3*y+40):
        err = mp.mpf(t.numerator)/t.denominator-mp.euler
        ratio = err*mp.exp(4*y)/((k+1)*mp.pi)
        assert 0 < ratio < 2
        print(k, m1, m2, round(log(t.denominator)/(m*log(m)), 5), mp.nstr(ratio, 10))


if __name__ == '__main__':
    for k in range(1,9):
        for a,b in [(10,10),(10,12)]:
            test(k, a*2**k, b*2**k)
