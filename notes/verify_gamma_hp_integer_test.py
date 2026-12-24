"""Certified rational bounds via downward recursion, with dyadic outward rounding."""
from fractions import Fraction
from math import log
def check(n,k=1):
    Q=2**(k*n)
    scale=2**(6*k*n+64)
    lo,hi=0,scale
    for j in range(n**3,n,-1):
        num=j*scale**2
        lo=num//((j+1)*(2*scale-lo))
        hi=-((-num)//((j+1)*(2*scale-hi)))
    assert 0<lo<hi<scale
    l,h=Fraction(lo,scale),Fraction(hi,scale)
    p=l.limit_denominator(Q)
    assert h.limit_denominator(Q)==p
    assert p<l or p>h
    d,e=sorted([abs(p-l),abs(p-h)])
    assert e-d<d/10**8
    print(n,k,p,round(-log(e)/n,7),round(-log(d)/n,7),flush=True)
if __name__=='__main__':
    for n in (12,16,24,32,48,64,96,128):
        check(n)

