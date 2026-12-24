"""Exact l-infinity minima of the HP relation lattice, without using gamma."""
from fractions import Fraction as F
from itertools import product
from math import gcd, lcm

def dot(x,y):
    return sum(a*b for a,b in zip(x,y))

def add(x,y,b):
    return tuple(a+b*t for a,t in zip(x,y))

def shortest(A,B,D):
    assert gcd(A,B,D)==1 and D>0
    if A==B==0:
        return (0,1,0)
    g=gcd(A,B)
    s=pow(A//g,-1,abs(B//g)) if B else A//g
    t=(g-A*s)//B if B else 0
    u=(B//g,-A//g,0)
    v=(-D*s,-D*t,g)
    while True:
        if dot(v,v)<dot(u,u):
            u,v=v,u
        a=dot(u,u)
        b=dot(u,v)
        if 2*abs(b)<=a:
            break
        v=add(v,u,-((2*b+a)//(2*a)))
    assert tuple(u[(j+1)%3]*v[(j+2)%3]-u[(j+2)%3]*v[(j+1)%3] for j in range(3)) in ((A,B,D),(-A,-B,-D))
    choices=(add(tuple(i*z for z in u),v,j) for i in range(-3,4) for j in range(3) if i or j)
    w=min(choices,key=lambda z:max(map(abs,z)))
    assert dot(w,(A,B,D))==0
    return w

def brute():
    for A,B,D in product(range(-7,8),range(-7,8),range(1,8)):
        if gcd(A,B,D)!=1:
            continue
        w=shortest(A,B,D)
        h=max(map(abs,w))
        assert not any((x or y) and abs(x*A+y*B)<h*D and (x*A+y*B)%D==0
                       for x,y in product(range(1-h,h),repeat=2))

def run(c,N):
    p0,p=F(0),F(1)
    q0,q=1,2
    H=F(1)
    last=None
    repeats=0
    streak=record=0
    small=0
    for n in range(2,N+1):
        p0,p=p,2*n*p-(n-1)**2*p0-F(n-2,n)
        q0,q=q,2*n*q-(n-1)**2*q0
        H+=F(1,n)
        U=p-c*q
        V=n*n*(p0-c*q0)+1
        D=(2*H-c).denominator
        assert lcm(U.denominator,V.denominator)==D
        x,y,z=shortest(int(D*U),int(D*V),D)
        rho=max(abs(x),abs(y),abs(z))
        small+=int(n*n*rho*rho<D*q)
        if last:
            a,b,r,M=last
            delta=-n*n*b*y-(a+2*n*b)*x
            assert delta%D==0
            if delta==0:
                repeats+=1
                streak+=1
                record=max(record,streak)
            else:
                streak=0
                assert abs(D*U)<=abs(a+2*n*b)*abs(z)+abs(n*n*r-a)*abs(y)
        last=x,y,z,D
    print(c,N,"parallel",repeats,"max run",record,"small K",small)

if __name__=="__main__":
    brute()
    for c in (F(0),F(7,11),F(577,1000),F(5772156649,10**10)):
        run(c,180)
