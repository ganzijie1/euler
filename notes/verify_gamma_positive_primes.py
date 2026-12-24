from math import comb,factorial as fac
from fractions import Fraction as F
from sympy import primerange
checks=0
for n in range(5,121):
    l=int(n**0.75)
    j=n-1-l
    c=[(-1)**i*comb(j,i)*fac(j)//fac(i) for i in range(j+1)]
    h=[1,F(1,2)]
    for s in range(2*l-1):
        A=2*(s+2)**2+(s+1)*(s+2)+2*j*(2*s+3)
        h.append((A*h[-1]-(s+1)**3*h[-2])/(2*(s+3+2*j)))
        assert h[-1]*2>=(s+2)*h[-2]
    for p in primerange(n+1,2*j+2):
        if any((s+3+2*j)%p==0 for s in range(-1,2*l-1)):
            continue
        k=p-1-2*l
        val=sum(c[i]*c[k-i] for i in range(max(0,k-j),min(j,k)+1))
        m=(p-1)//2
        orig=fac(j)**2*(-1)**m*comb(j,m)*pow(fac(p-1),-1,p)
        assert (val*h[-1].denominator-orig*h[-1].numerator)%p==0
        checks+=1
print('verified',checks,'prime comparisons')
