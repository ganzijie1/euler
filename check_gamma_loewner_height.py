"""Check harmonic interpolation, resultant and cancellation at integer nodes."""
from math import gcd,lcm,comb
from flint import fmpq
from check_gamma_loewner import H


def differences(y):
    out = []
    while y:
        out.append(y[0])
        y = [b-a for a,b in zip(y,y[1:])]
    return out


def check(r):
    L = lcm(*range(1,2*r+1))
    S = [comb(r,j)*comb(2*r-1-j,r-1) for j in range(r+1)]
    D = [v*(r-j) for j,v in enumerate(S)]
    def value(c,n):
        return sum(v*comb(n,j) for j,v in enumerate(c))
    U,V = [differences([H[i]*value(c,i) for i in range(2*r)]) for c in (S,D)]
    assert all(x==0 for x in U[r+1:]+V[r+1:])
    assert V[r]==1
    for n in [*range(2*r+2),3*r**3,10*r**4+37]:
        s,d = value(S,n),value(D,n)
        assert s*value(V,n)-d*value(U,n)==comb(2*r,r)*comb(n,2*r)
        assert L**6%gcd(s,d)==0
        z = n+1
        u = z-r
        assert z*(z-2*r)*value(D,z)==z*u*d-r**3*s
        assert z*(z-2*r)*value(S,z)==(z*u-r*r)*s-z*d
        assert r**3*L**6%gcd(d,value(D,z))==0


if __name__=='__main__':
    for i in range(1,61):
        check(i)
    print('interpolation and gcd checks passed')
