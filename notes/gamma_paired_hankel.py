"""Rational bounds from the paired positive measures, using integer moments."""
from math import factorial, comb
from flint import arb, ctx, fmpz_mat, fmpq, fmpq_poly


def weight(n, m, repair=False, length=1):
    p = fmpq_poly([fmpq((-1)**k*comb(n, k), factorial(k)*comb(m+k, k)) for k in range(n+1)])
    square = p*p
    g = [fmpq(length**j*factorial(2*j), 4**j*factorial(j)) for j in range(n+1)]
    c = -sum(g[j]*square[2*j+1] for j in range(n))/sum(g[j]*square[2*j] for j in range(n+1))
    assert 0 < c < 56
    w = square*fmpq_poly([1, c])
    if repair:
        norm = sum(g[j]*square[2*j] for j in range(n+1))
        scale = 1
        while scale < norm*m*comb(n+m, m):
            scale *= 2
        if repair == 'odd':
            scale *= 2
        approx = fmpq(int(c.numer())*scale//int(c.denom()), scale)
        if repair == 'odd' and int(approx.denom()) != scale:
            approx -= fmpq(1, scale)
            assert approx > 0
        correction = (c-approx)*norm
        w = square*fmpq_poly([1, approx])+fmpq_poly([0, correction])
        assert 0 <= correction <= fmpq(1, m*comb(n+m, m))
        c = approx
    assert not sum(g[j]*w[2*j+1] for j in range(n+1))
    gaussian = sum(w[2*j]*length**j*factorial(j-1) for j in range(1, n+1))
    base = gaussian-2*sum(w[k]*factorial(k-1) for k in range(1, 2*n+2))
    return w, c, base


def accelerated(n):
    w, c, base = weight(n, 1)
    assert sum(w[k]*factorial(k) for k in range(2*n+2)) == (1+c)/(n+1)
    b = 4*(1+c)/(n+1)-base
    # For the accelerated bounds the positive measure uses t instead of t^2.
    a = -base-2*(1+c)/(n+1)
    assert b-a == 6*(1+c)/(n+1)
    return c, a, b


def enclosure(n, s, repair=False):
    m = 2*s*s
    return scaled_enclosure(n, m, repair, 1, s, 2*3**(s*s))


def scaled_enclosure(n, m, repair, length, rho, majorant):
    w, c, base = weight(n, m, repair, length)
    fac = [factorial(k) for k in range(2*n+m+2)]
    def integral(j):
        return sum(w[k]*fac[k+j-1] for k in range(2*n+2))
    mass = fac[m-1]*(1+m*c)/comb(n+m, m)
    actual = integral(m)
    assert mass <= actual <= mass+fmpq(fac[m-1], comb(n+m, m))
    if not repair:
        assert actual == mass
    coef = [fmpq(1), fmpq(1)]
    for j in range(2, m):
        coef.append((coef[-1]-2*coef[-2]/length)/j)
    center = -base+2*sum(coef[j]*integral(j) for j in range(1, m))
    radius = 2*majorant*actual/rho**m
    return center, radius


def paired(k, repair=True):
    n = 2**k
    assert k >= 2
    a, ra = scaled_enclosure(n, n, repair, n, n//2, 3**(n//2))
    b, rb = scaled_enclosure(n, n, repair, 2*n, n, 3**n)
    if repair == 'odd':
        def depth(y):
            denominator = int(y.denom())
            return (denominator & -denominator).bit_length()-1
        for length, center in [(n, a), (2*n, b)]:
            d = depth(weight(n, n, repair, length)[1])
            expected = d+(length.bit_length()-2)*(n//2-1)-k
            assert depth(center) == expected
        assert depth((k+1)*a-k*b) == depth(b)-((k & -k).bit_length()-1)
    return (k+1)*a-k*b, (k+1)*ra+k*rb


def paired_residues(k, center):
    from sympy import primerange
    from math import isqrt
    n = 2**k
    hits = 0
    for p in primerange(isqrt(3*n+2)+1, n+1):
        h = n//p
        if 2*n//p != 2*h:
            continue
        val = center*p**(h+1)*factorial(2*h)**2
        rhs = (-1)**(h+1)*factorial(h-1)*factorial(h)**2*n**h*(k+1-k*2**h)
        assert int(val.denom()) % p and int(val.numer()-rhs*val.denom()) % p == 0, (k,p)
        hits += 1
    return hits


def residues(n, s, center, repair=False):
    from sympy import primerange
    from math import isqrt
    m = 2*s*s
    c = weight(n, m, repair)[1]
    hits = []
    exceptional = []
    for p in primerange(max(m, isqrt(2*n+m+2))+1, n+1):
        h = n//p
        if (n+m)//p != h:
            continue
        if int(c.denom()) % p == 0:
            exceptional.append(p)
            continue
        val = (-1)**(h+1)*center*p**(h+1)*h*factorial(h)
        assert int(val.denom()) % p and int(val.numer()-val.denom()) % p == 0, (n,s,p)
        hits.append((p,h))
    return len(hits), exceptional


def moment(sign, k):
    assert k > 0
    base = factorial(k-1)-2*factorial(2*k-1)
    return base+2*factorial(2*k+1) if sign == 1 else -base+4*factorial(2*k)


def bound(sign, n):
    m = [None]+[moment(sign, k) for k in range(1, 2*n+1)]
    h = fmpz_mat([[m[i+j] for j in range(1, n+1)] for i in range(1, n+1)])
    b = fmpz_mat([[m[i]] for i in range(1, n+1)])
    v = h.solve(b)
    assert h*v == b
    return sign*((b.transpose()*v)[0, 0]-(2 if sign == 1 else 4))


if __name__ == '__main__':
    with ctx.workprec(160):
        lo, hi = -2, 4
        for n in [1, 2, 4, 8, 16, 24, 32]:
            a, b = bound(1, n), bound(-1, n)
            assert lo < a < b < hi
            assert arb(a) < arb.const_euler() < arb(b)
            lo, hi = a, b
            print(n, arb(a).str(8), arb(b).str(8),
                  int(a.denom()).bit_length(), int(b.denom()).bit_length())
        for n in [1, 4, 16, 64, 128, 256]:
            c, a, b = accelerated(n)
            assert arb(a) < arb.const_euler() < arb(b)
            print(n, arb(c).str(7), arb(a).str(8), arb(b).str(8),
                  int(a.denom()).bit_length(), int(b.denom()).bit_length())
        with ctx.workprec(512):
            for n, s in [(16, 1), (32, 2), (64, 2), (128, 3), (256, 4)]:
                center, radius = enclosure(n, s)
                err = abs(arb(center)-arb.const_euler())
                assert 0 < err < arb(radius)
                print(n, s, arb(radius).str(6), err.str(6), int(center.denom()).bit_length())
                print('residue checks and excluded poles', residues(n, s, center))
                fixed, rad = enclosure(n, s, True)
                assert abs(arb(fixed)-arb.const_euler()) < arb(rad)
                count, poles = residues(n, s, fixed, True)
                assert not poles
                print('dyadic', count, arb(rad).str(6), int(fixed.denom()).bit_length())
    with ctx.workprec(1024):
        for k in range(3, 9):
            val, radius = paired(k)
            error = abs(arb(val)-arb.const_euler())
            assert 0 < error < arb(radius)
            print('paired', 2**k, arb(radius).str(7), error.str(7),
                  int(val.denom()).bit_length(), paired_residues(k, val))
            if k >= 4:
                odd, rad = paired(k, 'odd')
                assert abs(arb(odd)-arb.const_euler()) < arb(rad)
                den = int(odd.denom())
                print('odd pair', 2**k, (den & -den).bit_length()-1)
