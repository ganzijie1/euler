from fractions import Fraction
from math import factorial, gcd
from mpmath import mp
from sympy import primerange

Q, P = [1, 2], [0, 1]
W, U = [1, 1], [1, 1]
p = [Fraction(1), Fraction(5, 4)]
for k in range(2, 401):
    for t in (Q, P, p):
        t.append(2*k*t[-1]-(k-1)**2*t[-2])
    p[k] += Fraction(1, (k+1)**2)
    for v, t in ((W, Q), (U, P)):
        v.append(k*k*v[-1]-(k-1)**2*t[k-2])
        assert v[k] == (k*(k-1))**2*(p[k-2]*t[k-1]-p[k-1]*t[k-2])
    for m in range(2, k+1):
        assert (W[k]-W[k % m]) % m == 0
        assert (U[k]-P[m]*W[k % m]) % m == 0
    assert gcd(W[k], k*(k-1)) == 1

for k in (2, 6, 20, 50, 100, 200):
    n = k-2
    d = factorial(k)**2
    mp.dps = len(str(d)) + 80
    def compact(j):
        return mp.hyper([1,2], [j+3,j+3], -1)/((j+1)*(j+2))**2
    for v, t, limit in ((W, Q, 1/mp.e), (U, P, mp.euler+mp.e1(1))):
        error = (compact(n)*t[n+1]-compact(n+1)*t[n])/factorial(n)**2
        assert abs(v[k]-d*(limit+error)) < mp.mpf('1e-65')
def val(t, prime):
    assert t
    e = 0
    while t % prime == 0:
        t //= prime
        e += 1
    return e


count = 0
for k in range(2, 401):
    d = factorial(k)**2
    for j in (k-2, k-1):
        assert Q[j]*U[k]-P[j]*W[k] == d*p[j]
    g = gcd(W[k], U[k], d)
    for prime in primerange(2, k+1):
        if k*(k-1) % prime == 0:
            assert g % prime
            continue
        a = 1
        while prime**(a+1) <= k:
            a += 1
        b = k//prime**a
        h = sum(pow(i, -1, prime) for i in range(1, b+1)) % prime
        j = next(i for i in (k-2, k-1) if Q[i] % prime)
        t = p[j]*prime**a
        assert (t.numerator-2*h*Q[j]*t.denominator) % prime == 0
        e = val(d, prime)
        assert val(g, prime) == min(val(W[k], prime), e, e-a+val(t.numerator, prime))
        count += 1
print('399 paired minors, 79800 modulus tests, 12 analytic comparisons and', count, 'valuations passed')
