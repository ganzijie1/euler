from sympy import Matrix,zeros,Rational as Q
from itertools import product
from math import factorial as f, lcm
count=0
for X,deg in [([1],4),([1,1],2),([-1,2],2),([1,1,-1],2)]:
    for n in (1,2,3):
        words=[w for w in product(range(deg+1),repeat=len(X)) if sum(w)<=deg]
        M=len(words)-1
        N=M*n+n//2
        A,B=zeros(M+1),zeros(M+1)
        for i,w in enumerate(words):
            for j,s in enumerate(w):
                if s==0: continue
                v=list(w)
                v[j]-=1
                A[i,i]+=Q(s,X[j])
                B[i,i]-=s
                if j and X[j]==X[j-1]:
                    v[j-1]+=1
                    B[i,words.index(tuple(v))]-=s
                else:
                    A[i,words.index(tuple(v))]-=Q(s,X[j])
        assert A.is_diagonalizable()
        Y=[]
        for w in words:
            y=[1]+[0]*(N+n)
            for j,s in enumerate(w):
                h=[f(l)*X[j]**l for l in range(N+n+1)]
                if j and X[j]==X[j-1]:
                    h=[int(v*sum(Q(1,i) for i in range(1,l+1))) for l,v in enumerate(h)]
                for _ in range(s):
                    y=[sum(h[i]*y[l-i] for i in range(l+1)) for l in range(N+n+1)]
            Y.append(y)
        L=lcm(*range(1,N+n+1))
        assert all(v*L**(2*deg)%f(j)==0 for y in Y for j,v in enumerate(y))
        vec=[Matrix([y[i] for y in Y]) for i in range(N+n+1)]
        for j in range(1,N+n+1):
            assert (j-1)*vec[j-1]==A*vec[j]+B*vec[j-1]
        mat=Matrix([[Q(y[j+l],f(j)) for j in range(N+1)] for y in Y[1:] for l in range(1,n+1)])
        for b in mat.nullspace():
            q=[b[N-j]*Q(f(N),f(N-j)) for j in range(N+1)]
            v=[sum((q[k]*vec[j-k] for k in range(j+1)),zeros(M+1,1)) for j in range(N+1)]
            rows=[]
            for order in range(M*(M+1)//2+n//2+1):
                rows.append(sum(v,zeros(M+1,1)))
                if order>=M and Matrix.hstack(*rows).rank()==M+1:break
                v=[-A*v[0]]+[(i*x-B*x)-(A*v[i+1] if i+1<len(v) else zeros(M+1,1)) for i,x in enumerate(v)]
            assert Matrix.hstack(*rows).rank()==M+1
            count+=1
print('monomial checks',count)
