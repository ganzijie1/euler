"""Local checks of Sondow discrepancies without evaluating Euler's constant."""
from math import lcm
from flint import arb, ctx, fmpz


def log_product(n, d):
    left, right = fmpz(0), sum(d // i for i in range(1, n+1))
    choose = fmpz(1)
    weight = fmpz(0)
    value = arb(0)
    for k in range(n):
        weight += 2 * choose**2 * (right-left)
        value += weight * arb(n+k+1).log()
        choose = choose * (n-k) // (k+1)
        left += d // (k+1)
        right -= d // (n-k)
    return value


def nearest(x):
    result = (x + arb(1)/2).floor().unique_fmpz()
    assert result is not None
    return result


def verify(n):
    ctx.prec = 5*n + 256
    d = fmpz(lcm(*range(1, 2*n+1)))
    x = log_product(n, d)
    for j in range(n, n+3):
        new = fmpz(lcm(int(d), 2*j+1, 2*j+2))
        y = log_product(j+1, new)
        a = (4*j+2)*(new//d)
        b = j+1
        residual = a*(x-nearest(x)) - b*(y-nearest(y))
        K = -nearest(residual)
        assert new*(4*j+2)*2 < 16**(j-1)
        print(j, K, flush=True)
        assert (K == 0) == (j == n+1)
        d, x = new, y


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    for index in [2279, 2843, 3872, 5790]:
        verify(index-1)
