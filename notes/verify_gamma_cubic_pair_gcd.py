from math import factorial, gcd, log, lcm, comb
from functools import cache


@cache
def data(x):
    n = 4*x
    D = lcm(*range(1, n+1))
    f = g = h = 0
    t = factorial(n)**3
    for j in range(n+1):
        if j:
            t, rem = divmod(t*x**3, j**3)
            assert not rem
            h += D//j
        f += t
        g += h*t
    return f, D*f//gcd(g, D*f)


for r in range(1, 10):
    d = 2*r
    c = comb(d+2, 2)
    s = sum(comb(d-i+2, 2) for i in range(r+1))
    k = s-c
    assert s*s-c*c == 2*k*s-k*k
    for a, b in [(1, 2), (2, 3), (3, 5)]:
        height = sum((d-i+1)*(d-j+1)*(a*min(i, r)+b*min(j, r))
                     for i in range(d+1) for j in range(d+1))
        assert height == (a+b)*k*c

for a, b in [(1, 2), (2, 3), (3, 5)]:
    for x in [4, 8, 16, 32, 64, 128]:
        f, q = data(a*x)
        g, t = data(b*x)
        print(a, b, x, round(log(gcd(f, g))/(12*x*log(x)), 5),
              gcd(q, t).bit_length())

D = 1
for j in range(1, 11):
    f, q = data(2**j)
    print(j, q.bit_length(), gcd(q, D).bit_length())
    D = lcm(D, q)
