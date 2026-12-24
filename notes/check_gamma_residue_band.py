from math import gcd,prod
from collections import Counter
from flint import arb,ctx,fmpq
from sympy import factorint


def make(l):
    D={0:{1:2}}
    E={}
    slots=sorted([(j,'D',j) for j in range(1,l+1)]+[(l-j,'E',j) for j in range(1,l+1)])
    for h,kind,j in slots:
        if kind=='D':
            avoid=prod(n for k in (j,j+1) for n in E.get(k,{}))
            i=2**h+1
            while gcd(i*(i+2),avoid)>1:
                i+=2
            D[j]={i:-1,i+2:1}
        else:
            avoid=prod(n for k in (j-1,j) for n in D.get(k,{}))
            i=2**h
            while gcd(i*(i+1),avoid)>1:
                i+=1
            E[j]={i:-1,i+1:1}
    P=Counter(D[l])
    for j in range(1,l+1):
        for s,k in [(1,j-1),(-1,j)]:
            for u,c in D[k].items():
                for v,d in E[j].items():
                    assert gcd(u,v)==1
                    P[u*v]+=s*c*d
    return {n:c for n,c in P.items() if c}


if __name__=='__main__':
    ctx.prec=180
    for l in [5,8,10,12,14,16,20,24,32]:
        P=make(l)
        N=2**l
        assert sum(P.values())==0
        assert sum(n*c for n,c in P.items())==2
        assert sum(abs(c) for c in P.values())<=8*l+2
        assert min(P)>=N//2
        W=Counter()
        for n,c in P.items():
            for p,k in factorint(n).items():
                for i in range(1,k+1):
                    W[p**i]+=n*c
        assert not any(W.values())
        if l<=14:
            A=sum(c*(n*fmpq.harmonic(n)-fmpq(1,2)) for n,c in P.items())
            error=2*arb.const_euler()-arb(A)
        else:
            error=-sum(c*(n*(arb(n+1).digamma()-arb(n).log())-arb(1)/2) for n,c in P.items())
        print(l,len(P),min(P),max(P),float(error*N*N/l))
