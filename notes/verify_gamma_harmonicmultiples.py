from math import comb,prod
from fractions import Fraction as F
from sympy import nextprime


def check(q,k,h):
    g=int(nextprime(k))
    A=lambda j:prod(g*j+r for r in range(1,g+1))
    def row(b,j):
        return sum(F(1,g*b*j+r) for r in range(1,g*b+1))-sum(F(1,b*j+r) for r in range(1,b+1))
    for b in range(2,k+1):
        j=(q-1)*pow(g*b*b,-1,q*q)%(q*q)
        assert (g*b*b*j+1)%(q*q)==q
        u=[(-1)**i*comb(h,i)*A(j+i) for i in range(h+1)]
        assert sum(v*row(1,j+i) for i,v in enumerate(u))==0
        for c in range(2,k+1):
            y=q*sum(v*(2*q*row(c,j+i)-row(c*c,j+i)) for i,v in enumerate(u))
            assert y.denominator%q
            if b>c:
                assert y.numerator%q==0
            if b==c:
                assert (y.numerator+y.denominator*A(j))%q==0 and y.numerator%q
    print(q,k,h,'passed',flush=True)


if __name__=='__main__':
    for k in (2,3,4,5):
        for h in (12,19):
            check(1000003,k,h)
