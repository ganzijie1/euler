"""Test denominators using the universal odd prime divisors of dilation differences."""
from math import comb, isqrt, factorial, gcd, lcm
from sympy import primerange


def check(nmax):
    r = isqrt(nmax-1)+1
    primes = list(map(int,primerange(3,nmax+2)))
    den = 1
    for n in range(1,nmax+1):
        g = 1
        for p in primes:
            if n%(p-1)==0:
                g *= p*gcd(p**n.bit_length(),n)
        f = comb(n+r,r)*(1-factorial(n))-n*(n+1)*factorial(n)
        den = lcm(den,g//gcd(f,g))
    for p in primes:
        if (r+1)*(p-1)<=nmax:
            assert den%p==0
        if (r//p+1)*p*(p-1)<=nmax:
            assert den%(p*p)==0
        if p>r+1:
            assert den%p
        if p<=r and 2*p*(p-1)>nmax and 2*p>r:
            assert den%(p*p)
    return den


if __name__=="__main__":
    cases = list(range(4,201))+[j*j+t for j in (17,23,29,37) for t in (-1,0,1)]
    for n in cases:
        d = check(n)
    print(len(cases), n, d)
def optimal(N,R):
    d = 1
    for p in primerange(3,N+2):
        k = N//(p-1)
        pk = 1
        while k//pk > R//pk:
            d *= p
            pk *= p
    return d


if __name__=="__main__":
    for r in range(2,38):
        assert check(r*r) == optimal(r*r,r)
    print("36 square truncations verified")
