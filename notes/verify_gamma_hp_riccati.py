"""Exact formal Riccati coefficients and degree loss for determinant shifts."""
from flint import fmpq_poly as P, fmpq as Q, fmpq_mat as Mat
from math import comb
def branch(M):
    p=[Q(1),Q(1)]
    def residual():
        a=P(p)
        b=P([])
        z=P([0,1])
        g=P([Q(comb(j,j//2),2**j) if j%2==0 else 0 for j in range(M+3)])
        for x in reversed(p):
            b=(b*z*g).truncate(M+3)+x
        return (a-2)*(1+z*z)*b+1
    for j in range(2,M+1):
        p.append(-residual()[j+1]/2)
        assert (1<<(4*(j-1)-1))%int(p[-1].denominator)==0
    assert residual().truncate(M+2)==0
    return P(p)
def test(p,N,K):
    powers=[P([1]),p,p*p]
    A=Mat([[powers[i][j+2*h] if j+2*h>=0 else 0 for i in range(3) for h in range(N+1)] for j in range(-2*N,K)])
    R,d=A.rref()
    piv=[next(j for j in range(A.ncols()) if R[i,j]) for i in range(d)]
    j=next(j for j in range(A.ncols()) if j not in piv)
    x=[Q(0)]*A.ncols()
    x[j]=1
    for i,k in enumerate(piv): x[k]=-R[i,j]
    assert (A*Mat([x]).transpose()).rank()==0
    a,b,c=[P(x[k*(N+1):(k+1)*(N+1)]) for k in range(3)]
    n=P([0,1])
    def S(a,b,c):
        a,b,c=[f(n+1) for f in (a,b,c)]
        return (n+1)**2*c,-(n+1)*(n+2)*(b+4*c),(n+2)**2*(a+2*b+4*c)
    d,e,f=S(a,b,c)
    g,h,i=S(d,e,f)
    D=a*(e*i-f*h)+b*(f*g-d*i)+c*(d*h-e*g)
    assert 0<=D.degree()<=N+6-K
    return D.degree()
p=branch(75)
print([(N,test(p,N,N),test(p,N,N-2)) for N in range(2,25)])
