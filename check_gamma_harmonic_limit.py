"""Exact arithmetic checks for reciprocal and harmonic identities."""
from fractions import Fraction as F


def d(j):
    return F(1,2*j-1)-F(1,2*j)


def check():
    for u in range(1,20001,2):
        assert -4*d(2*u*u)+2*d(u)-2*d(u+1)+d((u+1)//2)==F(1,u*u)
    H = [F(0)]
    for j in range(1,10001):
        H.append(H[-1]+F(1,j))
    def W(n):
        return (2*H[n]-H[n*n])-(H[n]+H[n-1]-H[n*n-1])
    def C(n,m):
        return H[n]+H[m]-H[n*m]
    for n in range(2,51):
        assert 4*W(2*n)-W(n)==F(1,n)
        for m in range(1,51):
            assert C(2*n,m)-C(n,2*m)-C(2*n-2,m)+C(n-1,2*m)==d(n)
    print('10000 reciprocal, 49 square, 2450 two-index identities passed')


if __name__=='__main__':
    check()
