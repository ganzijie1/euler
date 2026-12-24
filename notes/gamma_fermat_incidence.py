"""Exact small-field checks of the five jets and the integer-lift relation."""
from itertools import combinations_with_replacement
from flint import nmod_poly, nmod_mat
from sympy import primerange


def jets(p):
    e, b, c = [1], [0], [0]
    fact = 1
    harm = 0
    for k in range(1, p):
        inv = pow(k, -1, p)
        harm = (harm+inv) % p
        fact = fact*inv % p
        e.append(fact)
        b.append(fact*harm % p)
        c.append(inv)
    return tuple(nmod_poly(poly, p) for poly in (e, b, c))


def fermat(p, a):
    return (pow(a, p-1, p*p)-1)//p


def checks(p, h, degree, width):
    e, b, c = jets(p)
    x = nmod_poly([0,1], p)
    y = x+h
    t, s, w = e(y), b(y), c(-x*pow(h,-1,p))
    assert x*e.derivative() == x*e+x**p
    assert x*b.derivative() == x*b+e-1
    assert y*t.derivative() == y*t+x**p+h
    assert y*s.derivative() == y*s+t-1
    assert x*y*w.derivative() == x**p-x
    for a in range(1,p-h):
        assert ((a+h)*fermat(p,a+h)-a*fermat(p,a)-h*fermat(p,h)+h*int(w(a))) % p == 0
    rows = []
    for variables in combinations_with_replacement((1,e,b,t,s,w), degree):
        prod = x**0
        for f in variables:
            prod = (prod*f).truncate(p)
        for i in range(width):
            rows.append([0]*i+[int(prod[j]) for j in range(p-i)])
    assert nmod_mat(rows,p).rank() == len(rows)
    return p-h-1


if __name__ == '__main__':
    count = 0
    for p in primerange(43, 100):
        for h in (1,2,p//2,p-1):
            count += checks(p,h,2,2)
    for h in (1, 100, 500):
        count += checks(503,h,2,4)
    print('integer lift identities checked', count)
