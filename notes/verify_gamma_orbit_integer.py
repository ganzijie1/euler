from math import factorial, comb
from fractions import Fraction as Q
import mpmath as mp
from flint import arb, ctx


def row(n):
    d = 2**(n-1)*factorial(n-1)
    w = [Q((-1)**(n-j)*comb(n-1,j-1)*(2*j-1)**(n-1), d) for j in range(1,n+1)]
    assert w[0].denominator == d and sum(w)==1
    for h in range(1,n+1):
        moment = sum(c*Q(2,2*j+1)**h for j,c in enumerate(w))
        assert (moment==0)==(h<n)
    return w


def integral(n):
    def f(t):
        if t<mp.mpf('1e-32'):
            return mp.mpf(2)/3
        u = mp.log(2*t/(-mp.expm1(-2*t)))
        du = 1/t-2/mp.expm1(2*t)
        return mp.exp(-n*u)*(1/mp.sinh(t)+du*(-1/mp.expm1(-u)-2/u))
    return mp.quad(f,[0,1,4,20,mp.inf])


def check():
    mp.mp.dps=85
    ctx.prec=512
    errors=[]
    for n in range(1,41):
        w = row(n)
        err = arb.const_euler()+2*arb(n).log()-sum(arb(c.numerator)*arb(2*j+1).log()/c.denominator for j,c in enumerate(w))
        errors.append(err)
        if n in (1,2,3,5,10,20,40):
            ref = mp.euler+2*mp.log(n)-sum(c.numerator*mp.log(2*j+1)/c.denominator for j,c in enumerate(w))
            assert abs(integral(n)-ref)<mp.mpf('1e-55')
    for h in range(40):
        assert all(e>0 for e in errors)
        errors=[a-b for a,b in zip(errors,errors[1:])]
    print('40 rational rows, 820 interval signs, 7 numerical integrals')


if __name__=='__main__':
    check()
