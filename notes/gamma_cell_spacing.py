"""Exact affine spacing after releasing the first moment at n=1024."""
from math import gcd, lcm
from flint import arb, ctx, fmpq
from gamma_cell_lattice import direction, weights, antiderivative


def verify():
    n = 1024
    F = antiderivative(n)
    H = sum(fmpq(1, i) for i in range(1, n+1))
    primitive = [F(i) for i in range(n+1)]
    cells = [H+x-y for x,y in zip(primitive[1:], primitive)]
    for p,e in [(3,515), (5,259), (257,5)]:
        for j,v in enumerate(cells, 1):
            z = v*p**e
            residue = int(z.p)*pow(int(z.q), -1, p) % p
            assert residue == {3:(j-1)%3, 5:1, 257:64}[p]

    moves = [direction(a,b) for a in range(30,35) for b in range(44,49)]
    moves.append({30*44:1, 30*45:-1, 31*44:-1, 31*45:1})
    vals = [sum(c*cells[x-n-1] for x,c in w.items()) for w in [weights(5)]+moves]
    den = lcm(*(int(v.q) for v in vals))
    t, *row = [int(v*den) for v in vals]
    step = gcd(*row)
    q = 2**1035*5**259*257**5
    assert den % q == 0
    m = den//q
    g = gcd(step,m)
    assert t % g == 0
    modulus = step//g
    residue = (t//g)*pow(m//g,-1,modulus) % modulus
    ctx.prec = 4096
    y = arb.const_euler()*q
    nearest = int(((y-residue)/modulus+arb(1)/2).floor().unique_fmpz())
    num = nearest*modulus+residue
    assert (num*m-t) % step == 0 and gcd(num,q) == 1
    print('spacing', modulus, 'residue', residue, 'q bits', q.bit_length())
    print('distance',float(abs(y-num)))
    assert modulus == 2*5*257
    for v in cells:
        z = q*v
        assert gcd(int(z.q),modulus) == 1
        assert (int(z.p)-residue*int(z.q)) % modulus == 0
    assert 568 < abs(y-num) < 569


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    verify()
