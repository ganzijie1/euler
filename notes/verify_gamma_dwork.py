"""Finite checks of Gamma derivatives and their local normalizations."""
from fractions import Fraction
from math import factorial
from sympy import bernoulli, primerange
import mpmath as mp

mp.mp.dps = 60
primes = list(primerange(5, 100))
B = [Fraction(bernoulli(k)) for k in range(16)]
B[1] = Fraction(-1, 2)


def residue(x, mod):
    return x.numerator * pow(x.denominator, -1, mod) % mod


def derivative(r, q):
    return sum((-1)**(k-1) * B[k] * Fraction(q, r)**k / k
               for k in range(1, len(B)))


def log_unit(x, p, mod):
    z = (pow(x, p - 1, mod) - 1) % mod
    return residue(sum(Fraction((-1)**(k-1) * z**k, k*(p-1))
                       for k in range(1, 16)), mod)


for p in primes:
    f = factorial(p-1)
    approx = sum(derivative(r, p) for r in range(1, p))
    gamma = -(residue(approx, p**2) + log_unit(f, p, p**2))
    gamma *= pow(p-1, -1, p**2)
    assert (gamma + p*((f+1)//p)) % p**2 == 0
    if p > 13:
        continue
    for h in (1, 2):
        q = p**h
        z = mp.exp(2j*mp.pi/q)
        for r in range(1, q):
            if r % p == 0:
                continue
            d = derivative(r, q)
            assert residue(d + Fraction(q, 2*r), q*q) == 0
            m = p**3
            mod = p**7
            prod = 1
            inv = pow(r, -1, mod)
            for j in range(m):
                prod = prod * (1+j*q*inv) % mod
            assert (log_unit(prod, p, mod)-m*residue(d, mod)) % mod == 0
            actual = mp.digamma(mp.mpf(r)/q)+mp.log(mp.mpf(q)/r)
            expected = -mp.euler-mp.log(r)+mp.fsum(
                z**(-a*r)*mp.log(1-z**a) for a in range(1, q))
            assert abs(actual-expected) < mp.mpf('1e-48')
print('Wilson checks:', len(primes), 'primes. Fourier and sample checks: p=5,7,11,13, h=1,2.')

