"""Least denominators in two exterior windows, using exact fractions."""
from fractions import Fraction as F
from math import factorial, gcd, isqrt
from notes.gamma_laguerre_interval import dyadic, minimum


def windows(a, b, L):
    w = F(1, L)
    assert 0 < b-a < w*w/4
    return minimum(a-w, a-w/2), minimum(b+w/2, b+w)


def total(a,b,L):
    l,r = windows(a,b,L)
    return l.denominator + r.denominator


def test_defect():
    count = 0
    for j in range(4, 8):
        L = factorial(j)
        M = (j+1)*L
        eps = F(1,16*M*M)
        for d in range(2, 60):
            if 2*d*d > L:
                break
            for c in range(1,d):
                if gcd(c,d) != 1:
                    continue
                a,b = F(c,d)-eps, F(c,d)+eps
                D = (j+1)*total(a,b,L)-total(a,b,M)
                assert -2*d < D < 2*(j+1)*d
                count += 1
    print('defect controls',count)


def run_controls():
    count = 0
    for j in (12, 16, 26):
        L = factorial(j)
        for length in (5, 6, 10):
            M = factorial(j+length)
            eps = F(1,16*M*M)
            for d in (3, 97, 7777):
                for sign in (-1,1):
                    t = F(d//2,d)
                    x = t+F(sign,10*M)
                    a,b = x-eps,x+eps
                    S = total(a,b,L)
                    for i in range(j+1,j+length+1):
                        prev,S = S,total(a,b,factorial(i))
                        D = i*prev-S
                        assert D <= 0 or D*D <= i*factorial(i)
                    z = max(windows(a,b,M),key=lambda r:r.denominator)
                    p,q = z.as_integer_ratio()
                    v = pow(p,-1,q)
                    u = (p*v-1)//q
                    parent = F(u,v) if 2*v <= q else F(p-u,q-v)
                    assert parent == t and parent.denominator <= isqrt(90000*L)
                    assert (d*x-t.numerator)**2*M*M < 160000*L
                    count += 1
    print('run controls',count)


def controls():
    L = factorial(12)
    eps = F(1, 16*L*L)
    count = 0
    for d in range(2, 101):
        if L % (d*d):
            continue
        for c in range(1, d):
            if gcd(c,d) != 1:
                continue
            t = F(c,d)
            l,r = windows(t-eps,t+eps,L)
            u = pow(c,-1,d)
            assert l.denominator == L//d + u
            assert r.denominator == L//d + d-u
            assert F(l.numerator+r.numerator,l.denominator+r.denominator) == t
            count += 1
    print('rational controls',count)


if __name__ == '__main__':
    controls()
    test_defect()
    run_controls()
    h = 3
    a,b = dyadic(h)
    for j in range(6, 42):
        L = factorial(j)
        while 4*L*L*(b-a) >= 1:
            h += 1
            a,b = dyadic(h)
        S = total(a,b,L)
        if j > 6:
            D = j*previous-S
            if D > 0 and D*D > 2*j*L:
                print('positive threshold', j-1, D)
        previous = S
        if j <= 40:
            print(j,h,S,S % 2,(S*S >= 8*L))
