from math import lcm, factorial, gcd, prod
from fractions import Fraction as F
from flint import arb, ctx


def test(q,z):
    d = 1
    partial = F(0)
    for m in range(1,81):
        d *= q**m-1
        partial += z**m*factorial(m-1)/d
        c = factorial(m)
        while gcd(c,q)>1:
            c //= gcd(c,q)
        factor = (d*abs(z.numerator)**m*lcm(*range(1,m+1)))/(c*z**m)
        assert factor.denominator == (factor*partial).denominator == 1
    def tail(m):
        value = arb(0)
        term = arb(z.numerator)/z.denominator/(q**(m+1)-1)
        for r in range(1,31):
            value += term
            term *= arb(z.numerator)*(m+r)/z.denominator/(q**(m+r+1)-1)
        return value+arb(0,2*abs(term))
    for j in range(1,9):
        u = [tail(90+i) for i in range(1+j*(j-1)//2)]
        for l in range(1,j):
            for _ in range(l):
                u = [q**l*b-a for a,b in zip(u,u[1:])]
        assert not u[0].contains(0)
    print(q,z,'ok')


if __name__=='__main__':
    ctx.prec=4096
    for q in (2,3,4,6,10):
        for z in (F(1),F(-2,3),F(7,5)):
            test(q,z)
