from collections import defaultdict
from fractions import Fraction as F
from math import lcm
from sympy import factorint


def v3(n):
    i=0
    while n%3==0:
        n//=3
        i+=1
    return i


def build(X,r):
    X*=2
    r/=2
    Y=2*X
    def e(n):
        return n*(n+1)*(n+2)
    w=defaultdict(int)
    def step(p,k,a):
        w[k+1]+=a
        w[k]-=a
        w[p*k+p]-=a
        w[p*k]+=a
    def simple(z,a):
        if z%2:
            step(2,z//2,2*a)
        else:
            assert z%3
            step(3,z//3,a)
            simple(6*(z//6)+ (1 if z%6==2 else 5),-a)
    h0=sum(F(1,e(2*k)) for k in range(X+1,2*X))
    m=round(r/h0)
    for k in range(X+1,2*X):
        step(2,k,2*m)
    r-=m*h0
    M=e(Y)
    chain=[]
    for n in range(Y+1,3*Y+1):
        t=lcm(M,e(n))
        if t!=M:
            chain.append((n,t//M,t))
        M=t
    C=defaultdict(int)
    for n,h,t in reversed(chain):
        assert (r*t).denominator==1
        b=int(r*t)*pow(t//e(n),-1,h)%h
        b+=h*round((e(n)*r-b)/h)
        C[n+1]+=b
        r-=F(b,e(n))
    assert (r*e(Y)).denominator==1
    C[Y+1]+=int(r*e(Y))
    counts=[0,0]
    for j in range(max(map(v3,C)),-1,-1):
        for z in [z for z in C if v3(z)==j]:
            a=C.pop(z)
            if not a:
                continue
            if z%6:
                simple(z,a)
                continue
            counts[0]+=1
            k=a*pow(z-1,-1,9)%9
            k+=9*round((F(a,z-1)-k)/9)
            simple(z+1,k*(z+2))
            a-=k*(z-1)
            assert a%9==0 and 2*abs(a)<=9*(z-1)
            b=1
            while b*z<3*X:
                b*=2
            for i in range(-3,4):
                if i:
                    c=9*b*max(b-abs(i),0)-b*b*3*max(3-abs(i),0)
                    if c:
                        simple(b*z+i,c*(a//9))
            t=b*z//3
            counts[1]+=int(bool(C[t]) and bool(a))
            C[t]+=b*b*(a//9)
    assert not C
    return {n:c for n,c in w.items() if c},counts


def check(X,r):
    w,counts=build(X,r)
    assert sum(w.values())==0
    factors=defaultdict(int)
    for n,c in w.items():
        for p,h in factorint(n).items():
            factors[p]+=c*h
    assert not any(factors.values())
    s=peak=0
    H=R=F(0)
    for n in range(1,max(w)+1):
        H+=F(1,n)
        if n in w:
            s+=w[n]
            peak=max(peak,abs(s))
            R+=w[n]*(H-F(1,2*n))
    assert R==r
    print(X,len(w),min(w),max(w),peak,*counts,flush=True)


if __name__=='__main__':
    for X in (12,35,128,511,1000,2000):
        L=lcm(*range(1,X+1))
        check(X,F(L//X-1,L))
        check(X,F(-1,L))
