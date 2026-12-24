"""Verify two signed Jacobi forms using only exact integers and fractions."""
from fractions import Fraction
from math import comb
from pathlib import Path
import json


def verify(w):
    p = 127
    assert len(w) == p+1 and not any(w[:15]+w[-15:])
    c = [0]*(p+1)
    r = [0]*(p+1)
    for m, z in enumerate(w):
        for j in range(m+1):
            v = z*(-1)**j*comb(m,j)
            c[p-j] += v*comb(p+m-j,m)
            r[p-j] += v
    s = sum(c)
    assert s == sum(w) == r[p] and s%p == 0
    for q in range(2,p+2):
        if any(q%i==0 for i in range(2,q)):
            continue
        power = q
        total = 0
        while power <= p+1:
            total += sum(c[power-1::power])
            power *= q
        assert total == 0
    a = sum(Fraction(sum(c[i:]),i) for i in range(1,p+1))
    assert a.denominator == 1 and (c[p]-p*a)%(p*p)==0 and a%p
    # Expand R in powers of 1-y and substitute (2-z-1/z)/4.
    modes = [sum(r[j]*4**(p-j)*(-1)**k*comb(2*j,j+k)
                 for j in range(k,p+1)) for k in range(p+1)]
    upper = Fraction(abs(modes[0])+2*sum(map(abs,modes[1:])),4**p)
    assert upper*10**16<2
    return s,int(a),upper,modes


if __name__=='__main__':
    assert __debug__
    data=json.loads(Path(__file__).with_name('gamma_jacobi_127.json').read_text())
    (s,a,u,modes),(t,b,v,other)=map(verify,data)
    assert (s*b-t*a)%(127**2)
    print('integer pairs', (s,a), (t,b))
    print('determinant', s*b-t*a)
    print('error bound',float(max(u,v)/128))
    print('denominator exceeds', int(128/max(u,v)))
    def pairing(x,y):
        return 2*sum(i*j for i,j in zip(x,y))-x[0]*y[0]
    g11,g12,g22 = pairing(modes,modes),pairing(modes,other),pairing(other,other)
    determinant = g11*g22-g12**2
    assert determinant>0
    # Vectors outside this box have norm squared at least 128**2.
    # Compare using the trace bound on the largest eigenvalue.
    limit = 128
    minimum = min(g22*x*x-2*g12*x*y+g11*y*y
                  for x in range(-limit,limit+1)
                  for y in range(-limit,limit+1)
                  if x%127 and (x*b-y*a)%127==0)
    assert minimum*(g11+g22)<determinant*(limit+1)**2
    mu = Fraction(16**127*minimum,determinant)
    print('two-row dual minimum lower bound', float(mu))
