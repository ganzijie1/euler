from math import comb, factorial, prod, log
from flint import fmpz, fmpq, arb, ctx
from collections import defaultdict


def data(m):
    a = m+1+m%2
    C = {n: (-1)**(m-i)*comb(n+m, i)*comb(n-i-1, m-i)
         for i,n in enumerate(range(a, a+2*m+1, 2))}
    assert sum(C.values()) == 4**m
    U = defaultdict(int)
    for n,v in C.items():
        U[n] += 2*4**m*v
        for l,w in C.items():
            U[n*l] -= v*w
    assert sum(U.values()) == 16**m
    return C,U


def check(m):
    C,U = data(m)
    N = max(U)
    L = fmpz(1)
    for i in range(1,N+1):
        L = L.lcm(i)
    H = A = fmpz(0)
    for i in range(1,N+1):
        v = L//i
        if i in U:
            A += U[i]*(2*H+v)
        H += v
    A = fmpq(A,2*L)
    ctx.prec = 12*m+128
    err = 16**m*arb.const_euler()-arb(A)
    ratio = err*arb.pi()**2*prod(C)**2/(2*16**m*factorial(m)**2)
    assert err > 0
    print(m, round(float(ratio),7), round(log(int(A.q))/m**2,6), flush=True)


if __name__ == '__main__':
    for m in (1,2,4,8,16,32,48,64,96):
        check(m)
