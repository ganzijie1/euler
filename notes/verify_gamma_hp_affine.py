"""Check finite interpolation, differentiation and divisibility exactly."""
from flint import fmpq as Q, fmpq_mat as M, fmpq_poly as P
from math import factorial, comb, lcm
z=P([0,1])
one=P([1])
def run(n,r,s,m,m0=None):
    smooth=m0 is not None
    h=[Q(0)]
    for j in range(1,n+1):
        h.append(h[-1]+Q(1,j))
    c=[factorial(j)*comb(n,j)**2 for j in range(n+1)]
    U=P(c)
    V=P([a*(2*h[n-i]-h[i]) for i,a in enumerate(c)])
    a={(0,0):U,(1,0):z*U.derivative()}
    w={(0,0):V,(1,0):z*V.derivative()+U,(0,1):one}
    forms=[{(0,0):one},a] if smooth else [a,w]
    def indices(d,b):
        return [(i,k) for k in range(b+1) for i in range(d-k+1)]
    out=indices(r,s)
    blocks=[indices(r,0),indices(r-1,0)] if smooth else [indices(r-1,s),indices(r-1,s-1)]
    rows=[(b,i,k) for b in range(2) for i,k in blocks[b]]
    cols=[(b,i,k,j) for b,i,k in rows for j in range(1+(m0 if smooth and b==0 else m))]
    H=len(out)-int(not smooth)
    L=(len(cols)-1)//H
    mat=M([[forms[b].get((x-i,y-k),P())[p-j] if p>=j else 0 for b,i,k,j in cols] for x,y in out for p in range(L)])
    R,d=mat.rref()
    piv=[next(j for j in range(len(cols)) if R[i,j]) for i in range(d)]
    X=[Q(0)]*len(cols)
    for j in range(len(cols)):
        if j not in piv:
            X[j]=Q(j+1)
            for i,p in enumerate(piv):
                X[p]-=(j+1)*R[i,j]
    assert any(X) and (mat*M([X]).transpose()).rank()==0
    den=lcm(*(int((v/factorial(idx[-1])).denominator) for v,idx in zip(X,cols)))
    row={u:P() for u in rows}
    for (b,i,k,j),v in zip(cols,X):
        row[b,i,k]+=den*v*z**j
    def pair():
        g={u:P() for u in out}
        for (b,i,k),v in row.items():
            for (x,y),f in forms[b].items():
                g[i+x,k+y]+=f*v
        return g
    def op(g,d):
        ans={u:P() for u in g}
        for (i,k),v in g.items():
            ans[i,k]+=z*z*v.derivative()-i*(1+2*n*z)*v
            if i: ans[i-1,k]-=i*z*v
            if k: ans[i+1,k-1]+=k*v
            if i+k<d: ans[i+1,k]+=n*n*(d-i-k)*z*v
        return ans
    data=[]
    factor=lcm(*range(1,n+m+2))**2
    g=pair()
    assert all(all(not p[j] for j in range(L)) for p in g.values())
    for t in range(len(rows)+3):
        assert pair()==g
        assert all((v*factor/factorial(L)).denominator==1 for p in g.values() for v in p.coeffs())
        data.append([row[u](1) for u in rows])
        nxt={}
        for b in range(2):
            new=op({u:row[(b,)+u] for u in blocks[b]},r-1+int(smooth and b==0))
            for u,v in new.items():
                nxt[(b,)+u]=v
        if not smooth:
            for u in blocks[1]:
                nxt[(0,)+u]-=z*row[(1,)+u]
        g=op(g,r)
        row=nxt
    print(n,r,s,m,m0,L,d,H*L,M(data).rank(),len(rows),flush=True)
if __name__=='__main__':
    for r in [3,4,5]:
        run(18,r,0,9,18//(r+1))
    for r,s in [(4,1),(5,2),(6,2),(15,1)]:
        run(9,r,s,5)

