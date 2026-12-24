from fractions import Fraction as F
from math import comb, gcd
from collections import defaultdict


def test(p,e,order,a):
    scale = 1
    while scale <= p**order:
        scale *= p+1
    rem = {1: F(a,p**e)}
    fine = [1]
    for _ in range(order):
        fine = [sum(fine[max(0,i-p+1):i+1]) for i in range(len(fine)+p-1)]
    coeff = defaultdict(F)
    for layer in range(e+1):
        grid = p**layer
        nxt = defaultdict(F)
        for j,c in rem.items():
            assert abs(c)<=1
            k = round(c*scale)
            assert abs(k)<=scale
            for r in range(order+1):
                coeff[F(j+r,grid)] += F((-1)**r*comb(order,r)*k,grid*scale)
            u = c-F(k,scale)
            assert abs(u)*2*scale<=1
            assert (u*(scale*p**(e-layer))).denominator==1
            if u:
                for r,t in enumerate(fine):
                    nxt[p*j+r] += u*p*t
        rem = nxt
    assert not rem
    for r in range(order+1):
        coeff[r+1] -= F((-1)**r*comb(order,r)*a,p**e)
    assert not any(coeff.values())


if __name__=='__main__':
    for p,e in [(2,6),(3,4),(5,3),(7,2),(11,2)]:
        for order in (4,6,8):
            for a in (1,-1,p**e//2+1):
                test(p,e,order,a)
    print('45 exact prime power refinements passed')
