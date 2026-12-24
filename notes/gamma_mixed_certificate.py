"""Interval certificate for mixed log relations with nonzero Sondow sum."""
from math import gcd, isqrt, lcm, prod
from flint import arb, ctx


def verify(limit=4096):
    ctx.prec = 8*limit + 256
    gamma = arb.const_euler()
    central = den = 1
    primes = []
    endpoint = 0
    for n in range(1, limit + 1):
        central = central * (4*n-2) // n
        if n >= 2 and all(n % j for j in range(2, isqrt(n)+1)):
            primes.append(n)
        while endpoint < 2*n + n//100:
            endpoint += 1
            den = lcm(den, endpoint)
        if n < 100:
            continue
        ps = [p for p in primes if 3*p > endpoint]
        P = prod(ps)
        D, rem = divmod(den, P)
        assert not rem and D % 4 == 0
        offset = (5*(D//4)*central*sum(P//p for p in ps)) % P
        alpha = D*central*gamma - arb(offset)/P
        height = 1 << ((n+1)//2)
        scale = 1 << (n+100)
        whole, a = divmod(int((alpha*scale).mid().floor().unique_fmpz()), scale)
        b = scale
        p0, p, q0, q = 1, 0, 0, 1
        while q <= height and a:
            k, rem = divmod(b, a)
            b, a = a, rem
            p0, p = p, k*p+p0
            q0, q = q, k*q+q0
        assert q > height and gcd(p, q) == 1
        err = abs(q*(alpha-whole)-p)
        bound = (n*central)**2
        assert err*height*bound + 3*q*height*D < bound, n
    print("Certified orders 100 through", limit)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    verify()
