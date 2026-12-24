from flint import fmpz_mat
from sympy import primerange, prevprime
from math import comb, prod
from fractions import Fraction as F

def dilate(t,n):
    D=[[0]*n for _ in range(n)]
    for j in range(n):
        # Compute coefficients of ((1+X)^t-1)^(j+1) by differentiation
        for i in range(1,n+1):
            prev=1 if i==1 and j==0 else D[i-2][j-1] if i>1 and j else 0
            w=D[i-2][j] if i>1 else 0
            D[i-1][j]=F(((j+1)*t+1-i)*w+(j+1)*t*prev,i)
    return D
def mv(D,v):
    return [sum(a*b for a,b in zip(row,v)) for row in D]
for L in range(7,34):
    N=int(prevprime(L+2))**2
    r=N//(L+1)
    h=(r//2).bit_length()-1
    T=2**h
    matrices=[]
    for s in range(2,r+1):
        D=dilate(s,L)
        assert mv(D,[comb(7,j) for j in range(1,L+1)])==[comb(s*7,j) for j in range(1,L+1)]
        matrices+=fmpz_mat([[int(x)-(i==j) for i,x in enumerate(row)] for j,row in enumerate(D)]).transpose().tolist()
        matrices=fmpz_mat(matrices).hnf().tolist()[:L]
    C=prod(p*p for p in primerange(r+1,L+2))
    assert all(C%int(x.denominator)==0 for x in fmpz_mat(matrices).inv().entries())
    x=[comb(N,i) for i in range(1,L+1)]
    z=mv(dilate(F(1,T),L),x)
    total=[0]*L
    D2=dilate(2,L)
    for j in range(h,0,-1):
        a=list(map(round,z))
        total=[u+v for u,v in zip(total,mv(dilate(2**j,L),a))]
        z=mv(D2,[u-v for u,v in zip(z,a)])
    assert [u+v for u,v in zip(total,z)]==x and all(t.denominator==1 for t in z)
print('27 quotient lattices and dyadic decompositions verified')
