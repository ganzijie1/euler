from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from flint import fmpq
from sympy import factorint


def add(P,c,block):
    for n,u in block.items():
        P[n] += c*u


def R(i,a):
    P=Counter()
    add(P,i+1,{i:a,a*i:-1})
    add(P,-i,{i+1:a,a*(i+1):-1})
    return P


def Z(q):
    assert q%8==3
    P=Counter()
    for m,c in [(1,2),(7,5),(9,3)]:
        add(P,c,R((m*q-1)//2,2))
    return P


@lru_cache(None)
def f(n):
    h=n*fmpq.harmonic(n)-fmpq(1,2)
    return Q(int(h.numerator),int(h.denominator))


def check(P,s=0):
    assert sum(n*c for n,c in P.items())==s
    traces=Counter()
    for n,c in P.items():
        for p,k in factorint(n).items():
            for l in range(1,k+1):
                traces[p**l]+=n*c
    assert not any(traces.values()),traces
    return -sum(c*f(n) for n,c in P.items())


def positive(y):
    e=(y.denominator & -y.denominator).bit_length()-1
    u=2**(e+1)
    i=(u-1)*pow(3,-1,2*u)%(2*u)
    while i%3!=1 or i<10:
        i+=2*u
    mod=2**(e+5)
    while True:
        r=Q(2*(2*i+1),(3*i+1)*(3*i+2))
        if mod*r<y/2:
            break
        i+=6*u
    def red(x):
        return x.numerator*pow(x.denominator,-1,mod)%mod
    b=red(2**e*y)*pow(red(2**e*r),-1,mod)%mod
    z=(y-b*r)/32
    assert z>0 and z.denominator%2==1
    q=z.denominator*(3*pow(z.denominator,-1,8)%8)
    coeff=21*q*z
    assert coeff.denominator==1
    assert b*r+int(coeff)*Q(32,21*q)==y
    return i,b,q,int(coeff)


if __name__=='__main__':
    for q in range(3,512,8):
        P=Z(q)
        assert check(P)==Q(32,21*q)
        assert sum(Q(c,n) for n,c in P.items())>12*check(P)
    for i in range(4,512,3):
        P=R(i,3)
        assert check(P)==Q(2*(2*i+1),(3*i+1)*(3*i+2))
        assert sum(Q(c,n) for n,c in P.items())/check(P)==12+Q(8,3*i*(i+1))
    for m in range(3,102,3):
        D={m+1:2,2*m+1:-1}
        E={m+2:2,2*m+3:-1}
        P=Counter()
        add(P,1,D)
        add(P,1,E)
        for n,v in D.items():
            for j,w in E.items():
                P[n*j]-=v*w
        check(P,1)
    for a in range(1,101):
        for d in range(1,101):
            positive(Q(a,d))
    print('Z 64, R 170, unit mass 33, rational targets 10000')
