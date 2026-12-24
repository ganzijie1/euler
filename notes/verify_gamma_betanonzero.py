from fractions import Fraction as F
from sympy import bernoulli
from verify_gamma_betacost import weights,v3


def approx(precision):
    log4 = sum(F((-1)**(j+1)*3**j,j) for j in range(1,2*precision+4))
    def value(x):
        return (log4/2 if x==2 else 0)-F(3,2*x)-sum(
            F(bernoulli(2*j))*F(3,x)**(2*j)/(2*j) for j in range(1,precision+4))
    return -(value(1)+value(2))/2


def measure(k,h,L):
    b=3**k
    s=3**h
    j=[1]+list(range(2,2*s,2))
    w,e=weights(k,j,L)
    assert max(v3(x.denominator) for x in w.values())==e
    u=sum(x*sum(F(b,l) for l in range(i,0,-b)) for i,x in w.items())
    target=2*k*s-1-h
    diff=u-approx(target+3)
    assert v3(abs(diff.numerator))-v3(diff.denominator)==target
    return target


if __name__=='__main__':
    for k in (1,2,3):
        for h in (1,2):
            print(k,h,[measure(k,h,L) for L in (0,4,8)])
