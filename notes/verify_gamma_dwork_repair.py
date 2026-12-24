"""Integer checks for the height bounds. The decimal comparison is illustrative."""
from math import log, prod
from fractions import Fraction
from itertools import product
from sympy import primerange

def entries(n):
    for p in primerange(5,n+1):
        v=0
        m=n
        while m:
            m//=p
            v+=m
        if v%p:
            yield int(p), int(v%p)

def check(n):
    data=sorted(entries(n),key=lambda x:Fraction(x[1],x[0]),reverse=True)
    P=1
    Q=prod(p**r for p,r in data)
    if Q==1:
        return
    for p,r in data:
        P1=P*p**(p-r)
        Q1=Q//p**r
        if P1>=Q1:
            break
        P,Q=P1,Q1
    upper=min(Q,P1)
    optimum=min(max(prod(a**(a-b) for (a,b),z in zip(data,bits) if z),
                    prod(a**b for (a,b),z in zip(data,bits) if not z))
                for bits in product((0,1),repeat=len(data)))
    assert P**r*Q**(p-r)<=optimum**p<=upper**p
    assert upper**p<=P**r*Q**(p-r)*p**(r*(p-r))

def estimate(n):
    data=sorted(entries(n),key=lambda x:x[1]/x[0],reverse=True)
    P=0.
    Q=sum(r*log(p) for p,r in data)
    shift=1-(log(n)-log(log(n)))/2
    for p,r in data:
        P1=P+(p-r)*log(p)
        Q1=Q-r*log(p)
        if P1>=Q1:
            print(n, 'normalized LP, feasible', (Q+(P-Q)*r/p)/n+shift, min(Q,P1)/n+shift)
            return
        P,Q=P1,Q1

for n in range(1,54):
    check(n)
print('53 exact exhaustive checks passed')
for k in range(3,7):
    estimate(10**k)

