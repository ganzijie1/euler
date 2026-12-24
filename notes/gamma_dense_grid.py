"""Exact dense-grid maxima at selected Laguerre indices."""
from fractions import Fraction as F
from math import gcd, isqrt, lcm
from gamma_corner_grid import corner, best
from gamma_joint_gcd import sequences


def center(n, u, J):
    k = isqrt(n-1)+1
    w = (2*n+1)**k
    return F(J[n]*w+corner(n, k), u[n]*w)-sum(F(2,i) for i in range(1,n+1))


def two_sided(j, u, J):
    x = (1 << (3*j//4))*center((j*j+63)//64, u, J)
    for b in range(1, j+1):
        p = round(b*x)
        if abs(b*x-p)*(j+1) <= 1:
            return b, p
    raise AssertionError("Dirichlet bound failed")


def parity_pair(j, u, J):
    a = 3*j//4
    x = (1 << a)*center((j*j+63)//64, u, J)
    def candidate(b):
        p = round(b*x)
        return abs(b*x-p), b, p
    error, b, p = min(candidate(b) for b in range(1, j-a+1))
    assert error*(j-a+1) <= 1
    return b, p


def optimizer(n, u, J):
    c = center(n, u, J)
    arg = F(isqrt(32*n**3), n)
    D = F(1)
    for i in range(n, 0, -1):
        D = 1+arg*D/i
    W = (1 << ((D.numerator-1)//D.denominator).bit_length())*lcm(
        *range(1, (n+1).bit_length()))
    B = W/D
    G = best(W, W*c, B)
    q = W//G
    p = round(q*c)
    assert gcd(p,q)==1 and abs(p-q*c)*D <= q
    return p, q, D, c


def certificate(n, u, J):
    p, q, D, c = optimizer(n, u, J)
    from flint import arb, ctx
    with ctx.workprec(q.bit_length()+100):
        error = -p-q*arb.const_euler()
        assert error > 0 and error < 1
    a = (q & -q).bit_length()-1
    return q >> a, a, D//q, float((F(p,q)-c)*D)


if __name__ == "__main__":
    indices = [958, 1883, 2344, 4650]
    u, J = sequences(max(indices))
    for n in indices:
        print(n, *certificate(n, u, J))
    values = [optimizer(n, u, J)[0] % 4 for n in range(900, 1001)]
    print("mod 4 counts:", [values.count(r) for r in range(4)])
    print("changes:", sum(a != b for a, b in zip(values, values[1:])))
    pairs = [two_sided(j, u, J) for j in range(256, 513)]
    from flint import arb, ctx
    with ctx.workprec(600):
        for j,(b,p) in enumerate(pairs,256):
            assert j*abs(p+(b << (3*j//4))*arb.const_euler()) < 1
    det = [a*r-(1 << (3*(j+1)//4-3*j//4))*b*p
           for j,((a,p),(b,r)) in enumerate(zip(pairs,pairs[1:]),256)]
    print("two-sided mod 4:", [sum(p%4==i for _,p in pairs) for i in range(4)])
    print("max abs determinant:", max(map(abs,det)))
    rows = [parity_pair(j,u,J) for j in range(256,513)]
    even_pairs = 0
    for j, ((b,p),(d,r)) in enumerate(zip(rows,rows[1:]),256):
        if p%2 == r%2 == 0:
            even_pairs += 1
            assert b*r == (1 << (3*(j+1)//4-3*j//4))*d*p
    print("odd numerators, adjacent even pairs:", sum(p%2 for b,p in rows), even_pairs)
