import mpmath as mp
from math import comb

mp.mp.dps=55
def check(a,b):
    assert abs(a-b)<mp.mpf("1e-40"),(a,b)

def F(b,k,t):
    return (mp.expm1(k*t)*mp.besseli(0,2*b*t)+(mp.besseli(0,2*b*t)-1))/t

def scaled(x):
    return mp.besseli(0,x)*mp.exp(-x) if x<200 else mp.hyp1f1(mp.mpf('0.5'),1,-2*x)

for a in (mp.mpf("0.5"),mp.mpf(1),mp.mpf(2)):
    u=mp.quad(lambda x: mp.exp(x)*mp.besseli(0,2*mp.sqrt(a*x))*mp.log(a/x),[0,a])
    check(mp.exp(a)*u,mp.fsum((comb(2*n,n)-1)*a**n/(n*mp.fac(n)) for n in range(1,150)))
    print("log integral",a,mp.nstr(u,20),flush=True)

for b in (mp.mpf(0),mp.mpf(1)/3,mp.mpf(1)/2,mp.mpf(9)/10,mp.mpf(1)):
    def g(v):
        x=1/(v*v)
        return 2*mp.exp(-(1-b)**2*x)*scaled(2*b*x)/v
    u=mp.quad(g,[0,mp.mpf("0.1"),1])
    check(u,-mp.euler-mp.quad(lambda t:F(b,-1-b*b,t),[0,1]))
    print("tail",mp.nstr(b,5),mp.nstr(u,20),flush=True)
