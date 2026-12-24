"""Exact Wronskian, Rodrigues, and modular checks."""
from flint import fmpq_poly, fmpz_poly, fmpq
from math import comb, factorial


def verify(n,d):
    z=fmpz_poly([0,1])
    h=[fmpq(0)]
    for i in range(1,n+d+1):
        h.append(h[-1]+fmpq(1,i))
    w=[comb(n,i)**2*(factorial(d+n)//factorial(d+i)) for i in range(n+1)]
    u=fmpq_poly(w)
    v=fmpq_poly([w[i]*(2*h[n-i]-2*h[i]-h[d+i]) for i in range(n+1)])
    wr=u*u+fmpq_poly(z)*(u*v.derivative()-u.derivative()*v)
    r=fmpz_poly([1])
    for i in range(1,n+1):
        for _ in range(2):
            r=z*r.derivative()+(d+i-z)*r
    assert wr==fmpq_poly(r)
    assert (r(1)==0)==(n==1 and d==1)
    return r


if __name__=='__main__':
    for d in [0,1,2,7,33]:
        pol=[verify(n,d) for n in range(61)]
        for p in [2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59]:
            for n in range(61-p):
                assert all(x%p==0 for x in (pol[n+p]-pol[n].left_shift(2*p)).coeffs())
    print("305 exact checks passed")
