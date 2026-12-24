"""Certify Sondow recurrence switches using a beta integral bound."""
from math import lcm
from flint import arb, ctx, fmpz


def verify(limit=10000):
    ctx.prec = 6*limit + 256
    gamma = arb.const_euler()
    den = 1
    central = fmpz(1)
    previous = None
    zeros = []
    previous_scale = None
    previous_zero = False
    prior_pair_gcd = None
    count = 0
    for n in range(1, limit+2):
        old = den
        den = lcm(den, 2*n-1, 2*n)
        central = central*(4*n-2)//n
        if n < 30:
            continue
        # E_n <= d_(2n)/(n*C_n)^2; round the entire interval.
        error = arb(den)/(n*central)**2
        value = gamma*(den*central)
        result = (value + arb(0, error) + arb(1)/2).floor().unique_fmpz()
        assert result is not None, n
        if previous is not None:
            discrepancy = n*result - (4*n-2)*(den//old)*previous
            scale = central*den
            pair_gcd = previous_scale.gcd(scale)
            assert (result % (scale//pair_gcd) == 0) == (discrepancy == 0)
            if prior_pair_gcd is not None:
                triple_gcd = prior_pair_gcd.gcd(scale)
                assert (result % (scale//triple_gcd) == 0) == (
                    previous_zero and not discrepancy)
            prior_pair_gcd = pair_gcd
            previous_zero = not discrepancy
            if not discrepancy:
                zeros.append(n-1)
                print("index, reduced numerator:", n-1, scale//pair_gcd)
            count += 1
        previous = result
        previous_scale = central*den
    print(count, "pairs; zero discrepancies:", zeros)
    assert count == limit - 29
    if limit == 10000:
        assert zeros == [2279, 2843, 3872, 5790]


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    verify()
