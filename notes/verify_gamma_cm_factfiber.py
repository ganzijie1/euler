"""Exact rational coefficients and ball error on a middle fiber."""
from flint import fmpq as Q, arb, ctx
from math import ceil,log,comb,factorial

def pair(n,m,r=3):
    H=[Q(0)]
    for i in range(1,n+1):
        H.append(H[-1]+Q(1,i))
    def term(t):
        return factorial(t)*comb(n,t)**r,r*H[n-t]-(r-1)*H[t]
    A=Q(0)
    B=0
    h=n//2
    for k in range(-(h//(m+1)),(n-h)//(m+1)+1):
        t=h+(m+1)*k
        s=h-m*k
        if 0<=s<=n:
            u,p=term(t)
            v,q=term(s)
            A+=u*v*((m+1)*p-m*q)
            B+=u*v
    return A/B

if __name__=='__main__':
    for n in (64,128,256,512,1024,2048,4096):
        m=ceil(log(n))
        x=pair(n,m)
        ctx.prec=2*n+128
        d=arb(x)-arb.const_euler()
        assert not d.contains(0)
        print(n,m,x.q.bit_length(),-float(abs(d).log()/arb(2).log()),flush=True)
