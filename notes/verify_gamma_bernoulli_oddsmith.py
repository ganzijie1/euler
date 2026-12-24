from flint import fmpz_mat
from sympy import primerange, factorint
from math import comb, factorial


def check(k,N,start=1):
    pp = list(primerange(3,N+1))
    rows = []
    for n in range(1,N+1,2):
        f = factorint(n)
        rows.append([f.get(p,0) for p in pp])
    for j in range(k):
        rows = [[b-a for a,b in zip(v,w)] for v,w in zip(rows,rows[1:])]
    mat = fmpz_mat(rows[(start-1)//2:]).hnf()
    D = 1
    for i in range(len(pp)):
        D *= mat[i,i]
    h = k+k%2
    v = factorial(h-1)
    e = h+(v&-v).bit_length()-2
    assert D == 2**e, (k,N,D,e)
    print(k,N,start,e,flush=True)


if __name__ == '__main__':
    for k in range(2,13):
        check(k,(2*k-1)**2)
        if k>=4:
            N=(2*k-1)**2
            check(k,N,2*(N//12)+1)
