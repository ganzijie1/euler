"""Numerical quadrature only, not an interval proof."""
import mpmath as mp
mp.mp.dps=42
theta=mp.pi/3
z=mp.exp(1j*theta)
c=mp.mpf('0.5')-1j/(2*mp.sqrt(3))
def A(u):
    x=mp.exp(u)
    return 2*mp.re(mp.e1(x)-mp.e1(z*x))
def B(u):
    x=mp.exp(u)
    return mp.euler+mp.e1(x)+2*u*mp.re(c*mp.exp(-z*x))
def test():
    r=[-90,-10,0,2,4,6]
    a0,a1=[mp.quad(lambda u:A(u)*u**k,r) for k in (0,1)]
    b=mp.quad(B,r)-6*mp.euler
    exact=mp.euler**2+theta**2+mp.euler*theta/mp.sqrt(3)
    for t,v in ((a0,theta**2),(a1,-mp.euler*theta**2),(b,exact)):
        print(mp.nstr(t,25),mp.nstr(abs(t-v),6))
        assert abs(t-v)<mp.mpf('1e-29')
if __name__=='__main__':
    test()
