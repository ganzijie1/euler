"""Exact modular checks for the doubling construction."""
from math import comb
from sympy import primerange, factorint
from flint import nmod_mat


def nodes(p, lower=False):
    if lower == 'triple':
        return sorted({m*d for m in range(p,2*p+1) for d in (1,2)}
                      | {3*m for m in range(p,4*p//3+1)}),0
    indices = {d*m for d in (1,2) for m in range(p,2*p+1)} | {4*p+8}
    unseen = set(range(1,p))
    extras = 0
    while unseen:
        t = min(unseen)
        u = t
        ratio = 1
        while u in unseen:
            unseen.remove(u)
            ratio = ratio*(3*pow(2,-1,p) if 2*u<p else 2)%p
            u = 2*u%p
        if ratio == 1:
            extras += 1
            if lower:
                while 4*t < p:
                    t *= 2
                m = t
            else:
                m = (2+t%2)*p+t
            indices.update((m,2*m))
    return sorted(indices),extras


def check(p, lower):
    ns,e = nodes(p,lower)
    primes = list(primerange(2,2*p+1))
    H = [0]
    for j in range(1,max(ns)):
        H.append((H[-1]+(pow(j//p,-1,p) if j%p==0 else 0))%p)
    rows = []
    for n in ns:
        D = comb(n+p-2,p-1)
        z = pow(D//p,-1,p) if D%p==0 else 0
        f = factorint(n)
        assert max(f)<=2*p
        rows.append([z*pow(n,j,p)%p for j in range(p-1)]
                    + [f.get(q,0) for q in primes] + [1,H[n-1]])
    M = nmod_mat(rows,p)
    assert M.rank()==M.ncols(),(p,lower,e)
    return e


if __name__ == '__main__':
    ps = list(primerange(11,301))
    print('tested',len(ps),'primes per variant')
    for lower in (False,True,'triple'):
        print(lower,[(p,e) for p in ps if (e:=check(p,lower))])
