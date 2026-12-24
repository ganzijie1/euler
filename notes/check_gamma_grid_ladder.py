"""Check the exact harmonic corrections and both parity projections."""
from math import comb, factorial, gcd, prod, isqrt
from fractions import Fraction as F
from functools import lru_cache


@lru_cache(None)
def weights(n):
    d=factorial(2*n)//2
    return [F((-1)**(n-i)*comb(2*n,n-i)*i**(2*n),d) for i in range(n+1)]


def ladder(l,d=2):
    return prod((d*i)**2-1 for i in range(1,l+1))


def check(n,k):
    top=3
    while 2*top<n:
        top*=2
    h=[F()]
    for i in range(1,2*top*n+1):
        h.append(h[-1]+F(1,i))
    for i in range(1,len(h)):
        h[i]-=F(1,2*i)
    w=weights(n)
    original=sum(w[i]*w[j]*(h[i]+h[j]-h[i*j])
                 for i in range(1,n+1) for j in range(1,n+1))
    @lru_cache(None)
    def f(l,d):
        return sum(x*h[d*i] for i,x in enumerate(weights(l)))
    y=original
    d=top
    while d>3:
        for l in range(2*n,n,-1):
            factors=[p for p in range(d*(l-1)+1,d*l+1)
                     if all(p%u for u in range(2,isqrt(p)+1))]
            m=prod(factors)
            if m==1:
                continue
            z=f(l,d)-f(l,d-1)-f(l-1,d)+f(l-1,d-1)
            ratio=-y/z
            t=ratio.numerator*pow(ratio.denominator,-1,m)%m
            y+=t*z
            assert gcd(y.denominator,m)==1
        d//=2
    assert abs(y-original) < F(1,148**n)
    q=ladder(4*n,3)
    bit=q & -q
    z=F(2,q)
    ratio=-y/z
    t=ratio.numerator*pow(ratio.denominator,-1,bit//2)%(bit//2)
    outputs=[]
    for choice in (t,t+bit//2):
        y1=y+choice*z
        u=y1*ladder(100*n)
        assert u.denominator==1
        j=u.numerator
        for l in range(100*n,k,-1):
            b=4*l*l-1
            digit=(-j*pow(2,-1,b))%b
            if 2*digit>b:
                digit-=b
            assert (j+2*digit)%b==0
            j=(j+2*digit)//b
        qk=ladder(k)
        assert abs(qk*y1-j)<1
        outputs.append(j)
    assert abs(outputs[0]-outputs[1])==1
    print(n,k,outputs,[gcd(x,qk) for x in outputs])


if __name__=='__main__':
    for l in range(1,32):
        for d in (2,3):
            assert sum(w*(F(1,d*i-1)-F(1,d*i+1))
                       for i,w in enumerate(weights(l)))==F(2*(-1)**(l-1),ladder(l,d))
    for n,k in [(8,6),(12,8),(16,10),(25,13),(31,15),(39,18)]:
        check(n,k)
