"""Rational enclosures from the integral remainder and harmonic series."""
from fractions import Fraction as F
from math import factorial


def enclosure(n, N, x=1):
    """Enclose gamma + log(x) for a positive integer x."""
    assert x >= 1 and N >= 2*x and n >= 1
    q, Q, p, P = 1, x+1, 0, 1
    for i in range(1, n+1):
        q, Q = Q, (2*i+1+x)*Q-i*i*q
        p, P = P, (2*i+1+x)*P-i*i*p
    M = factorial(n)**2
    assert q*P-p*Q == M and Q > (n+1)*q
    lo = F(P, Q)
    hi = F(P-(n+1)*p, Q-(n+1)*q)
    A, B, H, term = F(0), F(1), F(0), F(1)
    for i in range(1, N+1):
        term *= F(x, i)
        H += F(1, i)
        A += H*term
        B += term
    tail = 2*(H+F(1,N+1)+1)*term*x/(N+1)
    return (A-hi)/B, (A+tail-lo)/B


def dyadic(h):
    x = 1 << h
    lo, hi = enclosure(x, 6*x, x)
    lo2, hi2 = enclosure(2*x, 12*x, 2*x)
    return (h+1)*lo-h*hi2, (h+1)*hi-h*lo2


def family_bounds(j, depth=0):
    """Lower bounds on scaled errors for every higher second-scale order."""
    x = 1 << j
    a, b = enclosure(x, 6*x, x)
    y = 2*x
    l, r = enclosure(y+depth, 6*y, y)
    width = r-l
    # Refine the true second-scale value inside the original interval.
    l2, r2 = enclosure(2*x+6, 12*x+12, 2*x)
    g, G = dyadic(j+1)
    bottom = (j+1)*a-j*(r2+width), (j+1)*a-j*l2
    top = (j+1)*b-j*r2, (j+1)*b-j*(l2-width)
    assert bottom[1] < g and G < top[0]
    dl = minimum(*bottom).denominator
    du = minimum(*top).denominator
    # At fixed n the endpoint drift is bounded by four tail margins.
    if depth:
        term = F(y**(6*y+1), factorial(6*y+1))
        H = sum(F(1,i) for i in range(1,6*y+2))
        B = sum(F(y**i, factorial(i)) for i in range(6*y+1))
        margin = 8*j*(H+1)*term/B
    for n in range(y, y+depth):
        left, right = enclosure(n, 6*y, y)
        low, high = (j+1)*a-j*right, (j+1)*b-j*left
        dl = min(dl, minimum(low-margin, low+margin).denominator)
        du = min(du, minimum(high-margin, high+margin).denominator)
    return dl*(g-bottom[1]), du*(top[0]-G)


def minimum(lo, hi):
    assert 0 < lo < hi < 1
    a, b, c, d = 0, 1, 1, 1
    while True:
        mid = F(a+c, b+d)
        if mid <= lo:
            k = (lo*b-a)//(c-lo*d)
            a, b = a+k*c, b+k*d
        elif mid >= hi:
            k = (c-hi*d)//(hi*b-a)
            c, d = c+k*a, d+k*b
        else:
            assert b*c-a*d == 1 and F(a,b) <= lo < mid < hi <= F(c,d)
            return mid


if __name__ == "__main__":
    for n,N in [(16,10),(64,16),(256,27),(1024,48),(4096,84)]:
        lo, hi = enclosure(n,N)
        print(n, N, minimum(lo,hi).denominator)
