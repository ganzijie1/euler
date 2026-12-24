from math import factorial, prod
from fractions import Fraction as Q


def digits(n, p):
    while n:
        yield n % p
        n //= p


def invsquare(f):
    sq = [sum(f[i]*f[n-i] for i in range(n+1)) for n in range(len(f))]
    b = [Q(1)]
    for n in range(1, len(f)):
        b.append(-sum(sq[j]*b[n-j] for j in range(1, n+1)))
    return b


def modp(r, p):
    return r.numerator * pow(r.denominator, -1, p) % p


checked = 0
for p in (5, 7, 11, 13, 17, 19):
    h = (p-1)//2
    b = invsquare([Q(1, factorial(i)**2) for i in range(p)])
    moments = []
    for a in range(1, h+1):
        f = [Q(1)]
        for n in range(1, 101):
            f.append(f[-1]*Q((p*n-a)*(p*(n-1)+a), n*n))
        v = invsquare(f)
        moments.append(v)
        for n in range(1, 101):
            ds = list(digits(n, p))
            s = sum(ds)
            lhs = modp(v[n] * p**((n-s)//h), p)
            rhs = (-a*a)**s * prod(modp(b[i], p) for i in ds) % p
            assert lhs == rhs, (p, a, n)
            checked += 1
    for n in range(1, 101):
        ds = list(digits(n, p))
        s = sum(ds)
        v = sum(row[n] for row in moments)*p**((n-s)//h)
        if s < h:
            assert modp(v, p) == 0
        if s == h and max(ds) == 1:
            assert modp(v, p) == (2**h*h) % p
print(checked, "inverse-square coefficients and 600 weighted sums verified")
