"""Certified continued fraction prefix and exact factorial gcd tests."""
from flint import arb, ctx
from math import factorial, gcd, log

ctx.prec=16384
x=arb(1).exp()*arb(1).expint(1)
a,b=1,0
den=[]
cap=factorial(200)**2
while b<=cap:
    digit=x.floor().unique_fmpz()
    assert digit is not None
    a,b=b,a+int(digit)*b
    den.append(b)
    x=1/(x-int(digit))
print("prefix",len(den))
extended=set(den)
for j in range(1,len(den)):
    prev=den[j-1]
    older=den[j-2] if j>=2 else 0
    digit=(den[j]-older)//prev
    for t in range(1,digit):
        q=older+t*prev
        if q>cap:
            break
        extended.add(q)
den=sorted(extended)
print("including intermediate denominators",len(den))
for lo,hi in [(2,9),(10,19),(20,49),(50,99),(100,200)]:
    best=(-1,)
    for n in range(lo,hi+1):
        f=factorial(n)
        for j,q in enumerate(den):
            if q>f*f:
                break
            g=gcd(f,q)
            best=max(best,(log(g)/log(f),n,j,g))
            if n>=10:
                assert g*g<f
    print(lo,hi,best)

