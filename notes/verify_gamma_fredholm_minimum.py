"""Integer checks of the bounds for the last centered difference."""
from math import comb, lcm, factorial
from fractions import Fraction


def check(n):
    B = lcm(*range(1, 2*n+1))
    C = comb(2*n, n)
    A = [(-1)**(j-1)*B*comb(2*n, n-j)//(j*C) for j in range(1, n+1)]
    V = [(-1)**(n-j)*j*comb(2*n, n-j)//n for j in range(1, n+1)]
    H = sum(Fraction(1, j) for j in range(1, n+1))
    assert 2*sum(map(abs, A)) == B*H
    assert 2*sum(map(abs, V)) == C
    assert B > 3*n*n*C
    best = [a-3*n*(-1)**(n-1)*v for a, v in zip(A, V)]
    assert 2*sum(map(abs, best)) == B*H-3*n*C
    assert 2*sum(j*a for j, a in enumerate(best, 1)) == B
    if n <= 60:
        for k in range(1, 2*n, 2):
            assert sum(v*j**k for j, v in enumerate(V, 1)) == (
                factorial(k) if k == 2*n-1 else 0)
    # E/d between 1/(4BC) and 4/(BC), by zeta bounds and Bernoulli inequality.
    assert 2*n**3 < B**2 and 4*n < B*C
    # sum_{i>=2} binom(2n+i,i) (n/B)^i bounded by a geometric tail.
    x = Fraction(n*(2*n+1), B)
    assert x < 1 and 3*x*x/(1-x) < Fraction(1, 4*B*C)
    # Uniform tail ratio below 1/2, using exp(n)<3^n.
    assert 8*H*n**2*3**n < B
    # (2n-4)! / B^(2n-3) > 4d.
    assert (2*n-1)*B**2 > 8*factorial(2*n)//factorial(2*n-4)


if __name__ == "__main__":
    for order in range(40, 201):
        check(order)
    print("161 orders checked, including the signed endpoint bounds")
