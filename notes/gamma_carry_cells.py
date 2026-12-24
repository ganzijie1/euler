"""Compare carry-prime residues with exact integrated Newton interpolation."""
from math import comb, factorial, isqrt
from flint import fmpq, fmpz_poly, fmpq_poly, nmod_poly
from gamma_tensor_cells import weights


def antiderivative(n):
    # Integrate the interpolating polynomial once, then evaluate all cells.
    den = factorial(2*n)
    f = fmpz_poly([1])
    poly = fmpz_poly([0])
    for k in range(1, n+1):
        f *= fmpz_poly([1-k, 1])
        scale, rem = divmod(den * factorial(n), k * factorial(n+k))
        assert not rem
        poly += f * ((-1)**(k-1) * scale)
    return fmpq_poly(poly).integral()/den


def exact(n, w, primitive=None):
    if primitive is None:
        primitive = antiderivative(n)
    return (sum(fmpq(1, i) for i in range(1, n+1))*sum(w.values())
            + sum(c*(primitive(x-n)-primitive(x-n-1)) for x, c in w.items()))


def predicted(n, w, p):
    a, b = divmod(n, p)
    r = p-b
    m = a+b
    log = nmod_poly([(-1)**i*pow(i+1, -1, p) for i in range(m+1)], p)
    y = nmod_poly([1, 1], p)
    series = sum((c % p)*y**(x-n-1) for x, c in w.items())
    series *= log.inverse_series_trunc(m+1)**(a+1)
    total = sum(comb(b, s-r)*int(series[a+s]) for s in range(r, b+1))
    result = total * pow((2*a+1)*comb(2*a, a), -1, p)
    if a:
        result -= sum(c*pow(x, a, p) for x, c in w.items()) * pow(
            a*comb(2*a, a)*factorial(a), -1, p)
    return result % p


def verify(n, w):
    value = exact(n, w)
    for kind in (0, 1):
        residues = []
        for p in range(3, 2*n+1, 2):
            a, b = divmod(n, p)
            if bool(a) != bool(kind) or 2*b < p or a+b >= p-1 or p <= 2*a+2:
                continue
            if any(p % i == 0 for i in range(2, isqrt(p)+1)):
                continue
            z = value * p**(a+1)
            actual = int(z.p)*pow(int(z.q), -1, p) % p
            assert predicted(n, w, p) == actual, (n, p, actual)
            residues.append((p, actual))
        print(n, kind, len(residues), sum(bool(t) for _, t in residues), residues[:1])


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    verify(128, {137: 2, 201: -1})
    verify(1024, weights(5))
