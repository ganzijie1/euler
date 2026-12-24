"""Reduced fractions for the two-power integral and control."""
from fractions import Fraction
from sympy import primerange
from math import log


def sums(z):
    term = Fraction(1)
    t, b = term, 0
    for j in range(1,4*z+1):
        term *= Fraction(-z,j)
        t += term
        b -= term/j
    return t,b


def check(h,control):
    x,y = h*h,h**3
    def evaluate(z):
        t,b = sums(z)
        if control:
            b += sums(4*z)[1]-2*sums(2*z)[1]
        return t,b
    u,v = evaluate(x)
    w,s = evaluate(y)
    q = -3*v+2*s+6*(u-w)
    high = (16 if control else 4)*y
    for p in primerange(high//2+1,high+1):
        assert q.denominator%(p*p)==0 and q.denominator%(p**3)!=0
    if control:
        assert 5<q*Fraction(2.718281828459045)**x<7
    print(h,control,round(log(q.denominator),2),float(q))


if __name__=="__main__":
    for h in range(2,7):
        for ctrl in (False,True):
            check(h,ctrl)
