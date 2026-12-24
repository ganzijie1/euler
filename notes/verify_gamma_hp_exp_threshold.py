"""Weighted interpolation after elimination of the constant block."""
from flint import fmpq as Q, fmpq_mat as M, fmpq_poly as Poly
from math import comb, factorial, lcm
z=Poly([0,1])
def check(n,m,r):
    harm=[Q(0)]
    for i in range(1,n+m+2):
        harm.append(harm[-1]+Q(1,i))
    q=r+1
    D=3*r+1
    m0=n-2*m
    L=m0+(797*m)//600
    w=[comb(n,i)**2*factorial(i) for i in range(n+1)]
    u=Poly(w)
    v=Poly([a*(2*harm[n-i]-harm[i]) for i,a in enumerate(w)])
    g=[Poly([1]),v,v.derivative()*z+u,u,u.derivative()*z]
    def coeff(j,h,s,i):
        if s<q: return int(j==i and h==s)
        a,b=divmod(s-q,r)
        if h not in (b,b+1) or j<i: return 0
        return g[1+a+2*(h-b)][j-i]
    cols=[(s,i) for s in range(q,D) for i in range(m+1)]
    A=M([[coeff(j,h,s,i) for s,i in cols] for h in range(q) for j in range(m0+1,L)])
    R,d=A.rref()
    assert d==A.nrows()
    piv=[next(j for j in range(A.ncols()) if R[i,j]) for i in range(d)]
    X=[Q(0)]*A.ncols()
    for c in range(len(X)):
        if c not in piv:
            X[c]=Q(1+c)
            for i,j in enumerate(piv):
                X[j]-=R[i,c]*X[c]
    assert (A*M([X]).transpose()).rank()==0
    den=lcm(*(int((v/factorial(i%(m+1))).denominator) for i,v in enumerate(X)))
    row=[Poly() for _ in range(q)]+[Poly(X[i:i+m+1])*den for i in range(0,len(X),m+1)]
    def pair(row):
        a,b,c=row[:q],row[q:q+r],row[q+r:]
        return [a[j]+(b[j]*g[1]+c[j]*g[2] if j<r else 0)+(b[j-1]*g[3]+c[j-1]*g[4] if j else 0) for j in range(q)]
    row[:q]=[-Poly(h.coeffs()[:m0+1]) for h in pair(row)]
    H=pair(row)
    assert all(all(not p[j] for j in range(L)) for p in H)
    assert H[-1]!=0
    def op(a):
        return [z*z*p.derivative()+(j+1)*z*(a[j+1] if j+1<len(a) else 0) for j,p in enumerate(a)]
    data=[]
    factor=lcm(*range(1,n+m+2))**2
    for t in range(D+2):
        assert H==pair(row)
        assert all((v*factor/factorial(L)).denominator==1 for h in H for v in h.coeffs())
        data.append([p(1) for p in row])
        a,b,c=row[:q],row[q:q+r],row[q+r:]
        row=[v-w for v,w in zip(op(a),c+[0])]+[v-n*n*z*w for v,w in zip(op(b),c)]+[v+z*w+(1+2*n*z)*u for v,w,u in zip(op(c),b,c)]
        H=op(H)
    assert M(data).rank()==D
    print(n,m,r,L,D,flush=True)
if __name__=='__main__':
    for m in [10,14,20,25]:
        check(6*m+1,m,2)

