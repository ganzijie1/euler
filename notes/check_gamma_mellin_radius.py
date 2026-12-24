"""Check small-prime common factors without factoring large integers."""
from math import gcd, prod
from sympy import primerange, divisors, isprime


def check(n, primes):
    g = (1 << n) - 1
    target = prod(d+1 for d in divisors(n) if 10*(d+1)>n and isprime(d+1))
    for q in primes:
        if 10*q>n or g==target:
            break
        g = gcd(g,pow(q,n,g)-1)
    assert g%target==0
    return g==target


if __name__=="__main__":
    primes = list(primerange(3,501))
    exceptions = [n for n in range(20,5001) if not check(n,primes)]
    print(len(exceptions),exceptions[-12:])
