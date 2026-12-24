"""Exact dual construction and verification of prime corrections."""
from fractions import Fraction as F
from math import comb, factorial, gcd, lcm, prod, isqrt
from collections import defaultdict


def check(h, L, N, p):
    q = p
    while q < 3*L:
        q += 2*p
    r, s = (q-2*h-1)//2, (q+1)//2
    nodes = [(2*s, 1), (s, -1), (2*r, -1), (r, 1)]
    base = range(L, L+2*h)
    raw = defaultdict(F)
    for t, a in nodes:
        raw[t] += a
    for j in base:
        coeff = []
        for i in range(h):
            val = prod(2*j+k for k in range(2*h-1))
            val *= prod(F(-i-2*v, 2*(j-v)) for v in base if v != j)
            res = val*(-1)**i/(2*factorial(i)*factorial(2*h-2-i))
            coeff.append(-2*res if i == 0 else 2*(res+(0 if i%2 else coeff[i//2])))
        adjust = -sum(a*c/(t+i) for t,a in nodes for i,c in enumerate(coeff))
        raw[2*j] += adjust
        raw[j] -= adjust

    z = [raw[t]/comb(t+h-1,h) for t in range(L,N+1)]
    for _ in range(h):
        for i in range(1,len(z)):
            z[i] += z[i-1]
        assert z.pop() == 0
    den = lcm(*(a.denominator for a in z))
    assert gcd(p,den) == 1
    w = [int(den*a) for a in z]
    assert sum(w) == 0
    H = [F(0)]
    for n in range(1,N):
        H.append(H[-1]+F(1,n))
    A = sum(a*(H[t+h-1]+H[h]) for t,a in enumerate(w,L))
    assert A.denominator % p == 0 and A.denominator % (p*p) != 0
    assert (A*(A.denominator//p)).denominator == p
    assert A == (-1)**h*den*sum(a*H[t-1] for t,a in raw.items())
    logs = defaultdict(int)
    for t in range(L,N+1):
        c = comb(t+h-1,h)*sum((-1)**i*comb(h,i)*w[t-L-i]
                            for i in range(h+1) if 0 <= t-L-i < len(w))
        assert c == raw[t]*den
        d = 2
        while d*d <= t:
            while t%d == 0:
                logs[d] += c
                t //= d
            d += 1
        if t > 1:
            logs[t] += c
    assert not any(logs.values())
    return q > p


if __name__ == '__main__':
    for h in (1,2,3,5,7,10,15):
        L, N = 8*h, 90*h+1
        primes = [p for p in range(10*h+1,N)
                  if all(p%d for d in range(2,isqrt(p)+1))
                  and all(n%p for a,b in [(L,L+3*h),(2*L,2*L+5*h)]
                          for n in range(a,b+1))]
        hits = [check(h,L,N,p) for p in primes]
        print(h, len(hits), sum(hits))
