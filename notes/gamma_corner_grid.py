"""Exact translated-grid checks for the midpoint approximation."""
from fractions import Fraction as F
from math import ceil, floor, gcd, log, sqrt
from sympy import bernoulli, divisors
from gamma_joint_gcd import sequences


def midpoint(h, u, J):
    n = 2**h
    s, b = sqrt(2*n), 2*n+1
    k = ceil(4*s/log(b))+1
    w = b**k
    z = 4*sum((h*F(1, 3**j)+F(1, (4*n+1)**j))/j
              for j in range(1, 2*ceil(2*s), 2))
    z -= sum(F(bernoulli(2*r))*(2-4**r)/(r*b**(2*r))
             for r in range(1, ceil(4*s/log(n))+1))
    return w, F(J[n]*w+corner(n, k), u[n])-w*z


def corner(n, k):
    b = 2*n+1
    v = [0, -1]
    for i in range(2*k):
        v.append(v[-2]-(i+1)*v[-1]-2)
    a, c = 1, -1
    for r in range(2, n+1):
        a, c = c, (2*r-3)*c-(r-1)**2*a
    N = 0
    for _ in range(k):
        N = N*b+v[0]*((n-1)*c-n*n*a)-v[1]*c
        v = [-v[i+2]-(i+1)*v[i+1]+v[i]+i*v[i-1]
             for i in range(len(v)-2)]
    return (-1)**n*N


def best(w, x, radius):
    lo, hi = ceil(x-radius), floor(x+radius)
    for d in map(int, reversed(divisors(w))):
        p = d*(hi//d)
        if p >= lo:
            assert gcd(p, w) == d
            return d
    raise AssertionError("empty interval")


if __name__ == "__main__":
    u, J = sequences(4096)
    for h in range(3, 13):
        n = 2**h
        w, x = midpoint(h, u, J)
        # Rational radius <= W exp(-4s), using an upper bound for exp.
        from decimal import Decimal, localcontext, ROUND_CEILING
        with localcontext() as ctx:
            ctx.prec = 60
            ctx.rounding = ROUND_CEILING
            t = 4*Decimal(2*n).sqrt().next_plus()
            radius = F(w)/F(t.exp().next_plus())
        g = best(w, x, radius)
        print(n, gcd(w, round(x)), g, round(float(g/radius), 5))
