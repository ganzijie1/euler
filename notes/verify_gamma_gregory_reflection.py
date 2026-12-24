from flint import fmpq as Q, fmpq_mat as Mat, fmpq_poly as P
from math import comb


def test(d):
    tags = [(i, m-i, k) for m in range(d+1) for i in range(m+1)
            for k in range(m+1)]
    n = len(tags)
    length = n+d+6
    h = [Q(1)]
    for j in range(1, length+1):
        h.append(-sum(h[j-k]/(k+1) for k in range(1, j+1)))
    x = [Q(0)]+[sum(-2*h[j+1]/(j+1)*2**j*comb(l-1,j-1)*(-1)**(l-j)
                      for j in range(1,l+1)) for l in range(1,length)]
    assert x[1] == Q(1,6)
    y = [v*(-1)**j for j,v in enumerate(x)]
    cols = []
    for i,j,k in tags:
        p = P(x).pow_trunc(i,length).mul_low(P(y).pow_trunc(j,length), length)
        cols.append([p[l+k] for l in range(n+4)])
    mat = Mat(cols)
    red, rank = mat.rref()
    assert rank == n
    idx = [next(j for j in range(n+4) if red[i,j]) for i in range(n)]
    a = Mat([[col[j] for j in idx] for col in cols])
    b = Mat([[(-1)**j*int(i == 2)] for i,j,k in tags])
    v = a.solve(b)
    assert a*v == b
    bound = 2*sum(abs(v[i,0]) for i in range(n) if idx[i])
    print(d,n,max(idx),len(str(int(bound))),flush=True)


if __name__ == '__main__':
    for degree in range(2,5):
        test(degree)
