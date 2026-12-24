from sympy import Matrix
from verify_gamma_harmonicpoles import vp
from fractions import Fraction as F
from itertools import combinations


def test(q,M):
    k=len(M)
    a=[F(2,q**m)-F(1,q**(2*m)) for m in M]
    def col(l):
        return [2*q**(2*l*m)-q**(4*l*m)-x for m,x in zip(M,a)]
    def det(first):
        return F(Matrix([first]+[col(l) for l in range(1,k)]).det())
    base=det([1]*k)
    d=-2*M[-1]+2*sum((k-2-i)*v for i,v in enumerate(M[:-2]))
    assert vp(base,q)==d
    for l in range(k,k+3):
        assert vp(det(col(l))/base,q)==2*sum(M[:-1])


if __name__=='__main__':
    count=0
    for q in (5,7,11,13):
        for k in (2,3,4):
            for M in combinations(range(1,6),k):
                test(q,M)
                count+=1
    print(count,'ok')
