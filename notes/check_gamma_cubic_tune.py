"""Null weights with opposite convolution signs, exact rational checks."""
from fractions import Fraction as F
from collections import defaultdict
from math import lcm
import sympy as sp

x=sp.Symbol("x")
def moment(j,m):
    def B(n):
        return (1-sp.Rational(1,2**j))*(n**(-j)-(n+1)**(-j))
    return (m+1)*B(m)-2*(4*m+1)*B(2*m)

def series(j,a,b):
    m=a/x+b
    return sp.series(moment(j,m),x,0,7).removeO().expand()

v=[series(4,a,b) for a,b in [(1,0),(2,0),(1,1),(1,2)]]
mat=sp.Matrix([[f.coeff(x,i) for f in v] for i in (4,5,6)])
sol=mat.nullspace()[0]
coefs=list(map(int,sol*lcm(*(int(t.q) for t in sol))))
points=list(zip(coefs,[(1,0),(2,0),(1,1),(1,2)]))
def combined(j):
    return sp.expand(sum(t*series(j,a,b) for t,(a,b) in points))

assert combined(4)==0
assert combined(6)!=0
assert sp.expand(combined(2)+combined(6)/21)==0
print(points,combined(6),flush=True)

def weights(r,terms):
    w=defaultdict(int)
    def B(n,a):
        for j,t in [(n,1),(n+1,-1),(2*n,-1),(2*n+2,1)]:
            w[j]+=a*t
    for t,(a,b) in terms:
        n=a*r+b
        B(n,(n+1)*t)
        B(2*n,-2*(4*n+1)*t)
    return {k:v for k,v in w.items() if v}

def check(r):
    vs=[weights(r,[(1,(1,0))]),weights(r,points)]
    indices={i for w in vs for i in w}
    indices.update(i*j for w in vs for i in w for j in w)
    U={}
    S=F(0)
    for i in range(1,max(indices)+1):
        S+=F(1,i)
        if i in indices:
            U[i]=S-F(1,2*i)
    for idx,w in enumerate(vs):
        assert sum(w.values())==0 and sum(U[i]*a for i,a in w.items())==0
        assert all(sum(a*sp.factorint(i).get(p,0) for i,a in w.items())==0
                   for p in sp.primerange(2,max(w)+1))
        Q=sum(a*b*U[i*j] for i,a in w.items() for j,b in w.items())
        print(r,idx,float(Q*r**(8+4*idx)),flush=True)
        assert Q*(-1)**idx>0

if __name__=='__main__':
    for r in (5,8,12):
        check(r)
