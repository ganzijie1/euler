"""Certify a finite lower bound for rational denominators of Euler's constant."""
from flint import arb, ctx, fmpz


def reduce_to(a, b, target):
    """Return Euclidean row operations, stopping near target bits."""
    u, v, w, z = 1, 0, 0, 1
    while b and b.bit_length() > target:
        gap = a.bit_length() - target
        if gap > 256 and b.bit_length() > target + gap // 2:
            # Guess a unimodular transformation from leading bits.
            shift = max(0, target - 64)
            i, j, k, l = reduce_to(a >> shift, b >> shift,
                                     target + gap // 2 - shift)
            c, d = i*a+j*b, k*a+l*b
            if 0 < d < c < a and d < b:
                a, b = c, d
                u, v, w, z = i*u+j*w, i*v+j*z, k*u+l*w, k*v+l*z
                continue
        q, r = divmod(a, b)
        a, b = b, r
        u, v, w, z = w, z, u-q*w, v-q*z
    return u, v, w, z


def scaled_floor(bits):
    with ctx.workprec(bits):
        value = arb.const_euler()
        mid = (value * (fmpz(1) << (bits-8))).floor().unique_fmpz()
        if mid is None:
            raise ValueError("Ambiguous rounding; change precision")
    return mid, fmpz(1) << (bits-8)


def check_lattice(scale, mid, cap):
    u, v, w, z = reduce_to(scale, mid, scale.bit_length() // 2)
    s = w*scale+z*mid
    assert abs(u*z-v*w) == 1
    # The vector (z,s) and any independent lattice vector have
    # parallelogram area at least scale. Parallel vectors are multiples.
    norm2 = z*z+s*s
    assert cap < norm2 and cap*norm2 < scale*scale


def certify(bits, digits):
    mid, scale = scaled_floor(bits)
    check_lattice(scale, mid, 2*fmpz(10)**(2*digits))
    print("Excluded denominators through 10^", digits, sep="")
    return mid, scale


def harmonic_test(mid, scale, limit, digits):
    from sympy import primerange
    multiple = fmpz(1)
    for prime in primerange(2, limit+1):
        power = prime
        while power*prime <= limit:
            power *= prime
        multiple *= power
    shift = multiple.bit_length()
    size = scale >> shift
    assert size > 0 and size << shift == scale
    # The discarded bits and the initial floor each cost less than one.
    center = (mid*multiple >> shift) % size
    bound = fmpz(10)**digits
    check_lattice(size, center, 10*bound**2)
    assert size < bound * fmpz(10)**80000
    print("LCM digits:", len(str(multiple)))
    print("Distance exceeds 10^-80000 through multiplier 10^", digits, sep="")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    harmonic_test(*certify(3400000, 500000), 2000000, 75000)
