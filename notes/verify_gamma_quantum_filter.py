"""Small exact tests of simultaneous extraction on a geometric progression."""
from flint import arb, ctx, fmpq, fmpz, fmpz_poly

ctx.prec = 300


def harmonic(a, b):
    if a == b:
        return fmpq(1,a)
    m = (a+b)//2
    return harmonic(a,m) + harmonic(m+1,b)


def check(p,n):
    z = fmpz_poly([0,1])
    poly = 1+(n+1)*(1-z)
    denom = 1
    exps = [1] + list(range(2,2*n+1,2))
    for e in exps:
        u = p**e
        poly *= (u*z-1)*(u-z)
        denom *= (u-1)**2
    assert poly(1) == denom and poly.derivative()(1) == 0
    assert all(poly(p**e) == 0 for e in exps)
    assert all(sum(c*p**(e*(poly.degree()-j)) for j,c in enumerate(poly.coeffs())) == 0 for e in exps)
    h = fmpq(0)
    old = 0
    num = fmpq(0)
    for j, c in enumerate(poly.coeffs()):
        end = p**j
        h += harmonic(old+1,end)
        old = end
        num += c*h
    a = num/denom
    v = 0
    s = abs(a.p)
    assert s
    while s % p == 0:
        v += 1
        s //= p
    assert v >= sum(exps)
    err = arb(a)-arb.const_euler()
    assert not err.contains(0)
    print(p,n,end,v,sum(exps),float(err),float(arb(a.q).log()/end),flush=True)


if __name__ == '__main__':
    for prime,limit in [(2,7),(3,4),(5,2),(7,1)]:
        for i in range(1,limit+1):
            check(prime,i)
