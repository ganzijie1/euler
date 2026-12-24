"""All-denominator simultaneous test for the projected tails at base 2."""
from flint import arb, ctx, fmpz_mat
from itertools import product
from math import gcd, isqrt


def check(u, v, candidates, critical=False):
    hits = []
    for q in candidates:
        if critical and gcd(q,int((q*u+arb(1)/2).floor().unique_fmpz()))**4 < q:
            continue
        du, dv = (abs(q*x-(q*x+arb(1)/2).floor()) for x in (u, v))
        error = du if du > dv else dv
        score = error**2*q if critical else error**5*q**3
        assert du > dv or dv > du
        assert score < 1 or score > 1
        if score < 1:
            hits.append(q)
    return hits


def block(u, v, k, critical=False):
    Q = 1 << (k+1)
    scale = Q << (k//2 if critical else 3*k//5)
    a, b = [(scale*x).mid().floor().unique_fmpz() for x in (u, v)]
    assert abs(scale*u-a) < 2 and abs(scale*v-b) < 2
    mat = fmpz_mat([[1,a,b],[0,scale,0],[0,0,scale]])
    red, t = mat.lll(transform=True)
    assert abs(t.det()) == 1 and t*mat == red
    g = red*red.transpose()
    d1 = g[0,0]
    d2 = d1*g[1,1]-g[0,1]**2
    cap = 19*Q**2
    if d1 > cap and d2 > cap*d1 and g.det() > cap*d2:
        return []
    det = int(g.det())
    ranges = []
    for i in range(3):
        j, l = (i+1)%3, (i+2)%3
        minor = int(g[j,j]*g[l,l]-g[j,l]**2)
        bound = isqrt(cap*minor//det)
        ranges.append(range(-bound, bound+1))
    col = [int(red[i,0]) for i in range(3)]
    qs = {sum(a*b for a,b in zip(row,col)) for row in product(*ranges)}
    return check(u,v,sorted(q for q in qs if Q//2 <= q < Q),critical)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    ctx.prec = 1600
    a, b, c = (-arb(-n).ei() for n in (2, 4, 8))
    u, v = 2*a-b, a-2*b+c
    hits = check(u,v,range(1, 1 << 15))
    for k in range(15, 900):
        hits.extend(block(u,v,k))
    print("Hits:", hits)
    hits = check(u,v,range(1, 1 << 15),True)
    assert hits == [q for k in range(15) for q in block(u,v,k,True)]
    for k in range(15, 900):
        hits.extend(block(u,v,k,True))
    print("Critical gcd hits:", hits)
