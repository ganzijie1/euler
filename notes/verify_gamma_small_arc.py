from math import gcd, isqrt
from flint import fmpz_mat
from sympy import divisors, mobius, totient

def check(f):
    terms=[(int(k),int(mobius(f//k)*totient(k))) for k in divisors(f)]
    def gram(a,b):
        return sum(v*((a-b)%k==0)-v*((a+b)%k==0) for k,v in terms)//2
    columns=[[(j if f%2==0 else 2*j,1)] for j in range(1,isqrt(f)+1) if gcd(j,f)==1]
    if f%2:
        columns.extend([[(2*j,1),(j,-1)] for j in range(1,isqrt(2*f)+1) if gcd(j,2*f)==1])
    matrix=fmpz_mat([[sum(c*d*gram(a,b) for a,c in i for b,d in j)
                      for j in columns] for i in columns])
    return len(columns)-matrix.rank()

bad=[]
for f in range(3,601):
    if f%4!=2 and check(f):
        bad.append(f)
print('effective conductors with a deficit',bad)

