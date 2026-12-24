"""Exact denominator test for exp(Li2(z)) (1-z)^(-c)."""
from flint import fmpq as Q
from sympy import primerange

def vp(a,p):
    assert a!=0
    n=0
    while a%p==0:
        a//=p
        n+=1
    return n

def loss(x,p):
    return vp(int(x.q),p)-vp(int(x.p),p) if x else -100000

def fac(n,p):
    s=0
    while n:
        n//=p
        s+=n
    return s

for c in [Q(0),Q(1,3),Q(-13,7),Q(2,5)]:
    N=320
    a=[Q(1)]
    for n in range(1,N+1):
        a.append(sum((c+Q(1,j))*a[n-j] for j in range(1,n+1))/n)
    checks=0
    for p in primerange(2,N+1):
        if c.q%p==0:
            continue
        for n,y in enumerate(a):
            expected=2*(n//p)+fac(n//p,p)
            assert loss(y,p)<=expected
            if n%p==0:
                assert loss(y,p)==expected
                checks+=1
                if n:
                    for r in range(1,min(p,N-n+1)):
                        ratio=a[n+r]/y
                        assert loss(ratio-a[r],p)<=-1-vp(n,p)
    print(c,checks)
