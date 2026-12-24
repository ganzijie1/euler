"""Exact checks of the formal moment derivatives and reflection exception."""
import sympy as s
from math import factorial

T, z, w, c = s.symbols("T z w c")
limit = 12


def cumulant(j):
    if j == 1:
        return T
    if j % 2:
        return -factorial(j-1)*(w if j == 3 else s.Symbol(f"z{j}"))
    return factorial(j-1)*s.zeta(j).subs(s.pi**2, 6*z)


moments = [s.Integer(1)]
for n in range(1, limit+1):
    poly = s.expand(sum(s.binomial(n-1, j-1)*cumulant(j)*moments[n-j]
                        for j in range(1, n+1)))
    moments.append(poly)
    assert s.pi not in poly.free_symbols and not poly.has(s.pi)
    assert s.diff(poly, T) == s.expand(n*moments[n-1])
    assert s.expand(s.diff(poly, w) + s.diff(poly, T, 3)/3) == 0
    heat = sum(s.diff(cumulant(j), z)*s.diff(poly, T, j)/factorial(j)
               for j in range(2, n+1, 2))
    assert s.expand(heat - s.diff(poly, z)) == 0
    if n >= 3:
        reflection = s.expand(poly - (-1)**n*poly.subs(T, -T))
        assert s.expand(reflection.coeff(T, n-3) + 4*s.binomial(n, 3)*w) == 0

assert s.expand(moments[2] - moments[2].subs(T, c-T) - c*(2*T-c)) == 0
print("All symbolic identities through degree", limit, "passed")
