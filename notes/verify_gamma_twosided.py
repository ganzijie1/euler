"""Check the unrounded two-axis construction over the rationals."""
from collections import defaultdict
from fractions import Fraction as Q
from math import comb


def example(n):
    J = 2*n + 1
    K = n*n*J
    c = [(-1)**(j+1)*comb(J,j) for j in range(J+1)]
    W = {}
    for j in range(J+1):
        for k in range(K, K+n+1):
            x = Q(c[j])
            for i in range(K, K+n+1):
                if i != k:
                    x *= Q(j-i,k-i)
            assert x.denominator == 1
            W[j,k] = int(x)
    for h in range(n+1):
        for j in range(J+1):
            assert sum(W[j,k]*k**h for k in range(K,K+n+1)) == c[j]*j**h
        for k in range(K,K+n+1):
            assert sum(W[j,k]*j**h for j in range(J+1)) == 0
    nu = defaultdict(int)
    for (j,k), w in W.items():
        if j:
            nu[Q(j,k)] += w
    for h in range(-n,n+1):
        assert sum(w*r**h for r,w in nu.items()) == int(h<=0)
    return nu


def convolution(u,v):
    out = defaultdict(int)
    for r,w in u.items():
        for t,z in v.items():
            out[r*t] += w*z
    return {r:w for r,w in out.items() if w}


def transform(nu):
    mu = defaultdict(int)
    for r,w in nu.items():
        mu[r] += 2*w
    for r,w in convolution(nu,nu).items():
        mu[r] -= w
    return {r:w for r,w in mu.items() if w}


if __name__ == '__main__':
    for n in range(1,14):
        nu = example(n)
        if n <= 4:
            mu = transform(nu)
            for h in range(-n,n+1):
                assert sum(w*r**h for r,w in mu.items()) == int(h<=0)
            assert max(mu) <= Q(1,n*n)
            from sympy import factorint
            logs = defaultdict(int)
            for r,w in mu.items():
                for m,sgn in ((r.numerator,1),(r.denominator,-1)):
                    for p,e in factorint(m).items():
                        logs[p] += sgn*w*e
            assert not any(logs.values())
    print('integer matrix, positive and negative moments verified n=1..13')
    print('expanded convolution and exact prime exponents verified n=1..4')
