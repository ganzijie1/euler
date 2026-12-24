from itertools import combinations
from math import lcm, isqrt, log
from flint import fmpq, arb, ctx


def nodes(n):
    pts = []
    for a in range(n.bit_length()):
        b, m = 0, 1 << a
        while m <= n:
            pts.append((m, a, b))
            b += 1
            m *= 3
    pts.sort()
    for i in reversed(range(len(pts)-2)):
        for y, z in combinations(pts[i+1:], 2):
            u = [pts[i], y, z]
            w = [u[j-2][1]*u[j-1][2]-u[j-2][2]*u[j-1][1] for j in range(3)]
            if abs(sum(w)) == 1:
                w = [a*sum(w) for a in w]
                assert [sum(a*t[j] for a,t in zip(w,u)) for j in (1,2)] == [0,0]
                return [p[0] for p in u], w


def run(n):
    pts, weights = nodes(n)
    D = 2*lcm(*range(1,n+2))*lcm(*range(1, isqrt(n)+2))**2
    bern = [fmpq.bernoulli(2*j)/(2*j) for j in range(1,n//2+1)]
    assert all((a*D).q == 1 for a in bern)
    x = fmpq(0)
    rat = fmpq(0)
    for m, w in zip(pts, weights):
        v = fmpq(0)
        for a in reversed(bern):
            v = (v+a)/(m*m)
        x += w*D*v
        rat += w*D*(sum(fmpq(1,j) for j in range(1,m+1))-fmpq(1,2*m))
    assert rat.q == 1
    d = int(x.q)
    for prime in (2,3):
        while not d%prime:
            d //= prime
    assert d == 1
    ctx.prec = 8*n+128
    err = abs(arb(x+rat)-D*arb.const_euler())
    assert err > 0
    top, bot = int(x.p % x.q), int(x.q)
    q0, q1 = 0, 1
    while q1.bit_length() <= n and top:
        q, mod = divmod(bot,top)
        bot, top = top, mod
        q0, q1 = q1, q*q1+q0
    print(n, pts, weights, (-err.log()/n).str(7), round(log(q1)/n,5))


def check_interval(M):
    cache = {}
    biggest = (0, 0)
    for n in range(M+1, 117*M//100+1):
        pts, w = nodes(n)
        D = 2*lcm(*range(1,n+2))*lcm(*range(1,isqrt(n)+2))**2
        x = fmpq(0)
        for m, weight in zip(pts, w):
            j, u = cache.get(m, (0, fmpq(0)))
            while j+2 <= n:
                j += 2
                u += fmpq.bernoulli(j)/(j*m**j)
            cache[m] = j, u
            x += (D*weight)*u
        a, b = int(x.p % x.q), int(x.q)
        v, q = 0, 1
        while q <= (1 << n) and a:
            h, t = divmod(b,a)
            a,b = t,a
            v,q = q,v+h*q
        assert q > (1 << n) and q*(2**n) < 5**n
        biggest = max(biggest, (log(q)/n,n))
    print('interval', M+1, 117*M//100, biggest)


if __name__ == '__main__':
    for i in (32,64,128,256,512,1024,2048):
        run(i)
    check_interval(1024)
