"""Exact tests for three nearby cutoffs and the reduced Taylor denominator."""
from fractions import Fraction
from math import factorial, isqrt, log, prod


def data(p, q, r, s):
    sign = q * r - p * s
    assert abs(sign) == 1
    nodes = (2**p, 3**q, 2**(p-r) * 3**s)
    weights = tuple(sign*w for w in (-q*(p-r), -p*s, p*q))
    u, v, w = weights
    assert sum(weights) == 1
    assert p*u + (p-r)*w == q*v + s*w == 0
    return nodes, weights


def test(p, q, r, s, separate=False):
    nodes, weights = data(p, q, r, s)
    n = max(nodes)
    m = 4*n
    def moment(t, index):
        return sum(w*x**t for w, x in zip(weights, nodes)
                   if not separate or index <= 4*x)
    value = sum(Fraction((-1)**(j-1)*moment(j, j), j*factorial(j))
                for j in range(1, m+1))
    den = value.denominator
    count = 0
    for ell in range(isqrt(m)+1, m+1):
        if any(ell % i == 0 for i in range(2, isqrt(ell)+1)):
            continue
        t = m//ell
        assert den % ell**(t+2) != 0
        assert (den % ell**(t+1) == 0) == (moment(t, t*ell) % ell != 0)
        count += 1
    print(nodes, weights, 'log(den)/N', round(log(den)/n, 3),
          'prime checks', count)


def check_zero_moments():
    # Signed cofactor vectors give prescribed vanishing power sums.
    from itertools import permutations
    def det(rows):
        size = len(rows)
        return sum((-1)**sum(p[i] > p[j] for i in range(size)
                            for j in range(i+1, size))
                   * prod(rows[i][p[i]] for i in range(size))
                   for p in permutations(range(size)))
    for zeros in ((2, 4), (3, 5, 7), (3, 4, 5, 6)):
        nodes = list(range(10, 11+len(zeros)))
        weights = [(-1)**i*det([[x**t for x in nodes if x != y]
                                for t in zeros]) for i, y in enumerate(nodes)]
        assert sum(weights) != 0
        assert all(sum(w*x**t for w, x in zip(weights, nodes)) == 0
                   for t in zeros)
        coeff = {t: prod(Fraction(s, s-t) for s in zeros if s != t)
                 for t in zeros}
        assert sum(coeff.values()) == 1
        def cdf(x):
            return 1-sum(a*Fraction(x, nodes[-1])**t for t, a in coeff.items())
        assert sum(w*cdf(x) for x, w in zip(nodes, weights)) == sum(weights)
        assert abs(sum(weights)) <= sum(map(abs, weights))*cdf(nodes[0])
        print('zero moments', zeros, 'verified')


if __name__ == '__main__':
    check_zero_moments()
    for separate in (False, True):
        test(3, 2, 2, 1, separate)
        test(8, 5, 3, 2, separate)
