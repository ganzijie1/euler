"""Local denominator tests for the unmodified Richardson grid."""
from math import isqrt, prod
from notes.gamma_richardson_wide import approximation


def split(n,p):
    assert n
    v = 0
    while n%p==0:
        n //= p
        v += 1
    return v,n


def local(m,p,digits=12):
    I = range(m,2*m+1)
    weights = []
    for i in I:
        u,x = split(i**(2*m),p)
        v,y = split(prod(i*i-j*j for j in I if i!=j),p)
        weights.append((u-v,x,y))
    d = -min(t[0] for t in weights)
    mod = p**digits
    a = [p**(v+d)*x*pow(y,-1,mod)%mod for v,x,y in weights]
    M = 4*m*m
    h = 0
    while p**(h+1)<=M:
        h += 1
    h += int(p==2)
    H = 0
    F = [0]
    for n in range(1,M+1):
        v,u = split(2*n,p)
        term = p**(h-v)*pow(u,-1,mod)%mod
        F.append((H+term)%mod)
        H = (H+2*term)%mod
    z = sum(x*(2*p**d*F[i]-sum(y*F[i*j] for j,y in zip(I,a)))
            for i,x in zip(I,a))%mod
    assert z, (m,p,"increase precision")
    loss = split(z,p)[0]
    return max(0,2*d+h-loss),loss


def fourth_check(k):
    from itertools import combinations_with_replacement
    from math import factorial
    from collections import Counter
    m = 1 << k
    I = range(m,2*m+1)
    d = 2*m-3-k
    b = {}
    for i in I:
        v,u = split(prod(i*i-j*j for j in I if j!=i),2)
        w,x = split(i**(2*m),2)
        b[i] = 2**(d+w-v)*x*pow(u,-1,8)%8
    # 2^(4k+5) F(n) modulo 8: only the largest two harmonic
    # denominator levels and the endpoint correction can survive.
    def term(n):
        v,u = split(2*n,2)
        return 2**(4*k+5-v)*pow(u,-1,8)%8
    def scaled(n):
        return (sum(2*term(j) for j in range(8*m**4,n+1,8*m**4))-term(n))%8
    z = 0
    for inds in combinations_with_replacement(I,4):
        mult = 24//prod(factorial(c) for c in Counter(inds).values())
        z -= mult*prod(b[i] for i in inds)*scaled(prod(inds))
    threshold = isqrt(isqrt(8*m**4))
    assert z%8==4*int(threshold%4 in (1,2))
    return m,threshold%4,z%8


def dyadic_check(k):
    m = 1 << k
    threshold = isqrt(2*m*m)
    parity = ((threshold+1)//2)%2
    exponent,loss = local(m,2)
    assert exponent<=4*m-5
    assert (exponent==4*m-5)==bool(parity)
    return k,threshold%4,exponent,loss


if __name__ == '__main__':
    for k in range(2,6):
        print(fourth_check(k))
    for k in range(2,9):
        print(dyadic_check(k))
    rows = []
    for m in range(8,101):
        data = [local(m,p) for p in (2,3,5)]
        if m in (8,16,32,64,100):
            R,D,_ = approximation(m)
            assert [split(int(R.q),p)[0] for p in (2,3,5)]==[v for v,_ in data]
        rows.append(data)
    print([max(row[i][1] for row in rows) for i in range(3)])
    print(rows[-1])
