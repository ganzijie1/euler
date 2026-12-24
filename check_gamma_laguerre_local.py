"""Verify the reduced pencil in a polynomial basis over each residue field."""
from fractions import Fraction as F
from math import comb, factorial
from flint import nmod_mat


def reduce(x,p):
    return int(x.numerator)*pow(int(x.denominator),-1,p)%p


def check(p,a,k):
    q = p**a
    d = k*q
    hs = [F()]
    for i in range(1,2*d):
        hs.append(hs[-1]+F(1,i))
    def cell(r):
        return F(factorial(r))*(1+r*hs[r])*q
    u = [cell(i) for i in range(2*d)]
    # Compute the original moments between two Laguerre polynomials independently.
    b = [[F((-1)**j*comb(i,j),factorial(j)) for j in range(i+1)]
         for i in range(d)]
    v = [[sum(c*u[l+j] for l,c in enumerate(row)) for j in range(d)] for row in b]
    z = nmod_mat([[reduce(sum(c*r[l] for l,c in enumerate(row)),p)
                   for row in b] for r in v],p)
    T = nmod_mat([[2*i if i==j else -max(i,j) if abs(i-j)==1 else 0
                  for j in range(d)] for i in range(d)],p)
    R = nmod_mat([[reduce(hs[i] if i==j else F(-1,abs(i-j)),p)
                   for i in range(k)] for j in range(k)],p)
    assert (T.inv()*z).charpoly()==R.charpoly()**q


if __name__ == "__main__":
    count=0
    for p,a in [(2,1),(2,2),(2,3),(2,4),(3,1),(3,2),(5,1),(7,1),(11,1)]:
        for k in range(1,min(p, 48//(p**a))+1):
            check(p,a,k)
            count+=1
    print(count,"residue-field checks passed")
