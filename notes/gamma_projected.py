"""Exclude bounded polynomials in e and the two projected tails."""
from flint import arb, ctx, fmpz_mat


def separate(vals, bits, height):
    # Exclude absolute values <= height / scale.
    scale = 1 << bits
    n = len(vals)
    rows = []
    for i, x in enumerate(vals):
        z = (scale*x).mid().floor().unique_fmpz()
        assert abs(scale*x-z) < 2
        rows.append([int(j == i) for j in range(n)] + [z])
    mat = fmpz_mat(rows)
    reduced, transform = mat.lll(transform=True)
    assert abs(transform.det()) == 1 and transform*mat == reduced
    gram = reduced*reduced.transpose()
    prev = 1
    for k in range(1, n+1):
        det = fmpz_mat([[gram[i,j] for j in range(k)] for i in range(k)]).det()
        assert det > prev*(n+(2*n+1)**2)*height**2
        prev = det

def certify():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    ctx.prec = 4096
    e = arb(1).exp()
    height = 10**24
    bound = 160*height
    separate([e**k for k in range(4)], 416, bound)
    for n in range(2, 321):
        ctx.prec = 2400+5*n*n if n < 40 else 4096
        e = arb(1).exp()
        a, b = (-arb(-m).ei() for m in (n, n*n))
        u = 2*a-b
        if n < 40:
            v = a-2*b-arb(-n**3).ei()
            vals = [u**i*v**j*e**k for i in range(4)
                    for j in range(4-i) for k in range(4-i-j)]
            separate(vals, 2048+5*n*n, height)
        else:
            separate([u**i*e**k for i in range(4)
                      for k in range(4-i)], 1200+5*n, bound)
    print("Certified bases 2..39, coefficient blocks 40..320 and e block")


if __name__ == "__main__":
    certify()
