"""Exact checks on the factorial auxiliary rows for HP approximations."""
from math import comb, factorial, gcd, lcm
from fractions import Fraction as F
from sympy import Matrix

def check(n,m,a):
    d=2*a+1
    N=n+m
    H=[F(0)]
    for j in range(1,N+1):
        H.append(H[-1]+F(1,j))
    w=lambda r,j:comb(r,j)**a*factorial(j)
    c=lambda r,j:a*H[r-j]-(a-1)*H[j]
    Y=[]
    for j in range(n+1):
        u=w(n,j)
        v=u*c(n,j)
        Y.append(Matrix([int(j==0)]+[t*j**l for t in (u,v) for l in range(a)]))
    C=Matrix.zeros(d)
    G=Matrix.zeros(d)
    sign=(-1)**a
    for end in (a,2*a):
        for h in range(a-1):
            G[end-a+1+h,end-a+2+h]=1
        C[end,end]=sign
        for h in range(a):
            G[end,end-a+1+h]=-sign*comb(a,h)*n**(a-h)*(-1)**h
    C[2*a,0]=-sign*int(a==2)
    C[2*a,a-1]=sign*(a-1)
    for h in range(a):
        G[2*a,h+1]=sign*a*comb(a-1,h)*n**(a-1-h)*(-1)**h
    zero=Matrix.zeros(d,1)
    assert C*Y[0]==zero
    for j in range(n+1):
        assert (C*Y[j+1] if j<n else zero)+G*Y[j]==j*Y[j]
    for j in range(m+1,N+1):
        for i in range(m+1):
            R,Rp=F(factorial(n)**a,factorial(N)**a),0
            for l in range(i):
                for _ in range(a-1):
                    R,Rp=(j-l)*R,R+(j-l)*Rp
            for l in range(i+1,m+1):
                u=n-j+l
                for _ in range(a):
                    R,Rp=u*R,u*Rp-R
            assert R*w(N,j)==(w(n,j-i) if j-i<=n else 0)
            assert (R*c(N,j)+Rp)*w(N,j)==(w(n,j-i)*c(n,j-i) if j-i<=n else 0)
    D=lcm(*range(1,N+2))
    rows=[]
    for k in range(N+1):
        row=[]
        for i in range(m+1):
            row.extend(factorial(i)*(Y[k-i] if 0<=k-i<=n else zero))
        scaled=[a*D**2/factorial(k) for a in row]
        assert all(a.is_Integer for a in scaled)
        rows.append(scaled)
    M=Matrix(rows)
    assert len(M.rref()[1])==d*(m+1)
    L=d*m
    v=M[:L,:].nullspace()[0]
    v=v*lcm(*(int(z.q) for z in v))
    p=[v[d*i:d*i+d,:].T*factorial(i) for i in range(m+1)]
    y=sum(Y,zero)
    P=[]
    for j in range(16):
        r=sum(p,Matrix.zeros(1,d))
        assert (D**2*(r*y)[0])%factorial(L)==0
        P.append(r)
        if len(P)>=d and len(Matrix.vstack(*P).rref()[1])==d:
            break
        nxt=[Matrix.zeros(1,d) for _ in range(len(p)+1)]
        for i,t in enumerate(p):
            nxt[i]+=t*C
            nxt[i+1]+=i*t+t*G
        p=nxt
    b=y[a+1]/y[1]
    B=Matrix.zeros(1,d)
    B[0,1],B[0,a+1]=-b.p,b.q
    J=Matrix.vstack(B,*P)
    basis=list(J.T.rref()[1])
    assert len(basis)==d and basis[0]==0
    det=J[basis,:].det()
    assert det and (D**2*det)%factorial(L)==0
    print(a,n,m,"rank",M.cols,"jet",len(P)-1)

if __name__=='__main__':
    for a in range(2,6):
        for m in range(1,4):
            check(2*a*m+2*a+2,m,a)
