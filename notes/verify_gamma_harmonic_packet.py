from math import isqrt
from flint import fmpq
from functools import cache


@cache
def bern(j):
    return fmpq.bernoulli(j)/j


def series(k, z):
    return sum(2*z**j/j for j in range(1, 6*k, 2))


def data(k):
    a = series(k, fmpq(1, 3))
    d = k.bit_length()-1
    g = sum(fmpq(1, i) for i in range(1, k+1))-fmpq(1, 2*k)
    g += sum(bern(j)/k**j for j in range(2, 6*k, 2))
    g -= d*a+series(k, fmpq(k-2**d, k+2**d))
    return g, (a, a+series(k, fmpq(1, 5)))


def convergents(g):
    u, v = int(g.p), int(g.q)
    p, q, r, s = 0, 1, 1, 0
    while v:
        t, w = divmod(u, v)
        u, v = v, w
        p, q, r, s = r, s, p+t*r, q+t*s
        yield r, s


def check(k):
    X = 2**k
    g, slopes = data(k)
    below = (0, 1)
    for p, q in convergents(g):
        if q >= X**2:
            break
        below = p, q
    direct = q <= 4*X**2
    gap = min(X**2/below[1], q/X**2)
    if q > 4*X**2:
        if q > 90*X**2:
            p, q = below
    inv = pow(p, -1, q)
    assert abs(g-fmpq(p, q))*q*q < 1
    start = 5*X//4
    count = 0
    for slope in slopes:
        a, d = int(slope.p), int(slope.q)
        for j in [start]+[start+2**i for i in range(k-1)]:
            # Round q times the positive root of a*y^2 - j*d*y - d.
            z = (q*j*d+isqrt(q*q*(j*j*d*d+4*a*d))+a)//(2*a)
            c = (z*inv) % q
            b, rem = divmod(z-c*p, q)
            assert rem == 0 and max(abs(b), c) <= 100*X**2
            y = b+c*g
            assert X <= y <= 3*X
            assert abs(slope*y-1/y-j)*X**2 <= 20
            count += 1
    return count, gap, direct


if __name__ == "__main__":
    results = [(check(k), k) for k in range(8, 129)]
    print(sum(r[0] for r, k in results), sum(r[2] for r, k in results))
    print(max((r[1], k) for r, k in results))
