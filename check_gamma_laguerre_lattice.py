"""Independent integer arithmetic checks for prescribed harmonic projections."""
from fractions import Fraction
from math import comb, lcm
from random import Random


def correction(eta, start, end):
    d = {m: 6*comb(m, 6) for m in range(start, end+1)}
    D = {start: d[start]}
    for m in range(start+1, end+1):
        D[m] = lcm(D[m-1], d[m])
    assert D[end] % eta.denominator == 0
    coeff = [0]*(end+1)
    for m in range(end, start-1, -1):
        num = eta*D[m]
        assert num.denominator == 1
        if m == start:
            c = int(num)
        else:
            q = D[m]//D[m-1]
            assert m % q == 0
            c = (int(num)*pow(D[m]//d[m], -1, q)) % q
            if 2*c > q:
                c -= q
        for i in range(7):
            coeff[m-6+i] -= c*(-1)**i*comb(6, i)
        eta -= Fraction(c, d[m])
    assert eta == 0
    return coeff


rng = Random(14)
for end in range(30, 231):
    start = rng.randint(7, end//2)
    denominator = lcm(*range(1, end+1))
    target = Fraction(rng.randrange(-denominator, denominator), denominator)
    coeff = correction(target, start, end)
    H = Fraction()
    check = Fraction()
    for j in range(1, end+1):
        H += Fraction(1, j)
        check += coeff[j]*H
    assert sum(coeff) == 0 and check == target
print("201 exact harmonic corrections passed")
