from math import isqrt
from verify_gamma_dickmanrecipbinet import interpolant, value


def reduce_mod(x, p):
    return x.numerator * pow(x.denominator, -1, p) % p


def check(p):
    m = (p-1)//2
    d = next(k for k in range(1, m+1) if pow(4, k, p) == 1)
    u = 4**d-1
    harmonic = 0
    moment = 0
    for i in range(1, p):
        moment += harmonic * pow(i, -2, p)
        harmonic = (harmonic + pow(i, -1, p)) % p
    full = interpolant(m)
    assert reduce_mod(full[-1], p) == -3*moment % p
    assert reduce_mod(u*value(full, 0), p) == 0
    short = interpolant(m-1)
    expected = 3*moment*pow(4, -1, p)*sum(pow(j, -1, p) for j in range(1, m//d))
    assert reduce_mod(u*value(short, 0), p) == expected % p
    return int(expected % p != 0)


if __name__ == "__main__":
    results = [check(p) for p in range(5, 252, 2)
               if all(p % j for j in range(2, isqrt(p)+1))]
    print(len(results), sum(results))
