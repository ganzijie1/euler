"""No two vanishing partial sums in one block of length eight."""
from sympy import symbols,Poly,prod
from fractions import Fraction as F


def check():
    x=symbols('x')
    weights=(0,3,-6,3,-4,3,-6,3)
    for i in range(1,8):
        for j in range(i,8):
            terms=range(i,j+1)
            p=Poly(sum(weights[t]*prod(x+s for s in terms if s!=t)
                       for t in terms),x)
            assert not p.is_zero
            assert all(r<8 or r%8!=0 for r in p.ground_roots())
    for m,initial in [(2,-F(1,12)),(4,F(1,6)-F(1,60)),(8,F(1,6)+F(1,20))]:
        cost=initial+sum(F(1,m*i*(m*i+1)) for i in range(1,129))+F(1,128*m*m)
        assert 1-cost>F(7597,10000)
        print(m,float(1-cost))
    print('verified',28)


if __name__=='__main__':
    check()
