"""Exact integer weights and interval error checks."""
from fractions import Fraction
from math import lcm, prod
from flint import arb, ctx


def check(n):
    a = [(4*j+1)**2 for j in range(n)]
    q = 2**(4*n)*lcm(*range(1,4*n+1))**5
    s = sum(Fraction(1, i) for i in a)
    c = []
    for j in a:
        w = prod(Fraction(i, i-j) for i in a if i != j)
        d = -q*w*(s-Fraction(1,j))
        assert d.denominator == 1
        c.append(d.numerator)
    for k in range(n):
        assert sum(d*i**k for i,d in zip(a,c)) == (q if k==1 else 0)
    if n <= 10:
        ctx.prec = (n+2)*q.bit_length()+100
        err = arb.const_euler()+sum(d*(1+arb(i)/q).lgamma() for i,d in zip(a,c))
        scale = arb(q)/n*prod(arb(i)/(q+i) for i in a)
        assert scale/4 < err and err < 10*scale
        print(n, float(err.log()/arb(10).log()),float(err/scale))


if __name__ == '__main__':
    for n in range(2, 81):
        check(n)
