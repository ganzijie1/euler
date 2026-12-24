"""Check the integral correction and its asymptotics at finite orders."""
from math import comb
import mpmath as mp


def tail(n):
    return mp.hyper([1,1],[n+2,n+2],-1)/(mp.factorial(n)*(n+1)**2)


def check(n,k):
    mp.mp.dps = n+80
    a = sum((-1)**i*comb(k,i)*tail(n+i) for i in range(k+1))
    b = mp.factorial(n)*mp.hyperu(n+1,1-k,1)
    c = mp.mpf(k)/n**2
    r = (1+mp.sqrt(1-4*c))/2
    psi = 2*r+mp.log(1-r)
    K = c*mp.exp(1+1/(2*c)-c/(2*r*r))/(2*mp.pi*r*r*mp.sqrt(2*r-1))
    main = K*mp.exp(n*psi)/n
    print(n,k,mp.nstr(mp.e*a/b,8),mp.nstr(mp.e*a/(b*main),8),flush=True)


for n in (20,40,80,120):
    for c in (0.16,0.18):
        check(n,round(c*n*n))
