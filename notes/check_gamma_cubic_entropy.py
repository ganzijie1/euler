"""Exact checks of the dyadic seed, local projections and full CRT."""
from fractions import Fraction as F
from math import lcm
from sympy import primerange
from check_gamma_cubic_interpolate import e,split


def check(k,s,a):
    u=2**k
    R=4*u
    j=-round(F(s*(16+12*k),9))
    b=[s*(k+1)+j-k**3,-s*k-2*j+6*k**3,j-9*k**3,4*k**3]
    assert sum(b)==s and sum((k+i)*x for i,x in enumerate(b))==0
    assert abs(sum(F(x,4**i) for i,x in enumerate(b)))<=F(9,32)
    L=J=1
    while L<R:
        J+=1
        L=lcm(L,J)
    powers=[1]
    for p in primerange(2,J+1):
        d=p
        while p*d<=J:
            d*=p
        powers.append(d)
    H=F(0)
    r=F(-a)
    for i in range(1,2*R+1):
        H+=F(1,i)
        if i in (u,2*u,4*u,8*u):
            r+=b[i.bit_length()-1-k]*(H-F(1,2*i))
    def digits(c):
        result=dict(split(((d,d) for d in powers),F(c,L)))
        assert sum(F(x,d) for d,x in result.items())==F(c,L)
        return result
    local=F(0)
    primes=list(primerange(R,2*R))
    for p in primes:
        c=(-2*k**3*L+p//2)%p-p//2
        local+=sum(F(x,d*e(p)) for d,x in digits(c).items())
    assert all((r-local).denominator%p for p in primes)
    total=F(0)
    for n,c in split(((n,e(n)) for n in range(R,10*R+1)),L*r):
        assert n==R or abs(2*c)<=n+1
        total+=sum(F(x,d*e(n)) for d,x in digits(c).items())
    assert total==r
    return len(primes)


if __name__=='__main__':
    print(sum(check(k,s,a) for k in range(3,10) for s,a in [(1,0),(71,41),(-12,-7)]),
          'local checks and 21 complete decompositions passed')
