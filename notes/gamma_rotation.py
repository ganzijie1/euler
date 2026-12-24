"""Certify individual shifted rotations, not their limiting behavior."""
from math import gcd, lcm, isqrt, prod
from flint import arb, ctx


def scan(limit):
    ctx.prec = 7 * limit + 512
    gamma = arb.const_euler()
    central = den = 1
    end = 0
    primes = []
    record = 1
    for n in range(1, limit + 1):
        central = central * (4*n - 2) // n
        while end < 2*n + n//100:
            end += 1
            den = lcm(den, end)
            if end >= 2 and all(end % p for p in primes if p <= isqrt(end)):
                primes.append(end)
        if n < 100:
            continue
        ps = [p for p in primes if end-n//8 <= p < 2*n]
        P = prod(ps)
        if P == 1:
            continue
        Q, rem = divmod(den * central, P*P)
        assert not rem and gcd(Q, P) == 1
        offset = (Q * sum(P//p for p in ps)) % P
        phase = Q * gamma + arb(offset) / P
        scale = 1 << (2*P.bit_length() + 100)
        a = int((phase * scale).mid().floor().unique_fmpz())
        whole, a = divmod(a, scale)
        b = scale
        h0, h, q0, q = 1, 0, 0, 1
        while a:
            k, rest = divmod(b, a)
            if k*q + q0 >= P:
                break
            b, a = a, rest
            h0, h = h, k*h + h0
            q0, q = q, k*q + q0
        error = P * abs(q*(phase-whole)-h)
        while error * (2*record) < 1 and P//gcd(P,q) > 2*record:
            record *= 2
            print(n, record, P.bit_length(), q.bit_length())
    assert record > 1 and primes[:3] == [2, 3, 5]


if __name__ == "__main__":
    scan(4096)
