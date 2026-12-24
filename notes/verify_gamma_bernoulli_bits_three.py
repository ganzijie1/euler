from math import isqrt, lcm
from flint import arb, ctx, fmpq
from verify_gamma_bernoulli_nodes import nodes


def scale(n):
    return 2*lcm(*range(1,n+2))*lcm(*range(1,isqrt(n)+2))**2


def check(start, stop):
    ctx.prec = 2*stop+512
    gamma = arb.const_euler()
    cache = {}
    count = ones = blocks = empty = 0
    D = scale(start)
    for n in range(start,stop+1):
        d, D = D, scale(n+1)
        R, rem = divmod(D,d)
        assert not rem
        if R == 1:
            continue
        blocks += 1
        pts, weights = nodes(n)
        X = fmpq(0)
        for m,w in zip(pts,weights):
            j, a = cache.get(m,(0,fmpq(0)))
            while j+2 <= n:
                j += 2
                a += fmpq.bernoulli(j)/(j*m**j)
            cache[m] = j,a
            X += d*w*a
        digits = []
        for i in range(1,(R-1).bit_length()+1):
            first = (int(X.p)*(2 << i)+int(X.q))//(2*int(X.q)) % 2
            second = int((gamma*(d << i)+arb(0.5)).floor().unique_fmpz())%2
            assert first == second, (n,i,first,second)
            digits.append(first)
        count += len(digits)
        ones += sum(digits)
        empty += not any(digits)
    print(start, stop, blocks, count, ones, empty)


if __name__ == '__main__':
    check(32,512)
    check(513,2048)
