from flint import acb,arb,ctx,nmod_mat
from math import factorial
ctx.prec=10000
i=acb(0,1)
E=i.exp()
C=E*(i.expint(1)+i*arb.pi()/2)
g=arb.const_euler()
def nearest(w):
    a=(w.real+arb('0.5')).floor().unique_fmpz()
    b=(w.imag+arb('0.5')).floor().unique_fmpz()
    assert a is not None and b is not None
    return acb(a,b)
def digits(c,N):
    X=c
    R=E-1
    S=C+g*E
    for n in range(N):
        rot=i**((n+1)%4)
        x=X-nearest(X)
        X=(n+1)*X-factorial(n)*E
        w=(X-nearest(X)-(n+1)*x+R)/rot
        a=w.real.unique_fmpz()
        b=w.imag.unique_fmpz()
        assert a is not None and b is not None
        yield (int(a),int(b))
        R=(n+1)*R-rot
D=list(digits(C,800))
print('Real part 1:',[n for n,(x,y) in enumerate(D) if x==1])
for m in (20,50,100,200,400):
    print(m, [nmod_mat([[D[a+b][k] for a in range(m)] for b in range(m)],1000000007).rank() for k in range(2)])
for p,q in [(0,1),(1,1),(1,2),(4,7),(9,16),(30,53)]:
    z=list(digits(C+(g-arb(p)/q)*E,800))
    t=q
    for n in range(6*t,800-2*t):
        assert all(z[n+2*t][k]-2*z[n+t][k]+z[n][k]==0 for k in range(2))
    for h in range(1,t):
        assert any(z[n+2*h][k]-2*z[n+h][k]+z[n][k]!=0
                   for n in range(6*t,800-2*h) for k in range(2))
    if q==1:
        assert all(x==(p,0) for x in z[12:])
    if q>2 and 2*p>q:
        a,b=0,-1
        for n,(x,y) in enumerate(z):
            if n>=6*q:
                assert (x==1)==(a%q==0)
                if n%q==0:
                    assert y==n*(q-p)//q
            a,b=b,-(n+2)*(1+(n+1)*a)%q
    print(p,q,'ok')
