from flint import arb, ctx, fmpq
from math import isqrt


def check(n):
    ctx.prec = 200+16*isqrt(n)
    h = [fmpq(0)]
    for j in range(1, 2*n+1):
        h.append(h[-1]+fmpq(1, j))
    p = [fmpq(0) for _ in range(3)]
    q = [fmpq(0) for _ in range(3)]
    w = fmpq(1)
    for j in range(n+1):
        a = 2*h[j]+h[n+j]-2*h[n-j]
        for i in range(3):
            q[i] += w*j**i
            p[i] += w*(a*j**i-(i*j**(i-1) if i else 0))
        w *= fmpq((n-j)**2, (j+1)**2*(n+j+1))
    # The first three columns use powers 0,1,2. The last cancels order n.
    p.append(p[2]-n*p[0])
    q.append(q[2]-n*q[0])
    ratios = []
    for a, b, sign in zip(p, q, (1, -1, 1, -1)):
        err = (arb(a/b)-arb.const_euler())*(4*arb(n).sqrt()).exp()/(2*arb.pi())
        assert err.rel_accuracy_bits() > 80 and err*sign > 0
        ratios.append(float(err))
    return ratios


for n in (64, 256, 1024, 4096):
    print(n, check(n), flush=True)
