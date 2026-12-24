"""Verify the finite-difference generators by direct rational arithmetic."""
from fractions import Fraction as F
from math import comb, prod
from collections import defaultdict


def generator(h,d,n):
    poles = {F(j) for j in range(h+1)} | {F(j,d) for j in range(h+d)}
    m = len(poles)
    c = defaultdict(int)
    for i in range(m+1):
        k = n+i
        w = prod(k*a.denominator+a.numerator for a in poles)*d**h
        w *= (-1)**(m-i)*comb(m,i)
        for t,sign in ((k+1,1),(k,-1),(d*k+d,-1),(d*k,1)):
            c[t] += sign*w
    return c


def check(h,d,n):
    c = generator(h,d,n)
    H = [F(0)]
    for t in range(1,max(c)):
        H.append(H[-1]+F(1,t))
    assert sum(c.values())==0
    assert sum(v*H[t-1] for t,v in c.items())==0
    for j in range(h):
        assert sum(F(v,t+j) for t,v in c.items())==0
    logs = defaultdict(int)
    for t,v in c.items():
        assert v%comb(t+h-1,h)==0
        for a in range(2,t+1):
            while t%a==0:
                logs[a]+=v
                t//=a
    assert not any(logs.values())


if __name__=='__main__':
    for h in range(1,26):
        for d in (2,3):
            for n in (1,2,7,23,99):
                check(h,d,n)
    print("250 generator checks passed")
