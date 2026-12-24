"""Exact verification of the shifted trace, recurrence and rational image."""
from fractions import Fraction as F
from math import factorial, comb
from flint import fmpq_mat, fmpq


def sums(n, z):
    h = [F()]
    for i in range(1,n+1):
        h.append(h[-1]+F(1,i))
    w = [F(comb(n,i)*z**i, factorial(i)) for i in range(n+1)]
    return sum(w),sum(t*(2*h[i]-h[n-i]) for i,t in enumerate(w)),sum(t*h[i] for i,t in enumerate(w))


def trace(n,z):
    h = [fmpq(0)]
    for i in range(1,2*n+1):
        h.append(h[-1]+fmpq(1,i))
    g = [factorial(k)*(k+1+z) for k in range(2*n)]
    u = [factorial(k)*((k+1)*h[k+1]+z*h[k]) for k in range(2*n)]
    G = fmpq_mat([g[i:i+n] for i in range(n)])
    A = fmpq_mat([u[i:i+n] for i in range(n)])
    b = G.solve(A)
    t = sum(b[i,i] for i in range(n))
    f,_,s = sums(n,z)
    assert t == n*(h[n]-1)+h[n]-fmpq(s.numerator,s.denominator)/fmpq(f.numerator,f.denominator)


for z in [1,2,3,5,11]:
    v = [sums(j,z) for j in range(42)]
    for j in range(1,41):
        for k in [0,1]:
            assert (j+1)*v[j+1][k]-(2*j+1+z)*v[j][k]+j*v[j-1][k] == k*F((2*z-j-1)*z**j,factorial(j+1))
        if j<=12:
            trace(j,z)
print("60 trace and 400 recurrence identities verified")
