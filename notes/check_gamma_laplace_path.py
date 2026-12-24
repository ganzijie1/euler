"""Test path lattices by integer Hermite normal forms."""
from fractions import Fraction as Q
from math import factorial, prod
from sympy import Matrix, primerange
from sympy.matrices.normalforms import hermite_normal_form

def lattice(m,N,a):
    scale=factorial(N)
    columns=[]
    u=[Q(1)]+[Q(0)]*m
    for n in range(N+1):
        if n:
            u=[x+y/n for x,y in zip(u,[Q(0)]+u[:-1])]
        for j in range(m+1):
            columns.append([0]*j+[int(t*scale) for t in u[:m+1-j]])
    A=hermite_normal_form(Matrix(columns).T,D=scale**(m+1))
    fact=factorial(m)
    cols=[]
    for i in range(m+1):
        E=Matrix(m+1,m+1,lambda j,k: fact//factorial(j-k)*(a*i)**(j-k) if j>=k else 0)
        cols.append(E*A)
    d=int(A.det())*fact**(m+1)
    det=int(hermite_normal_form(Matrix.hstack(*cols),D=d).det())
    return scale**(m+1)//int(A.det()),d//det

def val(x,p):
    v=0
    while x%p==0:
        x//=p
        v+=1
    return v

def test(m,N,a):
    A,B=lattice(m,N,a)
    for p in primerange(2,m+1):
        k=N//p
        H=val(factorial(N),p)
        lower=sum(min(j,k) for j in range(m+1))
        upper=H*(m+1)
        E=upper-lower
        def r(n):
            return sum(j//p for j in range(n+1)) if a%p else 0
        assert lower<=val(A,p)<=upper
        assert r(m-k)-E<=val(B,p)<=r(m)+E
        if p*p>m:
            assert val(A,p)==lower
            assert val(B,p)==r(m-k)

if __name__=="__main__":
    count=0
    for m in range(1,11):
        for N in range(1,m+1):
            for a in (1,6):
                test(m,N,a)
                count+=1
    print(count,"path lattice checks passed")
