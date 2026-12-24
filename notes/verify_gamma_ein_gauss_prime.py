"""Finite heat-operator lower bounds and direct integer lattice check."""
from fractions import Fraction
from math import factorial, log, comb
from sympy import primerange
from verify_gamma_ein_gauss_cost import least


def valuation(n,p):
    if not n:
        return 10**9
    result = 0
    while n%p==0:
        result += 1
        n //= p
    return result


def fact(n,p):
    result = 0
    while n:
        n //= p
        result += n
    return result


def bound(p,k):
    a = (k-1)//p
    cost = min(max(0,a-i)+fact(i,p)-fact(i//2,p) for i in range(k))
    h = Fraction(0)
    for j in range(a+1):
        n = a+(p-1)*j
        row = Fraction(-2,n)
        if n%2==0:
            v = n//2
            row += (-1)**v*Fraction(factorial(n),v*factorial(v))
        h += (-1)**(a-j)*comb(a,j)*row
    return max(int(p>2),cost-valuation(h.numerator,p)+valuation(h.denominator,p))


if __name__=='__main__':
    for D,k in [(4,15),(5,21),(6,28),(7,36),(8,45)]:
        c = least(D,k,True)
        v = [(p,bound(p,k),valuation(c,p)) for p in primerange(2,k)]
        assert all(a<=b for p,a,b in v)
        print(D,k,v[:4])
    primes = list(primerange(2,1000000))
    partial = sum(log(p)/(p*(p-1)) for p in primes)
    print('partial',partial,'tail at most',2*(1+log(999999))/999999)
