"""Certify a finite lower bound for |a + b log(2) + c gamma|."""

from flint import arb, ctx, fmpz_mat


def main():
    height = 10**1000
    scale = 10**3012
    ctx.prec = scale.bit_length() + 128
    floors = [(scale * x).floor().unique_fmpz()
              for x in (arb(2).log(), arb.const_euler())]
    if None in floors:
        raise ArithmeticError("inconclusive interval rounding")
    basis = fmpz_mat([[1, 0, floors[0]], [0, 1, floors[1]], [0, 0, scale]])
    reduced, change = basis.lll(transform=True)
    if abs(change.det()) != 1 or change * basis != reduced:
        raise ArithmeticError("lattice basis not certified")
    gram = reduced * reduced.transpose()
    minors = [1]
    for size in range(1, 4):
        minor = fmpz_mat([[gram[i, j] for j in range(size)]
                          for i in range(size)]).det()
        if minor <= 11 * height**2 * minors[-1]:
            raise ArithmeticError("insufficient Gram-Schmidt bound")
        minors.append(minor)
    print("Certified: |a + b log(2) + c gamma| > 10^-2012")
    print("for integers a,b,c not all zero and |b|, |c| <= 10^1000.")


if __name__ == "__main__":
    main()
