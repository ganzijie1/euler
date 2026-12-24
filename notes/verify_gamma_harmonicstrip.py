from verify_gamma_harmonicfirst import run
from verify_gamma_harmonicpoles import vp
from fractions import Fraction as F
from math import isqrt,factorial
from sympy import nextprime


def test(M,q):
    w=run(M,1,1)
    s=int(nextprime(isqrt(M)))-2
    for z in (0,q,q*q):
        J={b:F(0) for b in [1,q,q*q]}
        U={b:F(0) for b in [1,q]}
        total=unit=F(0)
        for i in range(1,M*q*q+1):
            total+=F(1,i+z)
            if i%q:
                unit+=F(1,i+z)
            for b in J:
                if i%b==0 and i//b<=M:
                    J[b]+=total*w[i//b]
            for b in U:
                if i%(b*q)==0 and i//(b*q)<=M:
                    U[b]+=unit*w[i//(b*q)]
        a=F(q-1,q)
        V=((1+a)*U[1]-U[q])/a**2
        assert vp(V,q)>=s+vp(factorial(s),q)+1
        if z==0:
            assert V==1-(J[1]-2*J[q]+J[q*q])/a**2
            assert V!=1


if __name__=='__main__':
    for M in (16,24,26,48,50):
        for q in (2,3,5,7):
            test(M,q)
        print(M,'passed',flush=True)
