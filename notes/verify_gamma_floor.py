from flint import arb,ctx
from math import factorial
ctx.prec=30000
g=arb.const_euler()
e=arb(1).exp()
b=0
f=1
hits=[]
for n in range(1,2001):
    b=n*(b+1)
    f*=n
    assert (e*f).floor().unique_fmpz()==b+1
    x=g*b
    j=(x+arb('0.5')).floor().unique_fmpz()
    assert j is not None
    y=abs(x-j)*arb(n).exp()
    if y<1:
        hits.append(n)
    else:
        assert y>1
    for d in range(1,51):
        if n%d==0:
            assert b%d==0
    if n==1 or y<best:
        best=y
        index=n
print(hits,index,best.str(15))
