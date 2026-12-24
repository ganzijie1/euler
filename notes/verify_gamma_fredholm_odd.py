from fractions import Fraction as Q
from math import factorial, lcm, prod
from mpmath import mp
from sympy import nextprime

mp.dps = 130
for m in range(1,41):
    p = int(nextprime(16*m))
    a = list(range(1,2*m,2))
    P = prod(a)
    w = [Q((-1)**j*P**2,4**(m-1)*x*factorial(m-1-j)*factorial(m+j))
         for j,x in enumerate(a)]
    assert sum(w)==1
    assert all(sum(c*x**(2*r) for c,x in zip(w,a))==0 for r in range(1,m))
    D=lcm(*[(p*c/(2*x)).denominator for x,c in zip(a,w)])
    assert D//(D&-D)==lcm(*a)
    err=mp.fsum(mp.mpf(c.numerator)/c.denominator*p/(2*x)*(
        mp.loggamma(1-mp.mpf(x)/p)-mp.loggamma(1+mp.mpf(x)/p)) for x,c in zip(a,w))-mp.euler
    q=mp.fprod(mp.mpf(x*x)/(p*p-x*x) for x in a)
    assert 0<(-1)**(m-1)*err<mp.zeta(2*m)*q
    assert abs(err)*D<mp.exp(-m)
    if m%10==0:
        print(m,p,D.bit_length(),mp.nstr(abs(err)*D,8))
