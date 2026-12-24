"""Exact mass, prime exponents, and inverse-square residual."""
from collections import Counter
from math import isqrt,log,log1p
from fractions import Fraction as F
from flint import fmpz, fmpq


def build(n,h):
    a,b=isqrt(n-1)+1,isqrt(n+h)
    j=isqrt(n).bit_length()-1
    k=2**j
    c=Counter({a*a:1})
    def path(end,scale):
        v=k
        while v<end:
            q=(n+v-1)//v
            w=min((n+h)//q,end)
            assert v<w
            c[q*v]-=scale
            c[q*w]+=scale
            v=w
    path(k*2,-2*j)
    path(a,-2)
    return a,b,c


def verify(n,h,c):
    assert sum(c.values())==1
    ex=Counter()
    for x,w in c.items():
        assert n<=x<=n+h
        for p,v in fmpz(x).factor():
            ex[p]+=w*v
    assert not any(ex.values())
    # Pair fractions of comparable size to keep the exact sums fast.
    terms=[fmpq(w,x*x) for x,w in c.items()]
    while len(terms)>1:
        if len(terms)%2:
            terms.append(fmpq(0))
        terms=[terms[i]+terms[i+1] for i in range(0,len(terms),2)]
    return F(int(terms[0].p),int(terms[0].q))


def test(n,h):
    a,b,c=build(n,h)
    before=verify(n,h,c)
    s=log1p(h/n)
    first=sum(map(abs,c.values()))*s/(2*log(n))
    gap=(F(1,a*a)-F(1,b*b))**2
    m=round(-before/gap)
    c.update({a*a:m,a*b:-2*m,b*b:m})
    after=verify(n,h,c)
    assert after==before+m*gap and 2*abs(after)<=gap
    second=sum(map(abs,c.values()))*s*s/(8*log(n))
    print(n,len(c),round(first,5),round(second,5),round(float(after/gap),5),flush=True)


if __name__=='__main__':
    for k in (2,3,4,5):
        test(10**(3*k),10**(2*k))
