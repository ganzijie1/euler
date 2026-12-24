from math import comb, isqrt, lcm
from fractions import Fraction as F
from flint import fmpz_mat


def check(n):
    m = n+1
    L = m.bit_length()
    # Coordinates of the functional T on normalized products omitting i.
    prod = [1]
    for i in range(1,m+1):
        prod = [a-i*i*b for a,b in zip(prod+[0],[0]+prod)]
    weights = [F(L)]+[F(-1, 4**((L-1)*k)*(4**k-1)) for k in range(1,m)]
    den = lcm(*(w.denominator for w in weights))
    weights = [int(w*den) for w in weights]
    matrix = []
    for i in range(1,m+1):
        acc = val = 0
        for k in range(m):
            acc = prod[k]+i*i*acc
            val += weights[k]*acc
        matrix.append([1,i*i,i*i*val])
    _,change = fmpz_mat(matrix).hnf(transform=True)
    D = 1
    for row in change.tolist()[3:]:
        x = sum(F(int(row[2**j-1]),4**(n*(j-1))*comb(2*m,m-2**j)) for j in range(2,L))
        D = lcm(D,x.denominator)
    W = lcm(*(comb(2*m,m-2**j) for j in range(2,L)))
    total = 0
    for p in range(isqrt(2*m)+1,2*n-2):
        if p<7 or any(p%k==0 for k in range(2,isqrt(p)+1)):
            continue
        if any(pow(4,j,p)==1 for j in range(1,L+2)):
            continue
        assert (D%p==0)==(W%p==0),(n,p)
        total += int(W%p==0)
    return total


if __name__=="__main__":
    print(sum(check(n) for n in range(5,65)))
