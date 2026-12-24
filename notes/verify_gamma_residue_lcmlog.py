"""Construct simultaneous logarithm approximants with two real endpoint choices."""
from math import lcm, factorial, ceil
from fractions import Fraction as Q
from sympy import primerange
from verify_gamma_residue_uniformlog import vp


def local(p,d,l,r,L):
    e=2 if p==2 else 1
    scale=p**e
    s=vp(factorial(d),p)-e*(l-d)
    mod=p**max(0,s+vp(L,p))
    if mod==1:
        return mod,[0]*(r+1)
    # Divide the tail in Y=1-X by Y^(l+1). Use nodes Y=p^e*u.
    size=max(r+2,max(0,s)+3*(d+1).bit_length()+10)
    assert p**(e*size-s)>l+1+size
    a=[Q(scale**i,l+1+i) for i in range(size)]
    poly=[Q(0)]*(r+1)
    basis=[1]
    u=0
    w=0
    for j in range(size):
        u+=1
        if not u%p:
            u+=1
        for i in range(len(a)-2,-1,-1):
            a[i]+=u*a[i+1]
        if j and not j%(p-1):
            w+=1+vp(j//(p-1),p)
        if j<=r:
            h=a[0]/scale**j
            for i,b in enumerate(basis):
                poly[i]+=b*h
            basis=[-u*scale*b for b in basis]+[0]
            # Recover basis before multiplication to add the Y-times term.
            for i in range(len(basis)-1,0,-1):
                basis[i]+=basis[i-1]//(-u*scale)
        else:
            assert vp(a[0].numerator,p)-vp(a[0].denominator,p)+w>=s
        a=a[1:]
    def reduce(x):
        z=x*L
        return z.numerator*pow(z.denominator,-1,mod)%mod
    return mod,[reduce(x) for x in poly]


def build(d,offset=None):
    k=ceil(d/6)+4
    l=d+k
    r=ceil(4*d/21)+5
    D=l+1+r
    L=lcm(*range(1,D+1))
    exact=sum(L//j for j in range(1,l+1))+(sum(L//j for j in range(l+1,D+1))//2)+(offset or 0)
    step=1
    v=[0]*(r+1)
    for p in primerange(2,D+1):
        mod,w=local(p,d,l,r,L)
        if mod==1:
            continue
        if offset is not None:
            e=2 if p==2 else 1
            nodes=[i*p**e for i in range(1,2*r+2) if i%p][:r]
            basis=[1]
            for y in nodes:
                basis=[(a-y*b)%mod for a,b in zip([0]+basis,basis+[0])]
            delta=(exact-sum(L//j for j in range(1,l+1))-sum(w))*pow(sum(basis),-1,mod)
            w=[(x+delta*b)%mod for x,b in zip(w,basis)]
        v=[x+step*((y-x)*pow(step,-1,mod)%mod) for x,y in zip(v,w)]
        step*=mod
    if offset is not None:
        c=[L//j for j in range(1,l+1)]+[x+(L//(2*j)-x)//step*step for j,x in enumerate(v,l+1)]
        c[-1]+=exact-sum(c)
        assert all(0<=x<=L//j for j,x in enumerate(c,1))
        return L,c
    low=[L//j for j in range(1,l+1)]+v
    high=[c+(L//j-c)//step*step for j,c in enumerate(low,1)]
    assert all(0<=a<=b<=L//j for j,(a,b) in enumerate(zip(low,high),1))
    return L,low,high


def verify(d,L,c):
    D=len(c)
    assert L==lcm(*range(1,D+1))
    # Independent test: polynomial differences are integral-valued
    # iff their forward differences at zero are integral.
    for p in primerange(2,D+2):
        e=2 if p==2 else 1
        n=e*(d+1)+vp(factorial(d),p)+vp(L,p)
        m=p**n
        a=[]
        for j in range(1,max(D,n+2*d)+1):
            b=Q((c[j-1] if j<=D else 0))-Q(L,j)
            b*=p**(e*j)
            a.append(b.numerator*pow(b.denominator,-1,m)%m)
        while a and a[-1]==0:
            a.pop()
        for t in range(1,len(a)+1):
            y=0
            for z in reversed(a):
                y=(y*t+z)%m
            assert y*t%m==0


if __name__=='__main__':
    for d in (84,168,336):
        L,low,high=build(d)
        for c in (low,high):
            verify(d,L,c)
        print(d,len(low),float(Q(sum(high)-sum(low),L)))

