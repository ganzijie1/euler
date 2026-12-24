"""Exclude simultaneous large-prime congruences by Farey separation."""
from math import isqrt, prod

from gamma_farey_fast import certificate


def smooth_bound_bits(limit):
    # Each small prime contributes at most twice its exponent in the lcm.
    root = isqrt(limit)
    sieve = bytearray([1]) * (root + 1)
    powers = []
    for p in range(2, root + 1):
        if not sieve[p]:
            continue
        for i in range(p*p, root + 1, p):
            sieve[i] = 0
        power = p
        while power*p <= limit:
            power *= p
        powers.append(power)
    while len(powers) > 1:
        powers = [prod(powers[i:i+2]) for i in range(0, len(powers), 2)]
    return (powers[0]**2).bit_length()


def run():
    cached = {}
    for k in range(10, 36):
        start = 1 << k
        bits = min(2*start, 4500000)
        if bits not in cached:
            _, b, _, d = certificate(bits, 1)
            cached[bits] = min(b, d).bit_length(), max(b, d).bit_length()
        low, high = cached[bits]
        size = smooth_bound_bits(4*start)
        # Each failed prime can add at most two powers of a prime below 4N.
        budget = min(low - 1, 2*start - high - k - 4) - size
        failures = 1 + budget // (2*(k+2))
        print(k, size, low, high, failures, flush=True)
        assert failures >= 25
        enlarged = size + (failures-1)*2*(k+2)
        assert enlarged < low
        assert enlarged + high + k + 3 < 2*start


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    run()
