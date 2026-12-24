from fractions import Fraction as F
from math import prod, lcm, gcd
from sympy import primerange
from check_gamma_ein_shift_meshlocal import valuation


def check(N):
    primes=list(primerange(N+2))
    g=[-F(1)]
    J=L=1
    cnt=0
    for n in range(1,N+1):
        g.append(-sum(g[n-j]/(j+1) for j in range(1,n+1)))
        L=lcm(L,g[n].denominator)
        assert L==prod(p**(n//(p-1)) for p in primes)
        P=prod(p for p in primes if n%(p-1)==0)
        if n>=4:
            assert P<2**(2*n-3)
        if n>=5:
            assert n*P<2**(2*n-3)
        old=J
        J=lcm(J,(g[n]/n).denominator)
        assert (n*P)%(J//old)==0
        for p in primes:
            if p>n:
                break
            if p*p>n:
                assert valuation(J,p)==n//p+1+int(n//p==p-1),(p,n)
                cnt+=1
    print(N,cnt,J.bit_length(),L.bit_length(),flush=True)


if __name__=='__main__':
    check(384)
