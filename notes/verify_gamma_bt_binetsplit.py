"""Exact checks of the output lattice, congruence and integer rounding."""
from math import prod, gcd, lcm, factorial
from fractions import Fraction as F
from sympy import primerange


def check(k, d, n):
    a0, D = (n+127)//128, 8*d
    roots = {F(r, 2*j) for j in range(1, k+1) for r in range(1, 2*j)}
    x = F(1, 2*k)
    roots.remove(x)
    assert len(roots)+2*d < D
    R = (-x*(1-x))**d*prod(t.numerator-t.denominator*x for t in roots)
    c = R*(-2*k)**D*factorial(D)
    row = [c/prod(2*k*(a+j)+1 for j in range(D+1))
           for a in range(a0, n//2-D)]
    v = lcm(*(z.denominator for z in row))
    u = gcd(*(int(z*v) for z in row))
    large = list(primerange(4*k*k+1, n//16+1))
    M = prod(large[::2])
    b = F(1, lcm(*range(1, n//16+1)))
    V = lcm(v, b.denominator)
    U, S = u*(V//v), V
    for p in primerange(2, 4*k*k+1):
        while S % p == 0:
            S //= p
    assert S % M == 0 and gcd(U, S) == 1
    mod = S//M
    t = (-int(V*b)*pow(U, -1, mod)) % mod
    if 2*t > mod:
        t -= mod
    y = F(t*u, v)
    assert abs(y) <= F(U, 2*M)
    assert (V//S*M) % (b+y).denominator == 0
    C = (int(V*b)+t*U)//mod
    j = next(i for i in range(2*4**len(large[::2])) if gcd(C+i*U, M) == 1)
    t += j*mod
    y = F(t*u, v)
    assert gcd((b+y).denominator, S) == M
    # Descend through prefix gcds to obtain a small integer preimage.
    vals = [int(z*v)//u for z in row]
    prefix = [abs(vals[0])]
    for val in vals[1:]:
        prefix.append(gcd(prefix[-1], val))
    rem = t
    for i in range(len(vals)-1, 0, -1):
        step = prefix[i-1]//prefix[i]
        r = (rem//prefix[i]*pow(vals[i]//prefix[i], -1, step)) % step
        if 2*r > step:
            r -= step
        assert abs(r) <= 2*k*n
        rem -= r*vals[i]
    assert rem % vals[0] == 0
    assert abs(rem//vals[0]-y/row[0]) <= 2*k*n*len(row)


if __name__ == "__main__":
    for k in range(1, 5):
        for d in (4, 6, 8):
            check(k, d, 2048)
    print("12 lattice and rounding tests passed")
