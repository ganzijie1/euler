from math import gcd, lcm
from fractions import Fraction as F
from sympy import primerange


def run(limit):
    powers = {}
    for p in primerange(limit+1):
        q = p
        while q<=limit:
            powers[q] = p
            q *= p
    harmonic = F(0)
    tests = 0
    for n in range(1,limit+1):
        harmonic += F(1,n)
        d = harmonic.denominator
        prod = 1
        m = lcm(*range(n+1,n+(n+1)//2))
        for q,p in powers.items():
            if 2*q>n+(n+1)//2 and q<=n:
                prod *= p
        for h in range((n+1)//2,n+1):
            m = lcm(m,n+h)
            if h>(n+1)//2 and (n+h)%2==0:
                prod //= powers.get((n+h)//2,1)
            assert prod == d//gcd(d,m)
            tests += 1
    print(tests)


if __name__=='__main__':
    run(512)
