"""Compute minimal masses independently via two Hermite normal forms."""
from math import comb, prod
from flint import fmpz_mat
from sympy import primerange


def mass(d,M):
    b = [[comb(x,j) for j in range(1,d)] for x in range(M+1)]
    rows = [[b[x*y][j]-b[x][j]-b[y][j]+b[1][j] for j in range(d-1)]
            for x in range(2,M+1) for y in range(x,M//x+1)]
    def index(matrix):
        h = fmpz_mat(matrix).hnf()
        return int(prod(h[i,i] for i in range(d-1)))
    i = index(rows)
    j = index(rows+[b[1]])
    assert i and j and i%j==0
    return i//j


def estimate(d,M):
    v = 1
    for p in primerange(2,d+1):
        P = p
        e = 1
        while P*p <= M:
            P *= p
            e += 1
        s = max(0,(d-P//p)//(P-P//p))
        while e%p==0 and s:
            e //= p
            s -= 1
        v *= p**s
    return v


if __name__ == '__main__':
    for ratio in [2,3,4,8,16,32]:
        count = 0
        other = []
        for d in range(3,31):
            for M in [ratio*d,ratio*d+1]:
                D = mass(d,M)
                expected = estimate(d,M)
                assert D%expected==0
                if D!=expected:
                    other.append((d,M,D,expected))
                count += 1
        print(ratio,count,len(other),other[:3],flush=True)
