"""Integer checks for the inverse-square weighted CRT construction."""
from math import gcd, isqrt, log, ceil
from flint import fmpz, fmpq
from sympy import primerange


def verify(M):
    R = isqrt(M)//16
    q = 1 << ((M//(R+1)).bit_length()-1)
    primes = list(primerange(M+1))
    powers = {}
    L = fmpz(1)
    for p in primes:
        y = p
        while y <= M:
            powers[y] = p
            y *= p
        L *= y//p
    d = lambda n: 4*n*(n+1)*(2*n+1)
    D = fmpz(1)
    order = {}

    def add(n):
        nonlocal D
        assert R <= n <= M
        m = d(n)//gcd(int(D % d(n)), d(n))
        if m > 1:
            assert n not in order
            order[n] = m
            D *= m
        return m

    for i in range(q.bit_length()):
        for n in range(R<<i, (R+1)<<i):
            m = add(n)
            assert n == R or m <= 4*n+2
    stats = [0]*4
    for y in sorted(powers):
        if y <= q or D % (4*y) == 0:
            continue
        p = powers[y]
        if p == 2:
            assert add(y//2) <= y+1
            assert add(y-1) <= 4*y-2
            stats[0] += 1
        else:
            X = 1 << (y.bit_length()-1)
            B = min(log(M), M/(4*X))
            n = (y-1)//2
            if p == y and B >= 10:
                a = ceil(B) | 1
                for u in (a, a+2):
                    t = (u*y-1)//2
                    if D % (4*t*(t+1)*u) == 0:
                        n = t
                        stats[1] += 1
                        break
            if n == (y-1)//2:
                stats[2 if p == y else 3] += 1
            assert add(n) <= y
        assert D % (4*y) == 0
    assert D % (4*L) == 0
    z = fmpz(0)
    large = [p for p in primes if 4*p > 3*M]
    for p in large:
        z += ((p-1)//2*pow(4,-1,p) % p)*(D//p)
    T = 1 << (M.bit_length()-1)
    z -= ((2*T*z+D)//(2*D))*(D//T)
    assert abs(2*T*z) <= D
    target = fmpq(z,D)
    coeff = {}
    for n, m in reversed(order.items()):
        if n == R:
            assert D == d(n)
            coeff[n] = int(z)
            break
        h = D//d(n)
        c = (int(z % m)*pow(int(h % m),-1,m)+m//2)%m-m//2
        assert (z-c*h) % m == 0
        coeff[n] = c
        z = (z-c*h)//m
        D //= m
    assert sum(fmpq(c,d(n)) for n,c in coeff.items()) == target
    cost = sum(fmpq(abs(c),n*n) for n,c in coeff.items())
    for p in large:
        assert sum(abs(coeff.get(n,0)) for n in (p-1,p,(p-1)//2)) >= (p-1)/8
    assert cost >= fmpq(sum(p-1 for p in large),8*M*M)
    print(M, R, q, stats, len(order), float(cost), flush=True)


if __name__ == '__main__':
    for M in (4096,16384,65536,131072):
        verify(M)
