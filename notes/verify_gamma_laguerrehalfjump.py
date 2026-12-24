from fractions import Fraction
from math import factorial, comb
from sympy import primerange

h = [Fraction()]
for i in range(1, 3001):
    h.append(h[-1]+Fraction(1, i))
a = [factorial(i)*comb(2*i, i)**2 for i in range(1501)]
b = [v*(4*h[2*i]-3*h[i]) for i,v in enumerate(a)]
assert all(v.denominator == 1 for v in b)
checks = 0
for p in primerange(3, 500):
    d = (p-1)//2
    for i in range(1501):
        v = b[i].numerator
        expected = b[i].numerator if i <= d else -12*a[i-p] if p <= i <= p+d else 0
        assert (v-expected)%p == 0
        if i>d:
            assert a[i]%p == 0
        checks += 1
print(checks, 'coefficient comparisons')
