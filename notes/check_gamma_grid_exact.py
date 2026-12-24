"""Rational row spans for exact trapezoid identities on aligned blocks."""
from flint import fmpz_mat
from math import prod,comb,lcm,gcd
from sympy import divisors


def aligned(Q,k,first=False):
    for q in divisors(Q):
        ds=divisors(q)
        for d in ds[k+int(first):]:
            nodes=ds[:k+int(first)]+[d]
            den=[prod(r*r-s*s for s in nodes if r!=s) for r in nodes]
            coeff=[lcm(*den)//b for b in den]
            coeff=[x//gcd(*coeff) for x in coeff]
            if first:
                powers=[1]+list(range(0,2*k,2))
                coeff=[(-1)**i*int(fmpz_mat([[s**j for s in nodes if s!=r] for j in powers]).det()) for i,r in enumerate(nodes)]
                coeff=[x//gcd(*coeff) for x in coeff]
                assert sum(c*r for c,r in zip(coeff,nodes))==0
            assert all(sum(c*r**(2*j) for r,c in zip(nodes,coeff))==0 for j in range(k))
            for a in range(0,Q,q):
                v=[0]*(Q+1)
                for r,c in zip(nodes,coeff):
                    for i in range(0,q+1,r):
                        v[a+i]+=r*c*(1 if i in (0,q) else 2)
                yield v


def target(Q,k):
    for x in range(Q-2*k+1):
        if x<Q//2<x+2*k:
            continue
        v=[0]*(Q+1)
        for i in range(2*k+1):
            v[x+i]=(-1)**i*comb(2*k,i)
        yield v


if __name__=='__main__':
    for Q,k in [(24,2),(360,3)]:
        a=list(aligned(Q,k))
        b=list(target(Q,k))
        r=fmpz_mat(a).rank()
        t=fmpz_mat(a+b).rank()
        print(Q,len(a),len(b),r,t,flush=True)
        assert r==t
