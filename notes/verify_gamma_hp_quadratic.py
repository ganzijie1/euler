"""Interval check of the first nonzero Pell example, without evaluating q_n."""
from flint import arb,ctx
from math import isqrt,gcd
ctx.prec=192
b,y=-2,1
for j in range(1,101):
    b,y=49*b-120*y,49*y-20*b
    a=5*y**3+b
    n=(25*y**4+10*y*b-5)//16
    x=(a-(4*n+3)*y)//4
    assert a==4*x+(4*n+3)*y and gcd(x,y)==1
    assert a*a-(16*n+11)*y*y==-2
    if j==1:
        steps=32*isqrt(n)
        def forward(v):
            for i in range(n-steps+1,n+1):
                v=2-i/((i+1)*v)
            return v
        def backward(v):
            for i in range(n+steps,n,-1):
                v=i/((i+1)*(2-v))
            return v
        u=(n+1)*(2-forward(arb(1)).union(forward(arb(2))))
        w=(n+1)*(2-backward(arb(0)).union(backward(arb(1))))
        value=abs((x+u*y)*(x+w*y))*n/(w-u)
        print(n,x,y,value.str(12))
        assert value>arb('0.035') and value<arb('0.036')
print('100 integer triples verified')
