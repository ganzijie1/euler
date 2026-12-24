from math import comb, factorial as f
from fractions import Fraction
from functools import lru_cache
@lru_cache(None)
def coeff(m,n):
    M=m*n
    b=[(-1)**(m*n)*sum((-1)**h*comb(j,h)*comb(n+h,n)**m for h in range(j+1)) for j in range(M+1)]
    a=[((-1)**j*b[j]*f(n)**m)//f(j) for j in range(M+1)]
    assert abs(a[-1])==1
    c=[sum((-1)**(l+1+j)*a[j]*f(j-l-1) for j in range(l+1,M+1)) for l in range(M)]
    return a,c
def value(m,n,Z):
    a,c=coeff(m,n)
    M=m*n
    A=sum(t*Z**(M-j) for j,t in enumerate(a))
    B=sum(t*Z**(M-j) for j,t in enumerate(c))
    return Fraction(B,A)
count=0
for m in range(1,6):
    for n in range(1,15):
        for Z in [2,5,120,(n+1)**(m+1)]:
            v=value(m,n,Z)
            p,q=v.numerator,v.denominator
            k=(m*n+n)//2
            assert (abs(p)+q)*4**(k+1)*f(k+1)>=Z**k
            T=sum((-1)**j*f(j)*Z**(j+1) for j in range(m*n+n))
            assert (p-q*T)%Z**(m*n+n+1)==0
            count+=1
print('height tests',count)
