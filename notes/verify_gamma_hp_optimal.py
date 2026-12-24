"""Check the sign and size of the leading saddle term against exact HP sums."""
from flint import arb, ctx, fmpz, fmpq
from math import log
import mpmath as mp
mp.mp.dps=40

def check(n,a):
    ctx.prec=5*n+128
    D=fmpz(1)
    for j in range(1,n+1):
        D=D.lcm(j)
    H=[fmpz(0)]
    for j in range(1,n+1):
        H.append(H[-1]+D//j)
    w=fmpz(1)
    Q=P=fmpz(0)
    for j in range(n+1):
        Q+=w
        P+=w*(a*H[n-j]-(a-1)*H[j])
        w=w*(n-j)**a//(j+1)**(a-1)
    R=fmpq(P,D*Q)
    E=arb(R)-arb.const_euler()
    assert E.rel_accuracy_bits()>160
    err=mp.mpf(E.mid().str(36,radius=False))
    def f(z):
        return -(a-1)*mp.loggamma(1+z)-a*mp.loggamma(n+1-z)
    def fp(z):
        return -(a-1)*mp.digamma(1+z)+a*mp.digamma(n+1-z)
    def curv(z):
        return (a-1)*mp.psi(1,1+z)+a*mp.psi(1,n+1-z)
    x=mp.findroot(fp,n/(1+n**(-1/a)))
    z=mp.findroot(lambda z:fp(z)+2j*mp.pi,x+2j*mp.pi/curv(x))
    g=f(z)+2j*mp.pi*z-f(x)
    scaled=err/(4*mp.pi*mp.exp(g.real))
    prediction=(mp.exp(1j*g.imag)*mp.sqrt(curv(x)/curv(z))).imag
    print(n,a,*(round(float(v),7) for v in (scaled,prediction,log(int(R.q))/log(int(Q)))))
    assert abs(scaled-prediction)<0.01

for n,a in [(300,7),(1000,8),(3000,9),(10000,10)]:
    for h in range(2):
        check(n+h,a)
