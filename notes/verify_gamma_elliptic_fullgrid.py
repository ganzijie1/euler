"""Exact tests of multiplicative moments, interpolation, and harmonic shifts."""
from fractions import Fraction as Q
from math import comb, factorial, prod, lcm, gcd
from sympy import primerange, gcdex, factorint


def bezout(a):
    z = [1]
    g = a[0]
    for b in a[1:]:
        u, v, g = map(int, gcdex(g, b))
        z = [x*u for x in z] + [v]
    assert sum(x*y for x, y in zip(z, a)) == g == gcd(*a)
    return g, z


def test(m, B):
    n = 16*m + 8
    assert n < (2*m+2)**2 and B*(m+1) <= n
    primes = list(primerange(2*m+3, n))
    P = prod(primes)
    D = 2*lcm(*range(1, n+1))//P
    J = lcm(*(comb(2*m+2, i) for i in range(2*m+3)))
    h = [Q(0)]
    for i in range(1, n+1):
        h.append(h[-1] + Q(1, i))
    h = [h[i]-Q(1, 2*i) if i else Q(0) for i in range(n+1)]
    I = range(1, m+2)
    qs = range(2, B+1)
    pol = {}
    for k in I:
        a = [Q(1)]
        for i in I:
            if i == k:
                continue
            b = [Q(0)]*(len(a)+1)
            for r, x in enumerate(a):
                b[r] -= x*Q(k*k, i*i-k*k)
                b[r+1] += x*Q(k*k*i*i, i*i-k*k)
            a = b
        pol[k] = a

    def pi(k, t):
        return sum(a/Q(t**(2*r)) for r, a in enumerate(pol[k]))

    g = [1]
    rhs = {q: [Q(0)] for q in qs}
    for r in range(1, m+1):
        d, z = bezout([q**(2*r)-1 for q in qs])
        g.append(d)
        for q, v in zip(qs, z):
            rhs[q].append(Q(-v*q**(2*r), d))
    F = factorial(2*m+2)*lcm(*g)*D
    c = [0]*(n+1)
    c[1] = F
    for q in qs:
        for k in I:
            w = F*sum(x*y for x, y in zip(pol[k], rhs[q]))
            assert w.denominator == 1
            c[k] += int(w)
            c[k*q] -= int(w)
            for i in range(1, m+1):
                assert (J*(q*i)**(2*m)*pi(k, q*i)).denominator == 1

    def value(v):
        return sum(x*y for x, y in zip(v, h))

    target = Q(F*P//3 + 1, P)
    for p in reversed(primes):
        t = (p+1)//2
        u = [0]*(n+1)
        scale = D*J*t**(2*m)
        u[t] += scale
        u[2*t] -= scale
        for k in I:
            a = scale*pi(k, t)
            assert a.denominator == 1
            u[k] -= int(a)
            u[2*k] += int(a)
        assert ((value(u)*p+scale)/p).denominator % p
        y = (target-value(c))*p
        b = y.numerator*pow(-scale*y.denominator, -1, p) % p
        c = [x+b*z for x, z in zip(c, u)]
    want = target-value(c)
    assert want.denominator == 1
    K = 2*m+1
    M = 2*K+1
    rem = abs(int(want))
    coeff = [0]*K
    for l in range(K-1, 0, -1):
        a, rem = divmod(rem, l**(2*m))
        for i in range(1, l+1):
            coeff[i] += a*comb(K+l-i-1, l-i)*(1 if want>0 else -1)
    for k in range(1, M+1):
        z = sum(coeff[l]*comb(l+M,l+k)*comb(l+k-1,k-1)*comb(2*K,2*l)
                for l in range(1, K))
        z *= (-1)**k*(2*K+1)*comb(2*k+2*K, 2*K+1)
        for j in range(K+1):
            a = z*(-1)**j*comb(K,j)*(k+j)**(2*m)
            c[k+j] += a
            c[2*(k+j)] -= a
    assert sum(c) == F and value(c) == target
    factors = {}
    for i in range(1, n+1):
        for p, e in factorint(i).items():
            factors[p] = factors.get(p, 0)+e*c[i]
    assert not any(factors.values())
    for j in range(1, m+1):
        assert sum(Q(c[i], i**(2*j)) for i in range(1, n+1)) == 0
    return len(primes)


if __name__ == "__main__":
    counts = [test(m,B) for m in range(4, 16) for B in (3, 5, 8)]
    print(len(counts), "complete constructions,", sum(counts), "prime adjustments")
