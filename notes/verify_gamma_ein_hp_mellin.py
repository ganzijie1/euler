"""Check weighted HP integrals including shifts beyond n."""
from mpmath import mp
from math import factorial,comb
from fractions import Fraction as F

def check(n,coeff):
    def T(t):
        v,d=1,0
        S,R=0,0
        for j,b in enumerate(coeff):
            S+=b*v
            R+=b*d
            v,d=v*(t-n+j),v+d*(t-n+j)
        return S,R
    def f(x):
        return mp.polyval(list(reversed(coeff)),x)
    H=[0]
    for j in range(1,n+1):
        H.append(H[-1]+F(1,j))
    A,B=0,0
    for j in range(n+1):
        v,d=T(j)
        w=comb(n,j)**2*factorial(j)
        A+=w*(d+v*(2*H[n-j]-H[j]))
        B+=w*v
    B2=sum((-1)**j*b*sum(comb(n,r)*factorial(n)//factorial(r-j) for r in range(j,n+1)) for j,b in enumerate(coeff))
    assert B==B2
    tail=mp.mpf(0)
    for r in range(1,200):
        tail+=mp.mpf((-1)**(r-1)*factorial(r-1)*T(-r)[0])/factorial(n+r)**2
    I=mp.quad(lambda x:mp.exp(-x)*(1-1/x)**n*f(x)/x,[1,2,n+3,mp.inf])
    v=mp.mpf(A.numerator)/A.denominator-mp.euler*B
    err=abs(v-factorial(n)*I+factorial(n)**2*tail)
    return err/max(1,abs(v))

mp.dps=90
for n in [1,3,6,12,18]:
    cases=[[1],[0,1],[1,-2,1],[(-1)**i*(i+1) for i in range(2*n+2)],[0]*(n+1)+[1]]
    error=max(check(n,c) for c in cases)
    print(n,mp.nstr(error,5))
    assert error<mp.mpf('1e-60')
