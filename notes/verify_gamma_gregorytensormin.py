from collections import defaultdict
from fractions import Fraction as F
from math import factorial,comb,gcd
from sympy import factorint

def build(Q,K):
    m=Q*K
    t=Q**(K-1)
    f=factorial(K-1)
    while (b:=gcd(f,Q))>1:
        t*=b
        f//=b
    def weights(r):
        nodes=range(m+r,2*m,Q)
        for u in nodes:
            a=F(1)
            for z in nodes:
                if z!=u:a*=F(z,z-u)
            yield u,a
    c=defaultdict(int)
    logs=defaultdict(int)
    for r in range(Q):
        for i,x in weights(r):
            assert (x*t).denominator==1
            y=int(x*t)
            c[i*(m+1)]+=y
            logs[i]+=y
            logs[m+1]+=y
    diff=defaultdict(int)
    k=m.bit_length()-1
    w=2**k
    for i,x in logs.items():
        for j in range(w,2*w):diff[j]+=k*x
        for j in range(w,i):diff[j]+=x
    for i,x in weights(0):
        assert x.denominator==1
        for j,y in diff.items():
            c[i*j]+=int(x)*y
            c[i*(j+1)]-=int(x)*y
    mass=2*100**K*sum(map(abs,c.values()))
    for r in range(K+1):
        for l in range(K+1):
            a=(m//2-1+12*Q*r)*(m//2+l)
            c[a]+=mass*(-1)**(l+r+1)*comb(K,r)*comb(K,l)
    assert 8*min(c)>=m*m and max(c)<=13*m*m
    val=defaultdict(int)
    for a,x in c.items():
        for p,s in factorint(a).items():val[p]+=x*s
    assert not any(val.values())
    for k in range(K):
        u=[0]*Q
        for a,x in c.items():u[a%Q]+=x*a**k
        assert u==[t if k==0 else 0]*Q
    assert sum((-1)**(a-1)*x*a**K for a,x in c.items())>0
    return c
if __name__=='__main__':
    print(sum(bool(build(Q,K)) for Q in (2,4,6,8,10,12,18,30) for K in (2,4,6,8,10)))
