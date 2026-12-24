from fractions import Fraction as F
from math import comb
from sympy import primerange
import mpmath as mp
mp.mp.dps=380
def U(b,z,d):
    x=F(1)
    y=sum(F(1,j) for j in range(d,b))
    for j in range(1,d):
        x*=-F(z,b-j)
        y-=comb(d-1,j)*x/j
    return y
for k in range(5,11):
    z=2**k
    b=z*500//286
    d=2*((63*b+100)//200)
    r=(k+1)*U(b,z,d)-k*U(2*b,2*z,2*d)
    diff=mp.mpf(r.numerator)/r.denominator-mp.euler
    assert diff>0
    n=0
    for left,right,e in [(b,2*d-1,2),(b//2,d-1,3)]:
        for p in primerange(left+1,right+1):
            assert r.denominator%p**e==0 and r.denominator%p**(e+1)!=0
            n+=1
    print(k,b,n,float(mp.log(diff)/b),float(mp.log(r.denominator)/b))
