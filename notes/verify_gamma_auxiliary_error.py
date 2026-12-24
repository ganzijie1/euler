from flint import fmpz_poly, acb, arb, ctx
from math import factorial, comb
from sys import argv

def inspect(n):
    D = factorial(2*n)//factorial(n)
    with ctx.workprec(2*D.bit_length()+4*n+96):
        P = fmpz_poly([comb(n,k)*factorial(2*n-k)//factorial(n) for k in range(n+1)])
        logprod = acb(0)
        roots = P.complex_roots()
        assert sum(m for z,m in roots)==n
        for z,m in roots:
            a = -1/z
            logprod += m*((2+a).lgamma()-(2-a).lgamma())
        assert logprod.imag.contains(0)
        y = D**2*logprod.real
        delta = (-1)**n*(y-D**2*(1-arb.const_euler()))
        assert 0 < delta < arb(n+1)/(n*(2*n+1)*4**n)
        k = (y+arb(1)/2).floor().unique_fmpz()
        assert k is not None
        return abs(y-k)*(4*n+2)**2

vals = [inspect(n) for n in range(1,1+int(argv[1]))]
print('count',len(vals),'above half',sum(v>arb(1)/2 for v in vals))
print('minimum',min(vals).str(12))

