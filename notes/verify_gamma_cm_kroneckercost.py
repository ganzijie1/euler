from sympy import primerange
from flint import arb,ctx
from bisect import bisect_left
ctx.prec=165
B=10**30
N=10**6
def key(x):
    y=(x*B).floor().unique_fmpz()
    assert y is not None
    return int(y)
v=[]
for p in primerange(N+1):
    h=p
    z=arb(int(p)).log()
    while h<=N:
        v.append((-key(z/int(h)),int(h)))
        h*=p
v.sort()
tail=key(arb(N).log()/N)+1
def search(m):
    best=(B,())
    calls=[0]*(m+1)
    def rec(r,i,k,path):
        nonlocal best
        calls[k]+=1
        if abs(r)<best[0]:best=abs(r),path
        if k==0:return
        assert abs(r)>k*tail+best[0]
        if k==1:
            j=bisect_left(v,(-abs(r),0),lo=i)
            for u in (j-1,j):
                if i<=u<len(v):
                    z,h=v[u]
                    s=1 if r>0 else -1
                    rec(r+s*z,u,0,path+(s*h,))
            return
        for j in range(i,len(v)):
            z,h=v[j]
            if -k*z+best[0]<abs(r):break
            for s in (1,-1):
                y=r+s*z
                if abs(y)<=-(k-1)*z+best[0]:
                    rec(y,j,k-1,path+(s*h,))
    def seed():
        nonlocal best
        r=key(arb.const_euler())
        path=[]
        for _ in range(m):
            j=bisect_left(v,(-abs(r),0))
            z,h=min(v[max(j-1,0):j+1],key=lambda t:abs(abs(r)+t[0]))
            s=1 if r>0 else -1
            r+=s*z
            path.append(s*h)
        best=abs(r),tuple(path)
    seed()
    rec(key(arb.const_euler()),0,m,())
    print(m,best,calls)
for m in range(2,5):search(m)
