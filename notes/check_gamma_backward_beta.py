"""Exact denominator and coefficient checks plus an independent numerical integral."""
from fractions import Fraction as F
from math import comb,lcm,gcd
import mpmath as mp


def digits(N,h,x,a):
    k = N//2
    H = [F(0)]
    for j in range(1,N):
        H.append(H[-1]+F(1,j))
    ds = [1]+[r*comb(N-1,r) for r in range(1,k+1)]
    D = [1]
    for r in range(1,k+1):
        D.append(lcm(D[-1],ds[r]))
        assert D[r] == lcm(D[r-1],N-r)
    delta = x*(H[-1]+H[h])-a
    b = [x]+[0]*k
    for r in range(k,0,-1):
        m = D[r]//D[r-1]
        assert (N-r)%m == 0
        b[r] = (int(delta*D[r])*pow(D[r]//ds[r],-1,m))%m
        delta -= F(b[r],ds[r])
        assert D[r-1]%delta.denominator == 0
    b[1] += int(delta)*ds[1]
    assert x*(H[-1]+H[h])-sum(F(b[j],ds[j]) for j in range(1,k+1)) == a


def direct(N,h,r):
    H = [F(0)]
    for t in range(1,N):
        H.append(H[-1]+F(1,t))
    coeff = {N-h-r+i: (-1)**i*comb(h+r,i)*comb(N-r+i-1,h)
             for i in range(h+r+1)}
    S = sum(coeff.values())
    A = sum(c*H[t-1] for t,c in coeff.items())
    assert S == (-1)**h*(r==0)
    assert A == (-1)**h*(H[-1]+H[h] if r==0 else -F(1,r*comb(N-1,r)))
    E = S*mp.euler-mp.mpf(A.numerator)/A.denominator+sum(c*mp.log(t) for t,c in coeff.items())
    assert 0 < E < 1/(mp.pi**2*h*N*comb(N-1,h+r))
    return E


if __name__=='__main__':
    mp.mp.dps = 70
    for N in range(4,201):
        for x,a in [(1,0),(0,1),(-11,7),(3,-13)]:
            digits(N,N//4,x,a)
    print("788 denominator checks")
    for N in range(4,35):
        for h in range(1,N):
            for r in range(N-h):
                direct(N,h,r)
    print("all coefficients through N=34")
    mp.mp.dps = 26
    for N,h,r in [(7,2,3),(9,3,0)]:
        def outer(u):
            kernel = mp.quad(lambda t:t**(h-1)/(mp.pi**2+mp.log(u*(1-t)/t)**2),[0,1])
            return u**(N-h-r-1)*(1-u)**(h+r)*kernel
        integral = mp.quad(outer,[0,1])
        rel = abs(integral/direct(N,h,r)-1)
        print(N,h,r,float(rel))
        assert rel < 1e-17
