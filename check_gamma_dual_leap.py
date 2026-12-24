"""Check the exact continued fraction identities used at successive large quotients."""
from fractions import Fraction as F
from math import gcd


def verify():
    a,b,c,d=1,0,0,1
    last=1
    for k in range(1,302):
        for w in ([2,1] if k==1 else [2*k-2,1,1]):
            a,c=w*a+c,a
            b,d=w*b+d,b
        assert abs(a*d-b*c)==1
        assert b==2*d-last
        assert gcd(b,a)==1
        ratio=F(last,b)
        if k>=2:
            assert 2*b<a<3*b
            assert 0<ratio<=F(1,4*(k-1))
            assert ratio==1/(4*k-2+old)
            if k>=3:
                assert 1+F(1,2*(k-1))<=old/ratio<=1+F(2,k-1)
        last=b
        old=ratio
    print("300 successive quotient identities verified")


if __name__=="__main__":
    verify()
