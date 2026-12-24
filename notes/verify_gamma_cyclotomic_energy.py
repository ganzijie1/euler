from sympy import cyclotomic_poly,Poly,Symbol,factorint,totient,primerange
from math import prod,comb
from fractions import Fraction as Q
z=Symbol('z')
phi=lambda n:int(totient(n))
P={n:Poly(cyclotomic_poly(n,z),z) for n in range(1,151) if all(k==1 for k in factorint(n).values())}
edges=0
for n,F in P.items():
    disc=n**phi(n)//prod(p**(phi(n)//(p-1)) for p in factorint(n))
    assert abs(F.resultant(F.diff()))==disc
    for p in primerange(2,151//n+1):
        if n*p in P:
            assert abs(F.resultant(P[n*p]))==p**phi(n)
            assert Q(1,phi(n)*(p-1))==Q(1,phi(n*p))
            edges+=1

counts=0
for seed in range(10):
    mult={n:(seed*n+3*n*n+seed**2)%5 for n in P if n<=24}
    A=prod(P[n]**k for n,k in mult.items())
    for n,k in mult.items():
        jet=Poly(sum(A.nth(i)*comb(i,k)*z**(i-k) for i in range(k,A.degree()+1)),z)
        predicted=abs(P[n].discriminant())**k
        for p in factorint(n):
            predicted*=p**(phi(n//p)*mult[n//p])
        for p in primerange(2,25):
            if n*p in mult:
                predicted*=p**(phi(n)*mult[n*p])
        assert abs(P[n].resultant(jet))==predicted
        counts+=1
print(len(P),edges,counts)
