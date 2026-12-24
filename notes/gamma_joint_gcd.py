"""Exact checks for the scale-two joint gcd residue classes."""
from fractions import Fraction
from math import comb, factorial
from sympy import primerange


def sequences(limit):
    u, t, J = [1, 3], [1, -1], [0, 4]
    for n in range(2, limit + 1):
        u.append((2*n+1)*u[-1] - (n-1)**2*u[-2])
        t.append((2*n-3)*t[-1] - (n-1)**2*t[-2])
        d = u[n] - (-1)**n*t[n]
        assert d % n == 0
        J.append((2*n+1)*J[-1] - (n-1)**2*J[-2]
                 + 2*(d//n) - 2*(n-1)*u[n-2])
    return u, J


def digits(seq, p, r, a):
    # Degree bound from the truncated falling products, for p >= 7.
    assert p >= 7 and a >= 1
    modulus = p**a
    row = []
    for d in range(3*a+1):
        n = r + p*d
        row.append(seq[n]*pow(2, -n, modulus) % modulus)
    coeff = []
    while row:
        coeff.append(row[0])
        row = [(b-c) % modulus for c, b in zip(row, row[1:])]
    return coeff


def evaluate(coeff, d, modulus):
    return sum(c*comb(d, i) for i, c in enumerate(coeff)) % modulus


def lift_roots(seq, p, r):
    values = []
    for d in range(6):
        n = r + p*d
        z = seq[n]*pow(2, -n, p*p) % (p*p)
        assert z % p == 0
        values.append(z//p)
    coeff = []
    while values:
        coeff.append(values[0])
        values = [(b-a) % p for a, b in zip(values, values[1:])]
    assert coeff.pop() == 0
    return [d for d in range(p)
            if sum(v*comb(d, i) for i, v in enumerate(coeff)) % p == 0]


if __name__ == "__main__":
    limit = 2000
    u, J = sequences(6*limit)
    P = [Fraction(0), Fraction(1)]
    H = Fraction(1)
    for n in range(2, limit + 1):
        H += Fraction(1, n)
        m = n.bit_length() - 1
        v = n - n.bit_count()
        assert (u[n] & -u[n]) == 1 << v
        assert (J[n] & -J[n]) == 1 << (v + 1 - m)
        b = (2*H - Fraction(J[n], u[n])).denominator
        assert (b & -b) == 1 << max(0, m - 2)
    print("Binary checks:", limit - 1)
    H = Fraction(1)
    for n in range(2, 81):
        H += Fraction(1, n)
        P.append(2*n*P[-1] - (n-1)**2*P[-2] + Fraction(2, n) - 1)
        V = sum((-1)**n*comb(n, j)*(-2)**j*
                (factorial(n)//factorial(j))*P[j] for j in range(n+1))
        assert J[n] == 2*H*u[n] - V
    count = 0
    for p in primerange(3, limit+1):
        for n in range(p, limit+1):
            d, r = divmod(n, p)
            c = pow(2, d, p)
            assert (u[n] - c*u[r]) % p == 0
            assert (J[n] - c*(J[r]-d*(d+1)*u[r])) % p == 0
            count += 1
        for r in range(p):
            if u[r] % p == J[r] % p == 0:
                assert p >= 7
                roots_u = lift_roots(u, p, r)
                roots_J = lift_roots(J, p, r)
                print(p, r, roots_u, roots_J)
                assert not set(roots_u).intersection(roots_J)
    print("Checked pairs:", count)
    checks = 0
    for p, r in ((7, 6), (29, 18), (11, 2), (13, 0)):
        for a in range(1, 11):
            for seq in (u, J):
                coeff = digits(seq, p, r, a)
                for d in range(3*a+1, 401):
                    n = r+p*d
                    actual = seq[n]*pow(2, -n, p**a) % (p**a)
                    assert evaluate(coeff, d, p**a) == actual
                    checks += 1
    print("Higher digit checks:", checks)
