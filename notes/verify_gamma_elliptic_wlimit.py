"""Full Wronskians modulo the precision of the successive-layer statement."""
from math import comb
from flint import fmpz_poly as P

x = P([0,1])


def check(p,r):
    m = p**(2*r+2)
    def scaled(l):
        h = (p**l-1)//2
        f = P([comb(2*j,j)**2*pow(16,-j,m)%m for j in range(h+1)])
        g = f(P([1,-1]))
        return (-1)**h*P([0,1,-1])*(f*g.derivative()-g*f.derivative())
    diff = scaled(r+1)-p*scaled(r)(x**p)
    assert all(int(v)%m==0 for v in diff.coeffs())
    return any(int(v)%p for v in (diff//m).coeffs())


if __name__ == "__main__":
    cases = [(p,r) for p in (3,5,7,11,13,17,19,23,29,31,37,41,43) for r in range(1,7) if p**(r+1)<=2500]
    for p,r in cases:
        check(p,r)
    print(len(cases),"successive-layer checks passed")
