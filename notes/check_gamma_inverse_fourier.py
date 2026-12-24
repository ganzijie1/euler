from math import comb, factorial
from mpmath import mp

mp.dps=95


def test(d, a):
    xs=range(a,a+d+1)
    c=[(-1)**j*comb(d,j)*x**d for j,x in enumerate(xs)]
    b=factorial(d)**2
    def h(n,r):
        return mp.harmonic(n)-mp.mpf('0.5')/n if r==1 else -mp.zeta(r,n+1)-mp.mpf('0.5')/n**r
    def linear(r):
        return mp.fsum(x*y*(h(i,r)+h(j,r)-h(i*j,r)) for x,i in zip(c,xs) for y,j in zip(c,xs))
    err=b*mp.euler-linear(1)
    def single(t):
        v=mp.mpc(1)
        for x in xs:
            v/=x-1j*t
        return (-1)**(d//2)*factorial(d)*t**(d+1)*v.imag
    def kernel(t):
        return 2*factorial(d)*single(t)-mp.fsum(x*single(t/i) for x,i in zip(c,xs))
    def compare(r):
        if r==0:
            target=err
        else:
            target=linear(2*r+1)*(-1)**(r+1)*factorial(2*r)/(2*mp.pi)**(2*r)
        with mp.workdps(40):
            def f(t):
                q=mp.exp(-2*mp.pi*t)
                z=-mp.expm1(-2*mp.pi*t)
                p=[1/z,(1+q)/z**3,(1+11*q+11*q*q+q**3)/z**5][r]
                return 2*kernel(t)*q*p/t
            result=mp.quad(f,[0,1,4,mp.inf])
            assert mp.almosteq(result,target,rel_eps=mp.mpf('1e-23')), (r,target,result)
    for r in range(3):
        compare(r)
    return mp.nstr(abs(linear(3)/(2*mp.pi**2*err)-1),7)


if __name__=='__main__':
    for d in (4,6,8):
        print(d,test(d,d**3),flush=True)
