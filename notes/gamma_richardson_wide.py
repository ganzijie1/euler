"""Exact reduced denominators and prime tails for the full [m,2m] filter."""
from math import atan, lcm, log, log1p, pi, prod
from flint import fmpq
from sympy import primerange


def rate():
    lo,hi = 0.1,1.0
    for _ in range(60):
        x = (lo+hi)/2
        if pi+atan(2/x)-atan(1/x)<1/x:
            lo = x
        else:
            hi = x
    return x,2*log1p(4/x**2)-log1p(1/x**2)


def approximation(m):
    I = range(m,2*m+1)
    a = {i:prod(fmpq(i*i,i*i-j*j) for j in I if j!=i) for i in I}
    assert sum(a.values())==1
    M = 4*m*m
    tail = [fmpq(0) for _ in range(M+2)]
    for i in I:
        tail[i] += 2*a[i]
        for j in I:
            tail[i*j] -= a[i]*a[j]
    D = lcm(*(int(v.q) for v in a.values()))
    assert lcm(*(int(v.q) for v in tail))==D**2
    R = fmpq(0)
    for t in range(M,0,-1):
        R -= tail[t]/(2*t)
        tail[t] += tail[t+1]
        R += tail[t]/t
    assert tail[1]==1
    return R,D,tail


def check(m):
    R,D,tail = approximation(m)
    M = 4*m*m
    Q = int(R.q)
    small = Q
    lost = []
    for p in primerange(4*m+1,M+1):
        residue = sum(tail[k*p]/k for k in range(1,M//p+1))
        cancels = int(residue.p)%p==0
        assert cancels==(Q%p!=0)
        if cancels:
            lost.append(p)
        else:
            small //= p
            assert small%p
    assert (2*D**2*lcm(*range(1,M+1)))%Q==0
    return log(Q)/m,log(Q)/M,lost,2*log(D)/m,log(small)/m


if __name__ == '__main__':
    print(rate())
    for m in (8,16,32,64,100):
        print(m,check(m),flush=True)
