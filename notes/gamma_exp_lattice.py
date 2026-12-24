"""Finite separation of integer polynomials at (e, exp(-gamma))."""
from flint import arb, ctx, fmpz_mat


def certify(degree, height, bits):
    if not __debug__:
        raise RuntimeError("Assertions are required")
    scale = 1 << bits
    with ctx.workprec(bits + 128):
        gamma = arb.const_euler()
        values = [(arb(i) - j*gamma).exp()
                  for i in range(degree + 1) for j in range(degree + 1 - i)]
        rounded = []
        for value in values:
            x = scale * value
            z = x.mid().floor().unique_fmpz()
            assert z is not None and abs(x-z) < 2
            rounded.append(z)
    n = len(rounded)
    basis = fmpz_mat([[int(i == j) for j in range(n)] + [rounded[i]]
                      for i in range(n)])
    reduced, transform = basis.lll(transform=True)
    assert abs(transform.det()) == 1 and transform*basis == reduced
    gram = reduced * reduced.transpose()
    # The diagonal entries of the inverse Gram matrix are squared dual norms.
    dual = gram.inv()
    limit = n*height**2 + (2*n*height + 1)**2
    assert all(dual[i, i]*limit < 1 for i in range(n))
    print("Degree, height, separation exponent, dimension:", degree, height, bits, n)


if __name__ == "__main__":
    certify(5, 10**20, 1800)
