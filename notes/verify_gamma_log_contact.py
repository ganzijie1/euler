"""Rational checks for Hermite partial fractions and vertical translations."""
from fractions import Fraction as Q
from math import factorial as fac, comb, lcm

def check(m,r):
    D=(m+1)*r
    scale=fac(m)**r*lcm(*range(1,m+1))**(r-1)
    A=[]
    for i in range(m+1):
        a=[Q(1)]+[Q(0)]*(r-1)
        for v in range(m+1):
            if i==v: continue
            b=[Q((-1)**j*comb(r+j-1,j),(i-v)**(r+j)) for j in range(r)]
            a=[sum(a[j]*b[k-j] for j in range(k+1)) for k in range(r)]
        A.append(a[::-1])
    assert all((scale*b).denominator==1 for a in A for b in a)
    for j in range(r):
        c=sum(a[j] for a in A)
        assert (c>0 if j%2 else c==0)
    for l in range(D):
        value=sum(a[j]*comb(l,j)*i**(l-j) for i,a in enumerate(A) for j in range(min(l+1,r)))
        assert value==int(l==D-1)
for m in range(1,9):
    for r in (2,4,6,8,10):
        check(m,r)
print("40 rational cases passed")

