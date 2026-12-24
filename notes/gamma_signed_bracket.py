"""Rational certificates for two opposite interpolation errors."""
from collections import defaultdict
from math import factorial, lcm
from gamma_carry_cells import antiderivative, exact


def bracket(n):
    a = (3*n//2).bit_length()-6
    b = (3*n//2) >> a
    primitive = antiderivative(n)
    facts = [factorial(i) for i in range(n+1)]
    bounds = []
    for parity in (0, 1):
        w = defaultdict(int, {b << a: 1})
        for i in range(32,64):
            s = 3*n//(2*i)
            if i == 32:
                s = (81*n+1649)//1650
                s += (33*s-n-parity) % 2
                pivot = 33*s
            c = a+5+int(i<b)
            w[i*s] += c
            w[(i+1)*s] -= c
        assert sum(w.values()) == 1 and min(w)>n and max(w)<=2*n
        # Paired factors lie between i(i+1) and (i+1/2)^2.
        j = pivot-n
        lower = -w[pivot]*facts[j-1]*facts[n-j]*min(j,n-j+1)
        upper = sum(abs(c)*facts[x-n-1]*facts[2*n-x]*max(x-n,2*n-x+1)
                    for x,c in w.items() if x != pivot)
        assert lower > 4*upper, (n, parity)
        bounds.append(exact(n,w,primitive))
    assert bounds[0] < bounds[1]
    return bounds


def minimum_denominator(lo, hi):
    # Adjacent fractions a/b and c/d strictly enclose the interval.
    L, U, H, V = map(int, (lo.p, lo.q, hi.p, hi.q))
    a, b = L//U, 1
    c, d = a+1, 1
    if a*U == L or c*V <= H:
        return 1
    while True:
        x, y = a+c, b+d
        if x*U < L*y:
            k = (L*b-a*U-1)//(c*U-L*d)
            a, b = a+k*c, b+k*d
        elif x*V > H*y:
            k = (c*V-H*d-1)//(H*b-a*V)
            c, d = c+k*a, d+k*b
        else:
            assert b*c-a*d == 1 and a*U < L*b and c*V > H*d
            return y


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Assertions required")
    brackets = []
    for n in (1024,1025):
        lo,hi = bracket(n)
        brackets.append((lo,hi))
        d = lcm(*range(1,2*n+1))
        x,y = d*lo,d*hi
        assert x.q > 1 and x.p//x.q == y.p//y.q
        print(n, "width below 2^-", int((y-x).q//(y-x).p).bit_length()-1)
    lo, hi = max(x for x,y in brackets), min(y for x,y in brackets)
    assert lo < hi
    for m in (1,512,1024,1536,2048,2050):
        d = lcm(*range(1,m+1))
        q = minimum_denominator(d*lo,d*hi)
        print(m, q.bit_length(), str(q)[:12], len(str(q)))
