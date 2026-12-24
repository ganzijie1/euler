"""Integer checks for the moment and determinant constraints."""
from math import comb, factorial, gcd, lcm
from fractions import Fraction as F
from flint import fmpz_mat

def index(rows):
    diag = fmpz_mat(rows).snf()
    prod = 1
    for k in range(len(rows)):
        prod *= abs(int(diag[k,k]))
    return prod

for n in range(1,41):
    m = lcm(*range(1,n+1))
    w = [(-1)**(j-1)*comb(n,j)*m//j for j in range(1,n+1)]
    for k in range(1,n+1):
        assert sum(c*j**k for j,c in enumerate(w,1)) == m**k*(k==1)
    # Columns encode n! A_n and -(n)_j B_j. B_0 is separated.
    a = [[factorial(k)*int(j==k) for j in range(1,n+1)]
         +[-comb(k,j)*factorial(j) for j in range(1,n+1)] for k in range(1,n+1)]
    assert index(a) == index([row+[1] for row in a])*factorial(n)//factorial(n//2)
    for j in range(n+1):
        A = [F(comb(n-j,k)*factorial(n-k),factorial(n)) for k in range(n+1)]
        B = [F((-1)**k*comb(j,k)*factorial(n-k),factorial(n)) for k in range(n+1)]
        assert lcm(*(x.denominator for x in A)) == factorial(n)//factorial(j)
        assert lcm(*(x.denominator for x in B)) == factorial(n)//factorial(n-j)
        for k in range(n+1):
            assert sum(B[i]/factorial(k-i) for i in range(k+1)) == A[k]
print('40 Smith index tests and 860 exact determinant pairs passed')
