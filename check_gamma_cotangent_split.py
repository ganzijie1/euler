"""Finite constants for the two Euler truncation lengths."""
from fractions import Fraction as F
from math import comb


def harm(n):
    return sum(F(1, i) for i in range(1, n + 1))


def moment(m, d):
    return sum((-1)**(j-1) * j**d * sum(comb(m, i) for i in range(j, m+1))
               for j in range(1, m+1))


def margin(d, h):
    return sum(max(0, h-F(1, i)) for i in range(1, d)) - F(694, 1000)*h


if __name__ == "__main__":
    for d in range(1, 28, 2):
        assert all(moment(m, d) for m in range(2, 2*d+2))
        assert harm(d) < 4 - F(2, d+1)
    for d in range(5, 30, 2):
        h = max(F(45,1000), 2-harm(d-2)/2)
        assert margin(d,h)>0 and h>F(1,d-1)
        print(d, float(h), float(margin(d,h)))
