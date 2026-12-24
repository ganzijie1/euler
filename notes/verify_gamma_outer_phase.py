from flint import arb,ctx
import mpmath as mp
mp.mp.dps=48
def saddle(n):
    R=mp.root(16*n*n,3)
    def point(k):
        z=R*mp.expj(2*k*mp.pi/3)
        def f(j):
            fun=mp.loggamma if j==0 else lambda x:mp.psi(j-1,x)
            return ((-1)**j*(2*fun(n-z)-4*fun(2*n+1-z))-3*fun(1+z)
                    +[2j*k*mp.pi*z,2j*k*mp.pi,0][j])
        for _ in range(10):
            z-=f(1)/f(2)
        return f(0),f(2)
    x,y=point(0)
    a,b=point(1)
    return mp.im(mp.exp(a-x+9*R/2)*mp.sqrt(y/b))
ctx.prec=16000
for n in (400,800,1200,1600,2000,3000,5000):
    w=arb(1)
    d=-2*arb(n).digamma()-3*arb(1).digamma()+4*arb(2*n+1).digamma()
    a=b=arb(0)
    for j in range(n):
        a+=w
        b+=w*d
        if j+1<n:
            w=w*(2*n-j)**4/((j+1)**3*(n-j-1)**2)
            d+=arb(2)/(n-j-1)-arb(3)/(j+1)-arb(4)/(2*n-j)
    R=arb(16*n*n).root(3)
    pred=(3*arb(3).sqrt()*R/2-2*arb.pi()/3).sin()
    obs=b/a*(9*R/2).exp()/(4*arb.pi())
    refined=saddle(n)
    print(n,obs.str(8),pred.str(8),mp.nstr(refined,9))
    if n>=1200:
        assert abs(obs-arb(str(refined)))<1/R
