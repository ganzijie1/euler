from math import comb, factorial, prod
from fractions import Fraction as F


def check(p,d):
    b = (p-1)//2
    order = 4*b//5
    a = b-order
    ell = order-2*d+2
    base = F((-2)**order*factorial(order),2**(3*d)*prod(range(2*a+1,p+1,2)))
    factor = F((-1)**ell*comb(2*ell,ell),4**ell)
    u, v = factor.numerator, factor.denominator
    c = pow(u,-1,v)
    h = (1-c*u)//v
    weights = []
    for i in range(a,b+1):
        weights.append((i, (-1)**(b-i)*comb(order,i-a)*(i*(i+1)//2)**d*(c*comb(i,ell)+h)))
    value = sum(F(-x,4*i*(i+1)*(2*i+1)) for i,x in weights)
    assert value==base/v
    for r in range(2,d+1,2):
        assert sum(x*(F(1,(i+1)**r)-F(1,i**r)) for i,x in weights)==0
    return 1


if __name__=='__main__':
    print(sum(check(p,d) for d in range(4,15,2) for p in range(5*d+5,301,2)),'weighted differences')
