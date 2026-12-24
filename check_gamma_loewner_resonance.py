"""Locate the first resonance by exact integer sign tests."""
from math import sqrt, pi
from flint import fmpz, arb,ctx


def transfer(l,r,den=1):
    u,v = 2,1
    for j in range(l):
        t = (r+j*den)*(2*r+j*den)
        u,v = t*u-r*(r+j*den)*v,r*r*u+(t-r*r)*v
    return u,v


def pole(l,den):
    a,b = int(.46*l*l)*den,int(.63*l*l)*den
    sign = transfer(l,a,den)[1]
    assert sign*transfer(l,b,den)[1]<0
    while b-a>1:
        m = (a+b)//2
        if transfer(l,m,den)[1]*sign>0:
            a = m
        else:
            b = m
    return a/den


if __name__=='__main__':
    ctx.prec = 128
    for l in (30,60,120,240,480):
        R = pole(l,2**22)
        r = 2*round(R/2)
        u,v = transfer(l,r)
        d = r-R
        ratio = float(arb(fmpz(u))/arb(fmpz(r*v)))
        print(l,R,(R-sqrt(3)/pi*l*l)/l,d*ratio,3*sqrt(3)/pi)
