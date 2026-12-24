"""Rigorous small-degree search using rational intervals for log and integer Newton coefficients."""
from fractions import Fraction as F
from math import comb, factorial, ceil, floor
from functools import lru_cache


@lru_cache(None)
def target(k):
    u = F(1,2*k+1)
    v = 2*sum(u**(2*i+1)/(2*i+1) for i in range(16))-F(1,k+1)
    return v, v+2*u**33/(33*(1-u*u))


def solve(d,b):
    # Write P(1/k)=Q(k)/k**d with Q in the falling factorial basis at 1.
    # The d-th difference of Q vanishes, determining an interval for Q(1).
    def t(j):
        a,c = target(j)
        return b*a,b*c
    best = t(1)[1]
    coeff = [0]*d
    lower = t(1)[0]
    weights = [(-1)**(d-i)*comb(d,i)*(i+1)**d for i in range(d+1)]
    assert sum(weights)==factorial(d)
    def search(prefix,previous):
        nonlocal best, coeff, lower
        j = len(prefix)+1
        if j==d+1:
            lo=hi=0
            for k in range(d,10001):
                nextval=F(sum(c*comb(k,i)*factorial(i) for i,c in enumerate(prefix)),(k+1)**d)
                a,c=t(k)
                a,c=a-previous+nextval,c-previous+nextval
                lo=max(lo,a,-c)
                hi=max(hi,c,-a)
                if lo>best:
                    return
                previous=nextval
                size = sum(abs(v) for v in prefix)
                # For t <= 1/(k+1), k >= d, each basis polynomial
                # t**(d-i)*prod(1-j*t, j=1..i) has derivative bounded by d.
                if F(d*size+b,(k+1)**2)<lo:
                    break
            else:
                raise ValueError('tail')
            for k in range(1,d):
                def q(n):
                    return F(sum(c*comb(n-1,i)*factorial(i) for i,c in enumerate(prefix)),n**d)
                w=q(k)-q(k+1)
                a,c=t(k)
                lo=max(lo,a-w,w-c)
                hi=max(hi,c-w,w-a)
            lower=min(lower,lo)
            if hi<best:
                best,coeff=hi,prefix
            return
        start=sum(c*comb(j-1,i)*factorial(i) for i,c in enumerate(prefix))
        if j==1:
            low=high=0
            for k in range(1,d+1):
                weight=F(sum(weights[k:]),factorial(d))
                a,c=t(k)
                low+=min(weight*(a-best),weight*(c+best))
                high+=max(weight*(a-best),weight*(c+best))
        else:
            a,c=t(j-1)
            low=(previous-c-best)*j**d
            high=(previous-a+best)*j**d
        scale=factorial(j-1)
        for v in range(ceil((low-start)/scale),floor((high-start)/scale)+1):
            search(prefix+[v],F(start+scale*v,j**d))
    search([],0)
    assert 0<=best-lower<F(1,10**14)
    print(d,b,float(best),coeff,flush=True)


if __name__=='__main__':
    for d in range(1,5):
        for b in (1,2):
            solve(d,b)
