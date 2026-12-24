"""Exact checks of two remainders and five-row rank."""
from flint import fmpq as Q, fmpq_poly as P, fmpq_mat as Mat
from math import factorial as fac, comb, lcm

x = P([0, 1])
bases = (1, 2, 4)
ts = [Q(-1, b) for b in bases]


def check(h, r, s):
    size = 3 * (h + 1)
    eq = [[comb(m+j, j)*t**(m+j) if i < block else 0
           for i, t in enumerate(ts) for j in range(h+1)]
          for block, end in [(3, r), (1, s)] for m in range(1, end+1)]
    red, rank = Mat(eq).rref()
    piv = {next(j for j in range(size) if red[i,j]): i for i in range(rank)}
    free = next(j for j in range(size) if j not in piv)
    c = [-red[piv[j],free] if j in piv else Q(int(j == free)) for j in range(size)]
    scale = fac(h)*4**h*lcm(*(int(v.q) for v in c))
    ps = [P([scale*c[i*(h+1)+j]/fac(j) for j in range(h+1)]) for i in range(3)]
    assert all(ps)

    def coeff(p, t, k):
        return sum((p[j]*fac(j-k)*t**(j-k) for j in range(max(k+1,0), p.degree()+1)), Q(0))

    polys = [P([-coeff(p, t, k) for k in range(h)]) for p, t in zip(ps, ts)]
    row = [sum(polys), polys[0], *ps]
    vals = []
    for step in range(3*h+8-r-s+5):
        assert all(v.q == 1 for p in row for v in p.coeffs())
        for col, limit, block in [(0, r, 3), (1, s, 1)]:
            for k in range(-limit-2, h+step+1):
                value = sum(coeff(row[i+2], ts[i], k) for i in range(block))
                if k >= 0:
                    value += row[col][k]
                if k >= -limit:
                    assert value == 0
                else:
                    den = int((value/(fac(h)*fac(-k))).q)
                    assert den & (den-1) == 0
        vals.append([p(1) for p in row])
        if Mat(vals).rank() == 5:
            return step
        part = [x*p.derivative() for p in row]
        part[0] += sum(row[2:])
        part[1] += row[2]
        for i, b in enumerate(bases):
            part[i+2] += (1+b*x)*row[i+2]
        row = part
    raise AssertionError((h, r, s))


if __name__ == "__main__":
    tests = [check(h, 3*h+2-s-slack, s)
             for h in range(3, 15) for s in range(h+1)
             for slack in range(3) if s+slack <= h]
    print("cases", len(tests), "maximum derivative order", max(tests))
