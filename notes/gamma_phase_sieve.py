"""Exact sieve for a necessary asymptotic phase window, not for gamma itself."""
from fractions import Fraction
from math import isqrt


def atan_bounds(x):
    a = sum(Fraction((-1)**j, (2*j+1)*x**(2*j+1)) for j in range(160))
    return a, a + Fraction(1, 321*x**321)


a, b = atan_bounds(5)
c, d = atan_bounds(239)
scale = 1 << 600
lo = 3*(16*a-4*d)**2/4
hi = 3*(16*b-4*c)**2/4
num = int(scale*lo)
assert int(scale*hi) == num


def convergent(limit):
    a, b = num, scale
    u, v, p, q = 0, 1, 1, 0
    while b:
        k, r = divmod(a, b)
        if k*q+v > limit:
            break
        u, v, p, q = p, q, k*p+u, k*q+v
        a, b = b, r
    assert abs(num*q-scale*p)*limit <= scale
    return p, q


def window(t, m):
    low = t*(num*t-scale*m)
    high = low+t*t
    if low > 700*scale or high < 600*scale:
        return False
    assert low >= 600*scale and high <= 700*scale
    return True


def sieve(j, restricted=True):
    start = 1 << j
    p, q = convergent(2*start)
    inv = pow(p, -1, q)
    for det in range(-1403, 1404):
        first = start + (det*inv-start) % q
        for t in range(first, 2*start, q):
            k = isqrt(t)
            if restricted and (k*k != t or k % 4 != 3):
                continue
            m = (p*t-det)//q
            if (not restricted or m % 96 == 29) and window(t, m):
                yield t, m


if __name__ == "__main__":
    controls = 0
    for j in range(10, 17):
        expected = []
        for t in range(1 << j, 2 << j):
            m = num*t//scale
            if window(t, m):
                expected.append((t, m))
        assert sorted(sieve(j, False)) == expected
        controls += len(expected)
    assert controls > 0
    print("Positive controls:", controls)
    hits = []
    for j in range(10, 256):
        block = sorted(sieve(j))
        if j < 34:
            brute = []
            for k in range(isqrt(1 << j)+1, isqrt((2 << j)-1)+1):
                t = k*k
                m = num*t//scale
                if k % 4 == 3 and m % 96 == 29 and window(t, m):
                    brute.append((t, m))
            assert brute == block
        hits.extend(block)
    print("Hits:", hits)
