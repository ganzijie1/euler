from math import comb, log
from flint import fmpz_mat, fmpq_mat


def solve(d, m):
    pairs = [(a,n) for a in (2,3) for n in range(2,m//a+1)]
    mat = fmpz_mat([[comb(a*n,k)-comb(a,k)-comb(n,k)+comb(1,k)
                     for a,n in pairs] for k in range(1,d)])
    y = fmpq_mat([[-1]]+[[0]]*(d-2))
    gram = mat*mat.transpose()
    if gram.rank() != d-1:
        return None
    b = fmpq_mat(mat.transpose())*fmpq_mat(gram).solve(y)
    assert fmpq_mat(mat)*b == y
    w = [0,1]+[0]*(m-1)
    for i,(a,n) in enumerate(pairs):
        bi = b[i,0]
        w[a*n] += bi
        w[n] -= bi
        w[a] -= bi
        w[1] += bi
    assert sum(w)==1
    q = sum(abs(t) for t in w)
    return round((log(int(q.p))-log(int(q.q)))/d,6)


if __name__ == '__main__':
    for d in (24,48,72,96,120,144):
        print(d,[solve(d,d*k//12) for k in (18,19,20,21,22,23,24)],flush=True)
