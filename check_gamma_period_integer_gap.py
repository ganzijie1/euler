"""Exact finite checks for the Mellin pole bounds."""
from fractions import Fraction
from math import comb, factorial


def inverse(n):
    return Fraction(4 * (n + 1) * comb(2 * n + 1, n) ** 2, factorial(n))


def check():
    assert inverse(16) == Fraction(28861829975803, 6522880)
    assert inverse(42) > 1 > inverse(43)
    fib = [0, 1]
    for _ in range(405):
        fib.append(fib[-1] + fib[-2])
    for n in range(201):
        assert inverse(n + 1) / inverse(n) == Fraction(
            4 * (2 * n + 3) ** 2, (n + 2) * (n + 1) ** 2
        )
        assert inverse(n) <= inverse(16)
        assert sum(comb(2*n+2-k,k) for k in range(n+2)) == fib[2*n+3]
        high = Fraction(1)
        for k in range(1, n+1):
            high *= Fraction(n+1+k, n+1-k)
        assert high == comb(2*n+1, n)
        for m in range(n + 1):
            low = Fraction(factorial(n+m+2), factorial(2*m+2)*factorial(n-m))
            assert low == comb(n+m+2,n-m) < fib[2*n+3]
    print("Checked degrees 0 through 200 and all lower endpoints.")


if __name__ == "__main__":
    check()
