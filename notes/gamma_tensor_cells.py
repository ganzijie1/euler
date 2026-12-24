"""Integer multiplicative convolution for moment-free gamma quadrature."""
from collections import defaultdict
from math import comb


def choose(z, k):
    return comb(z, k) if z >= 0 else (-1)**k * comb(k-1-z, k)


def evaluation(start, degree, target):
    t = target - start
    return {start+i: choose(t, i)*choose(degree-t, degree-i)
            for i in range(degree+1)}


def weights(h):
    u = 2**h
    k = u//32
    left = evaluation(30*k, k, 0)
    right = evaluation(40*k, k, 0)
    far = evaluation(40*k, k, 2*u)
    base = {2*u: -2*h, 48*k: 2*h+1, 36*k: 2*h+1, 54*k: -2*h-1}
    w = defaultdict(int)

    def add(a, b, sign):
        for x, c in a.items():
            for y, d in b.items():
                w[x*y] += sign*c*d

    add(left, base, 1)
    diff = {x: -c for x, c in left.items()}
    diff[u] = 1
    add(diff, right, 1)
    add(diff, far, 1)
    add(diff, {2*u: 1}, -1)
    return {x: c for x, c in w.items() if c}


def verify(h):
    n = 4**h
    k = 2**(h-5)
    w = weights(h)
    assert sum(w.values()) == 1 and w[2*n] == -1
    assert all(x == 2*n or 32*n < 32*x <= 62*n for x in w)
    assert all(sum(c*x**a for x, c in w.items()) == 0 for a in range(1, k+1))
    orders = defaultdict(int)
    for x, c in w.items():
        p = 2
        while p*p <= x:
            while x % p == 0:
                orders[p] += c
                x //= p
            p += 1
        if x > 1:
            orders[x] += c
    assert not any(orders.values())
    print(n, k, len(w), sum(map(abs, w.values())).bit_length())


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    for exponent in range(5, 12):
        verify(exponent)
