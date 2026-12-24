"""Finite exclusion for shifted Sondow kernels, using Arb and integers."""
from math import gcd, lcm, comb
from fractions import Fraction
from flint import arb, ctx


def certify(limit=4096):
    ctx.prec = 8 * limit + 256
    gamma = arb.const_euler()
    central = den = 1
    harmonic = Fraction()
    lcms = [1]
    endpoint = 0
    failures = []
    for n in range(1, limit + 1):
        central = central * (4*n - 2) // n
        harmonic += Fraction(1, n)
        while endpoint < 2*n + n//2:
            endpoint += 1
            den = lcm(den, endpoint)
            lcms.append(den)
        if n < 100:
            continue
        height = 1 << (n//6)
        scale = 1 << (n//2 + 100)
        divisor = den
        if n <= 300:
            mass = 0
            for t in range(n//2):
                mass += comb(n, t)**2
                if lcms[t] * height * mass >= harmonic.denominator:
                    break
                j = endpoint - t
                if all(j % i for i in range(2, int(j**0.5)+1)):
                    divisor //= j
        alpha = gamma * (divisor * central)
        # Search using a dyadic midpoint; prove the bound on the full ball.
        a = int((alpha * scale).mid().floor().unique_fmpz())
        whole, a = divmod(a, scale)
        b = scale
        p0, p, q0, q = 1, 0, 0, 1
        while q <= height and a:
            k, rem = divmod(b, a)
            b, a = a, rem
            p0, p = p, k*p + p0
            q0, q = q, k*q + q0
        assert gcd(p, q) == 1
        err = abs(q * (alpha - whole) - p)
        cost = q * height * divisor
        bound = (n * central)**2
        if q <= height or not (err * height * bound + cost < bound):
            failures.append(n)
    print("Checked", 100, "through", limit, "uncertified:", failures[:25],
          "count:", len(failures))
    return failures


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    assert not certify()
