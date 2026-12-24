"""Rational intervals for gamma from harmonic numbers and Euler-Maclaurin."""
from fractions import Fraction as F
from math import comb
from verify_gamma_ein_filter import block


def gamma_interval():
    m = 1024
    h = sum(F(1,j) for j in range(1,m+1))
    terms = 320
    log2 = 2*sum(F(1,(2*j+1)*3**(2*j+1)) for j in range(terms))
    tail = F(9,4*(2*terms+1)*3**(2*terms+1))
    B = [F(1)]
    estimate = h-10*log2-F(1,2*m)
    for i in range(1,201):
        B.append(-sum(comb(i+1,j)*B[j] for j in range(i))/(i+1))
        if i%2 == 0:
            correction = B[i]/(i*m**i)
            if i == 200:
                assert correction < 0
                return estimate+correction-10*tail,estimate
            estimate += correction


def order(x):
    assert x>0
    e = len(str(x.numerator))-len(str(x.denominator))
    return e if x>=F(10)**e else e-1


def certify(b,k,lo,hi):
    roots = block(b,k)
    assert all(r<lo or r>hi for r in roots)
    low = [max(lo-r,r-hi) for r in roots]
    high = [max(hi-r,r-lo) for r in roots]
    assert order(max(low)) == order(max(high))
    products = [[e*r.denominator for e,r in zip(errors,roots)] for errors in (low,high)]
    assert order(min(products[0])) == order(min(products[1]))
    print(b,'below',sum(r<lo for r in roots),'above',sum(r>hi for r in roots),
          'min denominator digits',min(order(F(r.denominator))+1 for r in roots),
          'max error order',order(max(low)),'min q*error order',order(min(products[0])),flush=True)


if __name__=='__main__':
    lo,hi = gamma_interval()
    print('interval width order',order(hi-lo),flush=True)
    for b,k in [(9,82),(10,148)]:
        certify(b,k,lo,hi)
