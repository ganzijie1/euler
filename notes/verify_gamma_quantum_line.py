from fractions import Fraction as F
from math import factorial
from mpmath import mp
mp.dps = 50

def valuation(t,p):
    if not t: return 10**6
    if isinstance(t,F): return valuation(t.numerator,p)-valuation(t.denominator,p)
    v=0
    while t%p==0:
        v+=1
        t//=p
    return v

def get_value(p,n):
    h=[F(0)]
    for i in range(1,n+1): h.append(h[-1]+F(1,i))
    w=1
    a=b=0
    for j in range(n//p+1):
        m=n-p*j
        a+=w
        b+=w*(h[m]-h[j]/p)
        if m>=p:
            f=factorial(m)//factorial(m-p)
            w,rem=divmod(w*f*f,(p*(j+1))**2)
            assert rem==0
    assert valuation(a,p)==0
    return -2*p*b/((p-1)*a)

for p,mx in [(3,6),(5,4),(7,3),(11,3)]:
    last=None
    for k in range(1,mx+1):
        n=p**k
        slope=get_value(p,n)
        diff=mp.mpf(slope.numerator)/slope.denominator+2*mp.euler+2*mp.log(p)/(p-1)
        print(p,k,valuation(slope,p),valuation(slope-last,p) if last is not None else '-',mp.nstr(diff,7))
        last=slope

