"""Hermite matrices and a finite interval test for harmonic thresholds."""
from math import factorial
from flint import fmpz_poly,fmpz_mat,arb,ctx


def check(nodes,n):
    poly = fmpz_poly([0,1])
    columns = []
    for node in nodes:
        f = fmpz_poly([1])
        for x in nodes:
            f *= (poly-x)**(n-int(node==x))
        F = f
        while f.degree()>0:
            f = f.derivative()
            F += f
        col = [int(F(x)) for x in nodes]
        d = factorial(n-1)
        assert all(v%d==0 for v in col)
        columns.append([v//d for v in col])
    mat = fmpz_mat(columns)
    assert mat.det()!=0
    for col in columns:
        for x,y in zip(nodes,col):
            assert abs(arb(x).exp()*col[0]-y)<arb(nodes[-1]).exp()*nodes[-1]**(3*n)/d


def verify(limit):
    ctx.prec = 1024
    for j in range(1,8):
        for k in range(j+1,12):
            for n in range(1,9):
                check([0,j,k],n)
    ctx.prec = 2*limit+128
    gamma = arb.const_euler()
    ratio = arb(1).exp()
    x = (arb(1)-gamma).exp()
    for k in range(2,limit+1):
        x *= ratio
        m = (x+arb(1)/2).floor().unique_fmpz()
        assert m is not None
        assert x < m+arb(1)/2
        assert x > (m-arb(1)/2)*(1/(24*(m-arb(1)/2)**2)).exp()
    print('Hermite and rounding checks passed',limit)


if __name__=='__main__':
    verify(1000)
