from flint import arb, ctx, fmpq
from functools import lru_cache
from math import comb
from fractions import Fraction


@lru_cache(None)
def y(n):
    t=arb.pi()/n
    return t*sum((n-2*a)*(a*t).cot() for a in range(1,(n+1)//2))/n+(2*t.sin()).log()


def check(p,h,k):
    P=p**h
    moments=[(1+p*j,(-1)**j*comb(k,j)*(1+p*j)**(k-1)) for j in range(k+1)]
    for l in range(k):
        assert sum(Fraction(w,n**l) for n,w in moments)==0
    s=sum(Fraction(w,n**k) for n,w in moments)
    beta=Fraction(1)
    for j in range(1,k+1):
        beta*=Fraction(p*j,p*j+1)
    assert s==beta
    obs=sum(w*y(P*n) for n,w in moments)
    pred=2*(arb(fmpq.bernoulli(k))-1)*arb(k).zeta()/k/P**k*s.numerator/s.denominator
    ratio=obs/pred
    assert abs(ratio-1)<arb('0.05')
    return float(ratio)


if __name__=='__main__':
    ctx.prec=400
    for p,h in [(5,2),(5,3),(7,2)]:
        print(p,h,[check(p,h,k) for k in (2,4,6,8,10)])
