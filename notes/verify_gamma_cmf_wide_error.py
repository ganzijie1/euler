from flint import fmpq, arb, ctx
from math import log


def approximant(n, m):
    a = fmpq(0)
    H = [a]
    for j in range(1, m+1):
        a += fmpq(1,j)
        H.append(a)
    w, q, v = 1, 0, fmpq(0)
    for j in range(n+1):
        q += w
        v += w*(2*H[n-j]+H[m-j]-2*H[j])
        w = w*(n-j)**2*(m-j)//(j+1)**2
    return v/q


for n in (32, 128, 512, 2048):
    m = round(n*log(n))
    ctx.prec = 512
    r = n/arb(m-n).sqrt()
    frac = approximant(n, m)
    ratio = (arb(frac)-arb.const_euler())*(4*r).exp()/(2*arb.pi())
    assert ratio > 0
    def step(i, j):
        return ((arb(approximant(i, j))-arb.const_euler())/
                (arb(frac)-arb.const_euler())).log()
    dn = step(n-1, m)*n/r
    dm = step(n, m-1)*(m-n)/r
    assert dn > 0 and dm < 0
    print(n, m, ratio.str(12), (arb(frac.q).log()/(4*r)).str(8),
          dn.str(10), dm.str(10))
