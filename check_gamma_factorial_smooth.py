from math import factorial,prod
from flint import arb,ctx
from sympy import primerange


def shifts(m,k):
    moduli = []
    offsets = []
    for p in primerange(2,100):
        a = p
        while a**(2*k)<m:
            a *= p
        step = prod(moduli)
        h = -m*pow(step,-1,a)%a
        moduli.append(a)
        offsets.append((h or a)*step)
        if len(offsets)==k:
            return moduli, offsets


def check(m,k):
    a,h = shifts(m,k)
    error = arb(m).log()
    for mask in range(1,1<<k):
        j = (mask & -mask).bit_length()-1
        b = m+sum(h[t] for t in range(k) if (mask>>t)&1)
        assert b%a[j]==0
        error += (-1)**mask.bit_count()*(arb(a[j]).log()+arb(b//a[j]).log())
    assert error<0
    assert abs(error) < arb(factorial(k-1))*prod(h)/m**k


if __name__=='__main__':
    ctx.prec = 1300
    for k in range(2,9):
        for t in range(1,21):
            check(10**(15+t)+37*t,k)
    print(140)
