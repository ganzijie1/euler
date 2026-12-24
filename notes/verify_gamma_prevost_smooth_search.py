from math import lcm
from flint import fmpz_mat as Mat
from fractions import Fraction as F
from sympy import primerange,bernoulli
def val(i,p):
    t=0
    while i%p==0:
        t+=1
        i//=p
    return t

def test(D,m,bound):
    I=[i for i in range(D,3*D+1) if all(i%p for p in primerange(bound+1,3*D+1))]
    ps=list(primerange(2,bound+1))
    L=lcm(*range(1,3*D+1))
    H=[0]
    for n in range(1,3*D+1):H.append(H[-1]+L//n)
    P=lcm(*I)
    C=Mat([[val(n,p) for p in ps]+[(P//n)**j for j in range(1,m+1)]+[H[n-1]] for n in I]+[[0]*(m+len(ps))+[-L]])
    M=Mat([[int(i==j) for j in range(len(I)+1)] for i in range(len(I)+1)])
    for k in [len(ps),1]+[1]*m:
        F0=Mat([r[:k] for r in C.tolist()])
        B=M*F0
        _,U=B.hnf(transform=True)
        if B.rank()>=M.nrows():return
        M=(Mat(U.tolist()[B.rank():])*M).lll()
        if C.ncols()==k:break
        C=Mat([r[k:] for r in C.tolist()])
    results=[]
    for row in M.tolist():
        *w,a=map(int,row)
        s=sum(w)
        if not s:continue
        assert sum(x*H[n-1] for x,n in zip(w,I))==L*a
        assert all(not sum(x*val(n,p) for x,n in zip(w,I)) for p in ps)
        assert all(not sum(F(x,n**j) for x,n in zip(w,I)) for j in range(1,m+1))
        b=abs(F(bernoulli(m+2)))/(m+2)*sum(F(abs(x),n**(m+2)) for n,x in zip(I,w))
        results.append((b,s,a,w))
    results.sort()
    if not results:return print(D,m,'none')
    b,s,a,w=results[0]
    other=next(((x,y,z) for x,y,z,_ in results if y*a!=s*z),None)
    print(D,m,bound,len(I),s,a,float(b),float(other[0]) if other else None,flush=True)
for D in (12,20,30,40,60,80,100,140):
    for m in ((2,4,6) if D<=60 else (8,10,12)):
        test(D,m,11)
