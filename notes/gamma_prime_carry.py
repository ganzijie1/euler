"""Exact prime-power carry test using binary splitting."""
from math import lcm, factorial
from flint import fmpz, fmpq


def ein(x, length):
    def block(lo, hi):
        # Return the product of ratios and sum of prefix products
        # (including the empty prefix), with a common denominator.
        if hi == lo + 1:
            q = fmpz((lo+1)**2)
            return fmpz(-x*lo), q, q
        mid = (lo + hi)//2
        a, b, c = block(lo, mid)
        d, e, f = block(mid, hi)
        return a*d, b*e, c*e+a*f
    _, den, num = block(1, length+1)
    return fmpq(x*num, den)


def check(stop):
    previous = 0
    modulus = x = 1
    j = hits = 0
    misses = []
    for n in range(2, stop+1):
        old = modulus
        modulus = lcm(old, n)
        p = modulus//old
        if p == 1:
            continue
        if x < 4*n:
            while x < 4*n:
                x *= 4
                j += 1
            value = (j+1)*ein(x, 64*x)-j*ein(4*x, 64*x)
        num, den = value.p*modulus, value.q
        current = num//den
        carry = current-p*previous
        hit = num % (p*den) >= den
        assert -1 <= carry < p and hit == (carry != 0)
        if hit:
            hits += 1
        else:
            misses.append(n)
        previous = current
    return hits, misses


def rounded_bit(num, den):
    return int((2*num+den) % (4*den) >= 2*den)


def check_binary(stop):
    from flint import arb, ctx
    x, j, previous = 1, 0, 0
    counts = [0]*4
    with ctx.workprec(stop + 128):
        gamma = arb.const_euler()
        for n in range(1, stop+1):
            if x < 4*n:
                while x < 4*n:
                    x *= 4
                    j += 1
                value = (j+1)*ein(x, 64*x)-j*ein(4*x, 64*x)
            num, den = value.p << n, value.q
            symbol = int((num % (4*den))//den)
            current = num//den
            carry = current-2*previous
            assert carry in (-1, 0, 1)
            assert (symbol-2*previous) % 4 == carry % 4
            assert current == (gamma*(1 << n)).floor().unique_fmpz()
            rounded = (gamma*(1 << n) + arb(1)/2).floor().unique_fmpz()
            assert rounded is not None and rounded_bit(num, den) == rounded % 2
            counts[symbol] += 1
            previous = current
    return counts


def period_bound(length, witness=False):
    from flint import arb, ctx
    with ctx.workprec(length+128):
        scaled = arb.const_euler() * (1 << (length+1))
        prefix = scaled.floor().unique_fmpz()
        assert prefix is not None and not scaled.contains(prefix)
    digits = format(int(prefix), '0%db' % (length+1))
    bits = ''.join('1' if a != b else '0' for a, b in zip(digits, digits[1:]))
    # A period p after m symbols repeats the last length-m-p bits.
    left, right = 0, length
    while right-left > 1:
        size = (left+right)//2
        if bits[-size:] in bits[:-1]:
            left = size
        else:
            right = size
    assert bits[-right:] not in bits[:-1]
    if witness:
        start = bits[:-1].rfind(bits[length-left:])
        assert start >= 0
        period = length-left-start
        sign = (-1)**bits[start:start+period].count('1')
        den = ((1 << period)-sign) << start
        # Find the rational with this denominator in the certified cylinder.
        num = ((int(prefix)*den-1) >> (length+1)) + 1
        assert (num << (length+1)) // den == prefix
        assert (num << (length+1)) % den != 0
        print("Matching prefix: preperiod, period, sign:", start, period, sign)
    return length-left, left


def check_exception():
    # Two consecutive exceptional positions in the lacunary model.
    start = 16
    value = fmpq(9, 16) - sum(fmpq(1, 1 << (start*16**i))
                              for i in range(1, 4))
    last = None
    negative = []
    pulses = []
    exact_pulses = []
    for n in range(start, 4*start*16+1):
        x = 1
        while x < 4*n:
            x *= 4
        upper = value + fmpq(1, 1 << (3*x//2))
        current = (upper.p << n)//upper.q
        if rounded_bit(upper.p << n, upper.q):
            pulses.append(n)
        if rounded_bit(value.p << n, value.q):
            exact_pulses.append(n)
        if last is not None:
            carry = current-2*last
            assert current % 2 == 1 and carry in (-1, 1)
            if carry == -1:
                negative.append(n)
        last = current
    assert negative == [start+1, 16*start+1]
    # At 255 the upper approximation crosses the half-integer.
    assert exact_pulses == [16*start-1, 16*start]
    assert pulses == [16*start]
    return negative


if __name__ == "__main__":
    for den in range(1, 33):
        for num in range(-4*den, 4*den+1):
            assert rounded_bit(num, den) == ((2*num+den)//(2*den)) % 2
    for m in range(1, 32):
        assert ein(16, m) == sum(fmpq(-(-16)**k, k*factorial(k))
                                 for k in range(1, m+1))
    print("Hits and misses:", check(256))
    print("Binary prefix residues mod 4:", check_binary(256))
    print("Synthetic negative carries:", check_exception())
    print("Minimum preperiod plus period; longest repeated suffix:", period_bound(700000, True))
