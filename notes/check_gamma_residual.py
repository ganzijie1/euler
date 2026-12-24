"""Bound the residual denominator after clearing a large harmonic grid."""
from math import prod

from flint import fmpz
from sympy import primerange

from gamma_lattice_bound import check_lattice, scaled_floor


def certify():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    limit = 2_000_000
    powers = []
    for p in primerange(2, limit+1):
        q = p
        while q*p <= limit:
            q *= p
        powers.append(fmpz(q))
    while len(powers) > 1:
        powers = [prod(powers[i:i+2]) for i in range(0, len(powers), 2)]
    multiple = powers[0]
    print("LCM bits:", multiple.bit_length(), flush=True)
    mid, scale = scaled_floor(9_600_000)
    check_block(mid, scale, multiple)
    bound = fmpz(10)**1_000_000
    for factor in (fmpz(1), multiple):
        shift = factor.bit_length()
        size = scale >> shift
        center = (mid*factor >> shift) % size
        assert size << shift == scale
        check_lattice(size, center, 5*bound**2)
        print("Factor bits:", shift, "grid bits:", size.bit_length(), flush=True)


def check_block(mid, scale, multiple):
    # A shorter grid balances the multiplier and the distance threshold.
    low = 1_960_000
    size = fmpz(1) << 200100
    bound = fmpz(1) << 100000
    assert multiple*size < scale
    center = (mid*multiple*size // scale) % size
    check_lattice(size, center, 10*bound**2)
    factors = [fmpz(p) for p in primerange(2, low+1)]
    while len(factors) > 1:
        factors = [prod(factors[i:i+2]) for i in range(0, len(factors), 2)]
    loss = multiple // factors[0]
    assert multiple == loss*factors[0]
    assert loss * 2**100102 < 2**(low//12)
    assert multiple * bound * 2**100102 * 21 < fmpz(3)**(low-6)
    assert multiple * bound * 2**100102 * 4 < fmpz(12)**(low//2)
    print("Block loss bits:", loss.bit_length(),
          "prime count:", len(list(primerange(low, 2_000_001))), flush=True)


if __name__ == "__main__":
    certify()
