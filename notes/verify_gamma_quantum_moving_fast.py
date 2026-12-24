"""Exact coefficient recursion for the three moving Bessel arguments."""
from math import gcd, log, lcm


def rows(n, k, L):
    a,b,c = 1,0,0
    u,v,w = 0,0,0
    yield a,u
    for d in range(1,n+1):
        e = d*d
        bc = d*(c+4*b)
        b,c = d*a+bc//d, 4*d*a+bc//d
        # The ij moment picks up (k+2-k)*L times its unmarked value.
        uv = d*(w+4*v)+2*L*(bc//d)
        vnew = e*u+uv+L*k*b
        wnew = 4*e*u+uv+L*(2-k)*c
        assert (b+c)%d == 0
        a = (b+c)//d
        assert vnew%d == wnew%d == 0
        v,w = vnew//d,wnew//d
        assert (v+w)%d == 0
        u = (v+w)//d
        yield a,u


def fast(k):
    n = 11 << k
    m = n//2
    L = lcm(*range(1,n+1))
    H = sum(L//j for j in range(1,m+1))
    Hm = H
    # Weight at h=m and d=0.
    from math import factorial
    scale = (factorial(n)//factorial(m))**2
    A = B = 0
    for d,(a,u) in enumerate(rows(n,k,L)):
        if d%2:
            continue
        h = (n-d)//2
        B += scale*a
        A += scale*(u-H*a)
        if h:
            H -= L//h
            scale,rem = divmod((scale*h*h) << (2*k-4),((d+1)*(d+2))**2)
            assert not rem
    g = gcd(A,L*B)
    assert B & -B == 1 << n
    assert g & -g == 1 << (n+1)
    if k >= 6:
        tail = A+Hm*B
        assert (tail & -tail) == 1 << (n+k+3+3*k-7)
    print(k, round(log(L*B//g)/(1<<k),4),g//(g & -g))
    return A, L*B


if __name__ == "__main__":
    prev = None
    for k in range(4,11):
        a,b = fast(k)
        if k >= 8:
            c,d = prev
            top = 2*a*d-c*b
            assert (top & -top).bit_length()-(b*d & -(b*d)).bit_length()+k-1 == 3*(k-1)-1
        prev = a,b
