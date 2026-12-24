from flint import fmpq as Q, fmpz_poly as Poly, arb,ctx
from verify_gamma_bernoulli_inverse import inverse,vp
from sympy import factorint


def triangle(h,m):
    y=Poly([0,1])
    w0,w=Poly([]),y
    for j in range(1,h):
        w0,w=w,(y+2)*w-w0+2*y
    W=w//y
    a=inverse(m)
    c=[sum((-1)**i*W[i]*a[k-i] for i in range(min(k,h-1)+1)) for k in range(m+1)]
    assert c[0]==h*h
    for p,v in factorint(h).items():
        for k,x in enumerate(c):
            assert not x or (vp(x.p,p)-vp(x.q,p))*p**v*(p-1)>=-2*k
    z=Poly([0,1])
    den=Poly([1]*h)**2
    poly=z**(2*m)
    b=0
    while h*2**b<4*m:
        b+=1
    s=h*2**b
    def V(r):
        return 2*z**r-z**(2*r)-2*z**s+z**(2*s)
    for j in range(1-h,h):
        r=h*(2*m+j)
        e=0
        while r<4*m:
            r*=2
            e+=1
        q,rem=divmod(V(r)+(b-e)*V(2*s),den)
        assert not rem
        poly-=(h-abs(j))*q*z**(h-1)
    vals={}
    for t,u in enumerate(poly*den):
        if u:
            for p,v in factorint(t+1-h).items():
                vals[p]=vals.get(p,0)+v*u
    assert not any(vals.values()) and poly(1)==1
    r=Q(0)
    H=Q(0)
    for n,q in enumerate(poly):
        if n:
            H+=Q(1,n)
        if not q:
            continue
        f=(H-Q(1,2*n))*h*h
        u=Q(1,n*n-1)
        for k in range(1,m+1):
            f+=(-1)**(k-1)*c[k]*u
            u*=Q(2*k*(2*k+1),n*n-(k+1)**2)
        r+=q*f
    r/=h*h
    err=(-1)**(m+h-1)*(arb.const_euler()-r)
    assert err>0
    print(h,m,[vp(r.q,p) for p in [2,3,5,7]],float(arb(r.q).log()/m),float(-err.log()/m))


if __name__=='__main__':
    ctx.prec=1200
    for h in [2,3,4,6,12]:
        triangle(h,60)
