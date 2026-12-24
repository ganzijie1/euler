"""Numerical check of the double exponential-period representation of gamma."""

import mpmath as mp


def verify(precision: int = 40) -> tuple[mp.mpf, mp.mpf, mp.mpf]:
    mp.mp.dps = precision
    first = mp.quad(lambda x: mp.quad(lambda y: mp.exp(-x * y), [0, 1]), [0, 1])
    second = mp.quad(
        lambda x: mp.quad(lambda y: mp.exp(-x * y), [1, mp.inf]), [1, mp.inf]
    )
    value = first - second
    return first, second, value


if __name__ == "__main__":
    first, second, value = verify()
    error = abs(value - mp.euler)
    print(f"first  = {mp.nstr(first, 30)}")
    print(f"second = {mp.nstr(second, 30)}")
    print(f"difference = {mp.nstr(value, 30)}")
    print(f"gamma      = {mp.nstr(mp.euler, 30)}")
    print(f"error      = {mp.nstr(error, 5)}")
    assert error < mp.mpf("1e-30")
