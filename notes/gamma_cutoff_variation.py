"""Check the depth-three congruence against reduced rational numbers."""
from collections import Counter
from math import factorial
from flint import fmpq
from sympy import primerange
from gamma_mixed_moments import check_depth


def series(m, q):
    t = [0, q] + [sum(fmpq(1, j**k) for j in range(1, m+1)) for k in range(2, 41)]
    f = [fmpq(1)]
    for k in range(1, 41):
        f.append(sum(t[i]*f[k-i] for i in range(1, k+1))/k)
    return f


def mod(x, p):
    return int(x.numer()) * pow(int(x.denom()), -1, p) % p


def run():
    w = check_depth(symmetric=True)
    q = fmpq(3, 5)
    pairs = {}
    for h in (1, 2):
        f = series(h, 0)
        def pair(a, b):
            return sum(v*(f[32-i-a]*f[32+i-b]+f[32-i-b]*f[32+i-a])
                       for i, v in enumerate(w))
        pairs[h] = pair(0, 3), pair(1, 2)
        assert any(pairs[h])
    lower = {k: sum(fmpq((-1)**(j-1), factorial(j)*j**k) for j in range(1, 41))
             for k in range(24, 41)}
    counts = Counter()
    extra = []
    for m in range(257, 322):
        v = series(m, q)
        for k in lower:
            v[k] -= lower[k]
        y = sum(a*v[32-i]*v[32+i] for i, a in enumerate(w))
        for p in primerange(m//3+1, m+1):
            h, r = divmod(m, p)
            s2, s3 = [sum(pow(j, -k, p) for j in range(1, r+1)) % p for k in (2, 3)]
            a, b = pairs[h]
            pred = a*(q**3+3*q*s2+2*s3)/6 + b*q*(q**2+s2)/2
            assert mod(y*p**61, p) == mod(pred, p), (m, p)
            exponent = 0
            den = int(y.denom())
            while den % p == 0:
                exponent += 1
                den //= p
            assert (exponent == 61) == bool(mod(pred, p))
            counts[h, exponent] += 1
            if exponent < 61:
                extra.append((m, p, exponent))
    print(counts, extra)


if __name__ == '__main__':
    run()
