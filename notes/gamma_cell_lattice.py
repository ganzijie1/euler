"""Exact affine denominator correction at order 1024."""
from math import gcd, lcm
from flint import fmpz_mat, arb, ctx
from gamma_carry_cells import antiderivative, exact
from gamma_tensor_cells import weights


def direction(a, b):
    w = {}
    for i, s in enumerate((1, -1)):
        for j, t in enumerate((1, -2, 1)):
            x = (a+i)*(b+j)
            w[x] = w.get(x, 0) + s*t
    return w


def verify():
    n = 1024
    w = weights(5)
    moves = [direction(a, b) for a in range(30, 35) for b in range(44, 49)]
    poly = antiderivative(n)
    values = [exact(n, v, poly) for v in [w]+moves]
    den = lcm(*(int(v.q) for v in values))
    mod = den
    while mod % 2 == 0:
        mod //= 2
    target, *row = [int(v*den) % mod for v in values]
    d = len(row)
    g = gcd(mod, *row)
    print('obstruction', g, gcd(g, target))
    assert g == 3*5*257 and gcd(g,target) == 1
    while gcd(g,mod)>1:
        mod //= gcd(g,mod)
    # Add other columns into the pivot until it is a unit.
    pivot = [1]+[0]*(d-1)
    for i in range(1, d):
        a = gcd(row[0], mod)
        if a == 1:
            break
        b = mod//a
        while gcd(a, b)>1:
            b //= gcd(a, b)
        row[0] = (row[0]+b*row[i]) % mod
        pivot[i] = b
    inv = pow(row[0], -1, mod)
    basis = fmpz_mat([[mod]+[0]*(d-1)] +
                     [[-row[i]*inv % mod]+[int(i==j) for j in range(1,d)] for i in range(1,d)])
    change = fmpz_mat([[int(i==j) for j in range(d)] for i in range(d)])
    for j, x in enumerate(pivot):
        change[0,j] = x
    reduced = (basis*change).lll()
    start = fmpz_mat([[(-target*inv*x) % mod for x in pivot]])
    coords = (start*reduced.inv()).entries()
    near = fmpz_mat([[int((2*x.p+x.q)//(2*x.q)) for x in coords]])
    coeff = (start-near*reduced).entries()
    for z, move in zip(coeff, moves):
        for x, c in move.items():
            w[x] = w.get(x, 0)+int(z)*c
    assert sum(w.values()) == 1 and sum(x*c for x,c in w.items()) == 0
    result = exact(n, w, poly)
    assert gcd(int(result.q), mod) == 1
    ctx.prec = 4096
    err = arb.const_euler()-arb(result.p)/result.q
    assert result.q == 2**1035 * 3**515 * 5**259 * 257**5
    assert 1 < err*2**2070 < 2
    assert 2**422 < err*result.q < 2**425
    print('weight bits', sum(map(abs,w.values())).bit_length())
    print('den bits', int(values[0].q).bit_length(), int(result.q).bit_length())
    print('factors',result.q.factor())
    print('error exponent', float(abs(err).log()/arb(2).log()))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    verify()
