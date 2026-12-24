"""Finite two-sided certificate, using python-flint's Arb enclosure."""
from flint import arb, ctx, fmpz


def bracket(bits, multiplier=1):
    with ctx.workprec(bits):
        mid, rad, exp = arb.const_euler().mid_rad_10exp()
    assert exp < 0
    scale = fmpz(10) ** (-int(exp))
    mid = (mid * multiplier) % scale
    rad *= multiplier
    assert 0 < rad < mid < scale - rad
    # Keep signed residuals for the midpoint; extend only while
    # the entire ball stays strictly between the two fractions.
    a, b, c, d = map(fmpz, (0, 1, 1, 1))
    left, right = mid, scale - mid
    while True:
        if left > right:
            k = (left - rad*b - 1) // (right + rad*d)
            if not k:
                break
            a, b, left = a+k*c, b+k*d, left-k*right
        else:
            k = (right - rad*d - 1) // (left + rad*b)
            if not k:
                break
            c, d, right = c+k*a, d+k*b, right-k*left
    assert b*c-a*d == 1
    assert a*scale < (mid-rad)*b and (mid+rad)*d < c*scale
    assert abs((a+c)*scale-mid*(b+d)) <= rad*(b+d)
    n = 1000*(b+d)
    assert ((mid-rad)*b-a*scale)*n*n > b*scale
    assert (c*scale-(mid+rad)*d)*n*n > d*scale
    return a, b, c, d


if __name__ == "__main__":
    a, b, c, d = bracket(700000)
    bound = fmpz(10)**105359
    assert min(b, d) > bound
    assert b+d > 10*bound
    print("Decimal digits of b, d, b+d:", *(len(str(x)) for x in (b, d, b+d)))
    print("Both positive linear forms are below 10^-105359.")

    from sympy import primerange
    limit = 250000
    multiple = fmpz(1)
    for prime in primerange(2, limit + 1):
        power = prime
        while power * prime <= limit:
            power *= prime
        multiple *= power
    _, b, _, d = bracket(700000, multiple)
    assert b+d > fmpz(10)**50000
    print("Digits of lcm and minimum scaled denominator:", len(str(multiple)), len(str(b+d)))
