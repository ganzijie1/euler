"""Use exact rational arithmetic for the nearest integer and divisibility test."""
from flint import fmpq as Q,arb,ctx
from sympy import primerange
from math import prod,comb
from functools import lru_cache


@lru_cache(None)
def base(m):
    c=[Q(1)]
    for k in range(1,m):
        c.append(-sum(c[k-j]/(j+1) for j in range(1,k+1)))
    c.append(Q(1))
    def L(s):
        t=sum(Q(1,j) for j in range(1,s))
        den=s
        for j in range(1,m+1):
            t-=c[j]/den
            den=den*(s+j)//j
        return t
    b=m.bit_length()-1
    return (b+1)*L(m)-b*L(2*m)


def check(limit):
    primes=list(primerange(2,limit+2))
    ctx.prec=4*limit*limit.bit_length()+128
    previous=None
    hits=odd=0
    for h in range(2,limit+2):
        B=prod(p**((h-1)//(p-1)) for p in primes)
        r=prod(p for p in primes if h%(p-1)==0)
        m=1<<(4*h*(h-1).bit_length()-1).bit_length()
        X=B*base(m)
        n=int((X+Q(1,2)).floor())
        bound=Q(2*m.bit_length()*B,m*comb(2*m-1,m))
        assert n-Q(1,2)<=X<X+bound<n+Q(1,2)
        assert (B*arb.const_euler()-n).abs_upper()<Q(1,2)
        if previous is not None:
            oldB,oldr,oldn=previous
            assert B==oldB*oldr
            z=n-oldn*oldr
            assert abs(z)<oldr and bool(n%oldr)==bool(z)
            hits+=int(z!=0)
            odd+=n%2
        previous=B,r,n
    print('tested',limit-1,'nondivisible',hits,'odd',odd)


if __name__=='__main__':
    check(32)
