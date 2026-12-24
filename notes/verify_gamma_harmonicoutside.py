from fractions import Fraction as F
from math import comb,factorial,prod
from sympy import nextprime
from math import isqrt
from verify_gamma_harmonicprofile import run
from verify_gamma_harmonicpoles import vp


def test(M):
    p=int(nextprime(isqrt(M)))
    s=max(p-1,isqrt(10201*M)//100)
    w=run(M,1,1)
    S=[sum(w[k:]) for k in range(M+1)]
    for q in (2,3,5,7):
        d=max(vp(k,q) for k in range(1,M+1) if S[k])
        assert s<(q**(d+1)-1)*(d+1)
        z=F(1,q)
        J=sum(S[k]/(k+z) for k in range(1,M+1))
        assert vp(J,q)>=vp(factorial(s),q)
    a=next(a for a in range(2,p) if pow(a,(p-1)//2,p)==p-1)
    u=v=0
    for k in range(1,M+1):
        R=S[k]*pow(k*k-a,-1,p)
        u+=k*R
        v-=R
    assert (2*u+1)%p==0 and v%p==0
    print(M,p,'ok')


if __name__=='__main__':
    for M in (120,168,288,360,528,840,960,1368,1680):
        test(M)
