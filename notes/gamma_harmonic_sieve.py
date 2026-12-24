"""Exact finite prime filters for logarithm-cancelled harmonic sums."""
from fractions import Fraction
from math import lcm, prod
from notes.gamma_sondow_cone import prime


def check(factors):
    n = prod(p**e for p,e in factors.items())
    weights = {n: 1}
    for p in factors:
        weights = {m*q: w*c for m,w in weights.items()
                   for q,c in ((1,1),(p,-2*p),(p*p,p*p))}
    coeff = {}
    for m,w in weights.items():
        coeff[m] = coeff.get(m,0)+w
        for p in factors:
            k,e = m,0
            while k%p == 0:
                k //= p
                e += 1
            coeff[m] += w*e
            coeff[p*m] = coeff.get(p*m,0)-w*e
    M = max(coeff)
    d = lcm(*range(1,M+1))
    total = tail = 0
    for i in range(M,0,-1):
        tail += coeff.get(i,0)
        total += tail*(d//i)
    value = Fraction(total,d)
    assert tail == prod((p-1)**2 for p in factors)
    assert all(value.denominator%p for p in factors)
    prev = sorted(coeff)[-2]
    large = [p for p in range(max(prev,M//2)+1,M+1)
             if prime(p) and coeff[M]%p]
    assert all(value.denominator%p==0 for p in large)
    print(n,tail,M,len(large),value.denominator.bit_length())


if __name__ == '__main__':
    for factors in ({2:4},{3:3},{2:2,3:2},{2:1,5:1}):
        check(factors)
