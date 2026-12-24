from sympy import primerange
from fractions import Fraction as F

def layer(q, bound=5):
    power = q**bound
    block = [sum(pow(q*t+r,-1,power) for r in range(1,q))%power for t in range(q)]
    u = 0
    while u<bound and all(a%q**(u+1)==0 for a in block):
        u += 1
    assert 2 <= u < bound
    prefix = [0]
    for a in block:
        prefix.append((prefix[-1]+a//q**u)%q)
    assert prefix[-1]==0
    j = next(i for i,c in enumerate(prefix) if c)
    for t in [q,q+1,q*q+j,3*q**3+1]:
        a = sum(pow(q*t+r,-1,power) for r in range(1,q))%power
        assert (a-block[t%q])%q**(u+1)==0
    if q<20:
        H = [F(0)]
        for i in range(1,q**4+1):
            H.append(H[-1]+F(1,i))
        def Z(k):
            return 2*H[q*k]-H[q*q*k]-F(2*q-1,q*q)*H[k]
        z = (Z(j)-Z(q*j)-Z(q)+Z(q*q))/q**(u-1)
        assert z.numerator*pow(z.denominator,-1,q)%q==(-prefix[j])%q
    return u-1

from collections import Counter
print(Counter(layer(q) for q in primerange(5,200)))
