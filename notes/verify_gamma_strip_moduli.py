"""Compute the full modulus by integer changes of basis, without using gamma."""
from fractions import Fraction as F
from math import comb, factorial, lcm, gcd, prod, isqrt, log
from sympy import factorint
from verify_gamma_tensor_balanced import moments

def check(k):
    n=1<<k
    d=k-1+k%2
    T=list(moments(k,d))
    A=sum((1+(-1)**j*comb(d,j)*T[j-1])/j for j in range(1,d+1))
    N=[n]*(k-1)
    Z=[2*n]*k
    J=range(1,d+1)
    I=range(n+isqrt(n*k**4),n+isqrt(n*k**4)+d+2)
    layers=[]
    def insert(b,X,Y):
        layers.append([F((-1)**j*factorial(j-1)*comb(d,j)*comb(b+j-1,j-1)
                       *prod(comb(t+j-1,j) for t in X),
                        prod(comb(t-1,j) for t in Y)) for j in J])
    for a in range(d): insert(n-1+a,N,Z)
    for a in range(1,k+1): insert(n-1,N,[2*n+1]*a+Z[a:])
    for a in range(1,k): insert(n,[n+1]*a+N[a:],Z)
    for _ in range(d+1):
        for i in range(2):
            Z[i]+=1
            insert(n-1,N,Z)
    L=lcm(*(v.denominator for row in layers for v in row))
    a=int(A*L)
    assert a==A*L
    coeffs=[[int(v*L) for v in row] for row in layers]
    b=[sum(row[j-1]*comb(t+j-1,j-1) for j in J) for row in coeffs for t in I]
    B=max(map(abs,b))
    assert gcd(*b)==1 and max(b)<0
    blocks=[prod(p**(k*e) for p,e in factorint(2*n-i).items() if p>4*d) for i in J]
    assert L%prod(blocks)==0
    count=sum(B*r>=L for r in blocks)
    candidate=A.limit_denominator(1000000)
    q=candidate.denominator
    gap=min(q*a%L,-q*a%L)
    print(k,d,L.bit_length(),count,q,round(log(gap)-log(B),3),round(log(n*k*k),3),flush=True)
if __name__=='__main__':
    for k in range(9,17):
        check(k)

