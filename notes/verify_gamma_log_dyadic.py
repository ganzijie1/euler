from fractions import Fraction as F
from math import comb, factorial
import mpmath as mp
from sympy import primerange
mp.mp.dps=240
def H(n):
    return sum(F(1,i) for i in range(1,n+1))
def both(b,L):
    u,v=H(b-1)-H(L),H(b-1)+H(L)
    x=y=F(1)
    for j in range(1,L+1):
        x*=F(b+j-1,b)
        y*=F(b,b-j)
        c=F((-1)**(j-1)*comb(L,j),j)
        v-=c*x
        u+=c*y
    return v,u
def ord2(n):
    return (n & -n).bit_length()-1
def err(x):
    return mp.mpf(x.numerator)/x.denominator-mp.euler
for k in range(8,12):
    a=2**k
    L=a//64-1
    v,u=both(a,L)
    w,t=both(2*a,L)
    lo,hi=(k+1)*v-k*t,(k+1)*u-k*w
    assert err(lo)<0<err(hi)
    assert ord2(lo.denominator)==k*(L-1)-ord2(factorial(L-1))-ord2(k+1)
    assert ord2(hi.denominator)==(k+1)*(L-1)-ord2(factorial(L-1))-ord2(k)
    L=a//4-1
    z=(k+1)*both(a,L)[1]-k*both(2*a,L)[1]
    assert err(z)>0
    assert all(z.denominator%p==0 for p in primerange(a,2*a-L))
    print(a,float(mp.log(err(z))/a),z.denominator.bit_length())
