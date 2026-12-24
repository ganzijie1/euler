"""Exact rational roots, complex saddle comparison at high precision."""
from fractions import Fraction as F
from math import factorial, log, lcm, comb
import mpmath as mp


def block(n,b):
    a=b-1
    m=(b*n+b-1)//a
    L=lcm(*range(1,m+1))
    h=[0]
    for j in range(1,m+1):
        h.append(h[-1]+L//j)
    f=factorial(m)
    for j in range(b):
        M=b*n+j
        d=num=0
        for u in range((-j)%b,M//a+1,b):
            v=(M-a*u)//b
            z=f//(factorial(u)*factorial(v))
            d+=z
            num+=z*(b*h[u]-a*h[v])
        yield F(num,d*L)


def verify(n,b):
    mp.mp.dps=n//4+180
    a=mp.mpf(b-1)/b
    x=mp.findroot(lambda x:x+a*x**a-n,n*0.9)
    y=x**a
    delta=2*mp.pi/b
    z=mp.findroot(lambda z:x*mp.exp(1j*z)+a*y*mp.exp(1j*(a*z-delta))-n,0)
    f=x*mp.exp(1j*z)+y*mp.exp(1j*(a*z-delta))-1j*n*z
    scale=4*mp.pi*mp.exp(f.real-x-y)
    vals=list(block(n,b))
    errors=[(mp.mpf(r.numerator)/r.denominator-mp.euler)/scale for r in vals]
    gap=max(abs(t-mp.sin(f.imag-j*delta)) for j,t in enumerate(errors))
    print(n,b,'normalized extrema',float(min(errors)),float(max(errors)),
          'max discrepancy',float(gap),'log denom/n',round(min(log(r.denominator)/n for r in vals),5))
    assert min(errors)<0<max(errors)


if __name__=='__main__':
    for n,b in [(200,5),(400,6),(800,7),(1600,8),(2500,9)]:
        verify(n,b)
