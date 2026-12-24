from fractions import Fraction as F
from math import factorial
from mpmath import mp
mp.dps=45

def A(p,n):
    h=[F(0)]
    for i in range(1,n+1): h.append(h[-1]+F(1,i))
    w=1
    a=b=0
    for l in range(n//p+1):
        m=n-p*l
        a+=w
        b+=w*(h[m]-h[l]/p)
        if m>=p:
            w,r=divmod(w*(factorial(m)//factorial(m-p))**2,(l+1)**2)
            assert not r
    return p*b/((p-1)*a)

for p in [3,5,7,11,13]:
    for j in range(1,11):
        n=p*j
        a=(p*A(p,n*p)-A(p,n))/(p-1)
        v=a/(n*p)
        assert v.numerator*pow(v.denominator,-1,p)%p==(1+j)%p
    print(p,'passed')
for n in [3,9,27,81,243,729]:
    a=(3*A(3,n*3)-A(3,n))/2
    print(n,mp.nstr(mp.mpf(a.numerator)/a.denominator-mp.euler,7),a.denominator.bit_length())
