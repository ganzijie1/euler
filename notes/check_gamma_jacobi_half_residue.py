"""Exact half-pole interpolation at a chosen prime."""
from fractions import Fraction as Q
from math import lcm, prod
from sympy import nextprime

def test(h,p):
    N=512*h
    k=(h+2)//2
    d=h+1+k
    r=p*((((N-10*h)//p)-1)//2*2+1)
    a=(r-1)//2-k+1
    nodes=range(a,a+d)
    assert 8*a>=N and 2*(a+d)<=N
    roots=[Q(-j) for j in range(h+1)]+[Q(-2*j-1,2) for j in range(k)]
    M=2**(10*d)*lcm(*range(1,4*d+1))
    summands=[]
    for x in roots[h+1:]:
        summands.append((x,prod(x-t for t in nodes)/prod(x-y for y in roots if x!=y)))
    weights=[]
    for t in nodes:
        u=2*prod(t-x for x in roots)
        u*=sum(y/(x-t) for x,y in summands)/prod(t-s for s in nodes if t!=s)
        assert (M*u/p).denominator==1
        weights.append(M*u/p)
    def value(g):
        return sum(w*(g(2*t+2)-g(t+1)-g(2*t)+g(t)) for t,w in zip(nodes,weights))
    for j in range(h):
        assert value(lambda x: Q(1,x+j))==0
    assert sum(w*(Q(1,2*t+1)-Q(1,2*t)) for t,w in zip(nodes,weights))==Q(M,p)

if __name__=="__main__":
    count=0
    for h in [1,2,3,4,5,6,11,16,23,32,43]:
        for b in [100,117,160,185,230]:
            test(h,int(nextprime(b*h)))
            count+=1
    print(count,"exact half-residue checks passed")
