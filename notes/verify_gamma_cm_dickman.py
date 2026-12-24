from fractions import Fraction as Q
from math import comb, lcm, prod

N = 360
primes = [p for p in range(3,N+1,2) if all(p%k for k in range(2,p))]
m = [Q(1)]
den = 1
count = 0
for n in range(1,N+1):
    m.append(sum(comb(n,j)*m[j] for j in range(n))/n)
    a = m[n]*comb(n+2,2)
    assert a.numerator%2 and a.denominator%2
    for p in primes:
        if p>n:
            break
        z = m[n]*p**(n//p)-m[n%p]
        assert z.denominator%p and not z.numerator%p
        count += 1
    den = lcm(den,m[n].denominator)
    assert den == (1 << ((n//2+1).bit_length()-1))*prod(p**(n//p) for p in primes)
print(N,len(str(den)),count)
