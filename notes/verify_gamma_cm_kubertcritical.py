from math import comb
from collections import Counter
from flint import arb, ctx


def check(n, a=3, b=7):
    ctx.prec = 4*n*n+200
    k = 4**n
    q = k*k
    w = Counter()
    cache = {}

    def difference(j, step, multiplier=None):
        row = {1+i*step: (-1)**i*comb(j, i) for i in range(j+1)}
        for x in row:
            if x not in cache:
                cache[x] = (1+arb(x)/q).lgamma()
        value = sum(cache[x]*c for x,c in row.items())
        if multiplier is None:
            multiplier = int((residual/value).floor().unique_fmpz())
        w.update({x: multiplier*c for x,c in row.items()})
        return multiplier*value, value

    residual = a-difference(1, k//2, 2*b*k)[0]
    residual -= difference(2, k//2-1)[0]
    for j in range(2, n+1):
        delta, last = difference(j, k//(2*n))
        residual -= delta
    residual -= difference(n,k//(2*n),-1)[0]
    assert 0 < residual and residual < 2*last
    assert max(w)<=k and min(w)>0 and sum(w.values())==0
    assert sum(i*v for i,v in w.items())==-b*q
    cost = sum(abs(v) for v in w.values())/q
    limit = 16*abs(a-b*arb.const_euler())/arb(2).zeta()
    print(n, cost,float(limit),float(residual.log()/arb(10).log()))


if __name__ == '__main__':
    for n in (4,8,12,16,24,32,48):
        check(n)
