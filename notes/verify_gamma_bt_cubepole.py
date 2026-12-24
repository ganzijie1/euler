from fractions import Fraction as F
from math import comb, factorial, log
from sympy import primerange
import mpmath as mp


def residue(q, p):
    return q.numerator * pow(q.denominator, -1, p) % p


def integral_bound(n, d):
    t = mp.mpf(2*n)/d
    return 2**(n+1)*mp.gamma(t)*mp.zeta(t)/mp.factorial(n)**2/(2*mp.pi)**t


def check(limit=24):
    mp.mp.dps = 120
    target = {i**d for i in range(1, limit+1) for d in (2, 3)}
    h = {}
    s = F(0)
    for j in range(1, limit**3+1):
        s += F(1, j)
        if j in target:
            h[j] = s-F(1, 2*j)
    tested = lost = 0
    for n in range(3, limit+1):
        weights = [2*(-1)**(n-j)*j**(2*n)*comb(2*n, n-j)
                   for j in range(1, n+1)]
        scale = factorial(2*n)
        assert sum(weights) == scale
        a = sum(w*(3*h[j*j]-2*h[j**3])
                for j,w in enumerate(weights, 1))/scale
        err = abs(mp.mpf(a.numerator)/a.denominator-mp.euler)
        assert err <= 3*integral_bound(n,2)+2*integral_bound(n,3)
        for p in primerange(n*n+1, n**3):
            s = 0
            for j,w in enumerate(weights, 1):
                s += w*sum(pow(m,-1,p) for m in range(1,j**3//p+1))
            assert (scale*residue(p*a,p)+2*s) % p == 0
            assert (a.denominator % p == 0) == (s % p != 0)
            tested += 1
            lost += int(s % p == 0)
        if n%4 == 0:
            print(n, float(mp.log(err)), log(a.denominator)/n**3)
    print('prime pairs, cancellations:', tested, lost)


if __name__ == '__main__':
    check()
