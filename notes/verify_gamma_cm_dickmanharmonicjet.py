from math import factorial as f,comb
from flint import fmpz_poly as P,fmpz_mat as Mat
t=P([0,1])
count=0
for m in range(1,6):
    for n in range(1,9):
        N=m*n
        rows=[]
        lead=[]
        v=[P([1])]
        for i in range(1,N+m+n+2):
            v.append(v[-1]*(i+t))
        for k in range(m+1):
            M=N+k
            b=[sum((-1)**(n*m+h)*comb(j,h)*comb(h+n+1,n)**m*(-1-h-n)**k for h in range(j+1)) for j in range(M+1)]
            q=[b[j]*(f(M)//f(j)) for j in range(M+1)]
            row=[sum(q)]
            for r in range(m):
                row.append(sum(q[j]*sum(v[i][r] for i in range(j+1)) for j in range(M+1)))
                for l in range(1,n+1):
                    assert sum(q[j]*v[j+l][r] for j in range(M+1))==0
            rows.append(row)
            if k<m:
                lead.append([sum(q[j]*v[j+n+1][r] for j in range(M+1)) for r in range(m)])
        assert Mat(rows).det()==Mat(lead).det()*q[-1]!=0
        count+=1
print('harmonic jet determinants',count)
