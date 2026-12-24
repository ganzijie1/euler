"""Divide-and-conquer Farey certificates, verified by integer inequalities."""
from flint import arb, ctx, fmpz


def reduce_pair(l, r, target):
    # Subtract multiples until the smaller residual has at most target bits.
    # The returned matrix maps final residuals back to the input pair.
    a, b, c, d = map(fmpz, (1, 0, 0, 1))
    while min(l, r).bit_length() > target:
        size = max(l, r).bit_length()
        gap = size - target
        if gap > 256 and abs(l.bit_length()-r.bit_length()) < gap//4:
            shift = max(0, target-gap//2)
            u, v, w, z = reduce_pair(l >> shift, r >> shift,
                                      size-shift-gap//2)
            x, y = z*l-v*r, u*r-w*l
            if min(x, y) > 0 and max(x, y) < max(l, r):
                a, b, c, d = a*u+b*w, a*v+b*z, c*u+d*w, c*v+d*z
                l, r = x, y
                continue
        if l >= r:
            q, l = divmod(l, r)
            b, d = b+a*q, d+c*q
        else:
            q, r = divmod(r, l)
            a, c = a+b*q, c+d*q
    return a, b, c, d


def certificate(bits, digits, shift=0):
    with ctx.workprec(bits):
        value = arb.const_euler()
        if shift:
            value *= fmpz(1) << shift
            value -= value.floor()
            assert value > 0 and value < 1
        with ctx.workprec(bits-shift):
            mid, rad, exp = value.mid_rad_10exp()
    assert exp < 0
    scale = fmpz(10)**(-int(exp))
    u, v, w, z = reduce_pair(mid, scale-mid, scale.bit_length()//2+64)
    a, b, c, d = v, z+v, u, u+w
    left, right = mid*b-a*scale, c*scale-mid*d
    assert left > rad*b and right > rad*d
    while True:
        if left > right:
            q = (left-rad*b-1)//(right+rad*d)
            a, b, left = a+q*c, b+q*d, left-q*right
        else:
            q = (right-rad*d-1)//(left+rad*b)
            c, d, right = c+q*a, d+q*b, right-q*left
        if not q:
            break
    assert b > 0 and d > 0 and b*c-a*d == 1
    assert a*scale < (mid-rad)*b and (mid+rad)*d < c*scale
    assert abs((a+c)*scale-mid*(b+d)) <= rad*(b+d)
    assert b+d > fmpz(10)**digits
    return a, b, c, d


if __name__ == "__main__":
    from gamma_farey_ball import bracket
    assert certificate(4096, 600) == bracket(4096)
    a, b, c, d = certificate(3400000, 511751)
    print("Verified denominator > 10^511751; endpoint denominator bits:",
          b.bit_length(), d.bit_length())
