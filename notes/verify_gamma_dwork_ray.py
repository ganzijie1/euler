"""Check dilation and the mod p^2 triangular rank argument."""
from math import factorial, prod
from fractions import Fraction

def U(q, n):
    return factorial(q*n)//(q**n*factorial(n))

def log2(x,p):
    while x%p==0:
        x//=p
    return (1-pow(x,p-1,p*p))%(p*p)

for p in (5,7,11,13,17):
    for q in (5,7,11,13,17):
        for n in range(1,5):
            assert Fraction(U(q,p*n),U(q,n))==Fraction(
                U(p,q*n)*p**((q-1)*n), U(p,n)*q**((p-1)*n))
    T=[u for u in range(1,31) if u%p]
    k=6
    for u in T:
        a,b=[((p**k*z-1)*pow(u,-1,p**(k+2)))%p**(k+2) for z in (1,1+p)]
        for v in T:
            def diff(n):
                return log2(prod(v*n+j for j in range(1,v+1)),p)
            assert (diff(b)-diff(a))%(p*p)==p*(v%u==0)
    print(p,len(T),'rows passed')

