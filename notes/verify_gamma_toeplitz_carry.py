from math import gcd
from fractions import Fraction as F
import mpmath as mp

def verify(p,b):
    q=p**2
    M=q*q
    def log(x):
        t=pow(x,p-1,M)-1
        return sum((-1)**(i-1)*t**i*pow((p-1)*i,-1,M) for i in range(1,4))%M
    def t(b):
        out=0
        for a in range(1,(q+1)//2):
            if a%p:
                j=2*a*b%q
                out+=4*j*(log(j)-1)-2*q*log(j)
        return out%M
    target=sum(-4*sum(log(k) for k in range(1,(j*pow(2*b,-1,q))%q) if k%p) for j in range(1,b))
    assert (t(b)-b*t(1)-(p-1)*b*log(b)-q*target)%M==0
    def g(x):
        return mp.loggamma(x)-mp.loggamma(1-x)
    def T(u):
        return 2*q*sum(g(mp.mpf(2*u*j%q)/q) for j in range(1,(q+1)//2))
    def beta(u):
        return mp.euler-mp.quad(lambda x:(1-2*u*mp.tanh(x/(2*u))/x)/mp.expm1(x),[0,1,mp.inf])
    val=b*(mp.log(mp.pi/2)-beta(1/mp.mpf(b)))+b*(beta(mp.mpf(q)/b)-beta(q))/q
    assert abs((T(b)-b*T(1))/q-val)<mp.mpf('1e-30')
    for v in range(1,2*b,2):
        if gcd(v,b)>1:
            continue
        def W(c):
            return 4*sum((2*c*j)%b for j in range(1,(b+1)//2))-b*(b-1)
        if b%2:
            assert 2*sum((v*j)%(2*b) for j in range(1,b))==2*b*(b-1)+2*W(v*pow(2,-1,b))-W(v)
    print(p,b,'passed')

if __name__=='__main__':
    mp.mp.dps=45
    for p in (5,7,11,13,17,19,31):
        for b in range(2,p):
            if (p-1)%(2*b)==0:
                verify(p,b)
