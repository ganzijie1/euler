from math import comb, factorial as f, prod
from flint import fmpq_mat as Mat, fmpq as F
count=0
for J in range(9):
    for k in range(10):
        d=k+2
        G=Mat([[F(f(i+j+J+1)*f(J),f(i+j+2*J+2)) for i in range(d)] for j in range(d)])
        assert G.det()==prod(F(f(l)*f(J+1+l)*f(J+l),f(2*J+k+3+l)) for l in range(d))
        n=2*J+3*d+2
        for i in range(J+d+1,n-J):
            a=n+d-1-i
            poly=[0]*(n+1)
            for j in range(a+1):
                b=i+j-d
                c=(-1)**j*comb(a,j)*comb(i+j,d)
                poly[b]+=c
                poly[b+1]-=c
            for l in range(k+1):
                assert sum(F(x,l+j+1) for j,x in enumerate(poly))==0
            assert sum(F(x,1)*sum(F(1,r) for r in range(1,j+1)) for j,x in enumerate(poly))==0
            count+=1
print('many integral bases',count)
