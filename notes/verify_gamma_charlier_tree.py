import mpmath as mp
from verify_gamma_charlier import approximant

mp.mp.dps=110
data=[]
for n in range(1,161):
    a=approximant(n)
    r=mp.mpf(a.numerator)/a.denominator
    data.append((n,mp.mpf(n)**n/mp.factorial(n),r))
for x in map(mp.mpf,['0.05','0.1','0.2','0.3','0.4']):
    y=mp.findroot(lambda t:t-x*mp.exp(t)*(1-t),x)
    j=mp.quad(lambda s:(1-x*mp.exp(-s))/((s+x*mp.exp(-s))*(s+1)),[0,1,mp.inf])
    i=mp.quad(lambda t:1/(x*mp.exp(t)-t),[0,y])
    er=sum(f*x**n*(r-mp.euler-mp.log(n)) for n,f,r in data)
    print(x,mp.nstr(er-j+i,5))
    assert abs(er-j+i)<mp.mpf('1e-28')
    if x<mp.mpf('0.2'):
        t=-mp.lambertw(-x)
        g=sum(f*x**n*(r-mp.harmonic(n)) for n,f,r in data)
        assert abs(g+mp.log(t)/(1-t)+i)<mp.mpf('1e-60')
