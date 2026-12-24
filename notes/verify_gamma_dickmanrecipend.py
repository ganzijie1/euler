from fractions import Fraction as Q
from math import comb
import mpmath as mp

def val(a):
    return (a & -a).bit_length()-1

def verify(s):
    n=2**s+1
    L=s+1
    M=2**L
    h=t=Q(0)
    x=[]
    y=[]
    z=[]
    for i in range(1,2*M+1):
        h+=Q(1,i)
        t+=Q(1,i*i)
        if i==M:
            u=h-Q(1,2*i)
        if i<=M+1:
            x.append(Q(1,i*i))
            y.append(Q(i,2)-i*i-i**3*t)
            z.append(Q(i**3))
    for k in range(1,M+1):
        for j in range(M,k-1,-1):
            y[j]=(y[j]-y[j-1])/(x[j]-x[j-k])
            z[j]=(z[j]-z[j-1])/(x[j]-x[j-k])
    p=[]
    for j in reversed(range(n)):
        p=[a-x[j]*b for a,b in zip([Q(0)]+p,p+[Q(0)])]
        p[0]+=y[j]-z[j]*y[M]/z[M]
    def integral(J):
        return sum(a/(2*k*J**(2*k)) for k,a in enumerate(p,1))
    for a in range(s):
        if 2**(s-a-1)<4*s and a>0:
            continue
        for offset in (1,3):
            J=2**s+offset*2**a
            assert val(integral(J).denominator)==2*a*n+2**(s-a+1)+2*s+val(comb(2*n,n))
    R=(L+1)*(u+integral(M))-L*(h-Q(1,4*M)+integral(2*M))
    e=val(R.denominator)
    assert e==2*(L+1)*n+val(comb(2*n,n))+3*s-2-val(L)
    mp.mp.dps=2*n+30
    err=mp.euler-mp.mpf(R.numerator)/R.denominator
    assert err>0
    print(n,e,float(-mp.log(err)/n))

for s in range(5,9):
    verify(s)
