from math import comb
from fractions import Fraction
from flint import arb, ctx, fmpq


def cot_sum(x):
    return sum(-arb(i)/x.denominator*((arb.pi()*(x.numerator*i%x.denominator))/x.denominator).cot()
               for i in range(1,x.denominator))


def coefficients(m,nmax):
    B=[arb(0),arb(0)]
    for n in range(2,nmax+1):
        B.append(arb(fmpq.bernoulli(n))*arb(n).zeta()/(n*m**n))
        yield 2*(B[n]+sum(comb(n-1,j)*B[j+2] for j in range(n-1)))


def check(m,b,cs):
    z=arb(m*b.denominator)/(m*b.denominator+b.numerator)
    p=arb(b.numerator)/b.denominator
    val=m*sum(c*z**i for i,c in enumerate(cs,2))
    target=arb.pi()*(cot_sum(1/b)-p/(m+p)*cot_sum(1/(b+m)))-z/b.denominator+p*((m+p)/p).log()
    diff=abs(val-target)
    assert diff<arb('1e-16')
    return float(diff)


if __name__=='__main__':
    ctx.prec=2200
    for m in (1,2,3):
        cs=list(coefficients(m,280))
        print(m,max(check(m,b,cs) for b in [Fraction(1),Fraction(2,3),Fraction(5,4),Fraction(3,2)]))
