"""Rational certificates for upward rounding via Gregory coefficients."""
from flint import fmpq as Q


def bounds(limit, refined=False):
    coeff = []
    lower, mass = Q(0), Q(1)
    # Enclose integral u/(1+u) using log 2 = 2 atanh(1/3).
    terms = limit + 8
    log_lo = sum(Q(2, (2*i+1)*3**(2*i+1)) for i in range(terms))
    v_lo = 1-log_lo-Q(9, 4*(2*terms+1)*3**(2*terms+1))
    v_hi = 1-log_lo
    for n in range(1, limit + 1):
        c = Q(1, n+1) - sum(a/(n-i) for i, a in enumerate(coeff))
        coeff.append(c)
        mass -= c
        lower += c/n
        upper = lower + min(mass/(n+1), c)
        assert c > 0 and mass > 0
        if not refined:
            yield n, lower, upper
            continue
        v_lo = (n+1)*v_lo/n-c
        v_hi = (n+1)*v_hi/n-c
        lo = max(lower, lower + v_lo/(n+1))
        hi = min(upper, lower + v_hi/n)
        assert lower <= lo < hi <= upper
        yield n, lo, hi


if __name__ == "__main__":
    best = Q(1)
    print("n, numerator, lower and upper bounds for numerator - 2*n*gamma")
    for n, lo, hi in bounds(512, refined=True):
        if n % 2:
            continue
        a = (2*n*hi).ceil()
        gap = a-2*n*hi
        assert 0 <= gap < 1
        certified = a-2*n*lo
        if certified < best:
            best = certified
            print(n, a, float(gap), float(certified))
