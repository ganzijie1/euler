"""Rational checks of shifted Bernoulli rows and specialization."""
from sympy import Matrix, Rational, bernoulli, eye, zeros


def check(data, K, d):
    N=2**K
    t=[Rational(2)**b/q for q,b in data]
    u=[1-(N*x)%1 for x in t]
    dim=len(t)
    L=dim*(d+2)*2+1
    e=[[0]+[(-1)**(m+1)*bernoulli(m,y)/(m*x**m)
               for m in range(1,L+d+2)] for x,y in zip(t,u)]
    for i in range(dim):
        assert e[i][1]==(u[i]-Rational(1,2))/t[i]
    rows=Matrix([r[1+s:L+s] for r in e for s in range(d+2)])
    pivots=rows.rref()[1]
    assert len(pivots)==dim*(d+2)
    L=max(pivots)+2
    C=Matrix([r[1+s:L+s+1] for r in e for s in range(1,d+1)])
    A=Matrix.hstack(*C.nullspace())
    assert C*A==zeros(C.rows,A.cols)
    for value in (1,2,N):
        heads=[]
        for r in e:
            head=[0]
            for k in range(1,L+1):
                head.append(value*head[-1]+r[k])
            heads.append(head[1:])
        P=Matrix(heads)*A
        assert P.rank()==dim
    print(K,d,dim,L,A.cols,flush=True)


if __name__=='__main__':
    for data in (((3,0),(9,1),(27,0)),((3,0),(3,1),(5,0),(7,-1))):
        for K in (8,11):
            for d in (1,3,5):
                check(data,K,d)
