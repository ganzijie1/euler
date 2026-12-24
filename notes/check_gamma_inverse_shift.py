from math import comb, factorial
from fractions import Fraction as F
import mpmath as mp


def test(d,a):
    xs=range(a,a+d+1)
    cs=[(-1)**i*comb(d,i)*x**d for i,x in enumerate(xs)]
    b=factorial(d)
    assert sum(cs)==b
    for j in range(1,d+1):
        assert not sum(F(c,x**j) for c,x in zip(cs,xs))
    for t in (1,7,137):
        u,v=1,0
        den=1
        for x in xs:
            u,v=x*u-t*v,t*u+x*v
            den*=x*x+t*t
        assert sum(F(c*t*t,x*x+t*t) for x,c in zip(xs,cs)) == F((-1)**(d//2)*b*t**(d+1)*v,den)
    with mp.workdps(100+10*d):
        def h(x):
            return mp.harmonic(x)-mp.mpf('0.5')/x
        value=mp.fsum(c*k*(h(i)+h(j)-h(i*j)) for c,i in zip(cs,xs) for k,j in zip(cs,xs))
        error=b*b*mp.euler-value
        lead=(-1)**(d//2)*4*b*b*(d+1)*factorial(d+1)/(2*mp.pi*a)**(d+2)
        assert abs(error/lead-1)<1/d
        print(d,mp.nstr(error,8),mp.nstr(error/lead,10))


if __name__=='__main__':
    for d in (4,6,8,10,12,16,20):
        test(d,d**3)
