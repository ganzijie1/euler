"""Check the rescaled p-adic harmonic step functions at grid jumps."""
from fractions import Fraction as F
from math import gcd


def vp(x,p):
    if not x:
        return 10**6
    a,b = x.numerator,x.denominator
    j = 0
    while a%p==0:
        a //= p
        j += 1
    while b%p==0:
        b //= p
        j -= 1
    return j


def harmonic(n,r):
    return sum((F(1,i**r) for i in range(1,n+1)),F(0))


def scaled(u,p,j,r,k):
    return p**(k*r)*harmonic(int(u*(2**j)*p**k),r)


def layers(u,p,j,r,k):
    return sum(F(p)**(b*r)*sum(F(1,a**r)
                               for a in range(1,int(u*2**j*F(p)**b)+1) if a%p)
               for b in range(-5,k+1))


if __name__=='__main__':
    count = 0
    for p in (3,5,7):
        for j0 in range(3):
            for b in (0,1,2):
                a = next(i for i in range(2**j0*p**b,2**j0*p**b+8)
                         if gcd(i,2*p)==1)
                z = F(a,2**j0*p**b)
                shift = F(1,16*p**(b+1))
                for j in range(3):
                    for r in range(1,4):
                        left,right = (scaled(t,p,j,r,b+1) for t in (z-shift,z+shift))
                        assert right == layers(z+shift,p,j,r,b+1)
                        assert right-left == (F(p**b,2**(j-j0)*a)**r if j>=j0 else 0)
                        assert vp(right-left,p)==(r*b if j>=j0 else 10**6)
                        count += 1
    print(count)
