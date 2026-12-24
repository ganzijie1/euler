from flint import arb,ctx,fmpz_mat as Mat, fmpq_mat
from math import factorial as f,prod,isqrt,log
from itertools import product

def run(n,t):
    F=f(n)
    T=sum((-1)**j*f(j) for j in range(n))
    H=1<<(F.bit_length()*t//10)
    K=F**2
    ctx.prec=7*F.bit_length()+100
    A=arb(-1).exp()
    G=-arb(-1).ei()
    B=H**3*F
    a=int((A*B).mid().floor().unique_fmpz())
    g=int((G*B).mid().floor().unique_fmpz())
    assert abs(A*B-a)<2 and abs(G*B-g)<2
    L=Mat([[K,K*T,a*T-g],[0,K*F,a*F],[0,0,B]]).lll()
    U=L.tolist()
    def coords(r):
        u,v,z=map(int,r)
        assert u%K==v%K==0
        u//=K
        v//=K
        w,rem=divmod(z-a*v+g*u,B)
        assert rem==0 and (v-T*u)%F==0
        err=abs(A*v-G*u+w)
        return (arb(u*u+v*v)+(err*H**3/F)**2).sqrt()/H,err*H*H/F
    inv=fmpq_mat(L).inv()
    limit=2*isqrt(sum(int(x)**2 for x in U[0]))+10
    box=[]
    for j in range(3):
        b=sum(abs(inv[i,j]) for i in range(3))*limit
        box.append(range(-int(b),int(b)+1))
    best,err=coords(U[0])
    assert best*H*K+3*best*H<limit
    for vec in product(*box):
        if vec<=(0,0,0):
            continue
        r=[sum(vec[i]*int(U[i][j]) for i in range(3)) for j in range(3)]
        if sum(x*x for x in r)>limit**2:
            continue
        a0,b0=coords(r)
        assert a0>=arb('0.145')
        if a0<best:
            best,err=a0,b0
    return float(best),float(err)
if __name__=='__main__':
    for t in (6,7,8,9):
        out=[(*run(n,t),n) for n in range(12,133,4)]
        print(t,min(out),max(out),sum(v for v,e,n in out)/len(out))
