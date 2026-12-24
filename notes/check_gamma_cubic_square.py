"""Verify the sparse quadratic residues and projected test vectors."""
from collections import defaultdict
from math import isqrt
from flint import fmpq as F
from sympy import primerange


def Z(m):
    l,e = divmod(m,2)
    v = defaultdict(int)
    for t,b in ((l,l+1-e),(m,-2*(4*l+1+2*e))):
        v[t]+=b
        v[t+1]-=b
        v[2*t]-=b
        v[2*t+2]+=b
    return v


def U(i):
    return F.harmonic(i)-F(1,2*i)


def square(m):
    v = Z(m)
    assert sum(v.values())==sum(c*U(i) for i,c in v.items())==0
    q = sum(a*b*U(i*j) for i,a in v.items() for j,b in v.items())
    f = sum(F(c,i**4) for i,c in v.items())
    assert q>0
    for p in primerange((2*m)**2,(2*m+2)**2):
        assert q.q%p==0
    print(m,float(q/(f*f)),int(q.q).bit_length())


def cross(M):
    h = isqrt(M-1)+1
    count = 0
    for p in primerange(8*M*M,16*M*M):
        m = M+h*((p//(8*M)-M)//h)
        n = p//(4*m)
        assert M<=m<2*M<=n<=2*M+2*h
        A,B = Z(m),Z(n)
        u = 2*sum(a*b for i,a in A.items() for j,b in B.items() if i*j>p)
        assert u==-2*A[2*m]*B[2*n] and u%p
        count += 1
    return count


if __name__=='__main__':
    for m in (6,11,22,39,62,122,214):
        square(m)
    print(sum(cross(M) for M in (16,23,50,100,200)))
