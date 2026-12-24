from verify_gamma_harmonicfirst import run
from math import isqrt,comb,factorial,prod
from sympy import nextprime
from fractions import Fraction as F


def check(M):
    w=run(M,1,1)
    p=int(nextprime(isqrt(M)))
    for h in (1,2,p,p+1,2*p+2,p*((M+p-1)//p)):
        coeff=[0]*(M+h+1)
        for i in range(h+1):
            c=(-1)**i*comb(h,i)*(1+p*i)
            for j,v in enumerate(w):
                coeff[i+j]+=c*v
        val=sum(F(c,1+p*j) for j,c in enumerate(coeff))
        exact=-p**(h+1)*factorial(h)*sum(F(j*v,prod(1+p*(j+i) for i in range(h+1))) for j,v in enumerate(w))
        assert val==exact
        u=val/(p**(h+p-1)*factorial(h))
        assert u.denominator%p
        assert (u.numerator-comb(h+p-2,p-2)*u.denominator)%p==0
    print(M,p,'ok')


if __name__=='__main__':
    for M in [16,24,26,48,50,120,122,168,170,288]:
        check(M)
