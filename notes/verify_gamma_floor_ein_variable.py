from fractions import Fraction
from math import lcm, gcd
from sympy import bernoulli
from flint import fmpz_mat


def check(d):
    h = d // 3
    base = [Fraction(abs(bernoulli(2*j))/(2*j)) for j in range(1, d+h+1)]
    den = lcm(*(a.denominator for a in base))
    mu = [(int(a*den), int(a*den)*(4**(i+1)-1)) for i,a in enumerate(base)]
    mat = fmpz_mat([[(-1)**i*mu[i+j][r-t] if 0 <= r-t <= 1 else 0
                     for t in range(2) for i in range(d+1)]
                    for j in range(h) for r in range(3)])
    ns, n = mat.nullspace()
    rows = []
    for col in range(n):
        row = [int(ns[i,col]) for i in range(2*d+2)]
        g = gcd(*row)
        rows.append([a//g for a in row])
    basis = fmpz_mat(rows).lll()
    assert (mat*basis.transpose()).is_zero()
    def evaluate(row, k):
        x = 4**k
        q = [int(basis[row,i]+k*basis[row,d+1+i]) for i in range(d+1)]
        moments = [a+k*b for a,b in mu]
        for j in range(h):
            assert sum((-1)**i*c*moments[i+j] for i,c in enumerate(q)) == 0
        p = sum(c*sum((-1)**j*moments[j]*x**(i-1-j) for j in range(i))
                for i,c in enumerate(q))
        return p, den*sum(c*x**i for i,c in enumerate(q))
    def det(i, j, k):
        p, q = evaluate(i,k)
        a, b = evaluate(j,k)
        return p*b-a*q
    i,j = next((i,j) for j in range(1,n) for i in range(j) if det(i,j,2))
    zeros = [k for k in range(2,201) if not det(i,j,k)]
    print(d, n, (i,j), zeros)


if __name__ == '__main__':
    for degree in (9,12,18,24,30):
        check(degree)
