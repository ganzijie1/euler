"""Gregory polynomials with an even zero at -1."""
import sys
from math import comb
from flint import fmpz_mat
import search_gamma_gregorylarge as search
from gamma_gregory_precondition import basis


def with_zero(n,full=False):
    F,Z,S,C=basis(n,full)
    U=C*fmpz_mat([[(-1)**j,(-1)**j*j] for j in range(n)])
    H,T=U.hnf(transform=True)
    W=fmpz_mat([r for i,r in enumerate(T.tolist()) if H[i,0]==H[i,1]==0])
    # Work in the quotient by (x+1)^2, stripping a nonnegative factor.
    D=W*C
    rows=[]
    for row in D.tolist():
        for j in range(n-2):
            row[j+1]-=2*row[j]
            row[j+2]-=row[j]
        assert not any(row[-2:])
        rows.append(row[:-2])
    m=n-2
    E=fmpz_mat(rows)*fmpz_mat([[(-1)**j*comb(i,j) for j in range(m)] for i in range(m)])
    B=E*fmpz_mat([[comb(2*(m-i),m-i+j)*4**i for j in range(m+1)] for i in range(m)])
    B,V=B.lll(transform=True,delta=.99)
    X=V*W
    return fmpz_mat([r+[0,0] for r in B.tolist()])*16,X*Z,X*S,X*C


if __name__=='__main__':
    search.basis=with_zero
    for n in map(int,sys.argv[1:]):
        print('midzero',n,search.run(n),flush=True)
