"""Prime-power residue test using only integer arithmetic."""
from math import gcd


def check_large_primes(h):
    """Verify the predicted leading residue of W with all small factors removed locally."""
    from math import factorial, isqrt
    x = 1 << h
    a, b = ein(x)
    c, d = ein(2*x)
    num, den = (h+1)*a*d - h*c*b, b*d
    g = gcd(num, den)
    num, den = num//g, den//g
    count = 0
    for p in range(isqrt(16*x)+1, 16*x+1):
        if any(p % i == 0 for i in range(2, isqrt(p)+1)):
            continue
        q = 16*x//p
        unit, rem = divmod(den, p**(q+1))
        assert not rem and unit % p
        assert (num*q*factorial(q) - unit*h*pow(2*x, q, p)) % p == 0
        count += 1
    return count


def ein(x):
    # Common denominator j! lcm(1,...,j) after step j.
    a, f, l, power = 0, 1, 1, 1
    for j in range(1, 8*x+1):
        r = j // gcd(l, j)
        l *= r
        power *= -x
        a = a*j*r - power*(l//j)
        f *= j
    return a, f*l


def smooth_test(bound):
    from fractions import Fraction
    from math import prod
    from flint import arb, ctx
    primes = []
    for p in range(2, bound+1):
        if all(p % q for q in primes):
            primes.append(p)
    x = 4*prod(primes)
    w = (len(primes)+3)*Fraction(*ein(x))
    for p in primes:
        w -= (3 if p == 2 else 1)*Fraction(*ein(p*x))
    assert gcd(w.denominator, x) == 1
    assert w.numerator % x == 0
    ctx.prec = 2*x+128
    delta = arb(w.numerator)/w.denominator - arb.const_euler()
    assert 0 < delta < (len(primes)+3)*arb(-x).exp()/x
    return x, w.denominator.bit_length()


def jumps(limit):
    l, last, x = 1, 1, 0
    for n in range(2, limit+1):
        p = n // gcd(l, n)
        if p == 1:
            continue
        l *= p
        if x < 4*n:
            h = (4*n-1).bit_length()
            x = 1 << h
            a, b = ein(x)
            c, d = ein(2*x)
            num, den = (h+1)*a*d - h*c*b, b*d
        m = (2*l*num + den)//(2*den)
        yield n, p, m % p, m-p*last, l, m
        last = m


if __name__ == "__main__":
    from flint import arb, ctx
    print("Smooth scales:", [smooth_test(b) for b in (2, 3, 5)])
    ctx.prec = 4096
    gamma = arb.const_euler()
    print("Local checks:", sum(check_large_primes(h) for h in range(3, 10)))
    rows = list(jumps(1000))
    for n, p, residue, carry, l, m in rows:
        assert abs(l*gamma-m) < arb(1)/2
        assert (residue == 0) == (carry == 0)
    print(len(rows), sum(row[2] != 0 for row in rows))
    print([row[:4] for row in rows[-5:]])
