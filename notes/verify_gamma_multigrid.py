"""Exact checks of the common-grid restriction and output transfers."""
from fractions import Fraction as Q
from math import comb
from flint import fmpz_mat
from sympy import Symbol, Poly

X = Symbol("X")


def check(P, r):
    c = [int(i) for i in reversed(Poly(P, X).all_coeffs())]
    D = len(c) - 1
    assert abs(c[-1]) == 1 and c[0]
    N = 2 * D
    v = [[int(i == j) for j in range(D)] for i in range(D)]
    for h in range((2 * D + 2) * N + 1 - D):
        v.append([-c[-1] * sum(c[i] * v[h+i][j] for i in range(D))
                  for j in range(D)])
    # Restriction of arbitrary recurrence data to indices 0,k,...,Nk.
    # Intersection of the column spaces via the sum of their annihilators.
    rows = []
    for k in range(1, 2 * D + 3):
        A = fmpz_mat(v[:k*N+1:k])
        B, t = A.transpose().nullspace()
        rows.extend(B.transpose().tolist()[:t])
    assert fmpz_mat(rows).rank() == N + 1 - r
    for row in rows:
        assert all(sum(x * j**h for j, x in enumerate(row)) == 0 for h in range(r))


def R(m, x):
    return sum(Q(1, i) - 1/(x+i) for i in range(1, m))


if __name__ == "__main__":
    for r in range(1, 6):
        for extra in (1+X, (1+X)**2, 1+X+X**2, (X-2)*(X-4), X**4+1):
            check((1-X)**r * extra, r)
    for j in range(3, 42):
        for i in range(19):
            x = Q(i, 18)
            assert R(j, x) - R(j-1, x) == R(2, x/(j-1))/(j-1)
    print("25 recurrence intersections and 741 rational transfers passed")
