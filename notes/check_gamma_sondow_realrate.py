"""Test the Bernstein-coordinate residual directly on a complete finite grid."""
import numpy as np
from scipy.special import gammaln


def run(n):
    v=np.arange(n+1,dtype=float)/n
    u=v[:,None]
    z=-np.log(np.maximum(1/n,v))
    b=z
    a=z[:,None]
    t=u*v
    s=np.maximum(1e-10,a+b)
    # The asymptotic cutoff n^(-1/100) would exceed 1/2 in these tests.
    delta=min(.08,n**(-.01))
    def cutoff(x):
        w=np.clip(x/delta-1,0,1)
        return w*w*(3-2*w)
    q=u-t-(1-t)*b/s
    # g_uu = 2v r_u -(1-t)r_uu for r=b/(a+b)
    r=np.maximum(1/n,u)
    guu=2*v*b/(r*s**2)-(1-t)*b*(2-s)/(r**2*s**3)
    q-=cutoff(t)*(u*(1-u)*guu-v*(1-v)*guu.T)/(2*n)
    assert np.max(abs(q[-1,:]))<1e-9 and np.max(abs(q[:,-1]))<1e-9
    c=np.zeros(n+1)
    c[0]=1
    y=v[1:-1]
    l=z[1:-1]
    c[1:-1]=1-(1-y)/l
    second=(l*(1+y)-2*(1-y))/(y*y*l**3)
    c[1:-1]-=cutoff(y)*y*(1-y)*second/(2*n)
    d=n*u*(q-np.roll(q,1,axis=0))-n*v*(q-np.roll(q,1,axis=1))
    residual=1-u+d
    w=n**(-4/3)+1/((n*v+1)*np.log(n)**2)+np.exp(-n*v/16)/np.log(n)
    support=(1-v)*w
    margin=np.zeros_like(t)
    fac=gammaln(np.arange(n+1)+1)
    for i in range(n+1):
        j=np.arange(n+1)[:,None]
        k=np.arange(i+1)
        g=j-k
        valid=(g>=0)&(g<=n-i)
        g=np.clip(g,0,n-i)
        p=valid*np.exp(fac[i]-fac[k]-fac[i-k]+fac[n-i]-fac[g]-fac[n-i-g]
                       -fac[n]+fac[j]+fac[n-j])
        assert np.max(abs(p.sum(axis=1)-1))<1e-10
        residual[i,:]-=p@c[:i+1]
        margin[i,:]=p@support[:i+1]
    assert abs(residual[-1,-1])<1e-9
    margin[-1,-1]=1
    ratio=abs(residual)/margin
    print(n,round(ratio.max(),6),np.unravel_index(ratio.argmax(),ratio.shape),
          round(np.log(n)*w[:-1].sum(),6),flush=True)


if __name__=='__main__':
    from threadpoolctl import threadpool_limits
    with threadpool_limits(limits=1):
        for n in (8,16,32,64,128,256,512):
            run(n)
