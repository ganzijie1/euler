from fractions import Fraction as Q
from math import factorial, comb, lcm
from mpmath import mp
from sympy import primerange

mp.dps = 200
count = 0
for p in primerange(5,205):
    m=(p-1)//2
    c=[Q((-1)**(j-1)*comb(2*m,m-j),j*comb(2*m,m)) for j in range(1,m+1)]
    D=lcm(*range(1,2*m+1))
    assert lcm(*[(p*x).denominator for x in c])==D
    w=[int(p*D*x) for x in c]
    assert 2*sum((j+1)*x for j,x in enumerate(w))==p*D
    z=mp.fsum(x*(mp.loggamma(1-mp.mpf(j)/p)-mp.loggamma(1+mp.mpf(j)/p))
              for j,x in enumerate(w,1))
    err=(-1)**(m-1)*(z-D*mp.euler)
    factor=mp.mpf(p)*factorial(m)**3/factorial(3*m+1)
    assert 0<err<D*factor*mp.zeta(2*m)
    count+=1
    if p in [5,41,101,199]:
        print(p,m,mp.nstr(err,8),mp.nstr(abs(z-mp.nint(z)),8))
print(count,'center checks')
