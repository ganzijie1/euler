"""Rational tests of the two recovery formulas in the sparse-column arguments."""
from fractions import Fraction as Q
from math import comb,prod
from flint import fmpq_mat,fmpq


def loewner(mass):
    r = len(mass)
    u = [sum(fmpq(v,n+i) for n,v in mass.items()) for i in range(2*r)]
    L = fmpq_mat([[(u[i]-u[j])/(j-i) for j in range(r,2*r)] for i in range(r)])
    assert L.rank()==r
    z = L.solve(fmpq_mat([[v] for v in u[:r]]))
    assert sum(u[r+i]*z[i,0] for i in range(r))==sum(mass.values())


def moments(n,mass):
    r = len(mass)
    R = [sum(Q(v*comb(j,s-1),comb(n,s-1)) for s,v in mass.items() if s<=j+1)
         for j in range(n+1)]
    w = [(-1)**k*sum(R[j]*comb(n-j,k) for j in range(n-k+1)) for k in range(n+1)]
    B = max(abs(w[k])/comb(n,k) for k in range(n+1))
    total = 0
    for i in range(r):
        m = sum(w[j]*comb(i,j)/((n+i+1)*comb(n+i,j)) for j in range(i+1))
        assert m==sum(Q(v,s+i) for s,v in mass.items())
        assert abs(m)*(n+1)<=B*2**i
        total += m*prod(i+s for s in mass)/prod(i-t for t in range(r) if t!=i)
    assert total==sum(mass.values())


if __name__=="__main__":
    for r in range(1,13):
        for t in range(1,9):
            data = {i*4+t:(-1)**i*(i+t) for i in range(r)}
            loewner(data)
            moments(60,data)
    print("96 moment recoveries and 96 rational matrix recoveries")
