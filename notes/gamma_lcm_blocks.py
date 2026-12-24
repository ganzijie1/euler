"""Exclude near-integers for lcm(1,...,n)*gamma on whole blocks."""
from math import lcm

from flint import arb, ctx, fmpz
from sympy import primerange
from gamma_farey_fast import reduce_pair


def exclude_small_denominators(scaled, multiple, left):
    # Enclose the fractional part with a dyadic interval wide enough
    # to include every approximation of error at most 2^(-2*left).
    bits = 2 * left - multiple.bit_length()
    scale = fmpz(1) << bits
    frac = scaled - scaled.floor()
    mid = (frac * scale).floor().unique_fmpz()
    assert mid is not None and 2 < mid < scale - 2
    target = left // 16
    u, v, w, z = reduce_pair(mid, scale-mid, bits-target)
    a, b, c, d = v, z+v, u, u+w
    while b+d <= (fmpz(1) << target):
        x, y = (mid-2)*b-a*scale, c*scale-(mid+2)*d
        if x > y+4*d:
            k = (x-1)//(y+4*d)
            a, b = a+k*c, b+k*d
        elif y > x+4*b:
            k = (y-1)//(x+4*b)
            c, d = c+k*a, d+k*b
        else:
            raise ValueError("Small denominator in interval", left)
    assert b > 0 and d > 0 and b*c-a*d == 1
    assert a*scale < (mid-2)*b and (mid+2)*d < c*scale
    assert b+d > (fmpz(1) << target)


def block_lcms(limit):
    events = []
    for prime in primerange(2, limit + 1):
        power = prime
        while power <= limit:
            events.append((power, prime))
            power *= prime
    events.sort()
    index = 0
    multiple = fmpz(1)
    left = 256
    while left <= limit:
        right = min(limit, 5 * left // 4)
        factors = []
        while index < len(events) and events[index][0] <= right:
            factors.append(fmpz(events[index][1]))
            index += 1
        while len(factors) > 1:
            factors = [factors[i] * factors[i+1]
                       for i in range(0, len(factors)-1, 2)] + (
                           factors[-1:] if len(factors) % 2 else [])
        if factors:
            multiple *= factors[0]
        yield left, right, multiple
        left = right + 1


def verify(limit):
    blocks = list(block_lcms(limit))
    with ctx.workprec(2 * limit + 128):
        gamma = arb.const_euler()
        margin = 2 * limit
        for left, right, multiple in blocks:
            if right <= 1024:
                assert multiple == lcm(*range(1, right+1))
            scaled = gamma * multiple
            nearest = (scaled + arb(1)/2).floor()
            assert nearest.is_exact() and abs(scaled-nearest) > arb(1)/1024
            spare = 2 * left - multiple.bit_length() - 10
            assert spare >= 37
            exclude_small_denominators(scaled, multiple, left)
            margin = min(margin, spare)
    print(len(blocks), "blocks through", limit, "minimum spare bits:", margin)


if __name__ == "__main__":
    verify(1_000_000)
