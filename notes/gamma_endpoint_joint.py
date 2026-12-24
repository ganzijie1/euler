"""Exclude small scaled errors uniformly over the modified second endpoints."""
from fractions import Fraction as F
from notes.gamma_laguerre_interval import enclosure, dyadic
from notes.gamma_endpoint_inverse import valuation, harmonic_index, jet_matches, integral, series


def candidates(lo, hi, limit):
    assert 0 < lo < hi < 1
    u, v = lo.as_integer_ratio()
    s, t = hi.as_integer_ratio()
    pending = [(0, 1, 1, 1)]
    while pending:
        a, b, c, d = pending.pop()
        while b+d <= limit:
            p, q = a+c, b+d
            if p*v <= u*q:
                k = (u*b-v*a)//(v*c-u*d)
                a, b = a+k*c, b+k*d
            elif p*t >= s*q:
                k = (t*c-s*d)//(s*b-t*a)
                c, d = c+k*a, d+k*b
            else:
                yield F(p, q)
                pending.append((a, b, p, q))
                a, b = p, q


def check(j, threshold, moving=False, start=None):
    x, y = 1 << j, 2 << j
    if start is None:
        start = (9 if moving else 6)*x
    assert start >= 6*x
    a, b = enclosure(x, start, x)
    margin = 0
    if moving:
        _, _, B, T = next(row for row in series(x) if row[0] == start)
        margin = (j+1)*4*T/B
        # Uniform precision after undoing the combined endpoint.
        assert (j-1)*(start+1)-start.bit_length()-j-valuation(j) >= 7*y
    l, r = enclosure(y, 6*y, y)
    left, right = enclosure(y+5, 6*y+10, y)
    g, G = dyadic(j+1)
    totals = []
    for upper in (True, False):
        f = a if upper else b
        lo = (j+1)*f-j*(right+(r-l) if upper else right)-margin
        hi = (j+1)*f-j*(left if upper else left-2*(r-l))+margin
        error = g-hi if upper else lo-G
        assert error > 0
        limit = threshold//error
        count = passed = 0
        for z in candidates(lo, hi, limit):
            count += 1
            w = ((j+1)*f-z)/j
            bits = -valuation(w)
            assert bits < 6*y
            if bits < y.bit_length()-1:
                continue
            n = harmonic_index(w, bits, upper, y)
            if n is not None and n >= y:
                passed += 1
                if jet_matches(y, w, n, upper):
                    raise ArithmeticError((j,upper,z,n))
                if n <= 4096:
                    _, A, B, T = next(series(y))
                    direct = (A+(T if upper else 0)-integral(y,n,upper))/B
                    assert valuation(direct-w) < 7*y
        totals.extend((count, passed))
    return totals


if __name__ == "__main__":
    for j in range(3, 7):
        x = 1 << j
        rows = [check(j, 30, start=k, moving=k == 8*x)
                for k in range(6*x, 8*x+1)]
        print(j, rows[0], rows[-1], list(map(sum, zip(*rows))), flush=True)
