"""Exact rational and modular tests of the Bessel truncations."""
from fractions import Fraction as F
from functools import cache
from math import factorial

from sympy import divisors, factorint, mobius, totient


def ordp(n, p):
    if n == 0:
        return 10**8
    n = F(n)
    a, b = n.numerator, n.denominator
    v = 0
    while a % p == 0:
        v += 1
        a //= p
    while b % p == 0:
        v -= 1
        b //= p
    return v


@cache
def A(n):
    harmonic = [F(0)]
    for i in range(1, n + 1):
        harmonic.append(harmonic[-1] + F(1, i))
    w = [(factorial(n)//factorial(n-2*j)//factorial(j))**2 for j in range(n//2+1)]
    q = sum(w)
    assert (q - 1) % n**2 == 0
    value = sum(t*(2*harmonic[n-2*j]-harmonic[j]) for j, t in enumerate(w))/q
    assert ((value - 2*harmonic[n])*q/n).denominator == 1
    return value


def check_pairs():
    pairs = 0
    for n in [*range(1, 220), 256, 324, 400, 512, 729, 900]:
        b = sum(int(mobius(d))*(n//d)*A(n//d)
                for d in divisors(n) if mobius(d))/int(totient(n))
        for p, h in factorint(n).items():
            if h >= 2:
                assert ordp(b, p) >= 2*h-2-ordp(totient(n), p)
                pairs += 1
    return A.cache_info().currsize, pairs


def jet(length):
    u, v, du, dv, j0, j1 = 1, 0, 0, 0, F(0), F(0)
    c, dc = 1, 0
    for j in range(1, length+1):
        r = 2*j-1
        c, dc = 4*r*r*c, 4*r*r*dc-8*r*c
        u += c
        v += dc
        du += 2*j*c
        dv += 2*j*dc
        j0 += F(c, 2*j)
        j1 += F(c, 4*j*j)
    det = u*dv-v*du-u*u
    return det, v*j0-u*(4*det+j1)


def reverse(m):
    h = (m-1)//2
    a, b = F(1), -F(1, 2)
    i0 = i1 = i2 = j0 = j1 = j2 = F(0)
    for i in range(h+1):
        if i:
            a /= 16*i*i
        i0 += a
        i1 += a*2*i
        if i < h:
            i2 += a/(4*i+2)
    for i in range(m):
        if i:
            b /= 4*(2*i+1)**2
        j0 += b
        j1 += (2*i+1)*b
        if i < m-1:
            j2 += b/(4*i+4)
    return (j0*i1-i0*j1)/(m*a*b), 2*(i0*j2-i2*j0)/(m*a*b)


def check_limits():
    count = 0
    for p, kmax in [(3, 6), (5, 4), (7, 3), (11, 3), (13, 2), (17, 2)]:
        limits = jet(12*p)
        for k in range(2, kmax+1):
            values = reverse(p**k)
            for actual, target in zip(values, limits):
                assert ordp(actual-target, p) >= k-2, (p, k, ordp(actual-target, p))
                count += 1
    return count


if __name__ == "__main__":
    print("coefficient ratios and local pairs", check_pairs())
    print("truncated local comparisons", check_limits())
