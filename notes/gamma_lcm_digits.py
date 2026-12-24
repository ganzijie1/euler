"""Certified nearest-grid changes using the dyadic harmonic correction."""
from fractions import Fraction as F
from math import lcm
from sympy import bernoulli


def bracket(j):
    M = 2**j
    H = sum((F(1,i) for i in range(1,M//2+1)),F())
    y = H-(j-1)*sum((F(1,i) for i in range(M//2+1,M+1)),F())
    y -= F(j+1,2*M)
    for k in range(1,M//4+2):
        term = F(bernoulli(2*k))*(j*4**k-j+1)/(2*k*M**(2*k))
        if k > M//4:
            return y-2*abs(term),y+2*abs(term)
        y += term


def test(j):
    M = 2**j
    lo,hi = bracket(j)
    d = 1
    prev = round(lo)
    changes = []
    jumps = 0
    for k in range(2,M+1):
        D = lcm(d,k)
        if D == d:
            continue
        jumps += 1
        v = round(D*lo)
        assert v == round(D*hi)
        if v != (D//d)*prev:
            changes.append(k)
        prev,d = v,D
    assert (hi-lo)*d < 1
    return M,jumps,len(changes),changes[-1]


if __name__ == '__main__':
    for j in range(4,11):
        print(test(j))
