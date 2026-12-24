from fractions import Fraction as F
from sympy import primerange

q = [1, 2]
a = [F(1), F(5,4)]
for n in range(2, 2402):
    q.append(2*n*q[-1]-(n-1)**2*q[-2])
    a.append(2*n*a[-1]-(n-1)**2*a[-2]+F(1, (n+1)**2))
count = 0
for p in primerange(3, 49):
    for m in range(1, 8):
        t = p**m
        if t*p >= len(q):
            break
        b = (a[t]/q[t]-p*a[t*p]/q[t*p])/(1-p)
        residual = (b-1)*p/t
        assert residual.numerator*pow(residual.denominator, -1, p) % p == (3 if m == 1 else 2) % p
        count += 1
print(count, 'ray comparisons')
