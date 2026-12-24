"""Rational certificate for the three-factor polynomial and its prime-power pivot."""
from fractions import Fraction as F
from math import factorial


def certify():
    def f(x):
        return 5000*x*x-1933*x+180

    # 9*180 + 4*37 + 5*33 = 1933
    # exp(420.5) < (1-420.5/10^7)^(-10^7).
    # Instead use exp(420.5/1024) and a geometric tail.
    z = F(841,2048)
    E = sum(z**j/factorial(j) for j in range(21))
    E += z**21/factorial(21)/(1-z/22)
    for l, r in [(F(1,10),F(1,5)),(F(1,5),F(1,4))]:
        assert f(l)*f(r)<0
        for _ in range(26):
            m=(l+r)/2
            if f(l)*f(m)<0:
                r=m
            else:
                l=m
        bound=r**180*(1-4*l)**37*max(abs(1-5*l),abs(1-5*r))**33
        assert (bound * E**1024) < 1
        print('critical point',float(l),float(r))


def multiply(a,b):
    out=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            out[i+j]+=x*y
    return out


def check():
    f=[1]
    for poly,n in [([0,1,-1],180),([1,-4,4],37),([1,-5,5],33)]:
        for _ in range(n):
            f=multiply(f,poly)
    assert len(f)==501
    for d in (2,8,32):
        for p,k in [(3,7),(7,4),(11,3),(1009,1),(1013,1)]:
            P=p**k
            b=(P+1)//2
            a=b-500
            w={}
            for i,c in enumerate(f,a):
                w[2*i]=w.get(2*i,0)+c*i**d
                w[i]=w.get(i,0)-c*i**d
            assert all(sum(c*i**h for i,c in enumerate(f,a))==0 for h in range(d+1))
            assert sum(c for n,c in w.items() if n>=P)%p==f[-1]*pow(b,d,p)%p!=0
    print('15 pivots verified')


if __name__=='__main__':
    certify()
    check()
