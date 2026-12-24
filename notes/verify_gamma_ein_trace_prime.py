"""Check modular statements against reduced fractions."""
from math import isqrt, factorial, log
from verify_gamma_ein_trace import block


def verify(n,b):
    vals = list(block(n,b))+list(block(n+1,b))
    a = b-1
    end = b*n+2*b
    hits = [0.]*(2*b)
    primes = 0
    for p in range(end//(2*a)+1,n):
        if any(p%d==0 for d in range(2,isqrt(p)+1)):
            continue
        primes += 1
        f = [pow(factorial(i),-1,p) for i in range(p)]
        def coeff(t):
            return sum(f[u]*f[(t-a*u)//b] for u in range((-t)%b,t//a+1,b))%p
        w = [0]*end
        for i in range(a*p,end):
            w[i]=(b*coeff(i-a*p)-a*coeff(i-b*p))%p
            assert (i*w[i]-a*w[i-a]-b*w[i-b])%p==0
        assert any(w[b*n:b*n+b])
        for j,r in enumerate(vals):
            if w[b*n+j]:
                assert r.denominator%p==0
                hits[j]+=log(p)
    print(n,b,primes,'min/max log retained / n',round(min(hits)/n,4),round(max(hits)/n,4))


if __name__=='__main__':
    for n,b in [(100,5),(200,6),(400,7),(800,8)]:
        verify(n,b)
