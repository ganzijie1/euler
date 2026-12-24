"""Exact two-scale tests for the harmonic projection."""
from fractions import Fraction as Q
from collections import defaultdict
from math import comb,lcm
from sympy import factorint

def check(h,D,v):
    m=2*(h+D)
    c=defaultdict(int)
    for j in range(m):
        t=D*(v+j)
        b=0
        for i in range(0,m,2*D):
            r=v+i//(2*D)
            b+=comb(m-1,i)*(-1)**j*comb(r+j-1,j)*comb(r+m-1,m-1-j)
        u=-m*comb(2*t+m-1,m)*b
        for s,z in [(2*t+2*D,u),(t+D,-u),(2*t,-u),(t,u)]:
            c[s]+=z
    assert sum(c.values())==0
    log=defaultdict(int)
    for s,x in c.items():
        for p,e in factorint(s).items():
            log[p]+=x*e
    assert not any(log.values())
    for j in range(h):
        assert not sum(Q(x,s+j) for s,x in c.items())
    den=lcm(*range(1,m+1))
    assert all(den*x%comb(s+h-1,h)==0 for s,x in c.items())
    total=Q(0)
    for j in range(min(c),max(c)):
        total+=Q(sum(x for s,x in c.items() if s>j),j)
    assert total==1
    print(h,D,v,len(c),max(map(abs,c.values())).bit_length())

if __name__=="__main__":
    for h in (2,5,12,25):
        for d in (1,2,4):
            check(h,d,16*h)

