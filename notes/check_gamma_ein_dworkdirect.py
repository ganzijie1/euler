from flint import fmpq
from math import factorial


def vp(a,p):
    if not a:
        return 1000000
    def v(x):
        r=0
        while not x%p:
            x//=p
            r+=1
        return r
    return v(a.p)-v(a.q)


def check(p):
    # A_n / pi^n
    m=64 if p==2 else 30
    sign=(-1)**p
    a=[fmpq(1)]
    for n in range(1,p*m+1):
        a.append((-a[-1]-(a[n-p] if n>=p else 0))/n)
    c=[a[p*j]*(-p)**j for j in range(m+1)]
    for n in range(1,m+1):
        assert c[n]==sum(fmpq((-sign*p)**k,factorial(p*k)*factorial(n-k)) for k in range(n+1))
        y=sum(c[j]*(-1)**j*(factorial(n)//factorial(n-j)) for j in range(n+1))
        assert y==fmpq((sign*p)**n*factorial(n),factorial(p*n))
    b=sum(c[j]*factorial(j-1)/p for j in range(1,m+1))
    for k in ((3,4,5,6,7,8) if p==2 else (1,2,3)):
        n=p**k
        g=fmpq(sign**n*factorial(n*p),factorial(n)*p**n)
        assert vp((g-1)/(n*p)-b,p)>=k
    h=b
    for j in range(1,m+1):
        h=(p*h-c[j])/(p*j)
        assert (p-1)*p*vp(h,p)+p*j >= (p-1)**2*j-3*p*(p-1)
    print(p,int(b.p%p**3)*pow(int(b.q%p**3),-1,p**3)%p**3)


for p in (2,3,5,7,11,13,17,19):
    check(p)
