"""Enumerate rational directions exactly on small square windows."""
from fractions import Fraction as F
from math import gcd,lcm
from verify_gamma_ein_hp_minima import shortest

def window(j):
    N=j*j
    bound=2**j
    p0,p=F(0),F(1)
    q0,q=1,2
    H=F(1)
    data=[]
    for n in range(1,7*N+1):
        if n>1:
            p0,p=p,2*n*p-(n-1)**2*p0-F(n-2,n)
            q0,q=q,2*n*q-(n-1)**2*q0
            H+=F(1,n)
        if n>=N:
            data.append((n,p,q,n*n*p0+1,n*n*q0,H))
    def maximum(c,cap=None):
        best=F(-1)
        for n,p,q,r,s,H in data:
            D=(2*H-c).denominator
            U,V=p-c*q,r-c*s
            assert lcm(U.denominator,V.denominator)==D
            h=max(map(abs,shortest(int(D*U),int(D*V),D)))
            ratio=F(h*h,D*n*q)
            if ratio>best:
                best=ratio
                loc=n
                if cap is not None and best>cap:
                    return best,loc
        return best,loc
    values=[F(a,b) for b in range(1,bound+1) for a in range(b+1) if gcd(a,b)==1]
    p,q=data[0][1:3]
    values.sort(key=lambda c:abs(c-p/q))
    best=None
    for c in values:
        val,n=maximum(c,best)
        if best is None or val<best:
            best,loc,direction=val,n,c
    print(j,N,len(values),direction,loc,best*bound**3>=1,round(float(best*bound**3),6))

for j in range(1,7):
    window(j)
