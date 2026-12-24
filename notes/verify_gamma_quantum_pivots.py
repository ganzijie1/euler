"""Exact finite checks for the two-density argument."""
from math import comb
from sympy import Matrix


def catalan(n):
    return comb(2*n, n)//(n+1)


def cheb(k, r):
    if k == 0:
        return [1]
    prev, cur = [2], [-2*r, 1]
    for j in range(1, k):
        nxt = [0]+cur
        for i, x in enumerate(cur):
            nxt[i] -= 2*r*x
        for i, x in enumerate(prev):
            nxt[i] -= r*r*x
        prev, cur = cur, nxt
    return cur


def moments(r, degree, size):
    # Orthogonal shifted Chebyshev U_degree for the scaled semicircle.
    base = [r**n*catalan(n+1) for n in range(size+degree)]
    a, b = [0]*len(base), base
    for _ in range(degree):
        a, b = b, [b[j+1]-2*r*b[j]-r*r*a[j] for j in range(len(b)-1)]
    return b[:size]


def trial(r, m, gap):
    # The second block starts with many vanishing moments.
    d = 2*m+gap
    size = d+m+3
    data = [moments(r, k, size) for k in (0, d)]
    rows = [(a, i) for a in range(2) for i in range(m)]
    mat = Matrix([[data[a][i+j] for j in range(d+1)] for a, i in rows])
    pivots = mat.rref()[1]
    assert pivots == tuple(range(m))+tuple(range(d-m+1, d+1))
    old = mat[:, list(pivots)].det()
    new = Matrix([[sum(x*y*data[a][k+l]
                       for k, x in enumerate(cheb(i, r))
                       for l, y in enumerate(cheb(j, r)))
                   for j in pivots] for a, i in rows]).det()
    assert old == new != 0
    assert old % r**(sum(pivots)+m*(m-1)) == 0


if __name__ == '__main__':
    count = 0
    for radius in (1, 2, 3, 6, 11):
        s = moments(radius, 0, 102)
        for n in range(101):
            # A^2 = ((z-2R)A-1)/R^2.
            assert radius**2*sum(s[j]*s[n-1-j] for j in range(n)) == s[n+1]-2*radius*s[n]
        for order in range(1, 7):
            for skip in (0, 1, 4, 12):
                trial(radius, order, skip)
                count += 1
    print('Passed', count, 'pivot determinants and 505 square coefficients.')

