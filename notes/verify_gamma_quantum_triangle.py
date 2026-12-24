from fractions import Fraction as Q
from math import factorial, comb


def residue(x, p):
    return x.numerator * pow(x.denominator, -1, p) % p


def check(p):
    wilson = (factorial(p-1)+1)//p
    h = [Q(0)]
    for n in range(1, p*p):
        h.append(h[-1] + Q(1, n))
    total = 0
    slopes = {}
    for n in range(p*p):
        d, r = divmod(n, p)
        # Direct convolution after extracting pi^(2n)/(p*n!^2).
        base = slope = Q(0)
        for j in range(d+1):
            m = n-p*j
            w = Q(factorial(n), factorial(m)*p**j*factorial(j))**2
            base += 2*w*(p*h[m]-h[j])
            slope += (p-1)*w
        assert residue(base, p) == 0
        assert residue(slope, p) == -comb(2*d, d) % p
        c = comb(2*d, d)
        if d:
            assert residue(base-2*p*wilson*c, p*p) == 0
        else:
            assert base == 2*p*h[r]
        assert residue(slope-(p-1)*c*(1+p*d*(h[r]-wilson)), p*p) == 0
        if 1 <= d <= (p-3)//2:
            slopes[d, r] = -base/slope
        if d+r < (p-1)//2 and d:
            assert residue(base + slope*Q(-2, 3), p)
            total += 1
    if p >= 5:
        D = (p-3)//2
        ref = slopes[D, 0]
        for (d, r), value in slopes.items():
            assert residue(value-ref, p**(2*d+1)) == 0
        j = (p-1).bit_length()-1
        m = (p-1)//2
        target = slopes[D, 2**j]-j*(slopes[D, 2*m]-slopes[D, m])
        assert residue(target-ref, p**(p-2)) == 0
        leading = [-2*(p*h[r]-h[D])/(p-1) for r in range(p)]
        errors = [leading[r]-slopes[D, r] for r in range(p)]
        assert all(0 < 2*y < x for x, y in zip(errors, errors[1:]))
        approx = leading[2**j]-j*(leading[2*m]-leading[m])
        assert 0 < approx-target < Q(100*p**4*p**2, factorial(p)**2)
        assert target.denominator * approx.denominator * (approx-target) >= 1
        print(p, len(slopes), float(target), float(ref))


for prime in (3, 5, 7, 11, 13, 17, 19, 23, 29, 31):
    check(prime)
