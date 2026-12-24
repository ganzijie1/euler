"""Finite unrounded checks of the two local conditions and the null direction."""
from collections import defaultdict
from fractions import Fraction as F
from math import comb, lcm, factorial
from sympy import factorint
from check_gamma_inverse_one import inverse, layered, clear


def sample(d):
    n = 1024
    w = defaultdict(int, {n:1})
    for (a,b,x), value in clear(n,d).items():
        w[a*x] += value
        w[b*x] -= value
    for p, base, exponent in ((5,2,10),(7,3,7)):
        anchor = base**exponent
        loc = defaultdict(F, {anchor:F(1)})
        for a,b in ((base,1),(p,p-1)):
            rhs = [-exponent]+[0]*d if b == 1 else [0]+[
                -F(1,anchor**j)/(F(1,a**j)-F(1,b**j)) for j in range(1,d+1)]
            for x, v in inverse(layered((n+b-1)//b,p,d),rhs):
                assert v.numerator % p == 0 and v.denominator % p
                loc[a*x] += v
                loc[b*x] -= v
        den = lcm(*(x.denominator for x in loc.values()))
        scale = den*(1 if p==5 else 5)
        scale *= pow(scale,-1,p)
        for j in set(loc)|set(w):
            w[j] += int(scale*(loc[j]-w[j]))
    for j,x in w.items():
        assert n <= j <= 16*n
        assert x%5 == int(j==n) and x%7 == int(j==2187)
    assert sum(w.values()) == 1
    assert all(sum(F(v,i**j) for i,v in w.items())==0 for j in range(1,d+1))
    logs = defaultdict(int)
    for i,v in w.items():
        for q,h in factorint(i).items():
            logs[q] += h*v
    assert not any(logs.values())
    print(d, len(w), 'two local congruences and all rows passed')


def null_direction(d, n, a):
    def value(x):
        total = F()
        odd = 0
        product = 1
        for j in range(n+1):
            i = x+j
            coeff = (-1)**(n-j)*comb(n,j)*(i*(i+1))**d
            total += coeff*(F(1,2*i+1)-F(1,2*i+2))
            odd += coeff*(-1)**(i+1)
            product *= 2*i+1
        assert total == F(-1,4)**d*(-2)**n*factorial(n)/product
        return total,odd
    t,u = value(a)
    s,v = value(a+1)
    assert (2*a+2*n+3)*s == (2*a+1)*t
    assert u*v<0 and abs(u)>=2**n*a**(2*d)


if __name__ == '__main__':
    for d in (6,8,10):
        sample(d)
    for d in range(2,22,2):
        for a in (3,100,1024):
            for n in (2*d+1,3*d,5*d+1):
                null_direction(d,n,a)
    print('90 exact harmonic identities passed')
