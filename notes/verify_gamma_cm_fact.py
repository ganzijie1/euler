"""Real ball checks and exact degree tests for the factorial rescaling."""
from math import factorial, comb, ceil, log
from flint import arb, ctx, fmpq as Q, fmpq_poly as Poly

def coeff(N,r):
    H=[Q(0)]
    for k in range(1,N+1):
        H.append(H[-1]+Q(1,k))
    den=[factorial(k)*comb(N,k)**r for k in range(N+1)]
    num=[v*(r*H[N-k]-(r-1)*H[k]) for k,v in enumerate(den)]
    return num,den

def evaluate(f,x):
    z=0
    for a in reversed(f):
        z=z*x+arb(a)
    return z

def degree(N,m,p,q):
    M=N*m
    h=Poly([-1]+[0]*(M-1)+[factorial(N)])
    def ratio(j):
        x=Poly([0]*j+[1])
        a,b=Poly(p)(x)%h,Poly(q)(x)%h
        g,s,t=b.xgcd(h)
        assert g==Poly([1])
        return (a*s)%h
    z=((m+1)*ratio(m)-m*ratio(m+1))%h
    # square-free minimal polynomial of the image by modular linear algebra
    from flint import nmod_mat
    prime=1000000007
    from flint import nmod_poly
    def reducepoly(f):
        return nmod_poly([int(a.p)*pow(int(a.q),-1,prime)%prime for a in f.coeffs()],prime)
    zz,hh=reducepoly(z),reducepoly(h)
    y=nmod_poly([1],prime)
    rows=[]
    for i in range(M):
        rows.append([int(y[k]) for k in range(M)])
        y=(y*zz)%hh
    assert nmod_mat(rows,prime).rank()==M

for N in (8,12,16,24,32,64,128,256,512,1024):
    m=ceil(log(N))
    p,q=coeff(N,3)
    if N<=24:
        degree(N,m,p,q)
    ctx.prec=5*N+256
    t=-arb(factorial(N)).log()/(N*m)
    def ratio(j):
        x=(t*j).exp()
        return evaluate(p,x)/evaluate(q,x)
    d=(m+1)*ratio(m)-m*ratio(m+1)-arb.const_euler()
    assert not d.contains(0)
    print(N,m,'log10abs',float(abs(d).log()/arb(10).log()),flush=True)
