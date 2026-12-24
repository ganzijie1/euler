from flint import fmpq_series as Series, ctx, fmpq
from math import factorial
from sympy import primerange
from fractions import Fraction

def valuation(x,p):
    if not x: return 10**6
    n=int(x.p)
    d=int(x.q)
    v=0
    while n%p==0:
        n//=p
        v+=1
    while d%p==0:
        d//=p
        v-=1
    return v

N=144
ctx.cap=N+2
h=[fmpq(0)]
for i in range(1,N+2): h.append(h[-1]+fmpq(1,i))
I=Series([fmpq(1,factorial(n)**2) for n in range(N+2)])
S=Series([h[n]/factorial(n)**2 for n in range(N+2)])
W=Series([0,1])*(-2*S/I).exp()
Z=W.reversion()
assert all(Z[n]>0 for n in range(1,N+2))
for p in primerange(2,N+1):
    for V in (W,Z):
        if p<5:
            assert min(valuation(V[n+1],p)+2*n//(p-1) for n in range(1,N+1))==0
        else:
            lam=Fraction(3*p-2,p*(p-1))
            assert min(valuation(V[n+1],p)+n*lam for n in range(1,N+1))==Fraction(1,p-1)
            n=p
            while n<=N:
                assert valuation(V[n+1],p)+n*lam==Fraction(1,p-1)
                n*=p
            for n in range(p,N+1):
                a,t=divmod(n,p)
                c=-2 if V is W else 2*(t+1)
                diff=p**(3*a)*factorial(a)*V[n+1]-c**a*V[t+1]
                assert valuation(diff,p)>0,(p,n)
z=Series([0,1])
delta=z
for i in range(1,N+1):
    delta*=(1-z**i)**24
for p,c,depth in [(2,4,4),(3,-3,2)]:
    assert min(valuation(Z[i+1]*c**i-delta[i+1],p) for i in range(1,N+1))==depth
print('passed',N)
