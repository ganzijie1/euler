"""Exact tests of the dyadic rounding step, including its three projections."""
from fractions import Fraction as F
from itertools import accumulate
from math import isqrt
from random import Random


def check(K):
    rng=Random(K)
    t=[F(rng.randrange(-100,101),rng.randrange(2,83)) for _ in range(5*K-1)]
    t.append(-sum(t))
    u=t.copy()
    j=isqrt(2*K)|1
    n=(2*j+1)*(j-1)//2
    assert K<=n<n+j<6*K
    G=j*(4*j*j-1)
    moment=sum(i*v for i,v in enumerate(t))
    m=round(moment*(4*j*j-1))
    t[n-K]+=F(m,G)
    t[n+j-K]-=F(m,G)
    residual=sum(i*v for i,v in enumerate(t))
    t[0]+=residual
    t[1]-=residual
    a=list(accumulate(accumulate(t)))
    assert a[-2:]==[0,0]
    prefix=[0]+[round(s) for s in accumulate(a[:-2])]
    rounded=[F(0)]*len(t)
    rounded[n-K]-=F(m,G)
    rounded[n+j-K]+=F(m,G)
    for i in range(len(a)-2):
        k=prefix[i+1]-prefix[i]
        rounded[i]+=k
        rounded[i+1]-=2*k
        rounded[i+2]+=k

    def poly(y):
        v=[F(0)]*(12*K+1)
        for i,s in enumerate(y,K):
            b=2*i*(2*i+1)*s
            v[i+1]+=b
            v[i]-=b
            v[2*i+2]-=b
            v[2*i]+=b
        return v

    p=poly(rounded)
    assert all(x.denominator==1 for x in p) and sum(p)==0
    H=list(accumulate([F(1,i) for i in range(1,len(p))],initial=F(0)))
    assert sum(a*b for a,b in zip(p[1:],H))==0
    fac=p.copy()
    for i in range(len(p)-1,1,-1):
        l=next((q for q in range(2,isqrt(i)+1) if i%q==0),0)
        if l:
            fac[l]+=fac[i]
            fac[i//l]+=fac[i]
        else:
            assert fac[i]==0
    diff=poly([x-y for x,y in zip(u,rounded)])
    terms=[(i,x) for i,x in enumerate(diff) if x]
    norm=sum(x*y/(i+j-1) for i,x in terms for j,y in terms)
    assert norm>=0
    print(K,float(norm*K**3)**0.5,flush=True)


for K in (8,16,32,64):
    check(K)

