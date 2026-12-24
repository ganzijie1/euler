from math import log, exp, expm1, fsum
from sympy import primerange
import mpmath as mp


def locals_at(X):
    for p in primerange(2,X+1):
        power = p
        d = 1
        while p*power<=X:
            power *= p
            d += 1
        yield p,d,power


def log_factor(p,d,power,s):
    t = exp(-s*log(p))/p
    z = p*t*t
    return log((1-t)*(1-z**d)/(1-z)+z**d)


def check(X):
    L = log(X)
    data = list(locals_at(X))
    C = mp.euler-fsum(log(p)*(1-1/power)/(p-1) for p,d,power in data)
    direct = mp.euler-fsum(log(p)/p**j for p,d,power in data for j in range(1,d+1))
    assert abs(C-direct)<1e-10
    def value(w):
        s = w/L
        f = exp(fsum(log_factor(*row,s) for row in data))
        s1 = mp.e1(w)-mp.e1(2*w)-mp.log(2)
        return float(mp.zeta(1+s)*f/(2*mp.zeta(1+2*s)*mp.exp(s1))-1)
    print(X, float(C+L-2*mp.euler),*(value(w) for w in (.3,1,3)))


if __name__=='__main__':
    for X in (100,1000,10000,100000,1000000):
        check(X)
