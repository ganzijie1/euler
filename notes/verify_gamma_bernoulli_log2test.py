from math import isqrt,factorial
from sympy import primerange
from flint import arb,ctx
from verify_gamma_bernoulli_signed import best_residue


def mass(m):
    s=2*4**m
    for p in primerange(2,isqrt(43*m)+1):
        r=p
        while r*p<=43*m:
            r*=p
        s*=r
    return s


def run(M):
    ctx.prec=16*M+1024
    x=arb.const_euler()
    y=arb(2).log()
    miss=[]
    for m in range(16,M+1):
        h=int((arb(3*m)/5).exp().floor().unique_fmpz())
        assert h**3*mass(m)*factorial(m)**2<(100*m+1)**(2*m+2)
        b=1<<(4*m)
        a=int((b*mass(m)*x).floor().unique_fmpz())
        c=int((b*y).floor().unique_fmpz())
        if min(best_residue(a,b,h),best_residue(c,b,h))-h<=2*b//(h*h):
            miss.append(m)
    print(M,len(miss),miss[:20])


if __name__=='__main__':
    run(512)
