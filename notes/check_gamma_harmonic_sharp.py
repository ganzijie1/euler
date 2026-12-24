from fractions import Fraction as Q
from math import prod
from random import Random


def F(n):
    return [(n*n,2), (n*n-1,-2), (n,-4), (n-1,2), (n+1,2)]


def E(n):
    return [(2*n-2,1), (n-1,-1), (2*n,-1), (n,1)]


def fourth(k):
    return F(k*k) + [(n,-c) for n,c in F(k)+E((k*k+1)//2)]


def check(terms):
    assert sum(c for n,c in terms) == 0
    assert prod(Q(n)**c for n,c in terms) == 1
    total = Q(0)
    s = 0
    last = 1
    for n,c in sorted(terms):
        if s:
            total -= s*sum(Q(1,2*j)+Q(1,2*j+2) for j in range(last,n))
        s += c
        last = n
    return total


def repair(x, L):
    assert abs(x) <= Q(1,8*L**4)
    w = {}
    n = L**2
    for j in range((x.denominator & -x.denominator).bit_length()-1,0,-1):
        if (x.denominator & -x.denominator) < 2**j:
            continue
        d = max(1,j-2)
        n = ((n >> d)+1 | 1) << d
        w[n] = 2**(d+2-j)
        x -= Q(w[n],4*n*(n-1)*(2*n-1))
        n *= 3
    assert x.denominator % 2
    q = x.denominator
    while q%3 == 0:
        q //= 3
    t = 1
    while t < 3*q*L or (t*q)**4 % x.denominator:
        t *= 3
    a = int(x*(t*q)**4)
    b = a % q**4
    out = {}
    for z,v in [(b,t*q), ((a-b)//q**4,t)]:
        while z:
            z,r = divmod(z+40,81)
            assert v>=L and v not in out
            out[v] = r-40
            v //= 3
    assert x == sum(Q(c,k**4) for k,c in out.items())
    return w,out


if __name__ == '__main__':
    for k in range(3,22,2):
        assert check(fourth(k)) == Q(1,k**4)
    for n in range(2,501):
        assert check(E(n)) == Q(1,4*n*(n-1)*(2*n-1))
    rng = Random(123)
    for i in range(300):
        L = rng.randrange(10,500)
        d = 2**rng.randrange(16)*3**rng.randrange(8)*rng.randrange(10**12,10**15)
        a = rng.randrange(-(d//(8*L**4)),d//(8*L**4)+1)
        repair(Q(a,d), L)
    print('10 fourth-power identities, 499 doubling identities, 300 repairs passed')
