"""Exact arithmetic for upper and lower polynomial log bounds."""
from fractions import Fraction as Q
from math import comb,lcm,log
from sympy import primerange
def harmonic(n):
    return sum(Q(1,i) for i in range(1,n+1))
def run(k,d):
    n=2**k
    assert d%2 and 0<d<n
    C=(k+1)*harmonic(n-1)-k*harmonic(2*n-1)
    plus=minus=Q(1)
    p=m=-harmonic(d)
    L=R=1
    for j in range(1,d+1):
        plus*=Q((n+j-1)**(k+1),(2*n-j)**k)
        minus*=Q((2*n+j-1)**k,(n-j)**(k+1))
        L=lcm(L,plus.denominator)
        R=lcm(R,minus.denominator)
        c=Q((-1)**(j+1)*comb(d,j),j)
        p+=c*plus
        m+=c*minus
    lo=C-p
    hi=C+m
    assert 0<lo<hi<1
    D=comb(n-1,d)*comb(2*n-1,d)
    for a in primerange(max(d+1,2),2*n):
        if D%a and C.denominator%a==0:
            assert lo.denominator%a==hi.denominator%a==0
    print(k,n,d,*[round(log(x),3) for x in [lo.denominator,hi.denominator,L,R]],round(log((hi-lo).denominator)-log((hi-lo).numerator),3))
for k in range(9,15):
    run(k,2*(2**k//(40*k))+1)

