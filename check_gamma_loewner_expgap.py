"""Check the exact scaling of the integer transfer by independent binomial sums."""
from math import comb, factorial, gcd, lcm


def values(r, l):
    terms = [(-1)**k * comb(r+l-1, k) * comb(r, k)
             for k in range(r+1)]
    return (sum(terms[k]*comb(r-1, k-1) for k in range(1, r+1)),
            sum(terms[k]*comb(r-1, k) for k in range(r)))


count = 0
for r in range(2, 201, 2):
    center = values(r, 0)[0]
    u, v, product = 2, 1, 1
    bound = lcm(*range(1, 2*r+1))**7
    for j in range(31):
        a, b = values(r, j)
        assert (center*u, center*v) == (2*product*a, 2*product*b)
        assert gcd(u, v)*bound % factorial(j)**2 == 0
        u, v = ((r+j)*((2*r+j)*u-r*v),
                r*r*u+(r*r+3*j*r+j*j)*v)
        product *= (r+j)**2
        count += 1
print(count, "exact transfer checks passed")
