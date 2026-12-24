"""Rational inequalities used by the finite Fibonacci interval argument."""
from fractions import Fraction as Q
from math import factorial


def check():
    weights = [-19,-14,-11,-6,-3,2,5,10,13,21]
    def total(r):
        return sum(w*r**i for i,w in enumerate(weights))
    assert total(Q(174,173))*173**9 == -750640448176811159
    R = Q(501,500)
    assert total(R)<-1
    assert 10000/(4*R**5)>2000
    assert factorial(10)*4**10 < Q(3,2)**2000
    assert 10010*R**9<11000
    assert 38000000*R**11<39000000
    assert (10000+1)*Q(1001,1000)<10000*R
    assert 11000*Q(21,4)+1<60000
    assert factorial(9)*2**20<2**40
    assert factorial(8)<2**16
    assert Q(8,5)**3>4
    assert 38000000*Q(2,3)-2>25000000
    assert 25000000*Q(3,4)>4900000+600000+3
    assert 12500000>1000000+2*600000+6
    assert 62000000>33219382+600000
    print('finite window inequalities passed')


if __name__=='__main__':
    check()
