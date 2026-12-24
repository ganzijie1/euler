from flint import fmpq as Q, fmpq_poly as Poly, arb, ctx
from math import log, lcm

def h(k):
    return Q.harmonic(k)-Q(1,2*k)

def pair(n,m):
    d=n.bit_length()-1
    assert n==2**d
    x=[Q(n*n,k*k) for k in range(n,n+m+1)]
    p=Poly([1])
    for y in x:
        p*=Poly([-y,1])
    moments=[Q(d)]+[Q(-4**j,4**j-1) for j in range(1,m+1)]
    w=[]
    for y in x:
        g=p//Poly([-y,1])
        w.append(sum(g[j]*a for j,a in enumerate(moments))/g(y))
    assert sum(w)==d
    if m<=32:
        for r in range(1,m+1):
            assert sum(z*y**r for z,y in zip(w,x))==moments[r]
    a=h(n)+sum(z*(h(k)-h(2*k)) for k,z in enumerate(w,n))
    return a,w

if __name__=='__main__':
    ctx.prec=3000
    for n in [2,4,8,16,32,64,128,256]:
        a,w=pair(n,n)
        err=arb.const_euler()-arb(a)
        assert err>0
        print(n,round(-float(err.log()),3),round(log(int(a.q)),3),round(log(lcm(*(int(z.q) for z in w))),3))
