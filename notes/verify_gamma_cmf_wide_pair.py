from fractions import Fraction
from math import comb, factorial, gcd, log


def values(n, s):
    weights = [comb(n, j)**2 * comb(s, j) * factorial(j) for j in range(n+1)]
    y = [sum(w*(n-j)**i for j, w in enumerate(weights)) for i in range(3)]
    v = sum(w*(2*H[n-j]+H[s-j]-2*H[j]-2*H[n]-H[s])
            for j, w in enumerate(weights))
    assert v.denominator == 1
    return y, (v/y[0]+2*H[n]+H[s]).denominator


H = [Fraction(0)]
for i in range(1, 501):
    H.append(H[-1]+Fraction(1, i))
count = 0
for n in range(2, 81):
    l = max(3*n+3, round(n*log(n)))
    base, q = values(n, l)
    prev = base
    a, b, c, A = 1, 0, 0, 1
    for m in range(l+1, l+1+min(n, 20)):
        y, r = values(n, m)
        D = m-n
        x, u, v = y
        assert [m*t for t in prev] == [D*x+u, D*u+v, n*n*x-2*n*u+v]
        X, U, V = prev
        assert [m*t for t in y] == [(D+2*n)*X-U+V, n*n*X+D*(U-V),
                                    -D*n*n*X+(2*n*D+n*n)*U+D*D*V]
        a, b, c = D*a+n*n*c, a+D*b-2*n*c, b+c
        A *= m
        assert a > 0 and b > c >= 0
        g = gcd(base[0], x)
        assert (x//g*a-base[0]//g*A)*x + (x//g)*(b*u+c*v) == 0
        assert (q*r*g) % gcd((2*H[n]+H[l]).denominator,
                             (2*H[n]+H[m]).denominator) == 0
        prev = y
        count += 1
print(count, "pairs checked")
