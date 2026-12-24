"""Integral search and rational upper bounds for the dilation criterion."""
from math import comb, factorial, lcm
from fractions import Fraction as F
from sympy import primerange
from flint import fmpz_mat
from scipy.optimize import linprog
import numpy as np
from gamma_jacobi_log import short_kernel, valuation


def search(r,L,M,density=False):
    ns=list(range(L,M+1))
    ps=list(primerange(2,M+r))
    D=lcm(*range(1,r+1))
    p=[sum((-1)**(i-1)*comb(r,i)*(D//i) for i in range(j+1,r+1)) for j in range(r)]
    H=[F(0)]
    for j in range(1,M):
        H.append(H[-1]+F(1,j))
    den=lcm(*range(1,M))
    def logrow(n):
        return [sum(v*valuation(n+j,q) for j,v in enumerate(p)) for q in ps]
    rows=[logrow(n) for n in ns]
    data=[[a-b for a,b in zip(x,y)]+[-den//n] for n,x,y in zip(ns,rows,rows[1:])]
    data.extend([rows[-1]+[int(H[-1]*den)%den],[0]*len(ps)+[-den]])
    lattice=short_kernel(fmpz_mat(data))
    if not lattice:
        return
    if density:
        return density_search(r,L,M,lattice,density=="audit")
    weights=[max(1,round((M/n)**(r+1))) for n in ns[:-1]]+[max(1,M//r)]
    basis=fmpz_mat([[d*v for v,d in zip(row,weights)] for row in lattice]).lll().tolist()
    W=[[int(v)//d for v,d in zip(row,weights)] for row in basis]
    mat=np.array(basis,dtype=float).T
    scale=np.max(abs(mat),axis=1)
    scaled=mat/np.maximum(1,scale[:,None])
    result=linprog([0]*len(W)+[-1],A_ub=np.column_stack((-scaled,(scale>0).astype(float))),
                   b_ub=np.zeros(len(ns)),bounds=[(-1,1)]*len(W)+[(0,1)])
    if not result.success:
        return
    for k in range(60):
        xs=[round(2**k*v) for v in result.x[:-1]]
        y=[sum(a*b for a,b in zip(xs,col)) for col in zip(*W)]
        if min(y)<0 or y[-1]<=0:
            continue
        w=[a-b for a,b in zip(y,[0]+y)]
        A=sum(t*H[n-1] for n,t in zip(ns,w))
        assert A.denominator==1
        assert all(sum(a*b for a,b in zip(col,w))==0 for col in zip(*rows))
        err=F(factorial(r),r+1)*(sum(F(a,n**(r+1)) for n,a in zip(ns,y))+F(y[-1],r*M**r))
        return y[-1],int(A),float(err),w


def density_search(r,L,M,lattice,audit=False):
    n=M-L+1
    moments=[F(1)]
    for j in range(2*n):
        moments.append(moments[-1]*F(L+j,L+r+j))
    d=lcm(*(v.denominator for v in moments))
    gram=fmpz_mat([[int(moments[i+j]*d) for j in range(n)] for i in range(n)])
    B=fmpz_mat([[int(a-b) for a,b in zip(w[:n],[0]+w)] for w in lattice])
    reduced,T=(B*gram*B.transpose()).lll(rep='gram',gram='exact',transform=True)
    B=T*B
    var=F(r*(L+r-1),(L-1)**2*(L-2))
    beta=F(1,r*comb(L+r-1,r))
    cert=[]
    audit_rows=[]
    H=[F(0)]
    for j in range(1,M):
        H.append(H[-1]+F(1,j))
    for i,w in enumerate(B.tolist()):
        w=list(map(int,w))
        mu=sum(a*b for a,b in zip(w,moments))
        s2=F(int(reduced[i,i]),d)-mu**2
        assert s2>=0
        A=sum(a*b for a,b in zip(w,H[L-1:]))
        assert A.denominator==1
        if A or sum(w):
            audit_rows.append((i,sum(w),int(A),mu**2>var*s2))
        if mu**2>var*s2:
            bound=beta*(abs(mu)*F(L+r-1,L-1)+abs(mu))/(r+1)
            cert.append((float(bound),sum(w),i,w))
    if audit:
        from math import gcd
        dets=[a*d-b*c for i,a,b,_ in audit_rows for j,c,d,_ in audit_rows if i<j]
        return len(lattice),len(audit_rows),gcd(*dets),audit_rows[-3:]
    return len(cert),min(cert,default=None)


if __name__=="__main__":
    for r in range(1,13):
        s=search(r,24,96)
        print(r,s and s[:3],flush=True)

