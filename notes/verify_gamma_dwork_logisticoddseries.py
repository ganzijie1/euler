import mpmath as m
m.mp.dps=95
def test(N):
    g=[m.mpf(0)]
    L=0
    for k in range(1,N+1):
        g.append(1/m.mpf(2*k+1)-sum(g[j]/(2*(k-j)+1) for j in range(1,k)))
        L+=g[k]*((2*k-1)*(m.log(2)+m.harmonic(k-1)-m.harmonic(2*k-2))-m.mpf('.5'))
    S=m.mpf('.5')+L
    a=[1]
    for n in range(N):
        c=m.mpf(n+1)/(n+2)*m.binomial(2*n+2,n+1)/4**(n+1)
        I=sum(a[k]*m.factorial(2*k+2)*(2**(2*k+3)-1)*m.zeta(2*k+3)/m.pi**(2*k+2) for k in range(n+1))/m.factorial(2*n+2)
        A=m.beta(m.mpf('.5'),n+1)/2
        R=sum(g[k]*m.beta(k+m.mpf('.5'),n+1)/2 for k in range(1,N+1))
        assert 0<A-I-R<m.beta(N+m.mpf('1.5'),n+1)/2
        S+=c*(A-I-R)
        a=[4*(n+1)**2*x+y for x,y in zip(a+[0],[0]+a)]
    err=m.euler-S
    bound=m.beta(N+1,N+1)/2
    assert 0<err<bound
    return m.nstr(err,10),m.nstr(err/bound,8)
if __name__=='__main__':
    for N in (1,2,4,8,16,32,64,100):
        print(N,test(N))
