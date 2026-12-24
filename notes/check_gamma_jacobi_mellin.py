"""Exact checks of the Mellin zero constraints and the prime coordinate."""
from fractions import Fraction as Q
from math import comb, isqrt
from sympy import n_order, primepi, primerange
from flint import nmod_mat
from gamma_jacobi_log import search, valuation


def check(p):
    h, d = (p-3)//8, isqrt(p)
    assert n_order(2, p) > d+1
    sufficient = 2*(primepi(p)-primepi(p-h)+d)<(p-h)//2-h
    cols = list(range(h+1,p-h+1))+[p+1]
    rows = [[valuation(s,ell) if ell<=p-h else pow(s-ell,-1,p)
             for s in cols] for ell in primerange(2,p+1)]
    rows.extend([pow(s,-j,p) for s in cols] for j in range(2,d+2))
    rows.extend([[1]*len(cols), [0]*(len(cols)-1)+[1]])
    assert nmod_mat(rows,p).rank()==len(rows)
    basis = search(p, True, h, p-h, graph=True, moments=d)
    assert len(basis)==p-2*h+1-primepi(p)-d
    units = []
    for bound, s, a, w in basis:
        w = [0]*h+w+[0]*h
        c = [sum((-1)**j*comb(m,j)*comb(p+m-j,m)*w[m]
                 for m in range(j,p+1)) for j in range(p+1)][::-1]
        assert sum(c)==s and c[-2]==0 and (c[-1]-int(a)*p)%(p*p)==0
        for j in range(1,d+2):
            assert not sum(Q(x,(i+1)**j) for i,x in enumerate(c))
        assert sum(x!=0 for x in c)>h
        for ell in primerange(2,p+2):
            support = [s for s in range(ell,p+2,ell) if s>h]
            if len(support)<=d+1:
                for node in support:
                    exponent=(d+1)*valuation(node,ell)-sum(
                        valuation(abs(t-node),ell) for t in support if t!=node)
                    assert c[node-1]%ell**max(0,exponent)==0
        assert not sum(Q((-1)**m*w[m],m*comb(p,m)) for m in range(1,p+1))
        if a % p:
            units.append(bound)
    assert units
    print(p, d, len(basis), len(units), float(min(units)),sufficient,flush=True)


if __name__=='__main__':
    for prime in (37,53,61,67,83):
        check(prime)
