from fractions import Fraction as Q
from math import factorial
from flint import arb,ctx
ctx.prec=512
q,v,p,w=1,0,Q(0),Q(0)
a=b=0
for n in range(1,401):
    q,v=2*n*q-(n-1)**2*v,q
    p,w=2*n*p-(n-1)**2*w+Q(2-n,n),p
    a=n*(a+p)
    b=n*(b+q)
    assert a==(n+1)*(n*p-n*n*w-1)+1
    assert b==(n+1)*(n*q-n*n*v)
    lo=a/b
    hi=p/q
    def value(r):
        return arb(r.numerator)/r.denominator
    g=arb.const_euler()
    if n>=3:
        assert lo>old and value(lo)<g<value(hi)
    if n in [3,10,100,400]:
        print(n, len(str(lo.denominator)),((g-value(lo))/(value(hi)-g)).str(9))
    old=lo
