from sympy import Matrix, Rational as Q
from math import factorial as f
count=0
max_excess=0
for blocks in [{1:1,-2:2},{1:2,-1:2},{1:1,2:1,-3:2},{2:3,3:2}]:
    m=sum(blocks.values())
    for n in (1,2,3):
        N=m*n+n//2
        h=[[1]+[0]*(m-1)]
        for l in range(1,N+n+1):
            h.append([l*x+y for x,y in zip(h[-1],[0]+h[-1])])
        mat=Matrix([[h[j+l][r]*x**j*Q(1,f(j)) for j in range(N+1)]
           for x,b in blocks.items() for r in range(b) for l in range(1,n+1)])
        for vec in mat.nullspace():
            q=[vec[N-j]*Q(f(N),f(N-j)) for j in range(N+1)]
            V=[q]+[[sum(q[j-l]*h[l][r]*x**l for l in range(j+1)) for j in range(N+1)]
                 for x,b in blocks.items() for r in range(b)]
            rows=[]
            def step(z):
                return [0]+[i*t for i,t in enumerate(z)]
            for d in range(N-m*n+m*(m+1)//2+1):
                rows.append([sum(z) for z in V])
                if len(rows)>m and Matrix(rows).rank()==m+1:
                    break
                U=[step(V[0])]
                for x,b in blocks.items():
                    for r in range(b):
                        j=len(U)
                        t=step(V[j])
                        for i,y in enumerate(V[j]):
                            t[i]-=y/x
                            if not r:t[i]+=V[0][i]/x
                            t[i+1]+=y+(V[j-1][i] if r else 0)
                        U.append(t)
                V=U
            assert Matrix(rows).rank()==m+1
            max_excess=max(max_excess,d-m)
            count+=1
print('rank checks',count,'max extra derivatives',max_excess)
