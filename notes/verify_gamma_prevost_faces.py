from fractions import Fraction as F
from math import comb,prod,factorial
from sympy import Matrix

def H(i,n):
    return F(1,n*comb(n+i,i))

def moment(i,n):
    return 2*n*(2*n+1)*(H(i,n)-H(i,n+1)-H(i,2*n)+H(i,2*n+2))

def check(r):
    J=list(range(2,2*r+1))
    q=len(J)+2
    def W(j,n):return prod(2*n+k for k in J if k!=j)
    def diff(f):return sum((-1)**k*comb(q,k)*f(9+k) for k in range(q+1))
    def column(j):
        return [diff(lambda n:W(j,n)*moment(i,n))/diff(lambda n:F(1,2*n+j))/W(j,F(-j,2)) for i in range(r)]
    R=Matrix.hstack(*(Matrix(column(j)) for j in J))
    assert R[:,::2].det()!=0
    for i in range(r):
        assert diff(lambda n:W(0,n)*moment(i,n))==0
        for n in range(1,2*r+8):
            assert moment(i,n)==(2 if i==0 else 0)+sum(R[i,k]/(2*n+j) for k,j in enumerate(J))
    def aligned(j,i):
        a=1 if j%2 else 2
        def elem(n):
            t=a*n+(a-j)//2
            return a*W(j,t)*moment(i,t)/W(j,F(-j,2))
        return diff(elem)
    L=Matrix(r,len(J),lambda i,k:aligned(J[k],i))
    assert L==R*diff(lambda n:F(1,2*n+1))
    print(r,R[:,::2].det(),len(R.nullspace()))

for r in range(1,10):check(r)
