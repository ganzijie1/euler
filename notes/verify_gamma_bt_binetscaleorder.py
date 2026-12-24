"""Exact evaluation of the polynomial-to-kernel transform."""
from math import prod, comb, factorial
from sympy import I, Rational, Symbol, expand, re, cancel


def check(a, ell, d):
    X = Symbol("X")
    nodes = range(a, a+ell+1)
    D = prod(1-X/n for n in nodes).as_poly(X)
    E = sum(D.nth(j)*X**j for j in range(ell//8+1))
    P = X**(d+2)*(1-X**2/49)**2
    R = cancel(-P.subs(X, X/I)*E/X)
    w = [R.subs(X, n)*(-1)**i*comb(ell, i)*Rational(prod(nodes), factorial(ell))
         for i, n in enumerate(nodes)]
    for h in range(d+1):
        assert sum(u/n**h for u, n in zip(w, nodes)) == 0
    for t in (Rational(1, 3), 1, 3, 8, 23):
        val = sum(u*t**2/(n*n+t*t) for u, n in zip(w, nodes))
        rhs = P.subs(X, t)*re(expand(E.subs(X, I*t)/D.eval(I*t)))
        assert val == rhs


if __name__ == "__main__":
    for args in ((53, 24, 4), (117, 33, 8), (281, 48, 12)):
        check(*args)
    print("15 exact kernel comparisons passed")
