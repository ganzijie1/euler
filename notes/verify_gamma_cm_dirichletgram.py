from fractions import Fraction as Q
from math import gcd
import mpmath as mp
from sympy import nextprime

def ded(a,b):
    a%=b
    if b==1:
        return Q(0)
    assert gcd(a,b)==1
    return Q(a*a+b*b+1,12*a*b)-Q(1,4)-ded(b,a)

def direct(a,b):
    return Q(sum((2*j-b)*(2*(a*j%b)-b) for j in range(1,b)),4*b*b)

def run():
    mp.mp.dps=45
    for p in (17,101):
        for a in range(1,p):
            assert direct(a,p)==ded(a,p)
    s=mp.diff(lambda x:mp.log(mp.zeta(x)),2,2)
    print('S and threshold',mp.nstr(s,15),mp.nstr(mp.pi**2/3*(1+mp.euler**2/s),15))
    for p in [int(nextprime(10**r)) for r in [6,9,12,15]]:
        err=0
        K=min(32,int(p**(1/8)))
        for k in range(1,K+1):
            for l in range(1,K+1):
                d=ded(l*pow(k,-1,p),p)
                gram=4*p*p*mp.mpf(d.numerator)/d.denominator/(p-1)*mp.tan(k*mp.pi/p)*mp.tan(l*mp.pi/p)
                err=max(err,abs(gram-mp.pi**2/3*gcd(k,l)**2))
        print(p,K,mp.nstr(err,8))
if __name__=='__main__':
    run()
