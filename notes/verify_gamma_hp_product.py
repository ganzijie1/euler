"""Rational parameter recursion and Krylov rank checks."""
from flint import fmpq as Q, fmpq_mat as M, fmpq_poly as Poly
from math import comb, factorial, lcm
z=Poly([0,1])
def check(n,m,r,cap):
    harm=[Q(0)]
    for i in range(1,n+m+2):
        harm.append(harm[-1]+Q(1,i))
    q=r+1
    D=3*r
    L=(D*(m+1)-1-r*cap)//q
    l=L
    k=2*m+2-l-(cap-m-1)
    assert 0<l<n+cap
    T=M([[Q(1,x-y) if x!=y else harm[x+cap-m-1]-harm[l-1-x]+2*harm[n+m-x]-harm[x] for y in range(l)] for x in range(l)])
    F=M([[x**i for i in range(k)] for x in range(l)])
    W=[]
    for j in range(r):
        W+=F.transpose().tolist()
        F=T*F
    K=M(W)
    assert K.rank()==l
    w=[comb(n,i)**2*factorial(i) for i in range(n+1)]
    u=Poly(w)
    v=Poly([a*(2*harm[n-i]-harm[i]) for i,a in enumerate(w)])
    g=[Poly([1]),v,v.derivative()*z+u,u,u.derivative()*z]
    def coeff(j,h,s,i):
        if s<r: return int(j==i and h==s)
        a,b=divmod(s-r,r)
        if h not in (b,b+1) or j<i: return 0
        return g[1+a+2*(h-b)][j-i]
    A=M([[coeff(j,h,s,i) for s in range(D) for i in range(m+1)] for h in range(q) for j in range(L)])
    def tail(j,h,s,i):
        if s<r: return int(j==i and h==s)
        a,b=divmod(s-r,r)
        if b!=h or j>=i: return 0
        v=i-j
        return Q((-1)**v*factorial(v-1)*factorial(n)**2,factorial(n+v)**2)*(-v)**a
    A=M(A.tolist()+[[tail(j,h,s,i) for s in range(D) for i in range(m+1)] for h in range(q) for j in range(m-cap+1,m+1)])
    R,d=A.rref()
    assert d==q*L+r*cap
    piv=[next(j for j in range(A.ncols()) if R[i,j]) for i in range(d)]
    c=max(j for j in range(A.ncols()) if j not in piv)
    X=[Q(0)]*A.ncols()
    X[c]=1
    for i,j in enumerate(piv):
        X[j]=-R[i,c]
    assert (A*M([X]).transpose()).rank()==0
    den=lcm(*(int((Q(a)/factorial(i%(m+1))).denominator) for i,a in enumerate(X)))
    row=[Poly(X[i:i+m+1])*den for i in range(0,len(X),m+1)]
    def pair(row):
        a,b,c=row[:r],row[r:r+r],row[r+r:]
        return [(a[j] if j<r else 0)+(b[j]*g[1]+c[j]*g[2] if j<r else 0)+(b[j-1]*g[3]+c[j-1]*g[4] if j else 0) for j in range(q)]
    H=pair(row)
    assert H[-1]!=0
    def op(a):
        return [z*z*p.derivative()+(j+1)*z*(a[j+1] if j+1<len(a) else 0) for j,p in enumerate(a)]
    data=[]
    factor=lcm(*range(1,n+m+2))**2
    for t in range(D+2):
        assert H==pair(row)
        assert all((v*factor/factorial(L)).denominator==1 for h in H for v in h.coeffs())
        for j in range(m-cap+t+1,m+t+1):
            for h in range(q):
                assert not sum(tail(j,h,s,i)*row[s][i] for s in range(D) for i in range(max(0,j),m+t+1))
        data.append([p(1) for p in row])
        a,b,c=row[:r],row[r:r+r],row[r+r:]
        row=[v-w for v,w in zip(op(a),c)]+[v-n*n*z*w for v,w in zip(op(b),c)]+[v+z*w+(1+2*n*z)*u for v,w,u in zip(op(c),b,c)]
        H=op(H)
    assert M(data).rank()==D
    print(n,m,r,L,D,cap,flush=True)
if __name__=='__main__':
    for r in range(2,6):
        for m in [3,5,7]:
            check(m,m,r,m+2)
