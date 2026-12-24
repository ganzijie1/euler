from flint import nmod_mat
from math import comb
from itertools import product

def check(d,p):
    a=pow(2,pow(3,-1,p-1),p)
    assert a**3%p==2
    ns=[(3*(i+j*a+k*a*a)%p,d+1-i-j-k)
        for i,j,k in product(range(d+1),repeat=3) if i+j+k<=d]
    N=comb(d+4,4)
    fac=[1]
    for j in range(1,N):
        fac.append(fac[-1]*j%p)
    inv=[pow(v,-1,p) for v in fac]
    cols=[]
    det=1
    for i,(x,m) in enumerate(ns):
        for y,n in ns[:i]:
            det=det*pow(x-y,m*n,p)%p
        for h in range(m):
            det=det*fac[h]%p
            cols.append([0]*h+[pow(x,j,p)*inv[j]%p for j in range(N-h)])
    for v in inv:
        det=det*v%p
    assert det!=0 and nmod_mat(cols,p).det()==det
    return N

for d in range(1,8):
    print(d,[check(d,p) for p in [1000000007,10000019,1000037]])
