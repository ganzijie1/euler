"""Exact finite tests for continuous cyclotomic weight interpolation."""
from fractions import Fraction as F
from math import gcd, lcm
from sympy import factorint


def psi(a, q):
    return F(2 * (a % q) - q, 2 * q)


def project(q):
    h = {a: psi(a, q) for a in range(q) if gcd(a, q) == 1}
    for p in factorint(q):
        m = q // p
        if m % 2:
            continue
        sums, counts = {}, {}
        for a, value in h.items():
            k = a % m
            sums[k] = sums.get(k, 0) + value
            counts[k] = counts.get(k, 0) + 1
        h = {a: v - sums[a % m] / counts[a % m] for a, v in h.items()}
    norm = sum(v * v for v in h.values()) / len(h)
    assert norm == sum(v * psi(a, q) for a, v in h.items()) / len(h)
    if not norm:
        return None
    return {a: v / norm for a, v in h.items()}


def verify(modulus, nodes):
    units = [a for a in range(modulus) if gcd(a, modulus) == 1]
    kernels = {q: project(q) for q in nodes}
    exceptions = {q for q in nodes if kernels[q] is None}
    assert exceptions == nodes.intersection({12, 30})
    print("zero projections", sorted(exceptions))
    nodes = nodes - exceptions
    kernels = {q: kernels[q] for q in nodes}
    density = dict.fromkeys(units, F(0))
    for t in sorted(nodes):
        def integral(values, q):
            return sum(values[a % q] * psi(a, t) for a in units) / len(units)

        for q, kernel in kernels.items():
            z = integral(kernel, q)
            if t % q:
                assert z == 0
            else:
                assert abs(z) * len(kernels[t]) <= len(kernel) * 2**len(factorint(t // q))
                if t == q:
                    assert z == 1
        delta = -F(1, t) - integral(density, modulus)
        for a in units:
            density[a] += delta * kernels[t][a % t]
    for t in nodes:
        assert sum(density[a]*psi(a, t) for a in units) == -F(len(units), t)
    print(modulus, len(nodes), len(nodes)**2, "pair checks passed")


if __name__ == "__main__":
    for m in (360, 840, 2520):
        verify(m, {q for q in range(4, m+1, 2) if m % q == 0})
    grid = {lcm(*range(1, 2*n+1)) // j for n in range(2, 6) for j in range(1, n+1)}
    verify(2520, grid)
