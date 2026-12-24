import mpmath as m
m.mp.dps=100
def check(n,s):
    r=s+3
    R=(2**(r-1)*m.mpf(n)**(s-1))**(1/m.mpf(s))
    def phase(z,j):
        def f(u):
            return m.loggamma(u) if not j else m.psi(j-1,u)
        return (3*(-1)**j*f(n-z)-s*f(1+z)-(r-1)*(-1)**j*f(2*n+1-z)
                +(m.pi*1j*z if not j else m.pi*1j if j==1 else 0))
    z=R*m.expj(m.pi/s)
    for step in range(15):
        z-=phase(z,1)/phase(z,2)
    J=m.exp(phase(z,0)-phase(0,0))*m.sqrt(-2*m.pi/phase(z,2))
    m.mp.dps=1500
    a=m.mpf(1)
    v=-3*m.harmonic(n-1)+(r-1)*m.harmonic(2*n)+m.euler
    t=u=0
    for l in range(n):
        t+=a
        u+=a*v
        if l+1<n:
            a*=-m.mpf(2*n-l)**(r-1)/((l+1)**s*(n-l-1)**3)
            v+=m.mpf(3)/(n-l-1)-m.mpf(s)/(l+1)-m.mpf(r-1)/(2*n-l)
    m.mp.dps=100
    rel=abs((t+1j*u/m.pi)/(2*J)-1)
    print(n,s,m.nstr(R,6),m.nstr(rel,6))
    if n>=2000:
        assert rel<1/R
for s in (2,3):
    for n in (100,900,2000,3000):
        check(n,s)
