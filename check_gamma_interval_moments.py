"""Numerical cross-check of the symmetric and antisymmetric moments."""
from math import comb,factorial
import mpmath as mp


def check(m,odd):
    g = lambda x: (x*(1-x))**m*((1-2*x) if odd else 1)
    v = mp.quad(lambda x:g(x)*mp.psi(1,1+x),[0,1])
    coeff = [0]*m+[(-1)**i*comb(m,i) for i in range(m+1)]
    if odd:
        coeff = [a-2*b for a,b in zip(coeff+[0],[0]+coeff)]
        w = g(1)-mp.euler*(g(1)-g(0))
        for j in range(2,len(coeff)):
            w -= mp.mpf(coeff[j])*j/(j-1)
        for l in range(1,len(coeff)-1,2):
            diff = sum(coeff[j]*comb(j,l+1) for j in range(l+2,len(coeff)))*(l+1)
            w += diff*(mp.zeta(-l,derivative=1)+mp.harmonic(l)*mp.zeta(-l))
    elif m==1:
        w = 2-mp.log(2*mp.pi)
    else:
        w = -mp.beta(m-1,m+1)
        for j in range(1,m):
            w += (-1)**j*coeff[2*j+1]*factorial(2*j+1)*mp.zeta(2*j+1)/(2*mp.pi)**(2*j)
    assert abs(v-w)<mp.mpf('1e-60'),(m,odd,v,w)
    return abs(v-w)


if __name__=='__main__':
    mp.mp.dps = 90
    print(max(check(m,odd) for odd in (False,True) for m in range(1-int(odd),11)))
