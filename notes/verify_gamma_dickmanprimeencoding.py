from math import sqrt
from random import Random
from fractions import Fraction
from itertools import accumulate

rng = Random(72104)
for p in (2,3,5,7,11):
    J = 1
    while (1+sqrt(p))*(p-1)*p**(-J/2)/(1-p**(-.5))>=.5:
        J += 1
    count = 0
    for d in range(J+2,J+52):
        for mode in range(3):
            u = [0]*J+[1]+[(0,p-1,rng.randrange(p))[mode] for j in range(J+1,d-1)]+[0]
            a = [1]+[p*u[j-1]-u[j] for j in range(1,d)]
            s = sum(a)
            F = a+[-s]+[p**(d-j)*a[j] for j in range(d-1,-1,-1)]
            assert min(accumulate(F))>=0
            assert sum(c*p**(2*d-j) for j,c in enumerate(F))==p**(2*d)
            v = sum(j*c*p**(2*d-j) for j,c in enumerate(F))
            w = sum(u[j]*p**(d-j) for j in range(d))+d*s-sum(j*c for j,c in enumerate(a))
            assert v==w*p**d
            assert w>=d and (w-d)%(p-1)==0
            bound = sum(abs(c)*Fraction(1,p**(j//2)) for j,c in enumerate(a) if j)
            if 2*bound+Fraction(s,p**(d//2)) < 2:
                count += 1
    print(p, J, count)
