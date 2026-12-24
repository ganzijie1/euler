"""Hermite normal form test for Gaussian lattice inclusion."""
from flint import fmpz_mat
from math import isqrt

def check(d,n):
    rows = []
    for j in range(1,n+1):
        for k in range(1,n+1):
            re, im = 1,0
            a,b = [],[]
            for _ in range(d):
                a.extend((re,im))
                b.extend((-im,re))
                re,im=-j*re-k*im,k*re-j*im
            rows.extend([a,b])
    h = fmpz_mat(rows).hnf()
    new = fmpz_mat(rows+[[1]+[0]*(2*d-1)]).hnf()
    return all(h[i,j]==new[i,j] for i in range(2*d) for j in range(2*d))

if __name__ == '__main__':
    for d in [2,3,4,5,6,8,10,12,16,20,24,30,36]:
        n = isqrt(d-1)+1
        while not check(d,n):
            n+=1
            assert n <= 4*isqrt(d)+4
        print(d,n,flush=True)
