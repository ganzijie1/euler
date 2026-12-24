"""Check terminal prime residues against exact moved-zero fractions."""
from math import prod, gcd, log
from flint import fmpq as Q
from sympy import primerange


def forced(m):
    """Two terminal bands; omit the possible single top-band exception."""
    assert m%20==0
    n = 2*m
    top = list(primerange(n*(n-1)+1,n*(n+1)+1))
    second = []
    for p in primerange((n-2)*(n-1)+1,n*(n-1)+1):
        a = (4*m-1)*pow(3,-1,p)%p
        if pow(a,(p-1)//gcd(p-1,m//10),p)!=1:
            second.append(p)
    return top,second


def bound(m):
    top,second = forced(m)
    return log(prod(top[:-1])*prod(second))/m


def check(m):
    assert m % 20 == 0
    l = 3*m//10
    X = [i*(i+1) for i in range(m, 2*m+1)]
    base = [Q(x**(m-l), prod(x-y for y in X if y != x)) for x in X]
    R = [2*Q.harmonic(i)-Q.harmonic(x) for i,x in enumerate(X,m)]
    B = range(7*m*m//100-m, 7*m*m//100+m+1)
    den = [int(sum(a*(x+b)**l*r for a,x,r in zip(base,X,R)).q) for b in B]
    top,second = forced(m)
    for b,d in zip(B,den):
        assert all(d%p==0 for p in second)
        assert all((d%p==0)==((X[-1]+b)%p!=0) for p in top)
    primes = list(primerange(X[m-l-1]+1, X[-1]+1))
    losses = [0]*len(B)
    for p in primes:
        tail = [(x, int(a.p)*pow(int(a.q),-1,p)%p)
                for x,a in zip(X,base) if x>=p]
        assert 1<=len(tail)<=l+1 and all(w for _,w in tail)
        roots = 0
        for j,b in enumerate(B):
            residue = sum(w*pow(x+b,l,p) for x,w in tail)%p
            assert (den[j]%p==0) == bool(residue)
            if not residue:
                losses[j] += 1
                roots += 1
        assert roots<=l
    return m,len(primes),losses[m],max(losses),sum(losses)


if __name__ == "__main__":
    for m in (20,40,60,80):
        print(check(m))
    for m in (80,200,400,800,1600,3200,6400):
        print(m,bound(m))
