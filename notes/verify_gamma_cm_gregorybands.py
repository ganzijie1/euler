from flint import fmpq
from math import comb,factorial
from sympy import primerange
count=0
for a in (1,7,39,97):
    q=[]
    S=fmpq(0)
    for n in range(260):
        q.append((-1)**n*comb(a-1,n)-sum((q[j]/(n+1-j) for j in range(n)),fmpq(0)))
        if not n: continue
        S+=q[n]/n
        for p in primerange(3,n+1):
            k=n//p
            if k>=p-1 or n>=(k+1)*(p-1): continue
            x=S*p**(k+1)*k*factorial(k)-a**k
            assert int(x.numerator)%p==0 and int(x.denominator)%p
            count+=1
print(count)
