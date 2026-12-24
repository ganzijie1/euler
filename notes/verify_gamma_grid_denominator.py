from math import gcd
from fractions import Fraction as Q
from sympy import primerange

checks = 0
for p,r in [(5,5),(7,4),(11,4),(13,4),(17,3),(19,3),(23,3)]:
    N = p**r
    m = (p-1)//2
    def rep(x):
        return min(x%p,(-x)%p)
    def C(d,a):
        return Q(d*d,a*(d-a))
    base = sum(C(p,a) for a in range(1,p))/(2*(p-1))
    B = Q(p,(p-1)*(r-1))
    L = p**(r-1)
    Z = [0]+[base+B/2*(C(p,a)-sum(C(N,a+j*p) for j in range(L))/L)
             for a in range(1,m+1)]
    primes = list(primerange(N//(m+1)+1,N))
    for ns in [[0,1]+[0]*(m-1), [0,1,2]+[0]*(m-2), list(range(m+1)),
               [0,primes[-1]]+[1]*(m-1)]:
        H = sum(ns)
        hz = sum(n*z for n,z in zip(ns,Z))
        assert hz == H*base-B*p/2*sum(Q(ns[rep(k)],k) for k in range(p+1,N) if k%p)
        for ell in primes:
            J = N//ell
            w = sum(Q(ns[rep(j*ell)],j) for j in range(1,J+1))
            assert gcd(ell,w.denominator)==1
            assert (hz.denominator%ell==0) == (w.numerator%ell!=0)
            checks += 1
print(checks,'large prime denominator checks')
