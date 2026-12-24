"""Construct and check rational box certificates without using gamma."""
from math import lcm,isqrt
from flint import fmpz_mat, fmpq_mat, fmpq as Q
import sys


def nearest(x):
    return int((x+Q(1,2)).floor())


def coeff(k):
    M=2**k
    harmonic=Q(0)
    square=Q(0)
    D=Q(0)
    weights={M:2*k,2*M:2-3*k,4*M:k-1}
    for n in range(1,4*M+1):
        harmonic+=Q(1,n)
        if n in weights:
            D+=weights[n]*(harmonic-Q(3,4*n)-Q(1,2)-n*square/2)
        square+=Q(1,n*n)
    den=[n*n*(n+1)*(n+2)**2//2 for n in range(M,4*M+1)]
    H=sum(Q(1,d) for d in den)
    return D,H,den


def candidate(k,D,H):
    M=2**k
    X=isqrt(150**2*M**4//k)
    r=D+H*k/50
    a,b=int(r.numer()),int(r.denom())
    L=fmpz_mat([[b,a*X**2],[0,-b*X**2]]).lll()
    def pair(row):
        x,y=map(int,row)
        n=x//b
        return n,(a*n-y//X**2)//b
    (s,u),(t,v)=map(pair,L.tolist())
    best=None
    for j in range(-40,41):
        if not s:continue
        i=(X-j*t)//s
        for g in (i-1,i,i+1):
            S,A=s*g+j*t,u*g+j*v
            if 100*M**4<=k*S*S<=22500*M**4:
                c=(A-S*D)/H
                margin=min(c-Q(S*k,100),Q(3*S*k,100)-c)
                if best is None or margin>best[0]:
                    best=margin,S,A,c
    return best

def solve(k,width):
    M=2**k
    D,H,den=coeff(k)
    result=candidate(k,D,H)
    if not result or result[0]<=0:
        return None
    margin,S,A,c=result
    levels=[1]
    for d in den:
        levels.append(lcm(levels[-1],d))
    total=(A-S*D)*levels[-1]
    assert total.denom()==1
    rem=int(total)
    vec=[0]*len(den)
    for i in reversed(range(len(den))):
        stride=levels[i+1]//levels[i]
        unit=levels[i+1]//den[i]
        vec[i]=rem*pow(unit,-1,stride)%stride if i else rem
        rem=(rem-unit*vec[i])//stride
    assert rem==0
    y=[c-a for a in vec]
    for lo in range(0,M,width):
        hi=min(M,lo+width)
        ix=list(range(lo,hi))+list(range(M+2*lo,M+2*hi+1))
        D0=lcm(*(den[i] for i in ix))
        row=fmpz_mat([[D0//den[i]] for i in ix])
        _,U=row.hnf(transform=True)
        basis=fmpz_mat(U.tolist()[1:]).lll().tolist()
        square=fmpz_mat([r[:-1] for r in basis]).transpose()
        sol=fmpq_mat(square).solve(fmpq_mat([[y[i]] for i in ix[:-1]]))
        for r,w in zip(basis,sol.entries()):
            a=w
            z=nearest(a)
            for i,b in zip(ix,r):
                vec[i]+=z*int(b)
                y[i]-=a*b
    assert not any(y)
    assert S*D+sum(Q(a,d) for a,d in zip(vec,den))==A
    if 100*min(vec)<S*k or 100*max(vec)>3*S*k:
        return None
    assert 100*M**4<=k*S*S<=22500*M**4
    return S,A,vec

if __name__=='__main__':
    for k in range(2,10):
        witness=solve(k,4)
        assert witness is not None
        S,A,vec=witness
        print(k,S,A,min(vec),max(vec),flush=True)
        if '--vectors' in sys.argv:
            print(vec)
