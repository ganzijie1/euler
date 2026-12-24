"""Exact membership in the lattice of two-axis mixed differences."""
from math import lcm
from flint import fmpz_mat
from sympy import factorint


def trial(d, scale=9):
    I = range(d, scale*d+1)
    L = lcm(*I)
    def v(i):
        return [(L//i)**h for h in range(1,d+1)]
    def anchor(p):
        x, k = 1, 0
        while x < d:
            x *= p
            k += 1
        assert p*x in I
        return [(k+1)*a-k*b for a,b in zip(v(x),v(p*x))]
    base = v(d)
    R = fmpz_mat([[a-b for a,b in zip(v(i),base)] for i in I]).hnf().tolist()[:d]
    H = fmpz_mat([[a*b for a,b in zip(u,w)] for i,u in enumerate(R) for w in R[i:]]).hnf()
    target = [a*b for a,b in zip(anchor(2),anchor(3))]
    x = fmpz_mat(H.tolist()[:d]).transpose().solve(fmpz_mat([target]).transpose())
    return lcm(*(int(u.denominator) for u in x.entries()))


if __name__=='__main__':
    for d in range(2,21):
        print(d, factorint(trial(d)),flush=True)
