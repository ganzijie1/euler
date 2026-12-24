from math import factorial
from flint import fmpq_poly as P, fmpq as Q
z = P([0,1])
def check(k):
    s = 2*k
    L = factorial(s+1)
    K = factorial(s)//factorial(k)
    A,B = L*z**s,K*z**k
    U,V = A*A,A*(1-z)+B
    def row(u,v):
        C = P([u+Q(K,L)*(max(0,k-1-j)*u+(j<k)*v) for j in range(s)]+[v])
        return -((V*C)%(z**(s+1))),(u-v+z*v)/L,C
    a,b = row(1,0),row(-K,L)
    assert a[1]*b[2]-a[2]*b[1]==1+Q(k*K,L)
    for R in [(-V,P([]),P([1])),(-2*B*B,2*(1-z)**2,2*(B-(1-z)*A)),row(L,0),a,b]:
        assert R[0]+U*R[1]+V*R[2]==0
        if R not in (a,b):
            assert all((coef/factorial(i)).denominator==1 for r in R for i,coef in enumerate(r.coeffs()))
    assert row(L,0)[1](1)==1 and L**2>K*(K+1)
for k in range(1,51):
    check(k)
print('50 models checked')
