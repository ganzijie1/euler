"""Exact coefficient checks for the square-index argument."""
from math import comb, gcd
from random import Random
from sympy import Poly, ZZ, bernoulli, symbols


def residues():
    count = 0
    for p in [3, 5, 7, 11, 13, 17, 19]:
        for j in range(2, 402, 2):
            value = -2*p*bernoulli(j)
            if j % 4 == 0:
                value += 2*p*bernoulli(j//2)
            expected = 2*int(j % (p-1) == 0)-2*int(j % (2*(p-1)) == 0)
            assert value.q % p != 0 and (value-expected).p % p == 0
            count += 1
    return count


def preparation():
    y = symbols("y")
    count = 0
    for d in range(1, 7):
        for j in range(d+1):
            for p in (3, 5, 7):
                for b in range(2, 7):
                    modulus = p**b
                    ring = ZZ.frac_field()
                    c = Poly(sum((i+2)*y**i for i in range(j))+(p+1)*y**j, y, domain=ring)
                    r = Poly(sum((i+1)*y**i for i in range(j+1, d+1)), y, domain=ring)
                    w = term = Poly(1, y, domain=ring)
                    for l in range(1, b):
                        term = -(r*term).quo(c)
                        w += term*p**l
                    out = w*(c+p*r)
                    for i in range(j, out.degree()+1):
                        z = out.nth(i) - (p+1 if i == j else 0)
                        assert z.p % modulus == 0 and z.q % p
                    count += 1
    return count


def content():
    rng = Random(72)
    for _ in range(1500):
        a, b = rng.randint(-200, 200), rng.randint(1, 600)
        f = gcd(a, b)
        a, b = a//f, b//f
        r = rng.randint(1, 15)
        c = [rng.randint(-500, 500) for i in range(r)] + [rng.randint(1, 500)]
        s = [sum(c[i]*b**(r-i+j)*comb(i, j)*(-a)**(i-j)
                 for i in range(j, r+1)) for j in range(r+1)]
        assert c[r]**(r+1) % gcd(*s) == 0
    return 1500


if __name__ == "__main__":
    print("square derivative", residues())
    print("truncated division", preparation())
    print("integer content", content())
