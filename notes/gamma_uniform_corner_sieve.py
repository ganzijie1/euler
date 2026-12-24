"""Certify log d(n,k) > 4 sqrt(2n) simultaneously for every k."""
from math import isqrt
from sympy import primerange


def scan(limit):
    bits = [0] * (limit + 1)
    for p in primerange(3, limit + 1):
        a, b = 1, 3
        weight = p.bit_length() - 1
        for r in range(min(p, limit - p + 1, 15 * isqrt(p) + 1)):
            if a and (2*r + 1) % p:
                bits[p+r] += weight
            a, b = b % p, ((2*r+3)*b - (r+1)**2*a) % p
    # log(2) > 2/3 by the positive atanh expansion.
    return [n for n in range(1, limit + 1) if bits[n]**2 <= 72*n]


if __name__ == "__main__":
    failures = scan(100_000)
    print("uncertified count:", len(failures), "last:", failures[-10:])
