from math import prod
from flint import fmpq as Q
from sympy import primerange
from verify_gamma_gregory_mirrortriple import build


def red(v,r):
    return int(v.p)*pow(int(v.q),-1,r)%r


def trial(p):
    n=p-1
    weights=build(p)
    inv=[Q(1)]
    for k in range(1,p):
        inv.append(-sum(inv[k-i]/(i+1) for i in range(1,k+1)))
    A=[Q(0)]
    for m in range(1,p):
        A.append(-sum(inv[k]/k for k in range(1,p)))
        inv=[Q(1)]+[inv[k]-inv[k-1] for k in range(1,p)]
    primes=list(primerange((p+3)//2,p))
    P=prod(primes)
    S=2*p*P*sum(w*(A[i]+A[p-i]) for i,w in weights.items())
    assert all(S.q%r==0 and S.q%(r*r)!=0 for r in primes)
    assert red(S,p)==(-8*P)%p
    done=1
    tests=0
    for r in primes:
        if 3*r<=2*p:
            continue
        d=p-r
        values={}
        T=[1]
        for i in range(1,d):
            T=[(x-y*pow(i,-1,r))%r for x,y in zip(T+[0],[0]+T)]
        K=(pow(3,r,r*r)-2*pow(2,r,r*r)+1)%(r*r)
        assert K%r==0
        for x in range(max(1,(3*r-2*p+5)//6),(8*p-3*r)//18+1):
            V=A[3*x]-2*A[2*x]+A[x]
            residue=red(r*V,r)
            f=-K//r*x
            for i in range(1,d):
                f-=T[i]*(pow(3,i+1,r)-2*pow(2,i+1,r)+1)*pow(x,i+1,r)*pow(i*(i+1),-1,r)
            assert f%r==residue
            values[residue]=V
            tests+=1
        assert len(values)>=2,(p,r,d)
        u,v=list(values.values())[:2]
        delta=done*(u-v)
        c=-red(r*S,r)*pow(red(r*delta,r),-1,r)%r
        S+=c*delta
        done*=r
        assert S.q%r!=0
    assert all(S.q%r!=0 for r in primes if 3*r>2*p)
    assert red(S,p)==(-8*P)%p
    print(p,tests,len(str(S.q)),flush=True)


if __name__=='__main__':
    for p in [107,139,163,179,211,227,251,283,307]:
        trial(p)
