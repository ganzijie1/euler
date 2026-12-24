"""Independent floating-point checks of Gamma weights and the Fourier series."""
import mpmath as mp
from math import gcd
mp.mp.dps=65

def check(k,q,A):
    assert 0<k<q and gcd(A,q)==1
    x=mp.mpf(k)/q
    w=2*mp.pi*x
    J=mp.fsum(w*mp.sinpi(2*x*j)*((A*j)%q-j)/(q*(A-1)) for j in range(1,q))
    r=k*pow(A,-1,q)%q
    cot=lambda t:mp.cot(mp.pi*t)
    assert abs(J-w/(2*(A-1))*(cot(x)-cot(mp.mpf(r)/q)))<mp.mpf('1e-55')
    if k%A==0:
        assert abs(J-w/(2*(A-1))*(cot(x)-cot(x/A)))<mp.mpf('1e-55')
    if 3*k<=q:
        S=mp.fsum(w*mp.sinpi(2*x*j)*mp.loggamma(mp.mpf(j)/q) for j in range(1,q))
        C=w/2*cot(x)
        R=C*(mp.euler+mp.log(2*mp.pi))+2*mp.fsum(v*x**(2*j) for j,v in coeff)
        assert abs(S-R-mp.log(x)-C*mp.log(q))<mp.mpf('1e-50')

coeff=[(j,mp.harmonic(2*j-1)*mp.zeta(2*j)+mp.zeta(2*j,derivative=1))
       for j in range(1,61)]
count=0
for q in (7,11,13,25,37):
    for A in range(2,7):
        if gcd(q,A)==1:
            for k in range(1,q):
                check(k,q,A)
                count+=1
print(count,'cotangent samples passed, including all series checks with 3k<=q')

