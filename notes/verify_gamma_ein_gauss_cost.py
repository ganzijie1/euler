"""Least integer multiples using pure and quadratic exponential nodes."""
import sympy as sp
from math import factorial, lcm
from sympy.matrices.normalforms import hermite_normal_form


def least(D,k,extra):
    cols = []
    for a in range(D+1 if extra else 1):
        for j in range(D+1-a):
            moments = [1,j]
            for n in range(1,k-1):
                moments.append(j*moments[-1]-2*a*n*moments[-2])
            for r in range(D+1-a-j):
                cols.append([0 if n<r else factorial(n)//factorial(n-r)*moments[n-r]
                             for n in range(k)])
    mat = sp.Matrix(cols).T
    bound = abs(mat[:,:k].det(method='domain-ge'))
    assert bound
    H = hermite_normal_form(mat,D=bound)
    rhs = sp.Matrix([0]+[-sp.Rational(2,n)-(
        (-1)**(n//2-1)*sp.Rational(factorial(n),(n//2)*factorial(n//2))
        if n%2==0 else 0) for n in range(1,k)])
    sol = H.inv()*rhs
    return lcm(*(int(c.q) for c in sol))


if __name__=='__main__':
    for D,k in [(4,15),(5,21),(6,28),(7,36),(8,45)]:
        c = least(D,k,False)
        d = least(D,k,True)
        assert c%d==0
        print(D,k,'cost ratio',sp.factorint(c//d),'remaining',sp.factorint(d),flush=True)
