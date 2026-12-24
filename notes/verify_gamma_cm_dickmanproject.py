from flint import fmpz_mat
from math import gcd, factorial, prod
from fractions import Fraction as Q
from itertools import combinations

def index(rows):
    if not rows:
        return 1
    M=fmpz_mat(rows).transpose().hnf()
    return abs(int(prod(M[i,i] for i in range(len(rows)))))
count=0
points=[Q(1),Q(2),Q(3,2),Q(5,3),Q(6,5),Q(8,9),Q(9,8),Q(12,7)]
for m in range(1,6):
    for X in combinations(points,m):
        for d in [m,m+3,12]:
            for n in [1,d//2+1,d]:
                M=factorial(n)
                rows=[]
                for x in X:
                    row=[]
                    s=Q(0)
                    for k in range(d-1,-1,-1):
                        s+=(-1)**k*factorial(k)/x**(k+1)
                        val=s*x.numerator**d*M/gcd(M,factorial(k))
                        assert val.denominator==1
                        row.append(val.numerator)
                    rows.append(row)
                whole=index(rows)
                for i,x in enumerate(X):
                    mu=whole//index(rows[:i]+rows[i+1:])
                    lam=gcd(*rows[i])
                    bound=factorial(m-1)*prod(abs(y.numerator*x.denominator-y.denominator*x.numerator) for y in X if y!=x)
                    assert mu%lam==0 and bound*lam%mu==0
                    count+=1
print(count)
