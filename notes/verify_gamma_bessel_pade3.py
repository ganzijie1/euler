from flint import fmpz_poly as Poly
from math import comb, factorial as fac
x=Poly([0,1])
def mul(a,b):
    c,r=divmod(a,b)
    assert not r
    return c
def der(a):
    return x*a.derivative()
def D(row):
    a,b,c=row
    return der(a),der(b)+x*c,b+der(c)
for n in range(1,51):
    R=Poly([1])
    for k in range(n+1,3*n+1):
        R*=x-k
    values=[-int(R(k))//fac(k)**2 for k in range(n+1)]
    assert all(values[k]*fac(k)**2==-R(k) for k in range(n+1))
    b,c=[],[]
    S=R
    for i in range(n+1):
        b.append(S(i))
        S=mul(S-b[-1],x-i)
        c.append(S(i))
        S=mul(S-c[-1],x-i)
    assert not S
    a,b,c=Poly(values),Poly(b),Poly(c)
    d,e,f=D((a,b,c))
    g,h,i=D((d,e,f))
    assert a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g)==comb(2*n,n)*x**(3*n+1)
print('exact polynomial determinants verified through 50')
