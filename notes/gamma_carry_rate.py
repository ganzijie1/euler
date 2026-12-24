"""Check the terminal carry criterion against exact binomial gcds."""
from math import comb, factorial, gcd, isqrt, log, pi, prod
from sympy import primerange


def check(a, k, h):
    n = a+k
    g = gcd(*(comb(2*n+1,n-i)*comb(i+a,2*a)*(2*i+1)*(i*(i+1))**h
              for i in range(a,n+1)))
    count = 0
    for p in primerange(isqrt(2*n+1)+1,2*n+2):
        r,s,t = (2*n+1)%p, (-2*a-1)%p, k%p
        if min(r,t,(2*a+1)%p)<=3 or s<=3:
            continue
        assert (g%p==0)==(r+s<t)
        assert g%(p*p)!=0
        count += 1
    return count


def band_rate(k):
    return sum(log(p) for p in primerange(2,2*k+1)
               if 2*p<=4*(k%p)<3*p)/k


def polynomial_check(a,k,d,repeated=False):
    assert 2*d<=k
    n = a+k
    roots = [j*(j+1) for j in range(a,a+d)]
    if repeated:
        roots = [roots[0]]*d
    values = [prod(x-i*(i+1) for x in roots) for i in range(a,n+1)]
    assert factorial(2*d)%gcd(*values)==0
    factors = [(2*i+1)*comb(2*n+1,n-i)*comb(i+a,2*a) for i in range(a,n+1)]
    extra = gcd(*(v*f for v,f in zip(values,factors)))//gcd(*factors)
    count = 0
    for p in primerange(isqrt(2*n+1)+1,2*n+2):
        r,s,t = (2*n+1)%p,(-2*a-1)%p,k%p
        if min(r,s,t)>=2*d+2:
            assert extra%p
            count += 1
    return count


if __name__ == "__main__":
    print(sum(polynomial_check(a,k,d,r) for r in (False,True) for k in (50,100,200,400)
              for a in (1,k//2,k,2*k) for d in (1,3,7,13)))
    print(sum(check(a,k,5) for k in range(10,101) for a in (1,k//2,k,2*k,4*k)))
    for k in (1000,10000,100000):
        print(k,band_rate(k))
    print("limit",pi/2-log(2))
