"""Rational certificate for the real shift by log 2."""
from fractions import Fraction as F
from check_gamma_mixed_pair import moments,det


def check():
    loglower = sum(F(2,(2*j+1)*3**(2*j+1)) for j in range(6))
    upper = sum(F(1,i) for i in range(1,513))-10*loglower
    assert upper < -F(1,9)
    m = moments(89,-1,9)[0]
    assert all(det(m,n)>0 for n in range(1,45))
    value = det(m,45)
    assert value < 0
    print(upper < -F(1,9),value.bit_length(),value%1000000007)


if __name__ == '__main__':
    check()
