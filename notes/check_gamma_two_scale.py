"""Exact cutoff grid for the logarithm-free Bessel approximants."""
from flint import fmpq


def means(x, start, end):
    w = s = fmpq(1)
    h = t = fmpq(0)
    for j in range(1, end+1):
        w = w*x*x/(j*j)
        h += fmpq(1, j)
        s += w
        t += w*h
        if j >= start:
            yield t/s


def check(k):
    m = 1 << k
    a = [(k+1)*y for y in means(m, 4*m, 5*m)]
    b = [k*y for y in means(2*m, 8*m, 9*m)]
    power = 8*m*(k-1)-k-5
    previous = None
    sizes = []
    for u in a:
        for v in reversed(b):
            z = u-v
            assert z.q % 2
            if previous is not None:
                assert 0 < z-previous < 1
                assert (z.p*previous.q-previous.p*z.q) % (1 << power) == 0
            previous = z
            sizes.append(z.q.bit_length())
    sizes.sort()
    assert sizes[1] > power//2
    print(k, len(sizes), power//2, sizes[:2])


if __name__ == '__main__':
    for k in range(2, 8):
        check(k)
