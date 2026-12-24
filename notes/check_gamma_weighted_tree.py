"""Check the one-tree construction using exact rational arithmetic."""
from collections import defaultdict
from math import gcd
from flint import fmpq as F, fmpz


def check(a,b,S,A):
    R,Y=1<<a,1<<b
    assert b>=a+2
    U={}
    total=F(0)
    for i in range(1,Y+1):
        total+=F(1,i)
        if i in (R,Y//2,Y):
            U[i]=total-F(1,2*i)
    v=U[R]-(b-a)*U[Y//2]+(b-a-1)*U[Y]
    z0=S*(b*U[Y//2]-(b-1)*U[Y])-A
    j=int((-z0/v+F(1,2)).floor())
    r=z0+j*v
    w=defaultdict(int,{R:j,Y//2:b*S-(b-a)*j,Y:-(b-1)*S+(b-a-1)*j})
    d=lambda n:4*n*(n+1)*(2*n+1)
    D=fmpz(1)
    growth={}
    for i in range(b+1):
        for n in range(R<<i,(R+1)<<i):
            m=d(n)//gcd(d(n),int(D%d(n)))
            assert n==R or m<=2*(2*n+1)
            D*=m
            if m>1:
                growth[n]=m
    assert (D*r).q==1
    z=(D*r).p
    for n,m in reversed(growth.items()):
        h=D//d(n)
        if n==R:
            assert h==1
            c=int(z)
        else:
            c=(int(z%m)*pow(int(h%m),-1,m)+m//2)%m-m//2
        assert (z-c*h)%m==0
        z=(z-c*h)//m
        D//=m
        w[n]+=c
        w[n+1]-=c
        w[2*n]-=c
        w[2*n+2]+=c
    assert z==0 and D==1
    assert sum(w.values())==S
    assert R<=min(w)<=max(w)<=2*Y*(R+1)
    # Recompute both projections by summing across intervals between jumps.
    value=F(0)
    tail=S
    pos=1
    for n in sorted(w):
        if not w[n]:
            continue
        if tail:
            value+=tail*sum(F(1,i) for i in range(pos,n))
        value+=F(2*tail-w[n],2*n)
        tail-=w[n]
        pos=n+1
    assert tail==0 and value==A
    e=defaultdict(int)
    for n,c in w.items():
        f=2
        while f*f<=n:
            while n%f==0:
                e[f]+=c
                n//=f
            f+=1
        if n>1:
            e[n]+=c
    assert not any(e.values())
    cost=sum(F(abs(c),n*n) for n,c in w.items())
    print(R,Y,S,A,j,len(growth),float(cost),flush=True)


if __name__=='__main__':
    for a,b in ((4,6),(6,9),(8,12),(8,10)):
        for S,A in ((1,0),(0,1),(26,15)):
            check(a,b,S,A)
