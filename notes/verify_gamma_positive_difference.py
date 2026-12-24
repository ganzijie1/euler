from fractions import Fraction as F
from math import comb, factorial
from sympy import primerange
P=[F(1),F(5,4)]
Q=[1,2]
for k in range(1,250):
    P.append(2*(k+1)*P[k]-k*k*P[k-1]+F(1,(k+2)**2))
    Q.append(2*(k+1)*Q[k]-k*k*Q[k-1])
def dif(A,n):
    return sum((-1)**(n-i)*comb(n,i)*A[i] for i in range(n+1))
def val(x):
    return (x & -x).bit_length()-1
a=[dif(P,n) for n in range(251)]
b=[dif(Q,n) for n in range(251)]
for n in range(1,251):
    assert b[n]%factorial((n+1)//2)==0
    assert val(a[n].denominator)==(n+1).bit_length()-1+val(n+1)
cnt=0
for p in primerange(3,125):
    for r in range(p-1):
        t=p*a[p+r]-2*b[r]-F((-1)**(p+r),r+1)
        assert t.numerator%p==0 and t.denominator%p!=0
        cnt+=1
print('verified 250 orders and',cnt,'odd prime comparisons')
H=F(0)
for n in range(1,251):
    H+=F(1,n)
    raw=a[n]-(-1)**n*(H+F(1,n+1))/(n+1)
    rem=raw-2*sum(F((-1)**(n-i-1)*b[i],n-i) for i in range(n))
    for p in primerange(3,n+1):
        if n%p==0 and all(b[i]%(p**valp)==0 for i in range(p,n,p)
                          for valp in [next(k for k in range(1,n+1) if (n-i)%p**k)-1]):
            assert (n*raw).denominator%p and (n*raw).numerator%p and raw.denominator%p==0
    if n>=1:
        assert rem.denominator==1,(n,rem)
print('raw differences verified')
