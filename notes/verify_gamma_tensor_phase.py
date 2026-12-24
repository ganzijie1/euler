"""High precision independent checks of the two signs and the Mellin perturbation."""
import mpmath as mp
mp.mp.dps=85
def check(k):
    n=2**k
    h=mp.mpf(3*k+2)/n
    u=mp.pi/(3*k+2)
    D=mp.cos(2*u)**(n*(k+1))*mp.cos(u)**(2*n*k)
    def pert(z):
        return mp.exp(-2j*n*u)*(1-1j*mp.tan(2*u))**(-(n+z)*(k+1))*(1+1j*mp.tan(u))**(-(2*n-z)*k)
    assert all(abs(mp.im(pert(j))/D)<mp.mpf('1e-68') for j in range(-4,5))
    assert abs(mp.im(mp.diff(pert,0))/D-mp.pi)<mp.mpf('1e-68')
    m=3
    nodes=[mp.exp(h*j) for j in range(-m,m+1)]
    N=len(nodes)
    W=lambda t:mp.fprod((t-v)**2 for v in nodes)
    def M(j):
        return mp.rf(n,j)**(k+1)*mp.rf(2*n,-j)**k
    target=(k+1)*mp.digamma(n)-k*mp.digamma(2*n)
    for d in [N,N-1]:
        exps=list(range(-d,2*N-d))
        mat=[[a**j for j in exps] for a in nodes]+[[j*a**j for j in exps] for a in nodes]
        b=[mp.log(a) for a in nodes]+[1]*N
        c=mp.lu_solve(mp.matrix(mat),mp.matrix(b))
        val=mp.fsum(v*M(j) for v,j in zip(c,exps))
        err=(-1)**(d+1)*(target-val)
        assert err>mp.pi*D
        for t in [mp.mpf('0.72'),mp.mpf('1.31')]:
            delta=mp.log(t)-mp.fsum(v*t**j for v,j in zip(c,exps))
            rhs=(-1)**(d+1)*W(t)/t**d*mp.quad(lambda s:s**d/(W(-s)*(s+t)),[0,1,mp.inf])
            assert abs(delta/rhs-1)<mp.mpf('1e-45')
        print(k,d,mp.nstr(err,8),mp.nstr(mp.pi*D,8))
for k in [5,6,7,8]:
    check(k)

