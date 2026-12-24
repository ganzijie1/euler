"""Exact checks for the dyadic CM window."""
from flint import fmpq
from sympy import primerange

def val(a,p):
    assert a
    e=0
    while a%p==0:
        e+=1
        a//=p
    return e

def data(j):
    n=2**j
    r=2*fmpq.harmonic(n)-fmpq.harmonic(n*n)-fmpq(1,n)
    a,b=int(r.p),int(r.q)
    assert val(b,2)==2*j
    return a,b,b//n

def check():
    levels={j:data(j) for j in range(1,12)}
    total=0
    for J in range(1,5):
        a,b,c=levels[J]
        for L in range(J,3*J):
            expected=2**max(0,3*J-L-1)
            changes=set()
            for t in range(expected):
                y=t*2**(L+1)
                for j in range(J,L+1):
                    u,v,w=levels[j]
                    odd=w>>j
                    m=2**(2*j)
                    h=(y>>j)*pow(odd,-1,m)
                    target=(u-y*w)*pow(1+h*u,-1,m)%m
                    assert ((u-target)*w-y*(w*w+u*target))%(2**(3*j))==0
                    if j==J:
                        changes.add((target-a)%m)
                    total+=1
            assert changes==set(range(0,4**J,4**J//expected))
    count=0
    for J in range(2,6):
        for p in primerange(4**J//2,4**J):
            a,b,c=levels[J]
            assert val(b,p)==1
            forbidden=set()
            for j in range(J,2*J):
                u,v,w=levels[j]
                if v%p==0:
                    assert val(v,p)==1
                    forbidden.add(-(w//p)*pow(u,-1,p)%p)
            assert len(forbidden)<=J
            t=next(k for k in range(1,p) if k not in forbidden)
            for j in range(J,2*J):
                u,v,w=levels[j]
                if v%p==0:
                    z=u*(w//p)*pow(w//p+t*u,-1,p)%p
                    assert z and ((u-z)*w-p*t*(w*w+u*z))%(p*p)==0
                    count+=1
    print('dyadic checks',total,'odd prime checks',count)

if __name__=='__main__':
    check()
