"""Bound partial quotients following denominators <= (n!)^2."""
from flint import arb,ctx
from math import factorial
ctx.prec=12288
G=arb(1).exp()*arb(1).expint(1)
exceptions=[]
for lo,hi in [(10,19),(20,49),(50,99),(100,200)]:
    best=(0,)
    count=0
    for n in range(lo,hi+1):
        F=factorial(n)
        x=F*G
        digit=x.floor().unique_fmpz()
        assert digit is not None
        prev,q=0,1
        j=0
        while q<=F*F:
            x=1/(x-int(digit))
            digit=x.floor().unique_fmpz()
            assert digit is not None
            a=int(digit)
            count+=1
            best=max(best,(a,n,j,q.bit_length()))
            if (a+2)**4 >= F:
                assert a**4>F
                exceptions.append((n,j,q,a))
            prev,q=q,a*q+prev
            j+=1
    print(lo,hi,count,best)
assert exceptions==[(10,13,1241164,81),(10,21,4428462672695,319),(15,6,847,1472)]
print("exceptions", exceptions)

