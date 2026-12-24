from flint import fmpq,arb,ctx
from sympy import primerange


def partial(h,n):
    C=B=fmpq(0)
    fac=1
    for m in range(1,n+1):
        fac*=-m
        z=2**m-1
        term=fmpq(-z**(h-1),fac*m**(h-1))
        C+=term
        B+=term*fmpq(2-(h-1)*z,2*m)
    return B/C


if __name__=='__main__':
    ctx.prec=256
    for h in range(4,11):
        n=4*2**h
        r=partial(h,n)
        assert all(r.q%p==0 for p in primerange(n//2+1,n+1))
        gap=arb(r)-arb.const_euler()
        assert gap>0
        print(h,n,int(r.q).bit_length(),float(gap),flush=True)
