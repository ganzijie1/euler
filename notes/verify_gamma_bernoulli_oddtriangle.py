from math import comb, log, pi
from collections import defaultdict
from flint import fmpz, fmpq, arb, ctx
from functools import lru_cache
from mpmath import mp


@lru_cache(None)
def C(i):
    m = 2*i
    v = {n: (-1)**j*comb(n+m,j)*comb(n-j-1,m-j)
         for j,n in enumerate(range(m+1,3*m+2,2))}
    assert sum(v.values()) == 16**i
    return v


def row(n):
    v = defaultdict(int)
    for l,t in C(n).items():
        v[l] += 2*t
    for k,r in ((n,-1),(n-1,16)):
        for i in range(k//2+1):
            f = r if 2*i == k else 2*r
            for l,t in C(i).items():
                for b,u in C(k-i).items():
                    v[l*b] += f*t*u
    assert sum(v.values()) == 16**n
    return {l:t for l,t in v.items() if t}


def rational(v):
    sums = []
    total = 0
    end = max(v)
    for l in range(end,0,-1):
        t = v.get(l,0)
        sums.append(fmpq(2*total+t,2*l))
        total += t
    while len(sums)>1:
        sums = [sums[i]+sums[i+1] for i in range(0,len(sums)-1,2)]+(
            [sums[-1]] if len(sums)%2 else [])
    return sums[0]


def check(n):
    ctx.prec = 16*n+256
    v = row(n)
    a = rational(v)
    err = 16**n*arb.const_euler()-arb(a)
    assert err > 0
    ratio = float(err*729**n/16**n)*n/log(n)/(2*728*K*(pi/9)**2)
    print(n,max(v),len(v),round(ratio,6),round(log(int(a.q))/n**2,6),flush=True)


if __name__ == '__main__':
    K = float(mp.nsum(lambda s: (-1)**s*2*mp.zeta(2*s+2)*mp.pi**(4*s)/
                      ((2*mp.pi)**(2*s+2)*mp.factorial(2*s+1)),[0,mp.inf]))
    for n in (2,4,8,16,32,64,128):
        check(n)
