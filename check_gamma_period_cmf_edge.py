"""Interval signs at scale one for the order-three moment family."""
from flint import arb, ctx


def signs(n,d):
    h=[arb(0)]
    for i in range(1,n+d+1):
        h.append(h[-1]+arb(1)/i)
    w=arb(1)
    u=v=du=dv=arb(0)
    for i in range(n+1):
        c=2*(h[n-i]-h[i])-h[d+i]
        u+=w
        v+=c*w
        du+=i*w
        dv+=i*c*w
        w=w*(n-i)**2/((i+1)**2*(i+1+d))
    f=arb.const_euler()*u+v
    a=u*u+u*dv-v*du
    assert not f.contains(0) and not a.contains(0)
    return (1 if f>0 else -1,1 if a>0 else -1)


if __name__=='__main__':
    for k in [4,6,8,10,12,16,20]:
        n=k**3
        ctx.prec=10*k*k+160
        d0=round(3*2**(-2/3)*k*k+2**(2/3)*k)
        print(n,d0,[(d,signs(n,d)) for d in [d0-4*k//3,d0-k//2,d0,d0+k]],flush=True)
