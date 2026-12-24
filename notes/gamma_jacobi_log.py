"""Search for small Jacobi error polynomials with integral harmonic parts."""
from math import comb, gcd, lcm
from fractions import Fraction
from flint import fmpz_mat, fmpz_poly
from sympy import primerange, isprime


def valuation(n, p):
    v = 0
    while n % p == 0:
        v += 1
        n //= p
    return v


def short_kernel(matrix):
    """Use a graph lattice. A full-rank subset of zero rows is saturated."""
    height = matrix.nrows()
    rank = matrix.rank()
    scale = 2**(height+8)
    rows = matrix.tolist()
    for attempt in range(4):
        graph = fmpz_mat([[int(i==j) for j in range(height)] +
                          [scale*x for x in row] for i,row in enumerate(rows)])
        reduced = graph.lll()
        kernel = [v[:height] for v in reduced.tolist() if not any(v[height:])]
        if len(kernel)==height-rank:
            if kernel:
                basis = fmpz_mat(kernel)
                assert basis.rank()==height-rank
                assert not any((basis*matrix).entries())
            return kernel
        scale **= 2
    raise ArithmeticError('graph reduction failed to separate all kernel vectors')


def search(n, integral=True, low=0, high=None, graph=False, moments=0):
    high = n if high is None else high
    ms = list(range(low, high+1))
    primes = list(primerange(2, n+2))
    h = [Fraction(0)]
    for i in range(1, n+1):
        h.append(h[-1]+Fraction(1, i))
    den = lcm(*range(1, n+1))
    scale = lcm(den,n+1)
    rows, fourier = [], []
    for m in ms:
        coeffs = [(-1)**j*comb(m, j)*comb(n+m-j, m) for j in range(m+1)]
        assert sum(coeffs) == 1
        assert sum(v*h[n-j] for j, v in enumerate(coeffs)) == h[n]+h[m]
        row = [sum(v*valuation(n+1-j, p) for j, v in enumerate(coeffs))
               for p in primes]
        for t in range(2,moments+2):
            row.append(sum(v*(scale//(n+1-j))**t for j,v in enumerate(coeffs)))
        if integral:
            row.append(int(den*(h[n]+h[m])))
        rows.append(row)
        poly = fmpz_poly([1,1])**(2*m)*fmpz_poly([1,-1])**(2*(n-m))
        fourier.append([poly[j] for j in range(n+1)])
    if integral:
        rows.append([0]*(len(primes)+moments)+[-den])
    for j in range(len(primes),len(primes)+moments):
        divisor=gcd(*(row[j] for row in rows)) or 1
        for row in rows:
            row[j]//=divisor
    constraints = fmpz_mat(rows)
    if graph:
        kernel = [row[:len(ms)] for row in short_kernel(constraints)]
    else:
        hnf, transform = constraints.hnf(transform=True)
        kernel = [list(row[:len(ms)]) for row, image in
                  zip(transform.tolist(), hnf.tolist()) if not any(image)]
    if not kernel:
        return []
    basis = fmpz_mat(kernel).lll()
    reduced, trans = (basis*fmpz_mat(fourier)).lll(transform=True)
    solutions = []
    for vec, freq in zip((trans*basis).tolist(), reduced.tolist()):
        w = list(map(int, vec))
        s = sum(w)
        a = sum(z*(h[n]+h[k]) for z,k in zip(w,ms))
        assert not integral or a.denominator == 1
        assert not any((fmpz_mat([w+([int(a)] if integral else [])])*constraints).entries())
        norm = int(2*sum(map(abs, freq))-abs(freq[-1]))
        solutions.append((Fraction(norm,4**n), s, a, w))
    return sorted(solutions)


def audit(n, rows):
    small = [v for v in rows if v[0] < 1]
    units = 0
    for bound, s, a, w in small:
        r = [(-1)**(n-j)*sum(comb(i,n-j)*w[i] for i in range(n-j,n+1))
             for j in range(n+1)]
        assert r[0] == sum(r) == 0 and r[n] == s
        assert a == sum(Fraction(s-r[j], n-j) for j in range(n))
        c = []
        diffs = r
        for j in range(n+1):
            c.append(comb(n,j)*diffs[0])
            diffs = [y-x for x,y in zip(diffs,diffs[1:])]
        assert sum(c) == s
        for p in primerange(2,n+2):
            assert sum(z*valuation(j+1,p) for j,z in enumerate(c)) == 0
        if isprime(n):
            assert all(z % n == 0 for z in c)
            assert (c[-1]-int(a)*n) % (n*n) == 0
            units += (c[-1] % (n*n) != 0)
    return len(small), gcd(*(int(v[2]) for v in small)), units


def window_check(p):
    assert isprime(p)
    h = (p-3)//8
    rows = search(p, True, h, p-h, graph=True)
    padded = [(b,s,a,[0]*h+w+[0]*h) for b,s,a,w in rows]
    count,g,unit_count = audit(p,padded)
    pairs = [(s//p%p,int(a)%p) for b,s,a,w in rows if b<1]
    rank = 2 if any((s*b-t*a)%p for s,a in pairs for t,b in pairs) else int(
        any(s or a for s,a in pairs))
    return len(rows),count,unit_count,rank,float(rows[-1][0])


if __name__ == '__main__':
    for n in (8, 12, 16, 20, 30, 40, 50, 60):
        rows = search(n)
        print('small, gcd, prime witnesses', audit(n, rows))
        active = [v for v in rows if v[1]]
        bound, s, a, w = active[0]
        other = next((r for r in rows if r[1]*a != r[2]*s), None)
        if other:
            bound2, t, b, _ = other
            det = s*b-t*a
            assert det != 0
            print(n, 'det', det, 'max error <', float(max(bound,bound2)/(n+1)),
                  'denominator exceeds', int((n+1)/max(bound,bound2)), flush=True)
