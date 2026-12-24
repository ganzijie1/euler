from fractions import Fraction as Q
import mpmath as mp
mp.mp.dps = 105
pairs=[(2,32,5,-1),(6,36,2,-1),(-3,27,3,-1),(-5,25,2,-1),
       (-32,-2,1,-5),(-36,-6,1,-2),(-27,3,1,-3),(-25,5,1,-2),(-15,15,1,-1)]
def G(t):
    return mp.exp(t)*mp.re(mp.e1(t))
def X(t):
    return -mp.nsum(lambda k: (-t)**k/(k*mp.factorial(k)),[1,mp.inf])
assert len({v for x,y,r,s in pairs for v in (x,y)})==18
err = 0
for x,y,r,s in pairs:
    assert y-x==30 and Q(abs(x))**r * Q(abs(y))**s==1
    z=r*mp.exp(30)*G(x)+s*G(y)
    w=mp.exp(y)*(r*X(x)+s*X(y)-(r+s)*mp.euler)
    err=max(err,abs(z-w))
assert err<mp.mpf('1e-70')
print(mp.nstr(err,6))
