from flint import arb, ctx, fmpq
from math import log
from verify_gamma_bernoulli_trim import best_product, v2


def optimal(num, a, L):
    zmin = 1 << L
    best = 1
    den = 1 << a
    for s in range(L+1):
        if (1 << s) >= zmin:
            break
        x, t = best_product((num << s) % den, den, 1 << (a+s-L))
        if x*(1 << s) < zmin:
            zmin = x*(1 << s)
            best = t << s
    return fmpq(zmin), best


def run(m):
    u = sum(fmpq(1, i) for i in range(1, m+1))-fmpq(1,2*m)
    for j in range(2, m+1, 2):
        u += fmpq.bernoulli(j)/(j*m**j)
    ctx.prec = 96
    L = int(((1+(2*arb.pi()).log())*m/arb(2).log()).floor().unique_fmpz())
    a = v2(int(u.q))
    num = int(u.p)*pow(int(u.q) >> a, -1, 1 << a) % (1 << a)
    z, b = optimal(num, a, L)
    score = (log(int(z.p))-log(int(z.q)))/m
    print(m, a, L, v2(b), round(score, 6), flush=True)


if __name__ == '__main__':
    for a in range(3, 10):
        y = 1 << a
        for x in range(1, y, 2):
            for L in range(1, a+1):
                z, b = optimal(x, a, L)
                def cost(i):
                    return (i >> v2(i))*max(i*y, min(i*x%y,-i*x%y) << L)
                assert z*y == cost(b) == min(map(cost, range(1, (1 << L)+1)))
    for k in range(4, 10):
        run(1 << k)
