"""Compute the corrected orbit with an independent evaluation of E1(1)."""
from flint import arb,ctx,fmpq
from math import factorial,comb

def verify(limit):
    ctx.prec=factorial(limit+4).bit_length()+300
    e=arb(1).exp()
    g=arb(1).expint(1)
    gamma=arb.const_euler()
    q0,q=1,2
    i0,i=g,2*g-1/e
    H=fmpq(0)
    for n in range(1,limit+1):
        H+=fmpq(1,n)
        assert q==sum(comb(n,j)**2*factorial(j) for j in range(n+1))
        a=2*H*q-i+fmpq(1,(n+1)**2)-q*gamma
        r=a-a.floor()
        lo=fmpq(1,((n+1)*(n+2))**2)
        assert 0<r<lo
        assert r>lo*(1-fmpq(2,(n+3)**2))
        q0,q=q,2*(n+1)*q-n*n*q0
        i0,i=i,2*(n+1)*i-n*n*i0
    print('Passed',limit,'positive integral and residual checks')

if __name__=='__main__':
    verify(180)
