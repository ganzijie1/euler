"""Common odd denominator factors in the two moving endpoints."""
from math import prod
from sympy import primerange
from gamma_laguerre_interval import dyadic


def data(x):
    q, r = 1, x+1
    for i in range(1, x+1):
        q, r = r, (2*i+1+x)*r-i*i*q
    b = term = 1
    for i in range(1, 6*x+1):
        term *= x
        b = i*b+term
    return b, term, r, r-(x+1)*q


def sieve(j):
    x = 1 << j
    b, _, q, r = data(x)
    c, t, s, u = data(2*x)
    extra = (12*x+1)*c+4*x*t
    for p in primerange(6*x+2, 12*x+1):
        if all(k % p for k in (b,q,r,c,s,u,extra)):
            yield p, -j*extra*pow((12*x+1)*c,-1,p) % p, -j % p


if __name__ == "__main__":
    for j in range(2, 11):
        rows = list(sieve(j))
        if j <= 7:
            ends = dyadic(j)
            for p, l, r in rows:
                for y, residue in zip(ends,(l,r)):
                    assert y.denominator % p == 0
                    assert y.numerator*pow(y.denominator//p,-1,p) % p == residue
        print(j, len(rows), prod(p for p,_,_ in rows).bit_length())
