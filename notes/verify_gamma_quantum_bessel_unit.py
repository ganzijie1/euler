from fractions import Fraction as Q
from math import comb, prod
from collections import defaultdict
from sympy import factorint


def build(q,D):
    m=D+1
    n=q*m
    r=n-1
    weights=defaultdict(int)
    for a in range(1,n+2):
        L=prod(Q(-r-q*i,q*(a-i)) for i in range(1,n+2) if a!=i)
        c=(-1)**r*comb(n,r)*(q*a)*comb(q*a+n,n)*L*q**(2*n)
        assert c.denominator==1
        for k in range(m+1):
            t=c.numerator*(-1)**(m-k)*comb(m,k)*(a+k)**D
            weights[q*(a+k)]+=t
            weights[a+k]-=t
    return weights,q**(2*n-D)


def verify(D):
    A,u=build(2,D)
    B,v=build(3,D)
    r=pow(u,-1,v)
    s=(1-r*u)//v
    w={i:r*A[i]+s*B[i] for i in set(A)|set(B)}
    assert max(w)<=12*(D+1)+3
    logcoeff=defaultdict(int)
    H=total=Q(0)
    for j in range(1,max(w)+1):
        H+=Q(1,j)
        total+=w.get(j,0)*(H-Q(1,2*j))
        for p,k in factorint(j).items():
            logcoeff[p]+=k*w.get(j,0)
    assert total==1 and not any(logcoeff.values())
    for k in range(D+1):
        assert sum(Q(value,i**k) for i,value in w.items())==0


if __name__=="__main__":
    for D in range(2,42,2):
        verify(D)
    print("20 exact unit corrections")
