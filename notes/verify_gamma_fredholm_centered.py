"""Exact arithmetic checks of the centered Gamma product and its local window."""
from math import comb, lcm, isqrt
from fractions import Fraction


def unit(a, p):
    while a % p == 0:
        a //= p
    return a


def check(n, primes):
    D = lcm(*range(1, 2*n+1))
    weights = [Fraction((-1)**(j-1)*comb(2*n, n-j), j*comb(2*n, n))
               for j in range(1, n+1)]
    assert lcm(*(w.denominator for w in weights)) == D
    m = [int(D*w) for w in weights]
    if n <= 40:
        for k in range(n+1):
            expect = D if k == 0 else 0
            if k == n:
                from math import factorial
                expect = (-1)**(n-1)*D*factorial(n)**2
            assert sum(2*w*j**(2*k+1) for j, w in enumerate(m, 1)) == expect
    total = hits = 0
    for p in primes:
        if p > 2*n:
            break
        d = unit(D, p)
        q = D//d
        modulus = p*q
        inv = pow(d, -1, modulus)
        # log(unit x) = log(x^(p-1))/(p-1) modulo p*q.
        # Here q <= 2*n < 5^5, so up to four terms suffice for p >= 5.
        assert 2*n < 5**5
        val = extra = 0
        for j, w in enumerate(m, 1):
            if j % q == 0:
                extra += 2*w*j
                continue
            v = pow(unit(j, p)*inv, p-1, modulus)-1
            log = sum((-1)**(i+1)*v**i*pow(i, -1, modulus)
                      for i in range(1, 5))*pow(p-1, -1, modulus)
            val += 2*w*j*(1-log)
        expect = int(2*n < q+q//p)
        assert (val*inv)%modulus == q*expect, (n, p)
        assert (extra*inv)%modulus == q*int(q <= n), (n, p, "scale")
        for factor in (1, 2, p):
            B = D*factor
            C = unit(B, p)
            if C <= n:
                continue
            r = B//C
            u = 1+C*pow(C, -1, r)
            Z, rem = divmod(2*sum(w*((j*u)%B-j) for j, w in enumerate(m, 1)), D)
            a, b = divmod(n, q)
            answer = 1 if r > q else 0 if 2*b < q else C*pow(2*a+1, -1, p)
            assert not rem and (Z-answer)%p == 0, (n, p, "weight", factor)
        total += 1
        hits += expect
    return total, hits


if __name__ == "__main__":
    ns = list(range(1, 151))+[312, 313, 374, 375, 1200, 1201, 1371, 1372]
    primes = [p for p in range(5, 301) if all(p%j for j in range(2, isqrt(p)+1))]
    results = [check(n, primes if n <= 150 else [5, 7]) for n in ns]
    print(len(ns), "orders,", sum(x for x, y in results), "pairs,",
          sum(y for x, y in results), "nonzero residues")
