"""Exact local identities in the character criterion."""
from fractions import Fraction as Q


def test():
    def delta(n):
        return (Q(1,n-1)+Q(1,n))/2
    for n in range(2,10002):
        D = delta(2*n)+delta(2*n-1)-delta(n)
        assert D==-Q(1,4*n*(n-1)*(2*n-1))
        assert -2*D==Q(1,2*n-2)-Q(2,2*n-1)+Q(1,2*n)
        assert 2*delta(n*n)-2*(delta(n)-delta(n+1))==Q(1,n*n)-Q(1,n*n-1)
        assert Q(2,n**4-1)==Q(1,n*n-1)-Q(1,n*n+1)
    print('10000 exact index checks passed')


if __name__=='__main__':
    test()
