"""Exact common denominators via integer row lattices."""
from math import comb, lcm, gcd, log
from fractions import Fraction as Q
from flint import fmpz_mat
from sympy import primerange, factorint


def bern(d):
    v=[Q(1)]
    for k in range(1,d+1):
        v.append(-sum(comb(k+1,j)*v[j] for j in range(k))/(k+1))
    return v


def minimum(rows,target):
    n=len(target)
    L=[lcm(*(x.denominator for x in col)) for col in zip(*rows,target)]
    a=fmpz_mat([[int(q*x) for q,x in zip(L,row)] for row in rows])
    H=a.hnf()
    if H.rank()<n:
        return None
    v=fmpz_mat([[int(x*y) for x,y in zip(target,L)]])
    sol=fmpz_mat(H.tolist()[:n]).transpose().solve(v.transpose())
    return lcm(*(int(s.denominator) for s in sol.entries()))


def grid(N,d):
    den=minimum([[Q(i,N)**k for k in range(d+1)] for i in range(N+1)],
                [Q(1,k+1) for k in range(d+1)])
    v=1
    for p in primerange(2,d+2):
        t=N
        a=p-1
        while t%p==0:
            t//=p
            a*=p
        v*=p**(d//a)
    assert den==v


def logden(q,d,integral=False):
    B=bern(d)
    targets=[-B[k] for k in range(1,d+1)]
    rows=[]
    for m in primerange(2,q+1):
        for b in range(1,q//m+1):
            for a in range(1,b+1):
                if gcd(a,b)!=1:
                    continue
                x=Q(a,b)
                row=[(1-Q(1,m**k))*sum(comb(k,j)*B[k-j]*x**j for j in range(1,k+1))
                     for k in range(1,d+1)]
                if integral:
                    row.append(sum(Q(1,j)-1/(x+j) for j in range(1,m)))
                rows.append(row)
    if integral:
        rows.append([Q(0)]*d+[Q(1)])
        targets.append(Q(0))
    den=minimum(rows,targets)
    if den:
        for p in primerange(max(5,q//3+1),d+2):
            if 2*p<=q and d<2*p-1:
                continue
            assert den%(p*p)==0
    return den


if __name__=='__main__':
    for n in range(1,21):
        for d in range(1,n+1):
            grid(n,d)
    print('210 grid checks passed')
    for d in range(4,25,2):
        den=logden(d,d)
        both=logden(d,d,True)
        print(d,den and factorint(den),den and round(log(den)/d,3),den and both//den,flush=True)
