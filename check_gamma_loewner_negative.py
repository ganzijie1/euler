"""Exact negative-node binomial sums and projective recurrence."""
from math import comb
from flint import fmpq
from check_gamma_loewner import root,H


def direct(r,m):
    s = sum((-1)**j*comb(r,j)*comb(r-1,j-1)*comb(m-1,j) for j in range(1,r+1))
    d = r*sum((-1)**j*comb(r,j)*comb(r-1,j)*comb(m-1,j) for j in range(r))
    return s,d


def test(r):
    u,v = (0,1) if r%2 else (2,1)
    for j in range(19):
        s,d = direct(r,r+j)
        assert (s or d) and r*v*s==u*d
        if r<=10 and d:
            assert root(list(range(2*r)),-r-j)==2*H[r]+H[r-1]-fmpq(s,d)
        t = (r+j)*(2*r+j)
        u,v = t*u-r*(r+j)*v,r*r*u+(t-r*r)*v


if __name__=='__main__':
    for r in range(1,81):
        test(r)
    print('1520 negative parameters verified')
