"""Check the integer projection and its signed error by two interval formulas."""
from flint import arb,ctx,fmpq
from fractions import Fraction
from math import gcd,log,prod


def build(p,j,m):
    c = j+sum(Fraction(p**(2*i),p**(2*i)-1) for i in range(1,m+1))
    D = c.denominator
    w = [D+c.numerator,-c.numerator]
    for i in range(1,m+1):
        w = [p**(2*i)*a-b for a,b in zip([0]+w,w+[0])]
    b = sum(w)
    assert gcd(*w)==1 and b==D*prod(p**(2*i)-1 for i in range(1,m+1))
    assert sum((j+i)*a for i,a in enumerate(w))==0
    for k in range(1,m+1):
        assert sum(a*p**(2*k*(m+1-i)) for i,a in enumerate(w))==0
    return D,w,b


def check(p,m):
    j = m
    D,w,b = build(p,j,m)
    ctx.prec = 300+10*b.bit_length()
    nodes = [p**(j+i) for i in range(m+2)]
    E = sum(a*(arb(n).log()-arb(n).digamma()-arb(1)/(2*n)) for n,a in zip(nodes,w))
    assert E>0
    denrate = None
    if nodes[-1]<100000:
        A = sum(a*(fmpq.harmonic(n)-fmpq(1,2*n)) for n,a in zip(nodes,w))
        assert (b*arb.const_euler()-arb(A)).overlaps(E)
        denrate = round(log(int(A.q))/nodes[-1],5)
    print(p,m,round(log(D)/(m*m*log(p)),5),round(float(E.log()),4),denrate)


if __name__=="__main__":
    for p in (2,3,5):
        for m in (1,2,3,4,5,7,12,24):
            check(p,m)
