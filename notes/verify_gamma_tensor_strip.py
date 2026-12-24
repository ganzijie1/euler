"""Check the narrow-grid interpolation, one-step moves, endpoint, and rank."""
from fractions import Fraction as F
from math import comb,factorial,prod,gcd,lcm,isqrt
from flint import nmod_mat
def run(k):
    n=2**k
    d=k-1+k%2
    h=isqrt(n*k**4)
    I=list(range(n+h,n+h+d+2))
    lines=[]
    edges=[]
    def add(b,N,Z,parent=None,t=None,c=None):
        ix=len(lines)
        if parent is not None:
            edges.append((parent,ix,t,c))
        a=[F((-1)**j*comb(d,j)*factorial(j-1)*prod(comb(x+j-1,j) for x in N),prod(comb(x-1,j) for x in Z)) for j in range(1,d+1)]
        lines.append([sum(a[j-1]*comb(b+j-1,j-1)*comb(v+j-1,j-1) for j in range(1,d+1)) for v in I])
        return ix
    N=[n]*(k-1)
    Z=[2*n]*k
    r=add(n-1,N,Z)
    for i in range(1,d):
        r=add(n-1+i,N,Z,r,n-1+i,0)
    p=0
    for i in range(k):
        p=add(n-1,N,[2*n+1]*(i+1)+Z[i+1:],p,2*n,-1)
    q=1
    for i in range(k-1):
        q=add(n,[n+1]*(i+1)+N[i+1:],Z,q,n,1)
    r=0
    for _ in range(d+1):
        for i in range(2):
            Z[i]+=1
            r=add(n-1,N,Z,r,Z[i]-1,-1)
    y=sum(lines,[])
    den=lcm(*(v.denominator for v in y))
    g=gcd(*(int(v*den) for v in y))
    assert den%(g*lcm(*range(1,d+1)))==0
    rows=[]
    def emit(items):
        row=[0]*len(y)
        for b,i,c in items:
            row[b*len(I)+i]+=c
        assert sum(a*v for a,v in zip(row,y) if a)==0
        rows.append(row)
    for b in range(len(lines)):
        for i in range(2):
            emit([(b,i+j,(-1)**j*comb(d,j)) for j in range(d+1)])
    for b,e,t,c in edges:
        for i,a in enumerate(I[:-1]):
            sign=1 if c>=0 else -1
            emit([(e,i,t),(b,i,-t-c+sign*(a+1)),(b,i+1,-sign*(a+1))])
    for i in range(1,d+1):
        a=I[i]
        emit([(p,i,n),(p,i-1,-n),(q,i,d+a),(q,i+1,-a-1)])
    rank=nmod_mat(rows,1000000007).rank()
    assert rank==len(y)-1
    print(k,d,len(y),rank, max(sum(map(abs,row)) for row in rows))
for k in (4,5,7,8,11):
    run(k)

