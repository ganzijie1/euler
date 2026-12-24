from math import factorial,prod
from flint import fmpz_poly as P, fmpz_mat as Mat
z=P([0,1])
count=0
for xs in [[1],[-1,2],[1,-2,3],[-3,-2,1,2]]:
    m=len(xs)
    for n in range(1,9):
        N=m*n
        rows=[]
        for k in range(m+1):
            M=N+k
            B=z**k*prod((z-x)**n for x in xs)
            Q=P([int(B[j])*factorial(M)//factorial(j) for j in reversed(range(M+1))])
            row=[int(Q(1))]
            for x in xs:
                f=P([factorial(i)*x**i for i in range(M+n+3)])
                v=Q*f
                row.append(sum(int(v[i]) for i in range(M+1)))
                assert all(v[i]==0 for i in range(M+1,M+n))
                assert v[M+n]==factorial(M)*factorial(n)*x**(2*n+k)*prod((x-b)**n for b in xs if b!=x)
                assert all(v[i]%(factorial(M)*factorial(n))==0 for i in range(M+n,M+n+3))
            rows.append(row)
        c=prod(factorial(N+k)*factorial(n) for k in range(m))
        c*=prod(x**(2*n)*prod((x-b)**n for b in xs if b!=x) for x in xs)
        c*=prod(x-y for i,x in enumerate(xs) for y in xs[:i])
        assert Mat(rows).det()==c!=0
        count+=1
print('pade determinants',count)
