from fractions import Fraction as F
from math import comb


def columns(n):
    H=[F(0)]
    for j in range(1,n+1):
        H.append(H[-1]+F(1,j))
    for i in range(n):
        b=[comb(n-i,k-i)**2 if k>=i else 0 for k in range(n+1)]
        r=[2*b[k]*(H[k-i]-H[n-k]) for k in range(n+1)]
        for j in (0,1):
            d=[(i-k)*b[k] if j else b[k] for k in range(n+1)]
            v=[b[k]+(i-k)*r[k] if j else r[k] for k in range(n+1)]
            yield v[:n],sum(d[k]*H[k] for k in range(n+1))


def solve(n,sgn):
    import sympy as s
    cols=list(columns(n))
    R=s.Matrix([v for v,b in cols]).T
    B=s.Matrix([[b for v,b in cols]])
    rhs=s.Matrix([sgn*((k==1)-(k==0)) for k in range(n)])
    # Exact simplex, feasible initial basis from the triangular residue columns.
    idx=[]
    w=rhs.copy()
    for i in range(n):
        j=2*i+(1 if w[i]>0 else 0)
        idx.append(j)
        w-=R[:,j]*(w[i]/R[i,j])
    loops=0
    while True:
        loops+=1
        inv=R[:,idx].inv()
        x=inv*rhs
        assert min(x)>=0
        cost=B-B[:,idx]*inv*R
        if max(cost)<=0:
            return (B[:,idx]*x)[0],idx,x,loops
        j=next(i for i,c in enumerate(cost) if c>0)
        z=inv*R[:,j]
        _,_,k=min((x[i]/z[i],idx[i],i) for i in range(n) if z[i]>0)
        idx[k]=j


if __name__=='__main__':
    from mpmath import mp
    mp.dps=30
    for n in range(1,17):
        for sg in (1,-1):
            b,idx,x,loops=solve(n,sg)
            print(n,sg,str(b)[:25],float(sg*mp.euler-b),sorted(idx),loops,flush=True)
