from fractions import Fraction as F
from math import gcd
from collections import defaultdict
from sympy import factorint, bernoulli

def coefficients(ds):
    g=ds[0]
    u=[1]
    for v in ds[1:]:
        z=gcd(g,v)
        h=pow(v//z,-1,g//z)
        u=[a*((z-v*h)//g) for a in u]+[h]
        g=z
    assert g==1
    u[1:]=[a%ds[0] for a in u[1:]]
    u[0]=(1-sum(a*v for a,v in zip(u[1:],ds[1:])) )//ds[0]
    assert sum(a*v for a,v in zip(u,ds))==1
    return u

def check(a,b,l,m,r):
    k=(b**3-1).bit_length()
    t=2**k
    X=t**(2*r)*2**a*3**b
    det=l*b-a*m
    assert abs(det)==1
    h1=(m*(a+2*r*k)+l*b)//det
    h2=(-b*(a+2*r*k)-a*b)//det
    w={X:1-h1-h2,X*2**a//3**b:h1,X*2**l//3**m:h2}
    z=2*r+2
    for j in range(1,r+1):
        A=list(range(t+1,t+2*j+2))
        ds=[(y**(2*j)-t**(2*j))**2 for y in A]
        u=coefficients(ds)
        u2=[u[0]+ds[1],u[1]-ds[0]]+u[2:]
        def mult(v):
            return 1-sum(h*y**(4*j)*(F(t,y)**z-1)**2 for h,y in zip(v,A))
        u=max([u,u2],key=lambda v:abs(mult(v)))
        assert mult(u)
        out=defaultdict(int,w)
        for n,h in w.items():
            assert n%(t*t)==0
            for v,y in zip(u,A):
                q=h*v*y**(4*j)
                out[n]-=q
                out[n//t*y]+=2*q
                out[n//(t*t)*y*y]-=q
        w={n:h for n,h in out.items() if h}
    assert sum(w.values())==1
    val=defaultdict(int)
    for n,h in w.items():
        for p,e in factorint(n).items():val[p]+=h*e
    assert not any(val.values())
    for j in range(1,r+1):assert not sum(F(h,n**(2*j)) for n,h in w.items())
    main=abs(F(bernoulli(z))/z*sum(F(h,n**z) for n,h in w.items()))
    rem=abs(F(bernoulli(z+2))/(z+2))*sum(F(abs(h),n**(z+2)) for n,h in w.items())
    assert main>rem
    print(a,b,r,len(w),max(map(abs,w.values())).bit_length(),(main//rem).bit_length())

for x in [(19,12,8,5),(65,41,19,12)]:
    for r in range(1,5):check(*x,r)
