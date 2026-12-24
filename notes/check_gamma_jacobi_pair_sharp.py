"""Exact wide pair projection with the smaller polynomial denominator."""
from fractions import Fraction as Q
from math import prod, comb, lcm
from collections import defaultdict

def check(h,D):
    l=h+D
    k=h//2+D
    m=l+k
    nodes=[D*(24*h+i) for i in range(m)]
    roots=[Q(-i) for i in range(l)]+[Q(-2*i-1,2) for i in range(k)]
    factors=[]
    for i in range(0,l,D):
        x=Q(-i)
        factors.append((x,prod(x-t for t in nodes)/prod(x-y for y in roots if y!=x)))
    L=2*lcm(*range(1,4*m+1))**2
    u=defaultdict(Q)
    for t in nodes:
        v=-2*L*prod(t-y for y in roots)*sum(b/(x-t) for x,b in factors)
        v/=prod(t-s for s in nodes if t!=s)
        u[t+D]+=v
        u[t]-=v
    assert sum(u.values())==0
    for t,v in u.items():
        assert v.denominator==1
        assert all(v%comb(s+h-1,h)==0 for s in (t,2*t))
    for i in range(h):
        assert not sum(v*(Q(1,2*t+i)-Q(1,t+i)) for t,v in u.items())
    ans=delta=Q(0)
    for t in range(min(u),max(u)+1):
        ans+=u[t]*delta
        delta+=Q(1,2*t+1)-Q(1,2*t)
    assert ans==L

if __name__=="__main__":
    for h in [2,3,5,7,8,13,21,32,43]:
        for D in [1,2,4,8]:
            check(h,D)
    print("36 wide pair checks passed")
