from collections import deque,Counter
from sympy import primerange,prevprime,factorint
from math import factorial,isqrt,lcm
from fractions import Fraction

def local(p,N,m):
    if p*p<=N:
        return Counter({p:2,p*p:-1})
    d=m-p+2
    if d*d<=N:
        from math import comb
        w=Counter()
        a={j:(-1)**(j-1)*comb(d,j) for j in range(1,d+1)}
        for j,b in a.items():
            w[j]+=2*b
            for k,c in a.items():
                w[j*k]-=b*c
        return w
    s=min(N//p,isqrt(p)+1)
    prev={1:None}
    q=deque([1])
    while q:
        x=q.popleft()
        for y in range(2,s+1):
            t=x*y%p
            if t not in prev:
                prev[t]=(x,y)
                q.append(t)
    assert len(prev)==p-1,(p,N,s,len(prev))
    w=Counter({1:1})
    for t in range(2,p):
        while t!=1:
            x,y=prev[t]
            w[x*y]-=1
            w[x]+=1
            w[p*y]+=1
            w[p]-=1
            t=x
    return w

def check(m):
    N=int(prevprime(m//2+2))**2
    f=factorial(m)
    w=Counter()
    for p in primerange(2,m+1):
        e=1
        r=m
        while r:
            r//=p
            e*=p**r
        c=f//e*pow(f//e,-1,e)
        for x,a in local(p,N,m).items():
            w[x]+=c*a
    extra=sum(w.values())-1
    assert extra%f==0
    w[2]-=2*extra
    w[4]+=extra
    assert max(w)<=N and sum(w.values())==1
    logs=Counter()
    for x,a in w.items():
        for p,k in factorint(x).items():
            logs[p]+=k*a
    assert all(v==0 for v in logs.values())
    H=Fraction(0)
    for k in range(1,m+1):
        r=sum(v*x**k for x,v in w.items())
        assert r%factorial(k)==0
        H+=Fraction((-1)**(k-1)*r,k*factorial(k))
    assert lcm(*range(1,m+1))%H.denominator==0
    return N,H

if __name__=="__main__":
    for m in range(16,121):
        n,h=check(m)
        if m%20==0:
            print(m,n,h.numerator.bit_length(),h.denominator.bit_length())
