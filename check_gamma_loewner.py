"""Exact Loewner matrices on harmonic values."""
from flint import fmpq,fmpq_mat
from math import comb

H = [fmpq(0)]
for i in range(1,512):
    H.append(H[-1]+fmpq(1,i))


def root(nodes,shift=0):
    r = len(nodes)//2
    def det(t):
        return fmpq_mat([[((i-shift)*H[i]-(j-shift)*H[j])/(i-j)-t
                          for j in nodes[r:]] for i in nodes[:r]]).det()
    a,b = det(0),det(1)
    assert det(2)==2*b-a
    return a/(a-b)


def shifted(r,M):
    W = [comb(r,j)*comb(2*r-1-j,r-1)*comb(M,j) for j in range(r+1)]
    return 2*H[r]+H[r-1]-fmpq(sum(W),sum((r-j)*w for j,w in enumerate(W)))


if __name__=='__main__':
    for r in range(1,19):
        for k in (1,2,5,17,47):
            nodes = [0]+list(range(k,k+2*r-1))
            assert root(nodes)==root(nodes[1::2]+nodes[::2])==H[k+r-1]+2*H[r-1]
            sparse = [3*j+1 for j in range(2*r)]
            assert root(sparse)>H[r]+2*H[r-1]
    for r in range(1,9):
        nodes = list(range(2*r))
        for m in range(30):
            assert root(nodes,m)==shifted(r,m)
    print('exact checks passed')
