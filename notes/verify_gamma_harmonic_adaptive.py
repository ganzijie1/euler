from math import log, sqrt, prod
from functools import cache
from flint import fmpq
from sympy import factorint


@cache
def coefficient(j):
    return fmpq.bernoulli(j)/j


def valuation(x, p):
    assert x > 0
    e = 0
    while x % p == 0:
        x //= p
        e += 1
    return e


def select(M):
    T = log(M)
    Y = T/sqrt(log(T))
    factors = factorint(M)
    large = [(p, e) for p, e in factors.items() if p > Y]
    small = [(p, e) for p, e in factors.items() if p <= Y and p**e > T**5]
    if small:
        step = prod(p-1 for p, e in large)*prod(p**((e+1)//2)*(p-1) for p, e in small)
        return 6*M//step*step, large+small
    return 6*M//prod(p for p, e in large)*prod(p-1 for p, e in large), large


def check(M, h, selected):
    assert 0 < h <= 6*M and h % 2 == 0
    value = fmpq(0)
    for j in range(2, h+1, 2):
        value = M*M*value + coefficient(j)
    value /= M**h
    for p, e in selected:
        assert h % (p-1) == 0
        expected = e*h+1+valuation(h, p)
        if h == 6*M-2 and p in (2, 3) and p**e <= log(M)**2:
            exponents = [e*j+1+valuation(j, p) for j in range(2, h+1, 2)]
            if exponents.count(max(exponents)) > 1:
                assert valuation(int(value.denominator), p) <= max(exponents)
                if p == 2 and exponents.count(max(exponents)) == 2:
                    assert valuation(int(value.denominator), p) < max(exponents)
                continue
            expected = max(exponents)
            if M == 54 and p == 2:
                assert expected == 327
        assert valuation(int(value.denominator), p) == expected, (M, h, p)


count = 0
for M in range(20, 211):
    h, selected = select(M)
    if selected and min(p for p, e in selected)-1 > log(6*M, min(p for p, e in selected)):
        check(M, h, selected)
        count += len(selected)
print("adaptive valuation checks", count)
for M in (32, 48, 54, 64, 72, 81, 96, 108, 128, 144, 162, 192, 216, 243, 256):
    check(M, 6*M-2, factorint(M).items())
print("original truncation checks", 15)
for M in [2**50*19, 3**42*47, 2**90*3**50*101, 7**30*59]:
    h, selected = select(M)
    for p, e in selected:
        assert h % (p-1) == 0
        for gap in range(p-1, int(log(6*M, p))+2, p-1):
            assert valuation(h-gap, p) < e*gap
print("large prime-power index checks", 4)
