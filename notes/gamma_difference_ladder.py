"""Descending denominator correction by adjacent interpolation degrees."""
from math import comb, gcd, isqrt, prod, lcm
from collections import defaultdict
from flint import fmpq, arb, ctx
from gamma_carry_cells import exact


def verify(m):
    n = 2**m
    w = defaultdict(int, {3*n//2:1})
    for i in range(16,32):
        scale = 3*n//(2*i)
        c = m+int(i<24)
        w[i*scale] += c
        w[(i+1)*scale] -= c
    assert min(w)>n and max(w)<=2*n and sum(w.values())==1
    D = n*comb(2*n, n)
    y = D*exact(n, w)
    jumps = [1]*(n+1)
    for p in range(2, n+2):
        if all(p%i for i in range(2, isqrt(p)+1)):
            for k in range(p-1, n+1, p-1):
                jumps[k] *= p
    T = prod(jumps)
    M = int(y.q)//gcd(T, int(y.q))
    assert lcm(*range(1,2*n+1)) % (M*D) == 0
    y *= M
    ctx.prec = 10*n
    initial = abs(M*D*arb.const_euler()-arb(y.p)/y.q)
    v = [fmpq(1)]
    for k in range(1,n+1):
        v.append(sum((-1)**(i+1)*v[k-i]/(i+1) for i in range(1,k+1)))
    for k in range(n,0,-1):
        b = jumps[k]
        cell = sum(comb((k-1)//2,i)*v[k-i] for i in range((k-1)//2+1))
        assert (T*cell).q == 1 and gcd(int(T*cell), b) == 1
        c = -int(T*y)*pow(int(T*cell),-1,b) % b
        if 2*c > b:
            c -= b
        y += c*cell
        T //= b
        assert (T*y).q == 1
    err = abs(M*D*arb.const_euler()-int(y))
    print(n, M.bit_length(), float(initial), float(err))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Assertions required")
    for m in range(6,10):
        verify(m)
