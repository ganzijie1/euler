"""Test the finite interval criterion by integer arithmetic and continued fractions."""
from fractions import Fraction
from math import isqrt
from flint import fmpq, fmpz


def test(N):
    t = isqrt(N)
    assert t*t == N
    q,s,prev_q,prev_s,f = map(fmpz, (2,1,1,0,1))
    data = []
    for n in range(1,N+t):
        q,prev_q = 2*(n+1)*q-n*n*prev_q,q
        s,prev_s = 2*(n+1)*s-n*n*prev_s,s
        f *= n+1
        if n+1>=N:
            data.append((q,s,f))
            assert 0<s<q
    A,B,H = fmpq(0),fmpq(1),fmpq(0)
    fac = fmpz(1)
    for m in range(1,t+1):
        H += fmpq(1,m)
        fac *= m
        A += H/fac
        B += fmpq(1,fac)
        q,s,f = data[m]
        q1,_,f1 = data[1]
        if m>=2 and fac*f>64*(N+m)*q and 8*(q1+f1)*t*2**(m-1)<f1*t**(m-1):
            break
    else:
        raise ValueError('increase N')
    lo,hi = fmpq(0), fmpq(1)
    for q,s,f in data[:m+1]:
        center = (A-fmpq(s,q))/B
        radius = fmpq(f,8*(N+m)*q)/B
        assert lo<center-radius<center+radius<hi
        lo,hi = center-radius,center+radius
    assert 0<lo<hi<1 and (hi-lo)*4**t<1
    mid = (lo+hi)/2
    candidate = Fraction(int(mid.p),int(mid.q)).limit_denominator(2**t)
    c = fmpq(candidate.numerator,candidate.denominator)
    passed = not lo<c<hi
    assert passed == any(8*(N+m)*abs(q*(A-c*B)-s)>=f for q,s,f in data[:m+1])
    print('N',N,'m',m,'B=2^',t,'no fraction inside',passed)


for root in (50,64,80,100,128):
    test(root**2)
