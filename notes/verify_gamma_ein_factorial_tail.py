"""Coefficient and rank checks for E tails; negative-node interpolation."""
from math import factorial,comb,lcm
from fractions import Fraction as F
from sympy import Matrix

def tail(n,m):
    H=[F(0)]
    for i in range(1,n+4*m+1):
        H.append(H[-1]+F(1,i))
    D=lcm(*range(1,4*n+1))
    V=[Matrix([1,0,0])]
    C=Matrix([[0,0,0],[0,-n,0],[0,1,-n]])
    G=Matrix([[0,0,0],[1,1,0],[H[n],0,1]])
    for j in range(1,4*m+1):
        a=F(factorial(n),factorial(n+j))
        V.append(Matrix([0,a,H[n+j]*a]))
        assert j*V[j]==C*V[j]+G*V[j-1]
    L=29*m//10
    rows=[]
    for k in range(L):
        row=[]
        for j in range(m+1):
            row.extend(D**2*factorial(k)*(V[k-j] if k>=j else Matrix.zeros(3,1))/factorial(j))
        assert all(x.is_Integer for x in row)
        rows.append(row)
    vec=Matrix(rows).nullspace()[0]
    vec*=lcm(*(int(z.q) for z in vec))
    p=[vec[3*i:3*i+3,:].T/factorial(i) for i in range(m+1)]
    A=[]
    for j in range(3*m+6-L):
        v=factorial(m)*lcm(*range(1,n+1))*sum(p,Matrix.zeros(1,3))
        assert all(z.is_Integer for z in v)
        A.append(v)
        nxt=[Matrix.zeros(1,3) for _ in range(len(p)+1)]
        for i,w in enumerate(p):
            nxt[i]+=w*i+w*C
            nxt[i+1]+=w*G
        p=nxt
    assert len(Matrix.vstack(*A).rref()[1])==3

def remove(n,k):
    H=sum(F(1,i) for i in range(1,n+1))
    def W(t):
        j=comb(t,n) if t>=0 else (-1)**n*comb(n-t-1,n)
        return j*j+factorial(n)*(H-1)*((t-n)**2-t)
    values=[F(0)]
    for r in range(1,k+1):
        values.append((-W(-r)-(n+r)**2*values[-1])/r)
    coeff=[sum((-1)**(j-i)*comb(j,i)*values[i] for i in range(j+1))*factorial(k) for j in range(k+1)]
    assert all(z.denominator==1 for z in coeff)
    def S(r):
        return sum(comb(r,j)*v for j,v in enumerate(coeff))
    for r in range(1,k+1):
        assert factorial(k)*W(-r)+(n+r)**2*S(r-1)+r*S(r)==0

for n,m in [(12,5),(20,8),(40,12),(65,17)]:
    tail(n,m)
    remove(n,m)
    print(n,m,'OK')
