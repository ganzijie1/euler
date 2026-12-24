"""Exact simultaneous cancellation in the top prime interval."""
from fractions import Fraction as F
from math import comb, factorial, log, lcm
from notes.gamma_sondow_cone import prime


def construct(n, L, start=None):
    r = n//2
    M = 2*n+r
    assert M % 2 == 0 and not prime(M-1) and 3 <= L < r
    H = [F()]
    for i in range(1,n+1):
        H.append(H[-1]+F(1,i))
    X,Y,W = [0],[F()],[F()]
    for i in range(L+1):
        a = comb(n,i)**2
        X.append(X[-1]+a)
        Y.append(Y[-1]+a*(H[i]+H[n]-H[n-i]))
        W.append(W[-1]+2*a*(H[n-i]-H[i]))
    c = [F(1)]+[F()]*L
    if start is not None:
        assert start % 2 == 0 and not prime(start+1)
    rows = [t for t in range(3,L+1,2) if prime(M-t if start is None else start+t)]
    for t in rows:
        c[t-1] = -sum(c[j]*Y[t-j+1] for j in range(t-1))/Y[2]
        c[t] = -sum(c[j]*X[t-j+1] for j in range(t))
    for t in rows:
        assert sum(c[j]*W[t-j+1] for j in range(t+1)) == 0
    scale = lcm(*(v.denominator for v in c))
    assert all(factorial(2*j)*(n*(n+1))**j % v.denominator == 0
               for j,v in enumerate(c))
    result = [int(v*scale) for v in c]
    result.append(1+sum(abs(v) for v in result))
    return result, rows


def both(n, L):
    r = n//2
    s = r-3*L-5
    first, last = n+s+1, 2*n+r
    assert s >= 0 and first > last//2 and n % 12 == 4 and L % 2 == 0
    low, left = construct(n,L,first)
    high, right = construct(n,L)
    c = low[:-1]+[0]*(r-s-2*L-1)+high[:-1][::-1]
    assert len(c) == r-s+1
    c[L+1] = 4**(L+1)*(1+sum(map(abs,c)))
    assert sum(c) > 0
    # Independently compute the original log weights as scaled integers.
    d = lcm(*range(1,n+1))
    H = [0]
    for i in range(1,n+1):
        H.append(H[-1]+d//i)
    W = [0]
    a = 1
    for i in range(n):
        W.append(W[-1]+2*a*(H[n-i]-H[i]))
        a = a*(n-i)**2//(i+1)**2
    for start in (first,last-L):
        for p in range(start,start+L+1):
            if prime(p):
                assert sum(v*W[p-n-s-j] for j,v in enumerate(c)
                           if 1 <= p-n-s-j <= n) == 0
    print(n,L,s,len(left),len(right),round(log(sum(map(abs,c)))/n,5))


if __name__ == '__main__':
    for n,L in [(100,16),(1000,40),(4000,80),(10000,140)]:
        c,rows = construct(n,L)
        print(n,L,len(rows),round(log(sum(map(abs,c)))/n,5))
        both(n,6 if n == 100 else L)
