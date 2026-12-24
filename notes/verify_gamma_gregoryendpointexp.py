from gamma_gregorylarge_data import data
from math import comb,factorial as fac
from flint import fmpq, fmpz_poly, fmpq_series,ctx,arb

def run(c):
    N=len(c)
    ctx.cap=2*N+2
    ctx.prec=7*N
    u=[(-1)**j*sum(x*comb(i,j) for i,x in enumerate(c)) for j in range(N)]
    H=fmpz_poly(u[:-1][::-1])
    x=fmpz_poly([0,1])
    A=fmpq_series([fmpq(1,i+1) for i in range(ctx.cap)])
    inv=1/A
    weight=[fmpq(1,2)]
    for i in range(1,2*N):
        weight.append(weight[-1]+inv[i+1])
    q=fmpq_series(u)/A
    S=sum(q[i]/i for i in range(1,N))
    true=arb.const_euler()*u[0]+S
    E=0
    row=[]
    improved=[]
    for r in range(1,next(i for i,z in enumerate(c) if z)+1):
        H,rem=divmod(H*x,1-x)
        assert not rem
        lam=fmpq(fac(N-1)*fac(r),fac(N+r))
        D=sum(q[i]*comb(N-i+r-2,r-1) for i in range(N))
        E+=D*lam*(N+r)/r
        exact=sum(q[0]/(N+i) for i in range(r))+S-sum(q[i]*comb(N-i+r-1,r)/comb(N+r-1,r)/i for i in range(1,N))
        assert E==exact
        d=H.degree()
        v=[sum(H[i]*comb(2*i,i+j)*4**(d-i) for i in range(j,d+1)) for j in range(d+1)]
        B=lam*(2*sum(map(abs,v))-abs(v[0]))/(2*4**d)
        assert abs(true-E)<B
        HH=H*H
        variance=sum(a*weight[i] for i,a in enumerate(HH))
        B2=lam**2*variance/2
        assert abs(true-E)**2<B2<=B**2
        improved.append(round(float(arb(E**2/B2).sqrt()),5))
        row.append(float(arb(abs(E)/B)))
    print(N,[round(t,5) for t in row],flush=True)
    print('weighted',improved,flush=True)
if __name__=='__main__':
    for c in data:run(c)
