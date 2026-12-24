"""Small exact tests for the subdivision tree and positive harmonic forms."""
from fractions import Fraction as F
from math import gcd, lcm


def d(n):
    return 4*n*(n+1)*(2*n+1)


def lift(k,R,r):
    nodes=[n for j in range(k+2) for n in range(R<<j,(R+1)<<j)]
    L=1
    steps=[]
    for n in nodes:
        g=gcd(L,d(n))
        steps.append((n,L//g,d(n)//g))
        L=lcm(L,d(n))
    assert L%r.denominator==0
    x=int(L*r)
    J=-(-r*d(R)//1)
    res={}
    for n,u,m in reversed(steps[1:]):
        assert m<=5*n
        low=int(J)+5*n
        b=low+(x*pow(u,-1,m)-low)%m
        assert (x-b*u)%m==0
        x=(x-b*u)//m
        res[n]=b
    assert 0<x<=J
    res[R]=x
    assert sum(F(b,d(n)) for n,b in res.items())==r
    assert all(b>=res[n//2] for n,b in res.items() if n!=R)
    return res


def test(k,S,R):
    N=2**k
    H=F(0)
    for n in range(1,2*N+1):
        H+=F(1,n)
        if n==N:
            x=H-F(1,2*N)
    y=H-F(1,4*N)
    base=S*((k+1)*x-k*y)
    A=int(base)
    r=base-A
    assert r*R**2>=400
    res=lift(k,R,r)
    assert max(res.values())<=S
    W={}
    for n,b in res.items():
        for i,value in ((n,b),(2*n,-b),(2*n+1,-b)):
            W[i]=W.get(i,0)+value
    assert min(w+(0 if n<N else (k+1)*S if n<2*N else S) for n,w in W.items())>=0
    assert base-sum(w*(F(1,2*n)+F(1,2*n+2)) for n,w in W.items())==A
    print(k,S,A,R,len(res),max(res.values()))


if __name__=='__main__':
    for k in (3,4,5,6):
        test(k,10**8,200)
