from flint import ctx,arb
ctx.prec=6000
g=arb.const_euler()
x=g
p0,p1,q0,q1=0,1,1,0
while q1<=2**1000:
    a=x.floor().unique_fmpz()
    assert a is not None
    p0,p1=p1,int(a)*p1+p0
    q0,q1=q1,int(a)*q1+q0
    x=1/(x-a)
assert abs(p1*q0-p0*q1)==1
assert abs(g*q1-p1)<arb(1)/q1
assert 2**1000<q1<2**1010
print(q1.bit_length(),(abs(g*q1-p1)*q1).str(10))
from math import factorial
bound=factorial(20)*21**200
assert bound<2**970
assert 4*bound*2020**20*2**1011<arb(2000).exp()
print(bound.bit_length())
