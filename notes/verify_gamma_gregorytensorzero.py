from fractions import Fraction as F
from math import comb
from collections import defaultdict
from sympy import factorint

def test(j,h):
    m=3**j
    H=3**h
    K=m-1
    U={}
    for r in range(K+1):
        u=m+2*r
        c=F(1)
        for b in range(m,3*m,2):
            if u!=b:c*=F(b,b-u)
        U[u]=c
        assert (2**(2*K)*c).denominator==1
    ans=defaultdict(int)
    for i,x in U.items():
        ans[H*i*m]+=x*(2+h+2*j)
        ans[H*i*3*m]-=x*(h+2*j)
        for b,y in U.items():
            ans[H*i*b]-=x*y
    c=defaultdict(int)
    for i,x in ans.items():
        z=x*2**(4*K)
        assert z.denominator==1
        c[i]+=int(z)
        c[2*i]+=2*int(z)
        c[4*i]-=int(z)
    mass=2*100**K*sum(map(abs,c.values()))
    for r in range(K+1):
        for l in range(6*K+1):
            c[H*(m+12*r)*(m+l)]+=mass*(-1)**(l+r)*comb(K,r)*comb(6*K,l)
    assert sum(c.values())==2**(4*K+1)
    v=defaultdict(int)
    for a,x in c.items():
        for p,f in factorint(a).items():v[p]+=x*f
    assert not any(v.values())
    for k in range(K+1):
        if k:assert not sum(x*a**k for a,x in c.items())
        val=sum((-1)**(a-1)*x*a**k for a,x in c.items())
        assert val>0 if k==K else val==0
    assert min(c)>=H*m*m and max(c)<91*H*m*m
    print(j,h,K,len(c),flush=True)

if __name__=='__main__':
    for j in range(1,4):
        for h in (0,2):test(j,h)
