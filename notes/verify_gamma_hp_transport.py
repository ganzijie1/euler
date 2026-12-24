"""Exact coefficient recurrence and denominator checks at dyadic arguments."""
from math import factorial,gcd
from random import Random
rng=Random(117)
def add(v,k,w):
    return tuple(a+k*b for a,b in zip(v,w))
def det(a,b,c):
    return sum(a[i]*(b[i-2]*c[i-1]-b[i-1]*c[i-2]) for i in range(3))
def odd(k):
    return k//(k&-k)
cases=0
for j in range(4,16):
    x=2**j
    v=(1,0,0)
    u,w,z=(0,1,0),(0,0,1),(x,0,0)
    for l in range(1,101):
        prev=v
        v=add(u,-l,v)
        u,w,z=add(w,-l,u),add(z,-l,w),tuple(x*t for t in u)
        assert det(u,w,z)==x**(l+1)
        d=factorial(l)//gcd(factorial(l),*v)
        e=factorial(l-1)//gcd(factorial(l-1),*prev)
        assert (d*e)%odd(factorial(l-1))==0
        for row in (u,w,z):
            assert odd(gcd(*row))==1
            g=gcd(*add(v,rng.randrange(1,l**3+1),row))
            assert (g&-g)<=factorial(l)//odd(factorial(l))
        cases+=1
print(cases,'transfer checks')

