from fractions import Fraction as F
from random import Random
from math import prod,comb
from collections import defaultdict

def check(seq,B,T):
    x=y=F(1)
    k=0
    out=[]
    for a,b in seq:
        x*=F(a,b)
        s=0
        while x>=2:
            x/=2
            s+=1
        while x<1:
            x*=2
            s-=1
        new=F(int(x*T),T)
        z=F(a,b)*y/(F(2)**s*new)
        assert max(z,1/z)<=1+F(1,T)
        out.append(z)
        k+=s
        y=new
    if k<0:
        out.extend([F(1,2)]*(-k-1)+[y/2])
    else:
        out.extend([F(2)]*k+[y])
    u=prod(F(a,b) for a,b in seq)
    assert prod(out)==u
    assert all(max(q.numerator,q.denominator)<=4*B*B*T for q in out)
    assert prod(max(q,1/q) for q in out)<=max(u,1/u)*(1+F(1,T))**(2*len(seq))

def check_moments(m,a,b,T):
    c=defaultdict(int)
    for s in range(1,m+3):
        q=(-1)**(s-1)*comb(m+2,s)
        for n in range(b*s*T+1,a*s*T+1):
            c[n]+=4*(2*n-1)*q
            c[2*n]-=(4*n-3)*q
            c[2*n-1]-=(4*n-1)*q
    for j in range(m):
        assert sum(v*comb(i-1,j) for i,v in c.items())==0
    assert prod(F(i,i-1)**((2*i-1)*v) for i,v in c.items())==F(a,b)

if __name__=='__main__':
    rng=Random(321)
    for _ in range(300):
        B=rng.randint(2,100)
        seq=[(rng.randint(1,B),rng.randint(1,B)) for j in range(1+rng.randrange(80))]
        check(seq,B,rng.randint(1,100))
    print('300 products OK',flush=True)
    for m in range(1,5):
        for a in range(2,5):
            check_moments(m,a,a-1,1)
    print('12 logarithm and moment checks OK')
