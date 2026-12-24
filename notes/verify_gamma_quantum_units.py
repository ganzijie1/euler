"""Certified exclusion of short signed unit fraction expansions of Euler's constant."""
from flint import arb, ctx, fmpz, fmpz_mat
from sys import argv


def separation(bits):
    # Certify |gamma-p/q| >= 2^(-d) for 1 <= q <= 2^bits.
    for slack in range(6, 58, 4):
        d = 2*bits+slack
        ctx.prec = d+64
        scale = fmpz(1) << d
        ball = arb.const_euler()*scale
        a = ball.floor().unique_fmpz()
        if a is None:
            continue
        basis = fmpz_mat([[a, 1], [scale, 0]]).lll()
        assert abs(basis.det()) == scale
        x, y = basis[0, 0], basis[0, 1]
        assert (x-y*a) % scale == 0
        assert (basis[1, 0]-basis[1, 1]*a) % scale == 0
        norm = x*x+y*y
        threshold = fmpz(5) << (2*bits)
        if norm > threshold and scale*scale > threshold*norm:
            return d
    raise ArithmeticError('Increase slack')


def exclude(length):
    bits = 0
    for i in range(length+1):
        d = separation(bits)
        print(i, bits, d, flush=True)
        if i < length:
            bits += d + (length-i-1).bit_length()
    return d


if __name__ == '__main__':
    exclude(int(argv[1]) if len(argv)>1 else 8)
