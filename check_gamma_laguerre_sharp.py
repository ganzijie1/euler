"""Check local two-node spacing and the leading quadrature bound."""
from math import pi, sqrt, floor, ceil
from scipy.special import eval_genlaguerre
from scipy.optimize import brentq


def check(n, a, side, sign):
    h = pi/sqrt(n)
    center = 1 + sign*h/2
    shift = (a/2+0.25)*pi
    phase = (2*sqrt((n+side*22)*center)-shift)/pi
    j = ceil(phase) if side>0 else floor(phase)
    m = round(((j*pi+shift)/2)**2/center)
    assert side*(m-n)>=20
    f = lambda x: eval_genlaguerre(m,a,x)
    xl = brentq(f,center-.95*h,center)
    xr = brentq(f,center,center+.95*h)
    weight = lambda x: 0.5*(x+1)*(x-1)**2/x
    return ((xr-xl)/h, (xr+xl-2*center)/(2*h),
            (weight(xl)+weight(xr))/(2*h*h))


for n in [10000,40000,160000,640000]:
    tests = [check(n,a,side,sign) for a,side in [(0,1),(1,1),(19,-1)]
             for sign in [-1,1]]
    print(n, *(round(max(abs(r[k]-t) for r in tests),8)
              for k,t in enumerate([1,0,.5])))
