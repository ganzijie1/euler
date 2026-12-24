"""Exact projected mass divisibility for the higher derivative columns."""
from math import comb, lcm, prod, log, gcd
from sympy import factorint, primerange
from flint import fmpq as Q, fmpz_mat


def build(p,h,d):
    primes = list(primerange(2,p+1))
    fac = [factorint(n) for n in range(p+2)]
    H = [Q(0)]
    for j in range(1,p+d):
        H.append(H[-1]+Q(1,j))
    C = comb(p+d-1,d)
    T = comb(p+d,d)
    cols = []
    A = []
    for j in range(h+d,p-h+1):
        a = C*(H[p]+H[j-1]-H[p+d-1]+H[p-1])+Q(T,j)
        w = [comb(j-1,k)*comb(p-j+d,d-k) for k in range(d+1)]
        assert sum(x*(H[p]+H[j-k]) for k,x in enumerate(w))==a
        assert (a-Q(1,j)).p%p==0
        for q in primerange(p+1,p+d):
            assert (a+C//q).p%q==0
        A.append(a)
        b = dict.fromkeys(primes,0)
        for r in range(j+1):
            x = (-1)**r*comb(p,r)*sum(w[k]*comb(p+j-k-r,p) for k in range(d+1))
            for q,e in fac[p+1-r].items():
                b[q]+=x*e
        cols.append(list(b.values()))
    return cols,A


def check(p,h,d):
    cols,A = build(p,h,d)
    L = lcm(*(int(a.q) for a in A))
    B = [row+[int(a*L),1] for row,a in zip(cols,A)]
    B.append([0]*len(cols[0])+[L,0])
    M = fmpz_mat(B)
    F = M.hnf()
    g = int(F[M.ncols()-1,M.ncols()-1])
    assert g>0 and g%p
    forced = prod(primerange(p-h+1,p))
    assert g%forced==0
    print(p,h,d,round(log(g)/p,4),round(log(forced)/p,4),
          factorint(g//forced),flush=True)


if __name__=='__main__':
    for p in [59,83,101,127,149,181,211,251,307]:
        check(p,12*p//100,29*p//100)
