"""Exact arithmetic for the extra degree forced at each odd prime."""
from math import factorial
from fractions import Fraction as Q
from sympy import primerange


def vp(n,p):
    if not n:
        return 10**9
    t=0
    while n%p==0:
        n//=p
        t+=1
    return t


def forced(d,p):
    s=vp(factorial(d),p)
    # Need coefficients in Newton basis up to the last one not negligible.
    B=s+2*(d+s+2).bit_length()+5
    assert p**(B-s)>d+B+1
    a=[Q((-p)**j,d+j+1) for j in range(B)]
    u=0
    index=-1
    mass=0
    for j in range(B):
        u+=1
        if u%p==0:
            u+=1
        for i in range(len(a)-2,-1,-1):
            a[i]+=u*a[i+1]
        h=a[0]
        mass+=vp(j//(p-1),p)+1 if j and j%(p-1)==0 else 0
        if vp(h.numerator,p)-vp(h.denominator,p)+mass<s:
            index=j
        a=a[1:]
    return index


if __name__=='__main__':
    for d in (3,5,10,20,40,80,160,320,640):
        r,p=max((forced(d,p),-p) for p in primerange(3,d+2))
        print(d,d+1+r,-p,round((d+1+r)/d,5))
        assert r>=0

