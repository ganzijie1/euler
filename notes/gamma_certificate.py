"""Certify a finite denominator exclusion and LCM carries using integers."""
from math import gcd


def enclosure():
    # Ein(x) = exp(-x) sum H_k x^k/k!. Use the positive sums.
    x = 16384
    limit = 4 * x
    scale = 1 << 24000
    h = 0
    lo = hi = scale
    den_lo = den_hi = scale
    num_lo = num_hi = 0
    for k in range(1, limit + 1):
        lo = lo * x // k
        hi = (hi * x + k - 1) // k
        h += scale // k
        den_lo += lo
        den_hi += hi
        num_lo += lo * h
        num_hi += hi * (h + k)
    # First omitted weight < 1/scale; H_k <= k.
    lower = num_lo // (den_hi + 2)
    upper = (num_hi + 2 * (limit + 2) * scale) // den_lo + 1

    # log 2 = 2 atanh(1/3); truncate after 8000 terms.
    power = scale // 3
    log_lo = 0
    for k in range(8000):
        log_lo += 2 * (power // (2 * k + 1))
        power //= 9
    lower -= 14 * (log_lo + 16001) + (1 << 1200)
    upper -= 14 * log_lo
    assert 0 < lower < upper < scale
    return lower, upper, scale


def bracket(lo, hi, scale):
    a, b, c, d = 0, 1, 1, 1
    while True:
        left = lo * b - a * scale
        right = c * scale - hi * d
        u = (left - 1) // (c * scale - lo * d)
        v = (right - 1) // (hi * b - a * scale)
        if u:
            a, b = a + u * c, b + u * d
        elif v:
            c, d = c + v * a, d + v * b
        else:
            break
    assert b * c - a * d == 1
    assert a * scale < lo * b and hi * d < c * scale
    return b + d


def carries(lo, hi, scale, stop):
    modulus = 1
    previous = (lo + scale // 2) // scale
    assert previous == (hi + scale // 2) // scale
    count = steps = last = 0
    for n in range(2, stop + 1):
        ratio = n // gcd(n, modulus)
        if ratio == 1:
            continue
        modulus *= ratio
        current = (modulus * lo + scale // 2) // scale
        assert current == (modulus * hi + scale // 2) // scale
        steps += 1
        if current != ratio * previous:
            count += 1
            last = n
        previous = current
    return steps, count, last


if __name__ == "__main__":
    interval = enclosure()
    minimum = bracket(*interval)
    print("Denominator strictly above 10^", len(str(minimum - 1)) - 1)
    print("Steps, nonzero carries, last index:", carries(*interval, 15000))
