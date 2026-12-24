"""Rational-only low correction test at successive lcm indices."""
from collections import defaultdict
from math import comb, gcd, isqrt, lcm, prod
from flint import fmpq
from gamma_carry_cells import exact


def centered(n):
    a = (3*n//2).bit_length()-6
    b = (3*n//2) >> a
    w = defaultdict(int, {b << a: 1})
    for i in range(32,64):
        s = 3*n//(2*i)
        c = a+5+int(i<b)
        w[i*s] += c
        w[(i+1)*s] -= c
    assert min(w)>n and max(w)<=2*n and sum(w.values()) == 1
    return exact(n, w)


def ladder(limit):
    jumps = [1]*(limit+1)
    for p in range(2,limit+2):
        if all(p%i for i in range(2,isqrt(p)+1)):
            for k in range(p-1,limit+1,p-1):
                jumps[k] *= p
    v = [fmpq(1)]
    cells = [None]
    for k in range(1,limit+1):
        v.append(sum((-1)**(i+1)*v[k-i]/(i+1) for i in range(1,k+1)))
        cells.append(sum(comb((k-1)//2,i)*v[k-i] for i in range((k-1)//2+1)))
    return jumps,cells


def test(N, R, jumps, cells):
    n = N//2
    T = prod(jumps[:n+1])
    y = R*lcm(*range(1,N+1))
    K = 2*N.bit_length()
    low = high = fmpq(0)
    assert (T*y).q == 1
    for k in range(n,0,-1):
        b = jumps[k]
        z = T*cells[k]
        assert z.q == 1 and gcd(int(z),b) == 1
        c = -int(T*y)*pow(int(z),-1,b) % b
        if 2*c>b:
            c -= b
        y += c*cells[k]
        if k<=K:
            low += c*cells[k]
        else:
            high += c*cells[k]
        T //= b
        assert (T*y).q == 1
    distance = abs(low-(2*low.p+low.q)//(2*low.q))
    return 3*N*distance>1, 12*N*abs(high)<1


def jump_test(N, R):
    prev = lcm(*range(1,N))
    p = N//gcd(prev,N)
    if p == 1:
        return None
    value = prev*p*R
    nearest = int((2*value.p+value.q)//(2*value.q))
    return N,p,nearest % p


def beta_check(N, p, R):
    d = lcm(*range(1,N+1))
    x = R*d
    nearest = int((2*x.p+x.q)//(2*x.q))
    base = 3 if p == 2 else 2
    unit = fmpq(d//N, comb(N-1,(N-1)//2)*base**N)
    assert int(unit.p)%p and int(unit.q)%p
    if N == p:
        assert int(x.p)%p == 0 and int(x.q)%p
    scale = 1
    while int(x.q)%p == 0:
        x *= p
        scale *= p
    sign = 1 if x <= nearest*scale else -1
    assert 2*N*unit < 1
    residues = set()
    for k in range(N):
        z = x + sign*k*unit
        assert (2*z.p+scale*z.q)//(2*scale*z.q) == nearest
        residues.add(int(z.p)*pow(int(z.q),-1,N)%N)
    assert len(residues) == N


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    jumps,cells = ladder(160)
    results = []
    changes = []
    for n in range(128,161):
        R = centered(n)
        for N in (2*n,2*n+1):
            results.append(test(N,R,jumps,cells))
            change = jump_test(N,R)
            if change is not None:
                beta_check(N,change[1],R)
                changes.append(change)
    print(len(results), sum(a for a,b in results), sum(b for a,b in results))
    print(changes)
