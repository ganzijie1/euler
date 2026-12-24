from fractions import Fraction as F
from math import gcd


def block(p,j):
    return sum(F(1,p*j+i) for i in range(1,p))


def G(p,j):
    return block(p,2*j)+block(p,2*j+1)-block(p,j)


def v(p,x):
    assert x and x.denominator%p
    a=x.numerator
    h=0
    while a%p==0:
        a//=p
        h+=1
    return h


def D(j):
    return (2*j+1)*(2*j+2)


def direct():
    H=[F(0)]
    for i in range(1,1801):
        H.append(H[-1]+F(1,i))
    for p in (2,3,5,7,11,13,17,19,23,29,31):
        def T(j,n):
            return H[n*j]-H[n*(j+1)]-H[2*n*j]+H[2*n*(j+1)]
        for j in range(1,29):
            assert T(j,1)==F(1,D(j))
            assert T(j,p)-T(j,1)/p==G(p,j)
        print(p,min(v(p,G(p,j)) for j in range(1,29)))


def orbit():
    u,w=15,11
    for h in range(14):
        j,l=(w-3)//4,(u-3)//4
        assert 15*D(l)==28*D(j)
        assert v(2,15*G(2,j)-28*G(2,l))==0
        for _ in range(2):
            u,w=41*u+56*w,30*u+41*w
        assert u%4==w%4==3
    print('Pell pairs checked',14)


if __name__=='__main__':
    direct()
    orbit()
