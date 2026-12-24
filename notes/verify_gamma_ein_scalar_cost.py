"""Exact least multiplier from the integral column lattice."""
from math import factorial,lcm
import sympy as sp
from sympy.matrices.normalforms import hermite_normal_form


def multiplier(D,k):
    cols = [(i,j) for i in range(D+1) for j in range(D+1-i)]
    mat = sp.Matrix([[0 if n<i else (-1)**i*factorial(n)//factorial(n-i)*j**(n-i)
                      for i,j in cols] for n in range(k)])
    bound = abs(mat[:,:k].det(method='domain-ge'))
    assert bound
    H = hermite_normal_form(mat,D=bound)
    rhs = sp.Matrix([0]+[sp.Rational(1,i) for i in range(1,k)])
    coeffs = H.inv()*rhs
    C = lcm(*(int(c.q) for c in coeffs))
    assert C%lcm(*range(1,k))==0
    for p in sp.primerange(2,(k-1)//D+1):
        a = (k-1)//p
        assert C%p**(a-D)==0
    return C


if __name__=='__main__':
    for D,k in [(4,12),(5,20),(7,33),(8,42),(10,60)]:
        print(D,k,sp.factorint(multiplier(D,k)),flush=True)
