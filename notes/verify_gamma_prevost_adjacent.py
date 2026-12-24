from fractions import Fraction as F
from math import lcm
from mpmath import mp

mp.dps=60
def layers(a,b,l,m):
    sign=b*l-a*m
    assert abs(sign)==1
    c=[-sign*(a-l)*b,-sign*a*m,sign*a*b]
    assert sum(c)==1 and c[0]*a+c[2]*(a-l)==c[1]*b+c[2]*m==0
    ns=[2**a,3**b,2**(a-l)*3**m]
    d=min(ns)
    def error(n):
        return sum(-mp.bernpoly(2*i,0)/(2*i*mp.mpf(n)**(2*i)) for i in range(1,10))
    ratio=sum(-u*error(n) for n,u in zip(ns,c))*12*d**2/(2*mp.log(d))
    print(a,b,str(c),mp.nstr(ratio,12))
    return ns,c

t=mp.log(3)/mp.log(2)
a,b,l,m=1,0,0,1
for _ in range(10):
    q=int(t)
    t=1/(t-q)
    a,b,l,m=a*q+l,b*q+m,a,b
    if a>=8 and a<30000:
        ns,c=layers(a,b,l,m)
        if a<=12:
            H=[F(0)]
            for i in range(1,max(ns)+1):H.append(H[-1]+F(1,i))
            r=[H[n-1]+F(1,2*n) for n in ns]
            x=sum(u*v for u,v in zip(c,r))
            L=lcm(*range(min(ns),max(ns)+1))*2
            assert (L*(x-r[ns.index(min(ns))])).denominator==1
            print(ns,x.denominator.bit_length())
