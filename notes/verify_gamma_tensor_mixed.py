"""Test rational scalar relations over square arrays."""
from math import comb,factorial,lcm,gcd
from fractions import Fraction as F
from flint import nmod_mat
def test(k,d):
    n=2**k
    m=d+k+3
    p=1000000007
    c=[F((-1)**j*comb(d,j)*factorial(j)*comb(n+j-1,j)**(k-1),j*comb(2*n-1,j)**k) for j in range(1,d+1)]
    D=lcm(*(v.denominator for v in c))
    nums=[int(D*v) for v in c]
    U=[[comb(n+i+j-1,j-1) for j in range(1,d+1)] for i in range(m)]
    A=[sum(x*y*z for x,y,z in zip(u,v,nums)) for u in U for v in U]
    assert gcd(*A)==gcd(*nums)
    def delta(i,j):
        return {m*i+j:1}
    def add(a,b,h=1):
        a=a.copy()
        for r,v in b.items():
            a[r]=a.get(r,0)+v*h
        return a
    def shift(a,x,y):
        return {r+x*m+y:v for r,v in a.items()}
    def linear(a,b,h,axis=0):
        ans={}
        for r,v in a.items():
            t=n+divmod(r,m)[axis]+1
            ans[r]=ans.get(r,0)+(b-h*t)*v
            j=r+(m if axis==0 else 1)
            ans[j]=ans.get(j,0)+h*t*v
        return ans
    data=[]
    def emit(row):
        assert all(0<=i<m*m for i in row)
        assert sum(A[i]*v for i,v in row.items())==0
        data.append([row.get(i,0)%p for i in range(m*m)])
    for i in range(m):
        for j in range(m):
            e=delta(i,j)
            if i+d<m: emit({m*(i+b)+j:(-1)**b*comb(d,b) for b in range(d+1)})
            if j+d<m: emit({m*i+j+b:(-1)**b*comb(d,b) for b in range(d+1)})
            if i+1<m and j+1<m: emit(add(linear(e,0,1),linear(e,0,1,1),-1))
            if i>=1 and i+k+1<m and j>=1:
                left=e
                right=linear(linear(e,d-1,-1),1,1)
                for _ in range(k): left=linear(left,2*n-2,-1)
                for _ in range(k-1): right=linear(right,n+1,1)
                left=add(left,shift(left,-1,0),-1)
                left=add(left,shift(left,0,-1),-1)
                emit(add(left,right))
    rank=nmod_mat(data,p).rank()
    assert rank==m*m-1
    print(k,d,m,rank,len(data))
for k,d in ((3,2),(4,4),(5,6),(6,9)):
    test(k,d)

