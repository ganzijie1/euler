"""Exact checks on the factorial auxiliary rows for HP approximations."""
from math import comb, factorial, gcd, lcm
from fractions import Fraction as F
from sympy import Matrix

def check(n,m,m0):
    N=n+m
    H=[F(0)]
    for j in range(1,N+1):
        H.append(H[-1]+F(1,j))
    w=lambda r,j:comb(r,j)**2*factorial(j)
    c=lambda r,j:2*H[r-j]-H[j]
    Y=[]
    for j in range(n+1):
        u=w(n,j)
        v=u*c(n,j)
        Y.append(Matrix([int(j==0),u,j*u,v,j*v]))
    C=Matrix([[0]*5,[0]*5,[0,0,1,0,0],[0]*5,[-1,1,0,0,1]])
    G=Matrix([[0]*5,[0,0,1,0,0],[0,-n*n,2*n,0,0],[0,0,0,0,1],[0,2*n,-2,-n*n,2*n]])
    zero=Matrix.zeros(5,1)
    assert C*Y[0]==zero
    for j in range(n+1):
        assert (C*Y[j+1] if j<n else zero)+G*Y[j]==j*Y[j]
    for j in range(m+1,N+1):
        for i in range(m+1):
            R,Rp=F(factorial(n)**2,factorial(N)**2),0
            for a in range(i):
                R,Rp=(j-a)*R,R+(j-a)*Rp
            for a in range(i+1,m+1):
                u=n-j+a
                R,Rp=u*u*R,u*u*Rp-2*u*R
            assert R*w(N,j)==(w(n,j-i) if j-i<=n else 0)
            assert (R*c(N,j)+Rp)*w(N,j)==(w(n,j-i)*c(n,j-i) if j-i<=n else 0)
    D=lcm(*range(1,N+2))
    rows=[]
    for k in range(N+1):
        row=[]
        for i in range(m+1):
            row.extend(factorial(i)*(Y[k-i] if 0<=k-i<=n else zero))
        row.extend(factorial(i)*Y[0][0]*int(k==i) for i in range(m+1,m0+1))
        scaled=[a*D**2/factorial(k) for a in row]
        assert all(a.is_Integer for a in scaled)
        rows.append(scaled)
    M=Matrix(rows)
    assert len(M.rref()[1])==5*(m+1)+m0-m
    L=4*m+m0
    v=M[:L,:].nullspace()[0]
    v=v*lcm(*(int(z.q) for z in v))
    p=[v[5*i:5*i+5,:].T*factorial(i) for i in range(m+1)]
    for i in range(m+1,m0+1):
        p.append(Matrix([[v[5*(m+1)+i-m-1]*factorial(i),0,0,0,0]]))
    y=sum(Y,zero)
    P=[]
    for j in range(16):
        assert all(t[:,1:]==Matrix.zeros(1,4) for t in p[m+j+1:])
        r=sum(p,Matrix.zeros(1,5))
        assert (D**2*(r*y)[0])%factorial(L)==0
        P.append(r)
        if len(P)>=5 and len(Matrix.vstack(*P).rref()[1])==5:
            break
        nxt=[Matrix.zeros(1,5) for _ in range(len(p)+1)]
        for i,t in enumerate(p):
            nxt[i]+=t*C
            nxt[i+1]+=i*t+t*G
        p=nxt
    b=y[3]/y[1]
    B=Matrix([[0,-b.p,0,b.q,0]])
    J=Matrix.vstack(B,*P)
    basis=list(J.T.rref()[1])
    assert len(basis)==5 and basis[0]==0
    det=J[basis,:].det()
    assert det and (D**2*det)%factorial(L)==0
    print(n,m,"rank",M.cols,"jet",len(P)-1)

if __name__=='__main__':
    for m in range(1,9):
        check(6*m+6,m,3*m)


