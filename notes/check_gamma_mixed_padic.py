"""Rational checks on Bernoulli interpolation and the normalized linear form."""
from fractions import Fraction as Q
from math import comb
from sympy import bernoulli
from itertools import product

def B(n):
    return Q(-1,2) if n==1 else Q(bernoulli(n))

def f(m):
    return 2*(1-2**(2*m-1))*B(2*m)

def ord2(x):
    if x==0:
        return 10**6
    n,d=x.numerator,x.denominator
    return (n&-n).bit_length()-(d&-d).bit_length()

for m in range(1,49):
    assert f(m)==sum(2**j*B(j)*comb(2*m,j) for j in range(2*m+1))
    assert ord2(f(m))==0

L=5
count=0
for k in (6,7,8):
    X=2**k
    for m in (X-3,X,X+5):
        terms=[Q(2*m,m-l)*B(2*(m-l))*X**(2*l) for l in range(m)]
        for r in (1,2,3):
            full=[sum(x*4**(i*l) for l,x in enumerate(terms)) for i in range(r+1)]
            def ell(i,l):
                w=Q(1)
                for j in range(r+1):
                    if j!=i:
                        w*=Q(4**l-4**j,4**i-4**j)
                return w
            F=[sum(Q(m,m-l)*f(m-l)*X**(2*(l-i))*ell(i,l)
                   for l in (i,*range(r+1,L+1))) for i in range(r+1)]
            for a in product((-1,0,1),repeat=r+1):
                if not any(a):
                    continue
                b=[sum(t*4**(j*i) for j,t in enumerate(a))*X**(2*i) for i in range(r+1)]
                err=sum(x*y for x,y in zip(a,full))-sum(x*y for x,y in zip(b,F))
                assert ord2(err)>=2*k*(L+1)-m.bit_length()
                count+=1
print("normalized cases",count)
