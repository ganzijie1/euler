"""Exact certificates for a rectangular Fourier difference search."""
from math import isqrt, comb, factorial
from flint import fmpq, fmpq_poly
from gamma_pade_trial import comparison
from sympy import primerange


def denominator(k, j, h):
    n = 2**k
    z = -n*n
    a = sum(fmpq(1 if i<=n else -k,i) for i in range(1,2*n+1))-fmpq(k+2,4*n)
    poly = sum(comparison(i+j)*fmpq((-1)**j*comb(h,i)*16**(i+j),
                                  factorial(2*(i+j)+1)) for i in range(h+1))
    c = poly(z)
    quotient, rem = divmod(c-poly,fmpq_poly([-z,1]))
    assert not rem
    b = c*a
    for i,v in enumerate(quotient.coeffs(),1):
        b += v*(k+1-fmpq(k,4**i))*abs(fmpq.bernoulli(2*i))/(2*i)
    return int(b.denom())


def sieve(k, width):
    n = 2**k
    limit = 2*(width+2*n-1)+1
    primes = list(primerange(isqrt(max(limit,2*n))+1,limit+1))
    harmonic = []
    for p in primes:
        if p > 2*n:
            break
        residue = sum((1 if p*i <= n else -k)*pow(i,-1,p)
                      for i in range(1,2*n//p+1))
        if residue%p:
            harmonic.append(p)
    unresolved = []
    for h in range(2*n):
        ell = 2*h+1
        f = [1,4*n]
        for i in range(1,ell+2*width):
            f.append((4*n*f[i]+(i-ell)*f[i-1])//(i+1))
        target = 960*n*n*3**h
        for j in range(width+1):
            t = ell+2*j
            factor = 1
            for p in primes:
                if p > t or factor > target:
                    break
                a,u = divmod(t,p)
                if u < p-a and f[u]%p:
                    factor *= p**(a+1)
            if factor <= target:
                for p in harmonic:
                    if p > t and f[t]%p:
                        factor *= p
                        if factor > target:
                            break
            if factor <= target:
                unresolved.append((j,h))
            target *= 3
    remaining = [(j,h) for j,h in unresolved if denominator(k,j,h)<=960*n*n*3**(j+h)]
    print(n, width, 2*n*(width+1), len(unresolved), remaining[:5], flush=True)
    return remaining


if __name__ == "__main__":
    for k in range(4,8):
        sieve(k,8*2**k)
