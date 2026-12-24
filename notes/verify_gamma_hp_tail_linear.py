from math import factorial as f,comb,lcm
from fractions import Fraction as Q
from sympy import Matrix
for n in (1,3,8,20,50):
    for m in (1,2,4,8,12):
        def a(r,k):
            return Q((-1)**k*f(k)*f(r)**2,f(r+1+k)**2)
        L=3*m+2
        den=(n+1)**2*lcm(*range(1,n+L+2))**2
        rows=[]
        for k in range(L+1):
            if k:
                assert n*n*a(n-1,k)==-k*a(n,k-1)
            row=[]
            for i in range(m+1):
                row.append(int(k==i))
                x=Q(0) if i>k else a(n,k-i)*f(k)/f(i)
                row.extend([x,x*(k-i)])
            assert all((e*den).denominator==1 for e in row)
            rows.append(row)
        A=Matrix(rows)
        assert A.det()
        v=A[:L,:].nullspace()[0]
        p=[v[3*i:3*i+3,:].T/f(i) for i in range(m+1)]
        C=Matrix([[0,0,0],[0,0,1],[1,-(n+1)**2,-2*(n+1)]])
        B=Matrix([[0,0,0],[0,0,0],[0,-1,-1]])
        R=[]
        for j in range(4):
            R.append(sum(p,Matrix.zeros(1,3)))
            nxt=[Matrix.zeros(1,3) for _ in range(len(p)+1)]
            for i,w in enumerate(p):
                nxt[i]+=i*w+w*C
                nxt[i+1]+=w*B
            p=nxt
        assert Matrix.vstack(*R).rank()==3
print('25 exact tail matrices')
