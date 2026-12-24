"""Formal recurrence test over rational numbers; no asymptotic conclusions."""
from fractions import Fraction as Q
from math import factorial
from sympy import Matrix

def run(r,m,n):
    order=(2*r+1)*m//(r+1)-1
    width=m*(2*r+1)
    H=[Q(0)]
    for j in range(1,order+n+6):
        H.append(H[-1]+Q(1,j))
    def tail(j):
        return Q(factorial(n),factorial(n+j)) if j else Q(0)
    rows=[]
    for j in range(order):
        for i in range(r+1):
            row=[Q(0)]*width
            if j<m:
                row[m*i+j]=1
            for t in range(min(m,j+1)):
                if i:
                    row[(r+i)*m+t]=H[n+j-t]*tail(j-t)
                if i<r:
                    row[(r+1+i)*m+t]=tail(j-t)
            rows.append(row)
    ker=Matrix(rows).nullspace()
    p=[Q(0)]*width
    for j,vec in enumerate(ker):
        p=[x+(j+1)*Q(y) for x,y in zip(p,vec)]
    P=[p[j:j+m] for j in range(0,width,m)]
    vals=[]
    for _ in range(2*r+12):
        vals.append([sum(row) for row in P])
        A=P[:r+1]
        B=P[r+1:]
        out=[]
        for R,deg in [(A,r),(B,r-1)]:
            for i,row in enumerate(R):
                nxt=[Q(0)]*(len(row)+1)
                for j,v in enumerate(row):
                    nxt[j]+=(j+n*deg)*v
                    nxt[j+1]-=deg*v
                    if i:
                        nxt[j]-=(deg-i+1)*R[i-1][j]
                    if deg==r:
                        if i:
                            nxt[j+1]+=H[n]*B[i-1][j]
                        if i<r:
                            nxt[j+1]+=B[i][j]
                out.append(nxt)
        P=out
        for j in range(order):
            for i in range(r+1):
                a=P[i][j] if j<len(P[i]) else 0
                for t in range(min(len(P[i]),j+1)):
                    if i:
                        a+=P[r+i][t]*H[n+j-t]*tail(j-t)
                    if i<r:
                        a+=P[r+1+i][t]*tail(j-t)
                assert a==0
        if len(vals)>=2*r+1 and len(Matrix(vals).rref()[1])==2*r+1:
            break
    assert len(Matrix(vals).rref()[1])==2*r+1
    for u,v in [(1,0),(0,1),(7,-4),(11,-7)]:
        def val(w):
            return sum(t*u**i*v**(len(w)-1-i) for i,t in enumerate(w))
        assert len(Matrix([(val(w[:r+1]),val(w[r+1:])) for w in vals]).rref()[1])==2
    print(r,m,n,len(vals),"OK")

for r in range(2,6):
    for n in (0,3,31):
        run(r,9,n)

