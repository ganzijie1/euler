"""Certify the simultaneous 14- and 15-cycle by finite field arithmetic."""
from math import isqrt
from flint import nmod_mat, nmod_poly


def verify():
    p = 1571
    assert all(p % i for i in range(2, isqrt(p)+1))
    x = nmod_poly([0, 1], p)
    for n in (14, 15):
        h = [0]
        for i in range(1, n):
            h.append((h[-1]+pow(i, -1, p)) % p)
        rows = [[h[i] if i == j else -pow(abs(i-j), -1, p)
                 for j in range(n)] for i in range(n)]
        f = nmod_mat(rows, p).charpoly()
        z = x
        for k in range(1, n+1):
            z = (z**p) % f
            if k <= n//2:
                assert (z-x).gcd(f).degree() == 0
        assert z == x and f.degree() == n
        print(n, 'irreducible modulo', p)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    verify()
