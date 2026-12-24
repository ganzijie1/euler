from math import lcm, comb, gcd
from flint import fmpz_mat
from sympy import primerange


def cost(n, m, certificate=False):
    h = [0]
    scale = lcm(*range(1, n+1))
    for j in range(1, n+1):
        h.append(h[-1]+scale//j)
    w = [0]
    for j in range(n):
        w.append(w[-1]+2*comb(n,j)**2*(h[n-j]-h[j]))
    g = gcd(*w)
    w = [x//g for x in w]
    rows = [[] for _ in range(m-n+1)]
    for p in primerange(2,m+1):
        col = [0]*len(rows)
        q = p
        while q <= m:
            for j in range(q,m+1,q):
                for s in range(max(0,j-n),min(j,m-n+1)):
                    col[s] += w[j-s]
            q *= p
        for r,x in zip(rows,col):
            r.append(x)
    a = fmpz_mat([r+[1] for r in rows])
    if certificate:
        h,b = a.hnf(transform=True)
    else:
        h = a.hnf()
    for j in range(h.nrows()):
        if h[j,h.ncols()-1] and not any(h[j,i] for i in range(h.ncols()-1)):
            if certificate:
                assert (fmpz_mat([b.tolist()[j]])*a).tolist()[0] == h.tolist()[j]
            return int(h[j,h.ncols()-1])
    return 0


def first(n):
    lo,hi = n-1,2*n
    while cost(n,hi)!=1:
        lo,hi = hi,2*hi
    while hi-lo>1:
        mid=(hi+lo)//2
        if cost(n,mid)==1:
            hi=mid
        else:
            lo=mid
    assert cost(n,hi,True)==1
    return hi


if __name__ == "__main__":
    for n in range(1,16):
        print(n,first(n),flush=True)
