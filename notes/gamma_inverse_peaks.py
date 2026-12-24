"""Exact prime exponents at predicted adjacent Chebyshev peaks."""
from math import isqrt


def exponent(n, p, d):
    coeff = (-1)**n
    top = 0
    value = -4*d*n*n
    for i in range(n+1):
        top = max(top, abs(coeff))
        a = d*i
        while a >= p:
            a //= p
            value -= coeff*a
        num = -coeff*4*(n-i)*(n+i)
        den = (2*i+2)*(2*i+1)
        coeff, rem = divmod(num, den)
        assert not rem
    return value, top


if __name__ == '__main__':
    for p, d, power in [(3,2,6),(3,2,7),(5,2,5),(3,10,7),(7,2,4)]:
        m = p**power
        first = (isqrt(8*m*m)+1)//2
        for n in [first, first+1]:
            value, peak = exponent(n, p, d)
            assert (-1)**(n-m+1)*value > 0
            print(p*d,p,n,value.bit_length(),round(value/peak,6))
